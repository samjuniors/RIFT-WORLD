interface Env { DB: D1Database; ACCESS_TEAM_DOMAIN: string; ACCESS_AUD: string; FOUNDER_EMAIL: string; DASHBOARD_ORIGIN?: string; TASK_LEASE_SECONDS?: string; }
interface D1Result<T = Record<string, unknown>> { success: boolean; results?: T[]; meta?: { changes?: number }; }
interface D1PreparedStatement { bind(...values: unknown[]): D1PreparedStatement; first<T = Record<string, unknown>>(): Promise<T | null>; all<T = Record<string, unknown>>(): Promise<D1Result<T>>; run(): Promise<D1Result>; }
interface D1Database { prepare(query: string): D1PreparedStatement; batch<T = unknown>(statements: D1PreparedStatement[]): Promise<D1Result<T>[]>; }
type Json = Record<string, unknown>;
const json = (data: Json, status = 200, headers: HeadersInit = {}) => new Response(JSON.stringify(data), { status, headers: { 'content-type':'application/json; charset=utf-8', 'cache-control':'no-store', 'x-content-type-options':'nosniff', ...headers } });
const error = (message: string, status: number) => json({ error: message }, status);
const now = () => new Date().toISOString();
const uuid = () => crypto.randomUUID();
const encoder = new TextEncoder();
async function sha256(value: string): Promise<string> { const digest = await crypto.subtle.digest('SHA-256', encoder.encode(value)); return [...new Uint8Array(digest)].map(b => b.toString(16).padStart(2,'0')).join(''); }
function bearer(request: Request): string | null { const match = /^Bearer ([A-Za-z0-9._~-]{24,256})$/.exec(request.headers.get('authorization') || ''); return match?.[1] ?? null; }
async function body(request: Request): Promise<Json | null> { if (!request.headers.get('content-type')?.toLowerCase().includes('application/json')) return null; try { const v: unknown = await request.json(); return v && typeof v === 'object' && !Array.isArray(v) ? v as Json : null; } catch { return null; } }
const text = (v: unknown, max = 2000): string | null => typeof v === 'string' && v.trim().length > 0 && v.length <= max ? v.trim() : null;
let accessKeysCache: { expiresAt: number; keys: JsonWebKey[] } | null = null;
function decodePart(value: string): Uint8Array {
 const normalized=value.replace(/-/g,'+').replace(/_/g,'/');
 const binary=atob(normalized.padEnd(Math.ceil(normalized.length/4)*4,'='));
 return Uint8Array.from(binary,c=>c.charCodeAt(0));
}
async function accessKeys(domain: string): Promise<JsonWebKey[]> {
 if(accessKeysCache && accessKeysCache.expiresAt>Date.now()) return accessKeysCache.keys;
 const response=await fetch('https://'+domain+'/cdn-cgi/access/certs',{headers:{accept:'application/json'}});
 if(!response.ok) throw new Error('Access JWKS unavailable');
 const payload=await response.json() as {keys?:JsonWebKey[]};
 if(!Array.isArray(payload.keys)||payload.keys.length===0) throw new Error('Access JWKS invalid');
 accessKeysCache={keys:payload.keys,expiresAt:Date.now()+5*60*1000};
 return payload.keys;
}
async function requireAdmin(req: Request, env: Env): Promise<boolean> {
 const domain=env.ACCESS_TEAM_DOMAIN||'';
 if(!/^[a-z0-9-]+\\.cloudflareaccess\\.com$/i.test(domain)||!env.ACCESS_AUD||!env.FOUNDER_EMAIL) return false;
 const token=req.headers.get('cf-access-jwt-assertion');
 if(!token) return false;
 const parts=token.split('.');
 if(parts.length!==3) return false;
 try {
  const header=JSON.parse(new TextDecoder().decode(decodePart(parts[0]))) as {alg?:string;kid?:string};
  const claims=JSON.parse(new TextDecoder().decode(decodePart(parts[1]))) as {iss?:string;aud?:string|string[];exp?:number;nbf?:number;email?:string};
  if(header.alg!=='RS256'||!header.kid||claims.iss!=='https://'+domain) return false;
  const audiences=Array.isArray(claims.aud)?claims.aud:[claims.aud];
  if(!audiences.includes(env.ACCESS_AUD)||typeof claims.exp!=='number'||claims.exp<=Math.floor(Date.now()/1000)) return false;
  if(typeof claims.nbf==='number'&&claims.nbf>Math.floor(Date.now()/1000)) return false;
  if((claims.email||'').toLowerCase()!==env.FOUNDER_EMAIL.toLowerCase()) return false;
  const jwk=(await accessKeys(domain)).find(key=>key.kid===header.kid);
  if(!jwk) return false;
  const key=await crypto.subtle.importKey('jwk',jwk,{name:'RSASSA-PKCS1-v1_5',hash:'SHA-256'},false,['verify']);
  const valid=await crypto.subtle.verify('RSASSA-PKCS1-v1_5',key,decodePart(parts[2]),encoder.encode(parts[0]+'.'+parts[1]));
  return valid;
 } catch { return false; }
}
async function requireWorker(req: Request, env: Env): Promise<{id:string}|null> { const token = bearer(req); if (!token) return null; const row = await env.DB.prepare('SELECT id FROM workers WHERE token_hash = ? AND revoked_at IS NULL').bind(await sha256(token)).first<{id:string}>(); return row ? {id:row.id} : null; }
function audit(db: D1Database, taskId: string, actor: string, event: string, payload: Json = {}) { return db.prepare('INSERT INTO task_events (id,task_id,actor_type,actor_id,event_type,payload_json,created_at) VALUES (?,?,?,?,?,?,?)').bind(uuid(),taskId,actor.startsWith('worker:')?'worker':'founder',actor,event,JSON.stringify(payload),now()); }
function globalAudit(db: D1Database, actorType: string, actorId: string, event: string, payload: Json = {}) { return db.prepare('INSERT INTO audit_events (id,actor_type,actor_id,event_type,payload_json,created_at) VALUES (?,?,?,?,?,?)').bind(uuid(),actorType,actorId,event,JSON.stringify(payload),now()); }
async function handle(req: Request, env: Env): Promise<Response> {
 const path = new URL(req.url).pathname;
 if (req.method === 'OPTIONS') return new Response(null,{status:204});
 if (path === '/api/health' && req.method === 'GET') return json({ok:true,service:'rift-world-studio-api',persistence:'d1',execution:'not-configured'});
 if (path === '/api/audit' && req.method === 'GET') { if(!await requireAdmin(req,env)) return error('Unauthorized',401); const r=await env.DB.prepare("SELECT id,task_id,actor_type,actor_id,event_type,payload_json,created_at FROM task_events UNION ALL SELECT id,NULL AS task_id,actor_type,actor_id,event_type,payload_json,created_at FROM audit_events ORDER BY created_at DESC LIMIT 100").all(); return json({events:r.results??[]}); }
 if (path === '/api/workers' && req.method === 'GET') { if(!await requireAdmin(req,env)) return error('Unauthorized',401); const r=await env.DB.prepare('SELECT id,name,platform,created_at,last_seen_at,revoked_at FROM workers ORDER BY created_at DESC LIMIT 100').all(); return json({workers:r.results??[]}); }
 if (path === '/api/tasks/review' && req.method === 'POST') { if(!await requireAdmin(req,env)) return error('Unauthorized',401); const input=await body(req), taskId=text(input?.task_id,64), decision=text(input?.decision,16), notes=typeof input?.notes==='string'?input.notes.slice(0,4000):''; if(!taskId||!['approve','reject'].includes(decision??'')) return error('task_id and approve/reject decision required',400); const status=decision==='approve'?'done':'queued', ts=now(); const r=await env.DB.prepare("UPDATE tasks SET status=?,review_notes=?,updated_at=? WHERE id=? AND status='review'").bind(status,notes,ts,taskId).run(); if((r.meta?.changes??0)!==1) return error('Task is not awaiting review',409); await audit(env.DB,taskId,'founder',decision==='approve'?'task.approved':'task.rejected',{notes}).run(); return json({task_id:taskId,status}); }
 if (path === '/api/tasks' && req.method === 'GET') { if (!await requireAdmin(req,env)) return error('Unauthorized',401); const r=await env.DB.prepare('SELECT id,title,department,priority,status,acceptance_criteria,created_at,updated_at,lease_owner,lease_expires_at FROM tasks ORDER BY created_at DESC LIMIT 100').all(); return json({tasks:r.results ?? []}); }
 if (path === '/api/tasks' && req.method === 'POST') { if (!await requireAdmin(req,env)) return error('Unauthorized',401); const input=await body(req); const title=text(input?.title,160), department=text(input?.department,80), priority=text(input?.priority,12); const acceptance=typeof input?.acceptance_criteria==='string'?input.acceptance_criteria.slice(0,8000):''; if(!title||!department||!['low','normal','high','critical'].includes(priority??'')) return error('title, department and valid priority required',400); const id=uuid(), ts=now(); await env.DB.batch([env.DB.prepare('INSERT INTO tasks (id,title,department,priority,status,acceptance_criteria,created_at,updated_at) VALUES (?,?,?,?,?,?,?,?)').bind(id,title,department,priority,'queued',acceptance,ts,ts),audit(env.DB,id,'founder','task.created',{title,department,priority})]); return json({id,status:'queued'},201); }
 if (path === '/api/workers/enroll' && req.method === 'POST') { if(!await requireAdmin(req,env)) return error('Unauthorized',401); const input=await body(req), name=text(input?.name,100), platform=text(input?.platform,80); if(!name||!platform) return error('name and platform required',400); const id=uuid(), token=[...crypto.getRandomValues(new Uint8Array(32))].map(b=>b.toString(16).padStart(2,'0')).join(''); await env.DB.batch([env.DB.prepare('INSERT INTO workers (id,name,platform,token_hash,created_at,last_seen_at) VALUES (?,?,?,?,?,?)').bind(id,name,platform,await sha256(token),now(),now()),globalAudit(env.DB,'founder','founder','worker.enrolled',{worker_id:id,name,platform})]); return json({worker_id:id,token,warning:'Store securely; this token is shown only once.'},201); }
 if (path === '/api/workers/revoke' && req.method === 'POST') { if(!await requireAdmin(req,env)) return error('Unauthorized',401); const input=await body(req), id=text(input?.worker_id,64); if(!id) return error('worker_id required',400); const ts=now(); const r=await env.DB.prepare('UPDATE workers SET revoked_at=? WHERE id=? AND revoked_at IS NULL').bind(ts,id).run(); const revoked=(r.meta?.changes??0)>0; if(revoked) await globalAudit(env.DB,'founder','founder','worker.revoked',{worker_id:id}); return json({revoked}); }
 if (path.startsWith('/api/workers/')) { const worker=await requireWorker(req,env); if(!worker) return error('Invalid or revoked worker credential',401); const ts=now();
  if(path==='/api/workers/heartbeat'&&req.method==='POST'){await env.DB.prepare('UPDATE workers SET last_seen_at=? WHERE id=? AND revoked_at IS NULL').bind(ts,worker.id).run();return json({ok:true,worker_id:worker.id,server_time:ts});}
  if(path==='/api/workers/claim'&&req.method==='POST'){const lease=Math.min(900,Math.max(30,Number(env.TASK_LEASE_SECONDS||180))), expires=new Date(Date.now()+lease*1000).toISOString(); const task=await env.DB.prepare("UPDATE tasks SET status='in_progress',lease_owner=?,lease_expires_at=?,attempts=attempts+1,updated_at=? WHERE id=(SELECT id FROM tasks WHERE status='queued' OR (status='in_progress' AND lease_expires_at<?) ORDER BY CASE priority WHEN 'critical' THEN 0 WHEN 'high' THEN 1 WHEN 'normal' THEN 2 ELSE 3 END,created_at LIMIT 1) AND (status='queued' OR (status='in_progress' AND lease_expires_at<?)) RETURNING id,title,department,priority,acceptance_criteria,attempts,lease_expires_at").bind(worker.id,expires,ts,ts,ts).first<Json>(); if(!task)return json({task:null}); await audit(env.DB,String(task.id),'worker:'+worker.id,'task.claimed',{lease_expires_at:expires}).run(); return json({task});}
  const action=/^\/api\/workers\/(complete|fail)$/.exec(path); if(action&&req.method==='POST'){const input=await body(req), taskId=text(input?.task_id,64), evidence=typeof input?.evidence==='string'?input.evidence.slice(0,12000):''; if(!taskId)return error('task_id required',400); const success=action[1]==='complete', status=success?'review':'queued'; const r=await env.DB.prepare("UPDATE tasks SET status=?,lease_owner=NULL,lease_expires_at=NULL,result_evidence=?,updated_at=? WHERE id=? AND status='in_progress' AND lease_owner=? AND lease_expires_at>?").bind(status,evidence,ts,taskId,worker.id,ts).run(); if((r.meta?.changes??0)!==1)return error('Lease expired or task is not owned by this worker',409); await audit(env.DB,taskId,'worker:'+worker.id,success?'task.submitted_for_review':'task.failed',{evidence_length:evidence.length}).run(); return json({task_id:taskId,status});}
 }
 return error('Not found',404);
}
export default { async fetch(req: Request, env: Env): Promise<Response> { const origin=req.headers.get('origin'), allowed=env.DASHBOARD_ORIGIN||'http://localhost:8788'; if(origin&&origin!==allowed)return error('Origin not allowed',403); try { const response=await handle(req,env); const headers=new Headers(response.headers); headers.set('access-control-allow-methods','GET,POST,OPTIONS'); headers.set('access-control-allow-headers','authorization,content-type'); headers.set('access-control-max-age','600'); headers.set('vary','Origin'); if(origin===allowed)headers.set('access-control-allow-origin',origin); return new Response(response.body,{status:response.status,headers}); } catch { return error('Internal server error',500); } } };
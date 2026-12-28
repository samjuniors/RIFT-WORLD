import { createInterface } from "node:readline";
import { pathToFileURL } from "node:url";

export const API_ORIGIN = "https://rift-studio.samjuniors.com";
export const HEARTBEAT_INTERVAL_MS = 60_000;
export const REQUEST_TIMEOUT_MS = 10_000;

export const manifest = Object.freeze({
  protocol_version: "rift.worker.v1",
  providers: ["claude_code", "codex"],
  execution_zones: ["cloud_then_pc", "pc_required"],
  capabilities: ["repo_read", "test_runner", "unreal_editor"],
});

export function parseCredentials(value) {
  const parsed = JSON.parse(value);
  if (!parsed || typeof parsed !== "object" || Array.isArray(parsed)) {
    throw new Error("Credential input must be a JSON object.");
  }
  for (const key of ["worker_token", "access_client_id", "access_client_secret"]) {
    if (typeof parsed[key] !== "string" || parsed[key].trim().length < 8) {
      throw new Error(`Missing or invalid ${key}.`);
    }
  }
  return {
    workerToken: parsed.worker_token.trim(),
    accessClientId: parsed.access_client_id.trim(),
    accessClientSecret: parsed.access_client_secret.trim(),
  };
}

export function authHeaders(credentials) {
  return {
    authorization: `Bearer ${credentials.workerToken}`,
    "cf-access-client-id": credentials.accessClientId,
    "cf-access-client-secret": credentials.accessClientSecret,
    "content-type": "application/json",
  };
}

async function post(path, credentials, payload) {
  const response = await fetch(new URL(path, API_ORIGIN), {
    method: "POST",
    headers: authHeaders(credentials),
    body: JSON.stringify(payload),
    signal: AbortSignal.timeout(REQUEST_TIMEOUT_MS),
  });
  const text = await response.text();
  let body;
  try { body = text ? JSON.parse(text) : {}; } catch { body = {}; }
  if (!response.ok) {
    const reason = typeof body.error === "string" ? body.error : `HTTP ${response.status}`;
    throw new Error(`${path} failed: ${reason}`);
  }
  return body;
}

export async function handshake(workerId, credentials) {
  const result = await post("/api/workers/handshake", credentials, manifest);
  if (result.ok !== true || result.worker_id !== workerId ||
      result.protocol_version !== manifest.protocol_version) {
    throw new Error("Worker handshake response did not match the expected identity or protocol.");
  }
  return result;
}

export async function heartbeat(workerId, credentials) {
  const result = await post("/api/workers/heartbeat", credentials, {});
  if (result.ok !== true || result.worker_id !== workerId) {
    throw new Error("Worker heartbeat response did not match the expected identity.");
  }
  return result;
}

function readCredentialLine() {
  return new Promise((resolve, reject) => {
    const rl = createInterface({ input: process.stdin, terminal: false });
    rl.once("line", (line) => { rl.close(); resolve(line); });
    rl.once("error", reject);
    rl.once("close", () => reject(new Error("No credential bundle received on stdin.")));
  });
}

async function main() {
  const workerIndex = process.argv.indexOf("--worker-id");
  const workerId = workerIndex >= 0 ? process.argv[workerIndex + 1] : "";
  if (!workerId || !/^[a-f0-9-]{16,64}$/i.test(workerId)) {
    throw new Error("Usage: node worker/local/worker.mjs --worker-id <worker-id>");
  }

  process.stderr.write("RIFT Studio local worker v1. Credentials are read once from stdin and are never written to disk.\n");
  const line = await readCredentialLine();
  if (line.length > 4096) throw new Error("Credential bundle exceeds the 4 KiB input limit.");
  const credentials = parseCredentials(line);

  const connected = await handshake(workerId, credentials);
  process.stdout.write(`Handshake verified for worker ${connected.worker_id}.\n`);
  process.stdout.write("Registered providers: Claude Code, Codex. Unreal Engine 5.9 capability declared.\n");
  process.stdout.write("Safe mode: heartbeat only; task claiming and command execution are disabled.\n");

  let stopping = false;
  const stop = () => { stopping = true; };
  process.once("SIGINT", stop);
  process.once("SIGTERM", stop);

  while (!stopping) {
    await new Promise(resolve => setTimeout(resolve, HEARTBEAT_INTERVAL_MS));
    if (stopping) break;
    try {
      await heartbeat(workerId, credentials);
      process.stdout.write(`Heartbeat OK ${new Date().toISOString()}\n`);
    } catch (error) {
      process.stderr.write(`Heartbeat failed: ${error.message}\n`);
      process.exitCode = 1;
      break;
    }
  }
  process.stdout.write("RIFT Studio local worker stopped.\n");
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  main().catch(error => {
    process.stderr.write(`RIFT worker error: ${error.message}\n`);
    process.exitCode = 1;
  });
}

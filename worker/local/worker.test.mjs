import test from "node:test";
import assert from "node:assert/strict";
import { manifest, parseCredentials, authHeaders } from "./worker.mjs";

const valid = JSON.stringify({
  worker_token: "worker-token-123456789",
  access_client_id: "access-id-123456789",
  access_client_secret: "access-secret-123456789",
});

test("manifest advertises only verified provider and host capabilities", () => {
  assert.deepEqual(manifest.providers, ["claude_code", "codex"]);
  assert.deepEqual(manifest.execution_zones, ["cloud_then_pc", "pc_required"]);
  assert.deepEqual(manifest.capabilities, ["repo_read", "test_runner", "unreal_editor"]);
  assert.equal(manifest.protocol_version, "rift.worker.v1");
});

test("credential parser accepts a complete in-memory bundle", () => {
  const credentials = parseCredentials(valid);
  assert.equal(credentials.workerToken, "worker-token-123456789");
  assert.equal(credentials.accessClientId, "access-id-123456789");
  assert.equal(credentials.accessClientSecret, "access-secret-123456789");
});

test("credential parser rejects missing or malformed fields", () => {
  assert.throws(() => parseCredentials("{}"), /worker_token/);
  assert.throws(() => parseCredentials("[]"), /JSON object/);
  assert.throws(() => parseCredentials("not-json"), /JSON/);
});

test("auth headers keep worker and Access credentials in separate headers", () => {
  const headers = authHeaders(parseCredentials(valid));
  assert.equal(headers.authorization, "Bearer worker-token-123456789");
  assert.equal(headers["cf-access-client-id"], "access-id-123456789");
  assert.equal(headers["cf-access-client-secret"], "access-secret-123456789");
  assert.equal(headers["content-type"], "application/json");
});

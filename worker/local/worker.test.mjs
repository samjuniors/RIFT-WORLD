import test from "node:test";
import assert from "node:assert/strict";
import { generateKeyPairSync, publicEncrypt, constants } from "node:crypto";
import { Readable } from "node:stream";
import { manifest, parseCredentials, authHeaders, decryptAccessCredentials, readCredentialLine } from "./worker.mjs";

const valid = JSON.stringify({
  worker_token: "a".repeat(64),
  access_client_id: "access-id-123456789",
  access_client_secret: "access-secret-123456789",
});

test("credential reader resolves one line even when stdin closes immediately after it", async () => {
  const token = "a".repeat(64);
  const input = Readable.from([`${token}\n`]);
  assert.equal(await readCredentialLine(input), token);
});

test("credential reader rejects stdin that closes before any line arrives", async () => {
  await assert.rejects(readCredentialLine(Readable.from([])), /No credential received on stdin/);
});

test("manifest advertises only verified provider and host capabilities", () => {
  assert.deepEqual(manifest.providers, ["claude_code", "codex"]);
  assert.deepEqual(manifest.execution_zones, ["cloud_then_pc", "pc_required"]);
  assert.deepEqual(manifest.capabilities, ["repo_read", "test_runner", "unreal_editor"]);
  assert.equal(manifest.protocol_version, "rift.worker.v1");
});

test("credential parser accepts a complete in-memory bundle", () => {
  const credentials = parseCredentials(valid);
  assert.equal(credentials.workerToken, "a".repeat(64));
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
  assert.equal(headers.authorization, `Bearer ${"a".repeat(64)}`);
  assert.equal(headers["cf-access-client-id"], "access-id-123456789");
  assert.equal(headers["cf-access-client-secret"], "access-secret-123456789");
  assert.equal(headers["content-type"], "application/json");
});

test("encrypted Access credentials decrypt only with the matching private key", () => {
  const keys = generateKeyPairSync("rsa", { modulusLength: 2048 });
  const clear = JSON.stringify({
    access_client_id: "access-id-123456789",
    access_client_secret: "access-secret-123456789",
  });
  const cipher = publicEncrypt({
    key: keys.publicKey,
    padding: constants.RSA_PKCS1_OAEP_PADDING,
    oaepHash: "sha256",
  }, Buffer.from(clear));
  const envelope = JSON.stringify({
    algorithm: "RSA-OAEP-3072-SHA256",
    encrypted_credentials: cipher.toString("base64"),
  });
  assert.deepEqual(
    decryptAccessCredentials(envelope, keys.privateKey),
    { accessClientId: "access-id-123456789", accessClientSecret: "access-secret-123456789" }
  );
  assert.throws(() => decryptAccessCredentials(envelope, generateKeyPairSync("rsa", { modulusLength: 2048 }).privateKey));
});

test("encrypted credential parser rejects wrong algorithm and oversized input", () => {
  assert.throws(() => decryptAccessCredentials(JSON.stringify({algorithm:"none",encrypted_credentials:"abc"}), "unused"), /Invalid encrypted/);
  assert.throws(() => decryptAccessCredentials(JSON.stringify({algorithm:"RSA-OAEP-3072-SHA256",encrypted_credentials:"x".repeat(4097)}), "unused"), /Invalid encrypted/);
});

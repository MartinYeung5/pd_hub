# Implementation Plan

## 1. Bootstrap the monorepo

Create workspace packages under the designated source directories. Pin Node, pnpm, Python, and dependency lockfiles. Add formatting, linting, TypeScript strict mode, Python lint/type checks, unit tests, and conventional pull-request review. Keep shared schemas in a source package and validate every network boundary.

**Exit:** clean install and root `pnpm check` pass on a fresh machine.

## 2. Build mock contracts first

Define products, orders, ratings, health responses, error envelopes, pagination, idempotency keys, and request IDs. Implement repositories behind interfaces so the web/API can use deterministic synthetic fixtures before any chain code. Reject unknown fields and bound quantity, vector size, payload size, and timeouts.

**Exit:** contract, unit, integration, and browser tests run offline with no wallet.

## 3. Implement persistence and authorization

Add migrations for products, orders, ratings, consent evidence, audit events, and retention state. Separate buyer, operator, and service roles. Use opaque identifiers, encrypt sensitive fields, avoid raw event logs, redact telemetry, and make deletion/expiry jobs testable. Store neither wallet secret material nor direct identity mappings in the application database.

**Exit:** migrations roll forward/back in staging; access-control and retention tests pass.

## 4. Integrate miner/validator adapters

Implement signed server-to-server requests with nonce/timestamp replay protection, strict audience/host allowlists, response schemas, circuit breakers, and short deadlines. Keep matching in miner infrastructure, not Vercel functions. Validator scoring must be deterministic, versioned, explainable, resistant to duplicate ratings, and tested against manipulation. Signing keys stay on node hosts or a secret manager.

**Exit:** mock adapters pass; local Python nodes interoperate; failure modes degrade safely.

## 5. Add chain read/write separation

Chain reads may be exposed through a server adapter and cached. Weight-setting, registration, and other writes must run only in the validator/operator environment. The web deployment must not possess a coldkey. Network and netuid are explicit and displayed; testnet and mainnet configurations cannot share wallet paths.

**Exit:** local-chain protocol loop is documented and repeatable with disposable wallets.

## 6. Testnet readiness

Provision testnet wallets and funds out of band, verify official CLI syntax against the installed version, register nodes, run end-to-end upload/match/score/weight cycles, measure latency and score differentiation, test restart and rollback, and collect immutable release evidence. Testnet credentials are required; this package does not provide them.

**Exit:** readiness checklist in the runbook is signed by engineering, security, operations, and legal/privacy owners.

## 7. Production preparation

Complete threat modeling, penetration testing, dependency/SBOM review, privacy impact assessment, jurisdiction-specific legal advice, incident and breach exercises, backups and restore proof, capacity tests, observability, budgets, on-call ownership, and a canary plan. Reconfirm current Bittensor commands, costs, activation behavior, and parameters from authoritative documentation at deployment time; they are dynamic.

**Exit:** written go/no-go approval. No automatic testnet-to-mainnet promotion.

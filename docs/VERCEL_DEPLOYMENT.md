# Vercel Deployment

## Architecture boundary

Deploy only the web/API workspace to Vercel. Miner/validator processes are long-running stateful Python services and must run on separate hardened infrastructure. Never upload coldkeys, hotkeys, mnemonics, wallet directories, or validator signing capability to Vercel.

## Preview

1. Import the repository and select the web workspace as Root Directory.
2. Match the repository's pinned Node and pnpm versions; use the frozen lockfile.
3. Set preview variables: `PDH_MODE=mock`, mock endpoint, preview database, `NEXT_PUBLIC_NETWORK=mock`, `NEXT_PUBLIC_CHAIN_READS_ENABLED=false`.
4. Use a preview-only database and synthetic seed data; do not clone production data.
5. Deploy and run smoke tests for health, auth, ordering, matching, rating, error handling, and log redaction.

## Production

1. Create separate Production variables. Public variables may contain only nonsecret display configuration.
2. Put server secrets in Vercel encrypted environment variables or an approved external secret manager; rotate after staff/vendor changes.
3. Configure an allowlisted HTTPS miner gateway with signed requests. Set timeouts, retries with jitter, rate limits, idempotency, and circuit breakers.
4. Apply migrations as a controlled pre-deploy task with backup and rollback proof—not opportunistically in request handlers.
5. Deploy a canary, run smoke tests, inspect errors/latency, then promote.
6. Record commit, artifact digest, migration, approver, variables changed, and rollback target.

Rollback means restoring the prior immutable deployment and using a schema-compatible migration strategy. If integrity or confidentiality is in doubt, disable ordering/matching first, preserve evidence, rotate credentials, and invoke incident response.

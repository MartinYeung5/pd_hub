# Testing and CI

## Test layers

- **Static:** formatting, lint, strict TypeScript, Python type checks, secret scanning, dependency review.
- **Unit:** matching, scoring, consent scope, retention, authorization, serializers, replay defense.
- **Contract:** API schemas and TypeScript/Python interoperability.
- **Integration:** PostgreSQL migrations, transaction behavior, mock miner timeouts and malformed responses.
- **End to end:** synthetic upload, order, match, rating, dashboard; no live-chain writes in pull requests.
- **Protocol:** local-chain and testnet suites run manually in protected environments with credentials.
- **Nonfunctional:** load, abuse, re-identification risk, backup/restore, failover, and incident drills.

CI must use least-privilege tokens, pinned actions, protected environments, immutable artifacts, and no secrets for forked pull requests. Mainnet jobs must not exist in ordinary CI. Preview deployments use mock services and synthetic data.

The supplied workflow validates the operations package. Source-package owners should extend it with lockfile-based install, lint, typecheck, unit and integration jobs, plus Python checks. Required branch checks should include operations validation, build, tests, dependency review, and secret scanning.

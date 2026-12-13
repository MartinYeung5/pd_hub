# Security Policy

## Reporting

Do not open public issues for vulnerabilities. Configure a private security contact and response mailbox before public launch. Until then, restrict the repository and deployments to authorized contributors.

## Secret and wallet rules

- Coldkeys remain offline; use dual control for owner actions.
- Hotkeys are per environment and per role, least privilege, encrypted at rest, and rotated.
- Wallet files and mnemonics never enter Git, CI, Vercel, Docker images, logs, screenshots, tickets, or chat.
- Production and testnet credentials never share hosts or paths.
- Use short-lived CI identity federation where supported; audit every secret read.

## Baseline controls

Threat modeling, protected branches, signed releases, pinned dependencies/actions/images, SBOMs, vulnerability and secret scanning, input schemas, authz, rate limiting, replay protection, SSRF egress allowlists, TLS, database encryption, redacted structured logs, immutable audit events, backups, restore tests, incident exercises, and timely patching are release requirements.

Report suspected wallet compromise, data exposure, signature bypass, scoring manipulation, re-identification, dependency compromise, or authorization failure immediately. Mainnet launch remains blocked until a private reporting channel and on-call incident owner exist.

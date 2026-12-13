# Deployment Runbook

## Mock/local checklist

- [ ] `.env` derives from the safe template and `PDH_MODE=mock`.
- [ ] Synthetic seed validation, static checks, tests, and build pass.
- [ ] PostgreSQL health and migration rollback are verified.
- [ ] Miner failures, malformed data, replay, timeout, and duplicate order tests pass.
- [ ] Logs contain no payload vectors, secrets, direct identifiers, or authorization headers.

## Testnet readiness

- [ ] Official Bittensor CLI/SDK versions and current commands were rechecked.
- [ ] Separate owner, validator, and miner testnet wallets exist; backups were tested.
- [ ] Testnet endpoint, netuid, wallet names/paths, and test funds were provisioned outside Git.
- [ ] Coldkey remains offline; node hosts expose only required ports.
- [ ] Registration and chain writes require an operator confirmation showing network and netuid.
- [ ] End-to-end matching, validation, scoring, weight setting, restart, and recovery pass.
- [ ] Metrics cover availability, latency, score distributions, rejected signatures, replay attempts, chain lag, wallet balance, and registration state.
- [ ] Security and privacy reviews approve the synthetic/test dataset.

Example commands in the source brief are indicative only. CLI interfaces and chain economics change; use `btcli --help` and current authoritative documentation before execution. Never paste a mnemonic into a shell command or ticket.

## Mainnet go/no-go

**No-go by default.** Proceed only if every item has a named approver and timestamp:

- [ ] Legal opinions cover applicable jurisdictions, roles, authorization, data transfers, buyer terms, deletion, and incident duties.
- [ ] A privacy impact assessment and independent re-identification test pass.
- [ ] Three or more genuine buyers demonstrate repeat demand; retention and score-quality gates are independently verified.
- [ ] Current registration cost, funds at risk, activation rules, emissions, collateral, validator permit/stake, and all hyperparameters are confirmed.
- [ ] External security assessment, threat model, SBOM, dependency review, load test, backup restore, disaster recovery, and incident tabletop pass.
- [ ] Owner coldkey governance uses offline controls and dual approval; hotkeys are isolated and rotation tested.
- [ ] Production miner/validator capacity, monitoring, paging, runbooks, budget limits, and 24/7 ownership exist.
- [ ] Canary scope, stop conditions, rollback, communications, and evidence retention are approved.
- [ ] Vercel has read-only/public configuration only; no chain-write wallet is present.

## Change procedure

1. Open a change record with commit, network, netuid, expected effect, risks, and rollback.
2. Verify backups, health, balances, clock synchronization, endpoint certificates, and alerting.
3. Obtain dual approval for wallet or chain changes.
4. Deploy canary; pause on signature failures, data-integrity alarms, unexpected chain state, or budget threshold breach.
5. Validate business and technical metrics, then expand gradually.
6. Archive command output with secrets redacted and close the change.

## Incident priorities

Protect people and keys, stop unsafe writes, preserve evidence, and communicate through the incident lead. For suspected key compromise: isolate the host, disable services, rotate/revoke hotkeys using approved chain procedures, review unauthorized actions, and do not reuse backups without forensic approval. For privacy incidents: freeze affected processing, preserve audit evidence, engage legal/privacy officers, assess notification duties, and avoid deleting evidence outside the approved response process.

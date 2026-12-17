# Businesses

One folder per business: `businesses/<slug>/plan.md` plus its drafts and code. See `agents/ceo.md`.

| Slot | Folder | Status |
|---|---|---|
| 1 | `order-intake/` | live since 1 Dec 2026 |
| 2 | `sds-register/` | test, starts with batch 06 (17 Dec 2026) |
| 3 | `literature-scan/` | test, starts with batch 06 (17 Dec 2026) |

All tests share one email batch per run and one log: `order-intake/outbox/` (`batch-NN.json`, `log.csv`, column `test`).

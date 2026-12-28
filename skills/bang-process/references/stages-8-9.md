# Stages 8-9: ready to operate, then release

## Stage 8. Ready to operate

Green tests show the product works. This stage shows the builder can run it. The gate table always has all of these rows, even under time pressure:

| Condition | Evidence that counts | Usual time, small app (estimate) |
|---|---|---|
| Backup restored | restored into a new place, rows checked, minutes noted | 30-60 min |
| Way back | rollback tried once on staging or the host | 10-20 min |
| Cross-user access | A tried to read B's data on every endpoint | 30-60 min |
| Someone gets told | a test alert reached a phone | 10-20 min |
| Secrets | none in Git or logs; production keys differ from staging | 10 min |
| Personal data | purpose, notice, consent, deletion path; law checked | varies |
| Runbook | deploy, roll back, restore, rotate keys, who to tell about a leak | 30 min |
| Store rules, if mobile | `mobile-stores.md` checked | varies |
| AI, if used | spending cap, timeout, fallback, off switch | 30 min |

Companion: `ecc:production-audit` once the table is filled. Without it: the table is the audit.

IDs, health, financial or children's data: open `vietnam-law.md`, collect less if possible, encrypt, restrict and log access.

**Gate 8 is a full stop.** Give the verdict first. If the user has a deadline, offer the smallest safe release: a few invited users, the sensitive field switched off, or tomorrow after the drills.

## Stage 9. Release

1. Tag the version and write release notes.
2. Database: expand, migrate, contract, so the old version still runs. Back up before the contract step. Companion: `ecc:database-migrations`. Without it: never drop or rename a column in the release that stops using it.
3. Open gradually. Solo on the web: the host's instant rollback plus one or two feature flags. Canary needs enough traffic to show a difference.
4. Watch for 30-60 minutes. Companion: `ecc:canary-watch`. Without it: check status, errors, main journey and response time every few minutes.
5. When something looks wrong, roll back first and look for the cause afterwards.

With AI: a prompt change is a release. Version it, run the eval set, keep the old one ready. Compare quality, not only errors.

**Gate 9:** all users are on the new version and signals match normal for the whole watch period.

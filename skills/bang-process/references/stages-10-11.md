# Stages 10-11: run it, look after it, close it

ECC and Superpowers do not cover these stages, so the steps are here in full.

## Stage 10. Monitoring and incidents

Add layers as the product grows:

| When | Watch |
|---|---|
| Day one | uptime from outside the host, error tracking, spending alert |
| Real users | latency, traffic, errors, saturation; five to ten named product events |
| Paying users | an SLO, for example 99.5% over 30 days, which allows about 3.6 hours down (starting point) |
| Several services | distributed tracing |

Every alert either wakes someone, opens a task, or is only a log line. An alert nobody acts on gets deleted. With few users, percentage alerts mislead: at 10 requests an hour one error is 10%.

**Incident steps:** 1. Say it is an incident and note the time. 2. Pick the severity; when unsure take the higher. 3. Reduce harm: roll back or switch the feature off. 4. Tell users what is affected. 5. Confirm recovery with the numbers. 6. If personal data may have leaked, open `vietnam-law.md` at once, because a 72-hour limit can apply.

**Postmortem**, half a page, no blame: what happened, who was affected, how it was noticed, why it was possible, what changes. Each change has an owner and a date.

With AI: quality can fall although nobody touched the code. Keep prompt version, model, sources, tokens and cost per request, without personal data. Read about 20 traces a week (starting point) and turn each failure into an eval case.

**Gate 10** applies per incident: numbers back to normal, users told, prevention in the backlog.

## Stage 11. Maintenance and retirement

Sort each request: corrective (visible bug), preventive (hidden bug), adaptive (environment changed), additive (new feature), perfective (better quality), emergency.

| Rhythm (suggested) | Do |
|---|---|
| Daily, 5 min | new errors, did the backup run, support inbox |
| Weekly, 30-60 min | sort bugs, merge dependency updates, look at the metrics |
| Monthly | cost, access rights, slow queries, choose the next work |
| Quarterly | restore drill, incident rehearsal, large upgrades, repeat gate 8 |
| Yearly | framework upgrade, privacy policy, keep or close |
| At once | a vulnerability that is being exploited |

Spend about one day in five on technical debt where code changes most (starting point). Each large item for the next round points to an incident, a metric, feedback or an interview. Large changes go back to stage 1, small ones to 2 or 6.

With AI: put the provider's model shutdown dates in the calendar and run the eval set before switching.

**Closing a service:** announce, stop new sign-ups, let users export, go read-only, switch off, delete personal data, cancel paid services, revoke keys, keep the domain for a while.

**Gate 11:** to go round again, each chosen item has evidence. To close, no traffic, no bills, no personal data kept without a reason.

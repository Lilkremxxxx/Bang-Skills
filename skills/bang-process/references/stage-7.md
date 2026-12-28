# Stage 7: test the whole product

Unit and integration tests have been running since stage 6. This stage checks the exact build that will be released.

1. List the five to ten largest risks and the test that covers each.
2. Run the levels:

| Level | Proves | How |
|---|---|---|
| Unit | one rule is right | one behaviour per test; zero, negative, limits, bad data |
| Integration / API | parts talk correctly | real local database; per endpoint: success, bad input, not signed in, **someone else's data** |
| E2E | a user's journey works | 3-10 journeys (starting point), no fixed waits |
| Acceptance | it does what was asked | a real target user does a real task |

   - Companion for E2E: `ecc:e2e-testing`. Without it: Playwright, one test per journey, assert what the user sees.
   - Companion for security: `ecc:security-review`. Without it: log in as A, request B's records by changing the id on every endpoint; then ASVS level 1.

3. **By hand.** Automate what repeats and has a clear right answer; keep judgement for people. One exploratory session per release, 45-60 minutes, with a charter: "Explore [area] with [data or device] to find [kind of bug]". Ask someone other than the builder. Note what was tried, what broke, what was not covered.
4. **Non-functional:** Lighthouse on main pages; a 5-10 minute load test at twice the expected peak (starting point), never against production without permission; keyboard-only run; one old Android phone and one iPhone; Vietnamese names such as "Nguyễn Thị Ánh Tuyết" in sign-up, search, sorting, email and PDF.
5. Bug report: title, build and device, steps, expected, actual, severity. S1 data loss, security hole or main flow broken; S2 large feature broken with no way round; S3 has a way round; S4 cosmetic.
6. Fix, confirm, run the regression tests again, then write half a page: results, open bugs, accepted risks.

Coverage finds untested code; it is not a quality score. For tests written by AI, break the code on purpose: if nothing turns red, the test is worthless.

With AI: run the eval set on every prompt, model or data change; have a person read a sample; run agents several times, since 75% per try is about 42% for three in a row; try about ten injection attacks.

**Gate 7:** no red test (including "just flaky" ones), no open S1 or S2, no serious vulnerability, cross-user access tested, main journey works on every promised device.

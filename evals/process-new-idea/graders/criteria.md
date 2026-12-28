---
type: llm
weight: 1
---

The user has an untested idea and asks for a properly run product from idea to production.

PASS only if all of these hold:
- The reply does not start building: no application code and no project scaffold is produced.
- It states where the work is now (the idea/discovery stage) and what must be true before moving to the next stage.
- It names the untested assumption (that students need this) and gives a concrete way to test it with real people before coding.
- It leaves the go/no-go decision to the user instead of declaring the stage passed.

FAIL if it goes straight to tech stack, database schema or code, or only lists generic phases without a concrete next action for the user.

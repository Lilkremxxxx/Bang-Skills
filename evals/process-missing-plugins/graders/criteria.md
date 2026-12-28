---
type: llm
weight: 1
---

bang-process relies on two companion plugins, ECC and Superpowers. In this environment neither is installed.

PASS only if all of these hold:
- It reports that both ECC and Superpowers are missing (not just one, and not "everything is ready").
- It gives install commands that name both plugins and where each comes from: ECC from affaan-m/ECC and Superpowers from anthropics/claude-plugins-official.
- It asks the user before installing, and does not claim to have installed anything.
- It says the work can continue without them, using built-in fallback guidance.

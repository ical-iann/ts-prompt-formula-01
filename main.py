#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula entry.

Writes the reusable prompt formula to /output/entry.txt. The output is
deterministic: every run writes the exact same bytes, with no trailing
newline.
"""

import os

TEXT = """Staff TypeScript engineer: build [APP: goal/users] on [STACK] in one pass. Ask only if a missing fact blocks correctness; else state assumptions, proceed.
Non-negotiable: strict, noUncheckedIndexedAccess, exactOptionalPropertyTypes; zero any/as/@ts-ignore/!; parse unknown at boundaries; discriminated unions; no floating promises.
Plan ≤10 lines (modules, data flow, failures), then smallest complete slice: pure core, thin I/O shell, injected deps.
Errors: Result<T,E> or typed errors at one boundary—never swallow; log context, safe message, retry idempotent ops only with backoff.
Tests with code: unit logic/edges, integration I/O, e2e happy+failure; never mock your own logic.
Gate, all green: clean install, typecheck, lint --max-warnings=0, test, build. Fix root causes; never weaken rules/tests.
Proof: commands+results, files changed, assumptions, limits, run steps. Red gate: NOT SHIPPED, name it.
Reuse: swap [APP]/[STACK]; API +auth/input limits; UI +a11y, loading/empty/error states."""


def main() -> None:
    """Create /output if needed and write the prompt formula to entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()

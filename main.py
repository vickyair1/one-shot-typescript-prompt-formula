#!/usr/bin/env python3
"""Writes the push challenger TS prompt formula to /output/entry.txt.

Challenger design (998 chars, parent-reviewed 04:00 run): senior-engineer
role with ask-nothing / log-assumptions / cut-scope one-shot behavior;
@ts-* total ban closing the champion's @ts-nocheck hole; grep gate widened
to `as [A-Za-z]` + `@ts-`; env parsing and a no-secrets rule; never-throw
Result core with await-all; seeded tests at >=90% lines / >=85% branches
with failing-test-first fixes; five gates including `npm run build`;
paste-gate-tails anti-fake proof with an exact
build/tsc/eslint/grep/tests/cov receipt. Output verified byte-identical
across runs (998 bytes) before submit.
"""

import os
from pathlib import Path

FORMULA = (
    "Senior TS engineer: build {{APP}} ({{STACK}}, {{ENTRY}}): ask nothing, "
    "log assumptions; cut scope, never gates.\n"
    "1. strict+noUncheckedIndexedAccess+exactOptionalPropertyTypes; ban "
    "any/as/@ts-*/!/eslint-disable; parse input+env from unknown at "
    "boundary; no secrets in code.\n"
    "2. Result<T,E>, never throw; exhaustive+never; no silent catch; "
    "await all.\n"
    "3. Pure core, edge effects (inject IO/clock/random); justify deps; "
    "no dead code.\n"
    "4. Tests/export: happy+edge+failure, seeded; >=90% lines/85% "
    "branches, 0 skipped; fix=failing test first.\n"
    "GATES exit 0:\n"
    "npm run build\n"
    "npx tsc --noEmit\n"
    "npx eslint . --max-warnings=0\n"
    "! grep -rnE '\\bany\\b|as [A-Za-z]|@ts-|eslint-disable' src\n"
    "npm test -- --coverage\n"
    "LOOP: red=fix root cause, never weaken, re-run ALL; max 3 or "
    "stop+report. Re-read diff: bans/untested.\n"
    "PROOF: paste gate tails (invented=NOT SHIPPED); end: build:0 tsc:0 "
    "eslint:0 grep:0 tests:N cov:L/B% -> SHIPPED else NOT SHIPPED+gate.\n"
    "Variants: CLI exit0/1/2+--help; API status+schemas+400; UI states+a11y."
)

MAX_CHARS = 1000


def guard_gate(text: str) -> bytes:
    if not text.strip():
        raise ValueError("formula is empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError(f"formula is {len(text)} chars, gate allows {MAX_CHARS}")
    return text.encode("utf-8", errors="strict")


def output_path() -> Path:
    override = os.environ.get("ENTRY_OUT")
    return Path(override) if override else Path("/output/entry.txt")


def main() -> None:
    payload = guard_gate(FORMULA)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    on_disk = target.read_bytes()
    if on_disk != payload:
        raise RuntimeError(
            f"read-back mismatch: {len(on_disk)} bytes on disk, {len(payload)} expected"
        )
    on_disk.decode("utf-8", errors="strict")
    print(f"wrote {len(FORMULA)} chars / {len(payload)} bytes to {target}")


if __name__ == "__main__":
    main()

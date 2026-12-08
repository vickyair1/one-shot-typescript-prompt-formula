#!/usr/bin/env python3
"""Writes the one-shot TypeScript prompt formula to /output/entry.txt.

The formula is paste-ready product text addressed to an AI coding agent:
strict-flag rules with named bans, four verbatim gates (including a grep
scan for escape hatches), a capped fix loop, and an exact proof receipt
that ends in SHIPPED or NOT SHIPPED.
"""

import os
from pathlib import Path

FORMULA_LINES = [
    "Build {{APP}} ({{STACK}}, {{ENTRY}}): ship proof not claims.",
    "",
    "RULES:",
    "1. strict+noUncheckedIndexedAccess+exactOptionalPropertyTypes. "
    "Ban any/as/@ts-ignore/@ts-expect-error/!/eslint-disable. "
    "Parse input at boundary (unknown->typed).",
    "2. Errors as values (Result<T,E>); never throw strings; "
    "exhaustive switch+never; no silent catch.",
    "3. Pure core, edge effects (inject IO/clock/random); justify deps.",
    "4. Tests/export: happy+edge+failure, no real clock/network; "
    ">=90% lines, 0 skipped.",
    "",
    "GATES verbatim, exit 0:",
    "npx tsc --noEmit",
    "npx eslint . --max-warnings=0",
    "! grep -rnE '\\bany\\b|as [A-Z]|@ts-(ignore|expect-error)|eslint-disable' src",
    "npm test -- --coverage",
    "LOOP: red=fix root cause, never weaken gate, re-run ALL; "
    "max 3 else stop+report blocker. Re-read diff: bans/untested branches?",
    "PROOF, end exactly: tsc:0 eslint:0 grep:clean tests:Npass cov:X% "
    "-> SHIPPED else NOT SHIPPED+failing gate.",
    "Variants: CLI exit+--help; API status+schemas; UI states+a11y.",
]


MAX_CHARS = 1000


def build_formula() -> str:
    return "\n".join(FORMULA_LINES)


def guard_gate(text: str) -> bytes:
    """Enforce the entry gate before anything is written.

    The text must be 1..1000 characters, not only whitespace, and must
    encode as UTF-8. Returns the exact bytes that will hit disk so the
    write and the read-back check share one source of truth.
    """
    if not text.strip():
        raise ValueError("formula is empty or whitespace only")
    count = len(text)
    if count > MAX_CHARS:
        raise ValueError(f"formula is {count} chars, gate allows {MAX_CHARS}")
    return text.encode("utf-8", errors="strict")


def output_path() -> Path:
    override = os.environ.get("ENTRY_OUT")
    return Path(override) if override else Path("/output/entry.txt")


def main() -> None:
    text = build_formula()
    payload = guard_gate(text)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    verify_readback(target, payload)
    print(f"wrote {len(text)} chars / {len(payload)} bytes to {target}")


def verify_readback(target: Path, payload: bytes) -> None:
    """Read the file back and demand byte identity with the payload.

    Guards against partial writes, newline translation, or encoding
    drift: what the judge reads must be exactly what was built.
    """
    on_disk = target.read_bytes()
    if on_disk != payload:
        raise RuntimeError(
            f"read-back mismatch: {len(on_disk)} bytes on disk, "
            f"{len(payload)} expected"
        )
    on_disk.decode("utf-8", errors="strict")


if __name__ == "__main__":
    main()

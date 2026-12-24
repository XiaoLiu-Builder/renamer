"""Batch rename planning and execution for renamer. Dry-run by default."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Rules:
    prefix: str = ""
    suffix: str = ""
    replacements: list[tuple[str, str]] = field(default_factory=list)
    lower: bool = False
    upper: bool = False
    space_to_dash: bool = False
    sequence: bool = False
    pad: int = 2
    ext_filter: str | None = None


@dataclass
class Action:
    src: Path
    dst: Path
    status: str  # "ok" | "conflict"
    reason: str = ""

    def to_dict(self) -> dict:
        return {"src": str(self.src), "dst": str(self.dst),
                "status": self.status, "reason": self.reason}


def split_ext(name: str) -> tuple[str, str]:
    stem, ext = os.path.splitext(name)
    return stem, ext


def build_name(stem: str, ext: str, rules: Rules, index: int) -> str:
    for old, new in rules.replacements:
        stem = stem.replace(old, new)
    if rules.space_to_dash:
        stem = stem.replace(" ", "-")
    if rules.lower:
        stem = stem.lower()
    if rules.upper:
        stem = stem.upper()
    prefix = rules.prefix
    if rules.sequence:
        prefix = f"{index:0{rules.pad}d}-" + prefix
    return f"{prefix}{stem}{rules.suffix}{ext}"


def plan(directory: str | Path, rules: Rules) -> list[Action]:
    base = Path(directory)
    files = sorted(p for p in base.iterdir() if p.is_file())
    if rules.ext_filter:
        files = [p for p in files if p.suffix.lower() == rules.ext_filter.lower()]

    actions: list[Action] = []
    seen_targets: dict[str, Path] = {}

    for i, src in enumerate(files, start=1):
        stem, ext = split_ext(src.name)
        new_name = build_name(stem, ext, rules, i)
        dst = base / new_name

        reason = ""
        status = "ok"
        if dst == src:
            status, reason = "conflict", "name unchanged"
        elif dst.exists():
            status, reason = "conflict", "target already exists"
        elif str(dst) in seen_targets:
            status, reason = "conflict", "duplicate target in batch"
        seen_targets[str(dst)] = src
        actions.append(Action(src=src, dst=dst, status=status, reason=reason))

    return actions


def apply(actions: list[Action]) -> int:
    renamed = 0
    for action in actions:
        if action.status != "ok":
            continue
        os.rename(action.src, action.dst)
        renamed += 1
    return renamed

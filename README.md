<div align="center">

# renamer

**Safe batch file renaming with a dry-run by default — rule-based and conflict-aware.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Cross%20Platform-lightgrey.svg)](#)
[![Status](https://img.shields.io/badge/status-MVP-orange.svg)](#roadmap)

[English](./README.md) · [简体中文](./README.zh-CN.md)

</div>

## Why

Bulk renaming screenshots, downloads, exports or media files by hand is tedious, and a
bad bulk rename is hard to undo. Most scripts rename on sight and silently collide with
existing files or duplicate targets inside the same batch.

**renamer** plans every rename first and shows you a preview. It applies prefix/suffix,
substring replacement, case changes, space-to-dash and zero-padded sequence numbering,
flags conflicts when a target already exists or two files would collide, and only touches
the disk when you pass `--apply`. Default mode is a dry-run. Pure standard library.

## What you get

```text
$ renamer ./photos --prefix vacation_ --space-to-dash --lower --ext .jpg
DRY-RUN (no changes made) · 3 ok, 0 conflicts
  ✓ Screen Shot 2026.jpg  ->  vacation_screen-shot-2026.jpg
  ✓ Beach Day.jpg          ->  vacation_beach-day.jpg
  ✓ Sunset.jpg             ->  vacation_sunset.jpg
```

- **Dry-run by default** — preview every rename before anything is touched; pass `--apply`
  to execute.
- **Rule-based names** — prefix, suffix (before the extension), substring replacement,
  lowercase, uppercase, spaces to dashes.
- **Sequence numbering** — `--sequence` adds a zero-padded prefix (`01-`, `02-`, …),
  adjustable width with `--pad`.
- **Extension filter** — `--ext .jpg` limits the batch to one file type.
- **Conflict-aware** — existing targets, unchanged names and duplicate targets in the batch
  are flagged as conflicts and are not renamed.
- **Structured output** — text preview or `--json` for scripts.
- **Offline & private** — runs locally, standard library only.

## Quick start

> Requires Python 3.11+.

### Install from source

```bash
git clone https://github.com/XiaoLiu-Builder/renamer.git
cd renamer
pip install -e .
```

### Run without installing

```bash
set PYTHONPATH=src
python -m renamer ./photos --prefix vacation_
```

## Commands

| Command | What it does |
|---|---|
| `renamer <dir>` | Preview renames for every file in the folder (dry-run). |
| `renamer <dir> --prefix X --suffix Y` | Add a prefix and a suffix (suffix before extension). |
| `renamer <dir> --replace old new` | Replace a substring (repeatable). |
| `renamer <dir> --lower` / `--upper` | Lowercase / uppercase the name body. |
| `renamer <dir> --space-to-dash` | Replace spaces with dashes. |
| `renamer <dir> --sequence --pad 3` | Add a zero-padded sequence prefix. |
| `renamer <dir> --ext .jpg` | Only rename files with this extension. |
| `renamer <dir> --apply` | Actually rename (default: preview only). |
| `renamer <dir> --json` | Emit a JSON action list. |

## Conflict rules

| Status | Reason |
|---|---|
| `ok` | Target is free and the rename can proceed. |
| `conflict` | Name unchanged, target already exists, or duplicate target in batch. |

## Roadmap

- [ ] Recursive subfolder traversal
- [ ] Regex rename and capture-group substitution
- [ ] EXIF / media metadata-based naming (date taken, dimensions)
- [ ] Undo file / rename journal
- [ ] Duplicate-name detection across folders

## Contributing

Issues and PRs are welcome. Keep the standard-library-first principle: a new hard
dependency needs a good reason.

## License

[MIT](./LICENSE)

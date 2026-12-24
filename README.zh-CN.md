<div align="center">

# renamer

**安全批量重命名，默认先预览（dry-run），基于规则且能识别冲突。**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Cross%20Platform-lightgrey.svg)](#)
[![Status](https://img.shields.io/badge/status-MVP-orange.svg)](#roadmap)

[English](./README.md) · [简体中文](./README.zh-CN.md)

</div>

## 为什么需要

手工批量重命名截图、下载、导出或媒体文件很繁琐，而一次糟糕的批量重命名很难撤销。多数脚本看到名字就直接改，会悄悄撞上已有文件，或在同一批内产生重复目标。

**renamer** 先规划所有改名并展示预览。它支持前缀、后缀、子串替换、大小写转换、空格转横线和补零序号编号；当目标已存在或同批内出现撞名时标记为冲突；只有传入 `--apply` 才会真正写盘。默认模式为预览。纯标准库。

## 功能一览

```text
$ renamer ./photos --prefix vacation_ --space-to-dash --lower --ext .jpg
DRY-RUN (no changes made) · 3 ok, 0 conflicts
  ✓ Screen Shot 2026.jpg  ->  vacation_screen-shot-2026.jpg
  ✓ Beach Day.jpg          ->  vacation_beach-day.jpg
  ✓ Sunset.jpg             ->  vacation_sunset.jpg
```

- **默认预览** — 先展示每条改名，确认后再传 `--apply` 执行。
- **规则命名** — 前缀、后缀（位于扩展名前）、子串替换、小写、大写、空格转横线。
- **序号编号** — `--sequence` 生成补零前缀（`01-`、`02-`、…），可用 `--pad` 调整宽度。
- **扩展名过滤** — `--ext .jpg` 只处理某一类文件。
- **冲突识别** — 目标已存在、名字未变、同批内目标重复都会被标记为冲突且不改名。
- **结构化输出** — 文本预览或 `--json` 供脚本消费。
- **离线私有** — 本地运行，仅标准库。

## 快速开始

> 需要 Python 3.11+。

### 从源码安装

```bash
git clone https://github.com/XiaoLiu-Builder/renamer.git
cd renamer
pip install -e .
```

### 免安装运行

```bash
set PYTHONPATH=src
python -m renamer ./photos --prefix vacation_
```

## 命令说明

| 命令 | 作用 |
|---|---|
| `renamer <dir>` | 预览目录内所有文件的改名（dry-run）。 |
| `renamer <dir> --prefix X --suffix Y` | 添加前缀和后缀（后缀在扩展名前）。 |
| `renamer <dir> --replace old new` | 子串替换（可重复）。 |
| `renamer <dir> --lower` / `--upper` | 名称主体转小写 / 大写。 |
| `renamer <dir> --space-to-dash` | 空格替换为横线。 |
| `renamer <dir> --sequence --pad 3` | 添加补零序号前缀。 |
| `renamer <dir> --ext .jpg` | 仅处理该扩展名的文件。 |
| `renamer <dir> --apply` | 真正执行改名（默认仅预览）。 |
| `renamer <dir> --json` | 输出 JSON 动作列表。 |

## 冲突规则

| 状态 | 原因 |
|---|---|
| `ok` | 目标可用，可以执行改名。 |
| `conflict` | 名字未变、目标已存在，或同批内目标重复。 |

## 路线图

- [ ] 递归遍历子文件夹
- [ ] 正则改名与捕获组替换
- [ ] 基于 EXIF / 媒体元数据命名（拍摄日期、尺寸）
- [ ] 撤销文件 / 改名日志
- [ ] 跨文件夹重名检测

## 参与贡献

欢迎提交 Issue 和 PR。请优先保持标准库优先原则：引入新的硬依赖需要充分理由。

## 许可证

[MIT](./LICENSE)

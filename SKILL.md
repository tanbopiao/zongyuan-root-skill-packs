---
name: zongyuan-root-skill-packs
description: ZONGYUAN Skill Packs：16 个生产级智能体技能的技能包集合（技随包走，开包即用），含 Claude Code 安装路径与周增量（2026-W45）。需要安装或分发体系技能包时使用。
---

# zongyuan-root-skill-packs

A collection of 16 production-grade agent skills distilled into openable packs — open one and use it.

## 何时使用

- 需要按包安装体系技能（Claude Code 路径优先）
- 需要查阅技能目录与各包能力说明
- 需要跟踪周增量（2026-W45 起）

## 最小用法

```bash
git clone https://github.com/tanbopiao/zongyuan-root-skill-packs.git
# Option A — Claude Code（推荐）：把目标技能包放入 .agents/skills/ 或按 README 安装节操作
# 独立技能与核心技能目录见 README Skill Catalog 节
```

## 自检

```bash
python3 tests/test_core.py
```

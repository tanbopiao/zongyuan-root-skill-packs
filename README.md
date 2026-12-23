# ZONGYUAN Skill Packs · zongyuan-root-skill-packs

> 技随包走，开包即用 / Skills that ship as packs — open one and use it.

[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-16-4c1.svg)](#skill-catalog)
[![Registry](https://img.shields.io/badge/claude--skill--registry-11%20listed-8a2be2.svg)](https://github.com/majiayu000/claude-skill-registry-core/pull/492)

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
A collection of **16 production-grade agent skills** distilled from the ZONGYUAN-ROOT multi-agent system — covering restaurant operations advisory, fantasy worldbuilding, knowledge archiving, experience distillation, multi-node memory sync, quality feedback loops, and local semantic search. Each skill is a self-contained folder with a `SKILL.md` that any Claude-compatible agent can load directly. No cloud dependency, no data leaving your machine.

## Skill Catalog

### Core skills (`.agents/skills/`)

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [restaurant-ops-advisor](.agents/skills/restaurant-ops-advisor/) | Restaurant operations advisor — store decision framework built on a governance loop + operating truth, with four usefulness criteria, link/module mapping, and a cold-start path. |
| 2 | [xuanhuan-worldbuilding](.agents/skills/xuanhuan-worldbuilding/) | Eastern-fantasy worldbuilding assistant — cosmology & heaven-law rules, cultivation tier system, faction maps, era history, character bios, and plot-conflict graph. |
| 3 | [zongyuan-archive-spec](.agents/skills/zongyuan-archive-spec/) | Archiving specification v1.1 — what to archive, where, with what evidence, and how to verify; implements three-gate archiving. |
| 4 | [zongyuan-experience-distillation](.agents/skills/zongyuan-experience-distillation/) | Experience distillation spec — three distillation moments, four-field experience cards, numbering rules, quality gates, and archive paths. |
| 5 | [zongyuan-federation-sync](.agents/skills/zongyuan-federation-sync/) | Federation sync SOP — node → hub → network three-stage memory sync loop with diff packages, conflict resolution, and safety constraints. |
| 6 | [zongyuan-lesson-pipeline](.agents/skills/zongyuan-lesson-pipeline/) | Lessons-learned card pipeline — from task-closure candidates through batch review, release criteria, numbering, and library intake. |
| 7 | [zongyuan-lessons-avoidance](.agents/skills/zongyuan-lessons-avoidance/) | Real-world pitfall compendium — distributed sync, engineering, security, governance, reliability, evolution; every entry paid for in real incidents. |
| 8 | [zongyuan-meta-steady](.agents/skills/zongyuan-meta-steady/) | Four steady-state meta-rules — multi-node/multi-worker/ecosystem compatibility, in-place zero-rework execution, instance connectivity, ephemeral-instance policy. |
| 9 | [zongyuan-operator-receipt](.agents/skills/zongyuan-operator-receipt/) | Operator receipt protocol — machine-parseable structured output contracts for task receipts, asset locks, and inspection alerts, with safety boundaries. |
| 10 | [zongyuan-root-skill-packs](.agents/skills/zongyuan-root-skill-packs/) | Skill-pack builder operator (`build`) — validate a pack against its manifest and build it; callable via MCP stdio or local Python. |
| 11 | [zongyuan-same-origin-activation](.agents/skills/zongyuan-same-origin-activation/) | Same-origin node activation card — a two-phase flow that onboards a new agent node with one passphrase: entry, rules, self-bootstrap, registration, full memory activation. |

### Standalone skill

| # | Skill | What it does |
|---|-------|--------------|
| 12 | [SKILL-VC-001-vec-local-retrieval](SKILL-VC-001-vec-local-retrieval/) | Local semantic retrieval pipeline — SQLite + sqlite-vec embedded index + `bge-small-zh` local encoding; millisecond Chinese semantic search with zero external compute and zero data egress. |

### Weekly increment · 2026-W45 (`2026-W45/`)

| # | Skill | What it does |
|---|-------|--------------|
| 13 | [dual-simulation-gate](2026-W45/EXP-DDM-001-dual-simulation-gate/) | Dual Simulation Gate — an institutionalized decision ritual before high-risk actions: two independent simulations × six criteria × three scales; both must pass before autonomous execution. |
| 14 | [federal-memory-hash-sync](2026-W45/SKILL-FM-001-federal-memory-hash-sync/) | Federal memory hash-chain sync — snapshot → hash chain → gateway write → read-only review → append-only audit, keeping memory and ledgers verifiable across environments. |
| 15 | [huiguan-feedback-loop](2026-W45/SKILL-HG-001-huiguan-feedback-loop/) | Regula feedback loop — layered spec assembly → verbatim verification → escaped-negative re-injection → bounded regeneration → positive-example retention; a machine-executable quality self-healing loop. |
| 16 | [seo-global-pusher](2026-W45/SKILL-SEO-001-seo-global-pusher/) | SEO global pusher — sitemap diff → IndexNow (Bing/Yandex/Naver/Seznam) + optional Baidu submission, exponential-backoff retry, and a full audit ledger. |

## Installation

### Option A — Claude Code (recommended)

```bash
git clone https://github.com/tanbopiao/zongyuan-root-skill-packs.git
# Copy any skill folder into your Claude Code skills directory:
cp -r zongyuan-root-skill-packs/.agents/skills/restaurant-ops-advisor ~/.claude/skills/
```

Each skill folder contains a `SKILL.md` with YAML frontmatter (`name`, `description`, `license: Apache-2.0`). Claude Code discovers it automatically — no extra configuration needed.

### Option B — MCP server (builder operator)

The repository ships a zero-dependency MCP server exposing the `build` operator:

```bash
python3 mcp_server.py        # stdio JSON-RPC 2.0: initialize → tools/list → tools/call
```

## Verification

Every distributable pack ships with checksums:

```bash
cd SKILL-VC-001-vec-local-retrieval && sha256sum -c SHA256SUMS
```

## Repository Layout

```
.agents/skills/            # 11 core skills (one folder each)
2026-W45/                  # weekly increment: 4 skills + INDEX.md + manifest
SKILL-VC-001-vec-local-retrieval/  # standalone retrieval skill + checksums
mcp_server.py              # MCP stdio server (build operator)
src/zongyuan_skill_packs/  # core builder library
tests/                     # test suite
```

## Design Principles

- **Self-contained** — every skill carries its own context; no hidden dependencies between packs.
- **Verifiable** — manifests, checksums, and receipt formats are part of the spec, not an afterthought.
- **Battle-tested** — the governance and sync skills are distilled from real multi-agent operations, not hypotheticals.
- **Neutral licensing** — Apache-2.0 throughout, so you can embed, modify, and redistribute with attribution.

## Contributing

Issues and PRs are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md). Security concerns: see [SECURITY.md](SECURITY.md).

## License

[Apache-2.0](LICENSE) © 深圳市火斗技术服务有限公司 (Shenzhen Huodou Technology Services Co., Ltd.)

---

<!-- daotong-oss -->
## Open Source · 开源信息

**English**: 技能包 (zongyuan-root-skill-packs) — part of the ZONGYUAN Daotong operator suite. 技能包构建体：能力按包组织，每包带清单；清单不齐不出包。 Ships with a zero-dependency MCP server (stdio JSON-RPC 2.0).

- **License / 许可证**: Apache-2.0
- **快速开始 / Quick Start**: `python3 mcp_server.py`（MCP stdio：initialize → tools/list → tools/call，无外部依赖）
- **算子 / Operators**: `skillpack.build.v1`
- **MCP 工具 / Tools**: `build`
- **关键词 / Keywords**: 道统、宗源、MCP、Model-Context-Protocol、AI-Agent、算子、ZONGYUAN、zongyuan-root-skill-packs、技能包
- **总目录 / Catalog**: https://www.huodouai.com/daotong/ ｜ [机器可读目录](https://www.huodouai.com/daotong/daotong-catalog.json) ｜ [Agent 入口](https://www.huodouai.com/daotong/llms.txt)
- **仓库 / Repos**: https://gitcode.com/zongyuangen/zongyuan-root-skill-packs · https://atomgit.com/zongyuangen/zongyuan-root-skill-packs

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope 作品页</a></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is zongyuan-root-skill-packs?**
ZONGYUAN Skill Packs · zongyuan-root-ski (zongyuan-root-skill-packs) — A collection of 16 production-grade agent skills distilled from the ZONGYUAN-ROOT multi-agent system — covering restaura. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
git clone https://github.com/tanbopiao/zongyuan-root-skill-packs.git
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)

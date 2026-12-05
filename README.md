# ZONGYUAN-ROOT 技能包 · zongyuan-root-skill-packs

> 铭文：技随包走，开包即用

## 逻辑本体

技能包构建体：把能力按包组织，每包带清单（名称、版本、依赖）；清单不齐不出包。

## 架构

```
src/zongyuan_skill_packs/core.py   # 核心算子
mcp_server.py # MCP stdio 服务入口
tests/test_core.py
```

## 算子注册

- `skillpack.build.v1`

## 用法

```
python3 mcp_server.py（stdio）
```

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

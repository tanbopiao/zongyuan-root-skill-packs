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

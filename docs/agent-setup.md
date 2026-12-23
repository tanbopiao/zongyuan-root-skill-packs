# Agent 自装手册 — zongyuan-root-skill-packs

## 1. 环境确认

```bash
python3 --version
```

## 2. 安装

```bash
git clone https://github.com/tanbopiao/zongyuan-root-skill-packs.git
# Option A — Claude Code（推荐）：把目标技能包放入 .agents/skills/ 或按 README 安装节操作
# 独立技能与核心技能目录见 README Skill Catalog 节
```

## 3. 验证

```bash
python3 tests/test_core.py
```

自检通过即安装成功。

## 4. 首次调用自检

按 README 的快速开始/最小用法跑一遍，输出与 README 预期一致即接入完成。

## 5. 常见问题

- **安装失败**：确认 Python 版本与网络可达；纯标准库实现无需额外系统依赖。
- **自检不过**：先确认在仓库根目录或包已正确安装；再对照 README 的边界说明节。

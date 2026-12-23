# EVIDENCE · 声称即对账

## 声称即对账表

| 产品声称 | 证据类型 | 如何复现 | 预期结果 |
| --- | --- | --- | --- |
| 16 个生产级技能包，目录与安装路径明确 | 结构审读 | 对照 README Skill Catalog 节清点 | 目录与清单一致 |
| 周增量机制（2026-W45 起） | 结构审读 | 查看 2026-W45/ 目录 | 增量内容与周报口径一致 |

> 定性声称以文档审读与结构核对为准；可跑命令以本机重跑为准。

## 一键复现

```bash
git clone https://github.com/tanbopiao/zongyuan-root-skill-packs.git
python3 tests/test_core.py
```

## 回链

维护者站点与成果总册：[huodouai.com](https://huodouai.com)

"""技能包：构建算子。"""
from __future__ import annotations
from typing import Any, Dict, List


def build(skills: List[Dict[str, Any]]) -> Dict[str, Any]:
    """打包：每项须有 name 与 version，缺一不出包。"""
    valid, invalid = [], []
    for s in skills:
        if s.get("name") and s.get("version"):
            valid.append(s)
        else:
            invalid.append(s)
    return {"pack": valid, "excluded": invalid, "ready": not invalid and bool(valid)}


DISPATCH = {"build": build}
TOOLS_META = {"build": {"desc": "构建技能包（清单校验）", "schema": {"type": "object", "properties": {"skills": {"type": "array"}}, "required": ["skills"]}}}

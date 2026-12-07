"""Rebuild the homepage's join worksheet from the exercise itself. Requires pandas."""
from __future__ import annotations

import contextlib
import io
import runpy
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "week01-pandas" / "d4_joins.py"
OUT = ROOT / "docs" / "media" / "join-worksheet.svg"


def build():
    with contextlib.redirect_stdout(io.StringIO()):
        variables = runpy.run_path(str(SOURCE))
    orders, users = variables["orders"], variables["users"]
    if not all(frame.user_id.is_unique for frame in (orders, users)):
        raise ValueError("This one-row-per-user diagram needs unique input keys.")
    joined = {how: orders.merge(users, on="user_id", how=how)
              for how in ("inner", "left", "outer")}
    ids = sorted(set(orders.user_id) | set(users.user_id))
    # Spacing depends on actual labels and column count; export wide if inputs grow.
    cell = max(86, max(len(str(key)) for key in ids) * 17 + 26)
    left = 158
    width, height = max(600, left + cell * len(ids) + 74), 307
    svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg",
                     width=str(width), height=str(height), viewBox=f"0 0 {width} {height}",
                     role="img", attrib={"aria-labelledby": "title desc"})
    ET.SubElement(svg, "title", id="title").text = "连接实验：哪些用户被保留？"
    ET.SubElement(svg, "desc", id="desc").text = "圆点表示保留，短横表示排除。输入来自 week01-pandas/d4_joins.py。"
    def el(tag, **attrs):
        return ET.SubElement(svg, tag, {k.replace("_", "-"): str(v) for k, v in attrs.items()})
    def text(x, y, value, size, color="#163f30", align="start", weight=600):
        el("text", x=x, y=y, font_size=size, fill=color, font_weight=weight,
           font_family="system-ui, 'Noto Sans CJK SC', 'Microsoft YaHei', sans-serif", text_anchor=align).text = str(value)
    el("rect", width=width, height=height, fill="#fbf4df")
    text(22, 38, "同一对表，三种连接", 28, weight=800)
    text(22, 67, "列是 user_id；圆点保留，短横排除。", 20)
    text(23, 109, "连接", 20)
    for j, key in enumerate(ids):
        text(left + j * cell, 109, key, 23, align="middle")
    text(width - 22, 109, "行数", 20, align="end")
    for i, (how, result) in enumerate(joined.items()):
        y = 119 + i * 57
        el("rect", x=20, y=y, width=width - 40, height=51, fill=["#ede7d1", "#dfebc4", "#ede7d1"][i])
        text(32, y + 34, how, 24, weight=720)
        for j, key in enumerate(ids):
            x = left + j * cell
            if key in set(result.user_id):
                el("circle", cx=x, cy=y + 26, r=8, fill="#20583d")
            else:
                el("line", x1=x-7, x2=x+7, y1=y+26, y2=y+26, stroke="#796b53", stroke_width=3)
        text(width - 35, y + 34, len(result), 25, align="end", weight=800)
    ET.indent(svg)
    OUT.write_text(ET.tostring(svg, encoding="unicode") + "\n", encoding="utf-8")
    return {key: len(value) for key, value in joined.items()}


if __name__ == "__main__":
    print(build())

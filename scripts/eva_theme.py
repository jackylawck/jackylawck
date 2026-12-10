#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply EVA-01 theme with White-Gold A.T. Field Breach to 3D contribution SVG."""

from functools import lru_cache
from pathlib import Path
import colorsys
import os
import re
import sys
import tempfile
import xml.etree.ElementTree as ET

SRC_PATH = Path("profile-3d-contrib/profile-night-green.svg")
DEST_PATH = Path("profile-3d-contrib/profile-eva-01.svg")

# 圓形圖：機體專屬代表色矩陣（鍵值統一轉大寫供單次查表替換）
PIE_COLORS: dict[str, str] = {
    "#F1E05A": "#F29600",
    "#3572A5": "#19325C",
    "#E34C26": "#D9001B",
    "#3178C6": "#E85298",
    "#563D7C": "#8A3FFC",
    "#89E051": "#39FF14",
}

PROTECTED_COLORS: frozenset[str] = frozenset(
    c.upper()
    for c in [
        *PIE_COLORS.values(),
        "#FF1E27",
        "#39FF14",
        "#00FF66",
        "#FFFFFF",
        "#000000",
        "#15441E",
        "#28C70E",
        "#1A8A08",
        "#7B2CBF",
        "#5A189A",
        "#3C096C",
        "#FF7900",
        "#FFA500",
        "#FF4500",
        "#FFE066",
    ]
)

PIE_COLOR_RE = re.compile(
    "(?:" + "|".join(re.escape(k) for k in PIE_COLORS) + r")(?![0-9a-fA-F])",
    flags=re.IGNORECASE,
)
HEX6_RE = re.compile(r"#[0-9a-fA-F]{6}(?![0-9a-fA-F])")
RGB_RE = re.compile(r"rgb\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})\s*\)")
INLINE_CONTRIB_RE = re.compile(
    r"(>)(\s*)(\d[\d,]*)(\s+contributions\b)",
    flags=re.IGNORECASE,
)
PREV_NUM_TAG_RE = re.compile(
    r"(<(?:text|tspan)\b[^>]*>)(\s*\d[\d,]*\s*)(</(?:text|tspan)>)",
    flags=re.IGNORECASE,
)
IS_FILL_NONE_RE = re.compile(
    r"(?<![\w-])fill(?:\s*=\s*[\"']\s*none\s*[\"']|:\s*none\b)",
    flags=re.IGNORECASE,
)
POLYGON_RE = re.compile(r"<polygon\b[^>]+>", flags=re.IGNORECASE)
LINE_RE = re.compile(r"<line\b[^>]+>", flags=re.IGNORECASE)


def upsert_svg_attr(tag: str, attr: str, value: str) -> str:
    """Safely update or insert an SVG attribute (handles inline style and '/>')."""
    escaped = re.escape(attr)
    updated = False

    # 1. 若 inline style 中已有同名屬性，直接更新以避免 CSS 覆蓋 SVG 屬性
    style_pat = re.compile(rf"(?<![\w-]){escaped}:[^;\"']+", flags=re.IGNORECASE)
    if style_pat.search(tag):
        tag = style_pat.sub(lambda _: f"{attr}:{value}", tag)
        updated = True

    # 2. 若已有對應 SVG 屬性，直接覆寫
    attr_pat = re.compile(
        rf"(?<![\w-]){escaped}\s*=\s*(?:\"[^\"]*\"|'[^']*')",
        flags=re.IGNORECASE,
    )
    if attr_pat.search(tag):
        tag = attr_pat.sub(lambda _: f'{attr}="{value}"', tag)
        updated = True

    # 3. 兩者皆無時，安全插入於結尾 > 或 /> 之前
    if not updated:
        tag = re.sub(
            r"\s*(/?)>$",
            lambda m: f' {attr}="{value}"{m.group(1)}>',
            tag,
            count=1,
        )
    return tag


def remove_svg_attr(tag: str, attr: str) -> str:
    """Remove an SVG presentation attribute and matching inline style entry."""
    escaped = re.escape(attr)
    tag = re.sub(
        rf"\s*(?<![\w-]){escaped}\s*=\s*(?:\"[^\"]*\"|'[^']*')",
        "",
        tag,
        flags=re.IGNORECASE,
    )
    tag = re.sub(
        rf"(?<![\w-]){escaped}:[^;\"']+;?",
        "",
        tag,
        flags=re.IGNORECASE,
    )
    return tag


def highlight_contribution_count(svg: str) -> str:
    """1. 提交數字：鎖定 NERV 警戒紅 (#FF1E27) 與粗體。"""
    # 優先處理同行結構（例如 >1,280 contributions<），避免誤染前方年份
    svg, count = INLINE_CONTRIB_RE.subn(
        r'\1\2<tspan fill="#FF1E27" font-weight="bold">\3</tspan>\4',
        svg,
        count=1,
    )
    if count > 0:
        return svg

    # 備援處理分離標籤結構（例如 <text>1,280</text><text>contributions</text>）
    pos = svg.lower().find("contributions")
    if pos == -1:
        return svg

    start_pos = max(0, pos - 400)
    prefix = svg[start_pos:pos]
    matches = list(PREV_NUM_TAG_RE.finditer(prefix))
    if not matches:
        return svg

    last_m = matches[-1]
    open_tag, num_str, close_tag = last_m.groups()
    open_tag = upsert_svg_attr(open_tag, "fill", "#FF1E27")
    open_tag = upsert_svg_attr(open_tag, "font-weight", "bold")
    new_tag = f"{open_tag}{num_str}{close_tag}"
    prefix = prefix[: last_m.start()] + new_tag + prefix[last_m.end() :]
    return svg[:start_pos] + prefix + svg[pos:]


@lru_cache(maxsize=None)
def process_3d_color(r_val: int, g_val: int, b_val: int) -> str | None:
    """3. 3D 柱體與使徒黑底座色彩映射。"""
    _, lightness, saturation = colorsys.rgb_to_hls(
        r_val / 255.0, g_val / 255.0, b_val / 255.0
    )

    if lightness < 0.16 and saturation < 0.25:
        return "#000000"
    if 0.16 <= lightness < 0.40 and saturation < 0.28:
        return "#15441E"
    if 0.40 <= lightness < 0.55 and saturation < 0.28:
        return "#39FF14"
    if saturation < 0.15 and lightness >= 0.55:
        return "#FFFFFF"
    if g_val > r_val and g_val > b_val and saturation > 0.15:
        if (g_val >= 135 and lightness >= 0.46) or (r_val >= 70 and lightness >= 0.44):
            return "#39FF14"
        if lightness >= 0.30:
            return "#7B2CBF"
        if lightness >= 0.20:
            return "#5A189A"
        return "#3C096C"
    return None


def hex_cleaner(match: re.Match[str]) -> str:
    color = match.group(0).upper()
    if color in PROTECTED_COLORS:
        return match.group(0)
    r_val, g_val, b_val = int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16)
    mapped = process_3d_color(r_val, g_val, b_val)
    return mapped if mapped is not None else match.group(0)


def rgb_cleaner(match: re.Match[str]) -> str:
    r_val, g_val, b_val = (int(match.group(i)) for i in (1, 2, 3))
    if not (0 <= r_val <= 255 and 0 <= g_val <= 255 and 0 <= b_val <= 255):
        return match.group(0)
    hex_code = f"#{r_val:02X}{g_val:02X}{b_val:02X}"
    if hex_code in PROTECTED_COLORS:
        return match.group(0)
    mapped = process_3d_color(r_val, g_val, b_val)
    return mapped if mapped is not None else match.group(0)


def replace_radar_polygon(match: re.Match[str]) -> str:
    """4A/4B. 能力雷達圖：A.T. Field 實體光壁 × 突破撕裂白金烈光。"""
    tag = match.group(0)

    # A. 外層同心多邊形網格：A.T. Field 經典實體相位光壁環
    if IS_FILL_NONE_RE.search(tag):
        tag = upsert_svg_attr(tag, "stroke", "#FF7900")
        tag = remove_svg_attr(tag, "stroke-dasharray")
        tag = upsert_svg_attr(tag, "stroke-width", "2")
        tag = upsert_svg_attr(tag, "stroke-opacity", "1")
        return tag

    # B. 核心數據面：方案 A「白金烈光」（撕裂 A.T. Field 相位中和爆發點）
    tag = upsert_svg_attr(tag, "fill", "#FFFFFF")
    tag = upsert_svg_attr(tag, "stroke", "#FFE066")
    tag = upsert_svg_attr(tag, "fill-opacity", "0.7")
    tag = upsert_svg_attr(tag, "stroke-width", "2.5")
    return tag


def replace_radar_line(match: re.Match[str]) -> str:
    """4C. 雷達圖五軸放射線：A.T. Field 亮金橙能量軸。"""
    tag = match.group(0)
    tag = upsert_svg_attr(tag, "stroke", "#FFA500")
    tag = remove_svg_attr(tag, "stroke-dasharray")
    tag = upsert_svg_attr(tag, "stroke-width", "1.6")
    tag = upsert_svg_attr(tag, "stroke-opacity", "0.9")
    return tag


def validate_svg(svg: str) -> None:
    """5. 輸出前 XML 結構完整性檢查（Fail-Closed）。"""
    stripped = svg.strip()
    if not stripped.endswith("</svg>"):
        raise ValueError("Generated SVG does not properly close with </svg>.")
    if "<!DOCTYPE" in stripped.upper() or "<!ENTITY" in stripped.upper():
        raise ValueError("Disallowed DTD/ENTITY declaration detected in SVG.")
    ET.fromstring(stripped)


def atomic_write_text(dest_path: Path, content: str) -> None:
    """原子寫入輸出檔，避免中途異常留下殘缺 SVG。"""
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=dest_path.parent,
            prefix=f".{dest_path.stem}.",
            suffix=".tmp",
            delete=False,
        ) as tmp_file:
            tmp_file.write(content)
            tmp_path = Path(tmp_file.name)
        os.replace(tmp_path, dest_path)
    except Exception:
        if tmp_path is not None and tmp_path.exists():
            tmp_path.unlink(missing_ok=True)
        raise


def transform_svg(svg: str) -> str:
    svg = highlight_contribution_count(svg)
    svg = PIE_COLOR_RE.sub(lambda m: PIE_COLORS[m.group(0).upper()], svg)
    svg = HEX6_RE.sub(hex_cleaner, svg)
    svg = RGB_RE.sub(rgb_cleaner, svg)
    svg = POLYGON_RE.sub(replace_radar_polygon, svg)
    svg = LINE_RE.sub(replace_radar_line, svg)
    return svg


def main() -> None:
    if not SRC_PATH.is_file():
        print(f"Error: Source file '{SRC_PATH}' not found.", file=sys.stderr)
        sys.exit(1)

    svg = SRC_PATH.read_text(encoding="utf-8")
    rendered = transform_svg(svg)

    try:
        validate_svg(rendered)
    except (ValueError, ET.ParseError) as exc:
        print(f"Error: SVG integrity validation failed: {exc}", file=sys.stderr)
        sys.exit(1)

    atomic_write_text(DEST_PATH, rendered)
    print("Successfully rendered EVA-01 Masterpiece with White-Gold A.T. Field Breach!")


if __name__ == "__main__":
    main()

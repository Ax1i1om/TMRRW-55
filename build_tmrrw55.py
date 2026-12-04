#!/usr/bin/env python3
"""
TMRRW 55 — Minimalist Broken-Stroke 5x5 Dot-Matrix Typeface System
Compiles three precision-audited TrueType fonts (Rift, Phantom, Core)
on a unified Nothing Ndot-55 inspired anisotropic hardware grid:
  UPM = 1000, Dot Diameter D = 100 (R = 50)
  Horizontal pitch dx = 116 (gap = 16, tight bead-chain fusion)
  Vertical pitch   dy = 150 (gap = 50, crisp scanline air)
  CapHeight = 700 (5 rows: y = 50, 200, 350, 500, 650)
  xHeight   = 550 (4 rows: y = 50, 200, 350, 500)
  Descender = -150 (row -1: y = -100)
"""

import base64
import json
import math
import os
import struct

UPM = 1000
RADIUS = 50
DIAM = 100
DX = 116
DY = 150
ASCENT = 850
DESCENT = -200
CAP_HEIGHT = 700
X_HEIGHT = 550
SIDE_BEARING = 68  # Optical sidebearing so inter-letter gap (~136) > intra-letter horizontal gap (16) and harmonizes with vertical pitch (150)

def grid_to_xy(col, row, x_offset=SIDE_BEARING):
    return (int(round(x_offset + RADIUS + col * DX)), int(round(RADIUS + row * DY)))

def parse_art(lines, bottom_row=0):
    """Parse ASCII art grid into sorted list of (col, row) coordinates.
    Lines go from top row down to bottom_row. Any '#' or '●' is a dot.
    """
    pts = []
    n = len(lines)
    for idx, line in enumerate(lines):
        row = bottom_row + (n - 1 - idx)
        for col, ch in enumerate(line):
            if ch in ('#', '●', 'O', '*'):
                pts.append((col, row))
    return sorted(pts)

# ==============================================================================
# MASTER GLYPH DEFINITIONS — CORE (Unbroken 5x5 Baseline)
# ==============================================================================
CORE_SHAPES = {
    # --- UPPERCASE A-Z (5 rows: r4..r0) ---
    'A': (5, parse_art([
        '..#..',
        '.#.#.',
        '#...#',
        '#####',
        '#...#',
    ])),
    'B': (5, parse_art([
        '####.',
        '#...#',
        '####.',
        '#...#',
        '####.',
    ])),
    'C': (5, parse_art([
        '.####',
        '#....',
        '#....',
        '#....',
        '.####',
    ])),
    'D': (5, parse_art([
        '####.',
        '#...#',
        '#...#',
        '#...#',
        '####.',
    ])),
    'E': (5, parse_art([
        '#####',
        '#....',
        '####.',
        '#....',
        '#####',
    ])),
    'F': (5, parse_art([
        '#####',
        '#....',
        '####.',
        '#....',
        '#....',
    ])),
    'G': (5, parse_art([
        '.####',
        '#....',
        '#..##',
        '#...#',
        '.###.',
    ])),
    'H': (5, parse_art([
        '#...#',
        '#...#',
        '#####',
        '#...#',
        '#...#',
    ])),
    'I': (1, parse_art([
        '#',
        '#',
        '#',
        '#',
        '#',
    ])),
    'J': (4, parse_art([
        '...#',
        '...#',
        '...#',
        '#..#',
        '.##.',
    ])),
    'K': (5, parse_art([
        '#...#',
        '#..#.',
        '###..',
        '#..#.',
        '#...#',
    ])),
    'L': (4, parse_art([
        '#...',
        '#...',
        '#...',
        '#...',
        '####',
    ])),
    'M': (7, parse_art([
        '#.....#',
        '##...##',
        '#.#.#.#',
        '#..#..#',
        '#.....#',
    ])),
    'N': (5, parse_art([
        '#...#',
        '##..#',
        '#.#.#',
        '#..##',
        '#...#',
    ])),
    'O': (5, parse_art([
        '.###.',
        '#...#',
        '#...#',
        '#...#',
        '.###.',
    ])),
    'P': (5, parse_art([
        '####.',
        '#...#',
        '####.',
        '#....',
        '#....',
    ])),
    'Q': (5, parse_art([
        '.###.',
        '#...#',
        '#...#',
        '#..##',
        '.##.#',
    ])),
    'R': (5, parse_art([
        '####.',
        '#...#',
        '####.',
        '#..#.',
        '#...#',
    ])),
    'S': (5, parse_art([
        '.####',
        '#....',
        '.###.',
        '....#',
        '####.',
    ])),
    'T': (5, parse_art([
        '#####',
        '..#..',
        '..#..',
        '..#..',
        '..#..',
    ])),
    'U': (5, parse_art([
        '#...#',
        '#...#',
        '#...#',
        '#...#',
        '.###.',
    ])),
    'V': (5, parse_art([
        '#...#',
        '#...#',
        '#...#',
        '.#.#.',
        '..#..',
    ])),
    'W': (7, parse_art([
        '#.....#',
        '#..#..#',
        '#.#.#.#',
        '##...##',
        '.#...#.',
    ])),
    'X': (5, parse_art([
        '#...#',
        '.#.#.',
        '..#..',
        '.#.#.',
        '#...#',
    ])),
    'Y': (5, parse_art([
        '#...#',
        '.#.#.',
        '..#..',
        '..#..',
        '..#..',
    ])),
    'Z': (5, parse_art([
        '#####',
        '...#.',
        '..#..',
        '.#...',
        '#####',
    ])),

    # --- LOWERCASE a-z (x-height 4 rows r3..r0, ascender r4, descender r-1) ---
    'a': (5, parse_art([
        '.###.',
        '#..#.',
        '#..#.',
        '.####',
    ])),
    'b': (4, parse_art([
        '#...',
        '###.',
        '#..#',
        '#..#',
        '###.',
    ])),
    'c': (4, parse_art([
        '.###',
        '#...',
        '#...',
        '.###',
    ])),
    'd': (4, parse_art([
        '...#',
        '.###',
        '#..#',
        '#..#',
        '.###',
    ])),
    'e': (4, parse_art([
        '.##.',
        '####',
        '#...',
        '.###',
    ])),
    'f': (3, parse_art([
        '.##',
        '#..',
        '###',
        '#..',
        '#..',
    ])),
    'g': (4, parse_art([
        '.###',
        '#..#',
        '#..#',
        '.###',
        '###.',
    ], bottom_row=-1)),
    'h': (4, parse_art([
        '#...',
        '###.',
        '#..#',
        '#..#',
        '#..#',
    ])),
    'i': (1, parse_art([
        '#',
        '.',
        '#',
        '#',
        '#',
    ])),
    'j': (3, parse_art([
        '..#',
        '...',
        '..#',
        '..#',
        '..#',
        '##.',
    ], bottom_row=-1)),
    'k': (4, parse_art([
        '#...',
        '#.#.',
        '##..',
        '#.#.',
        '#..#',
    ])),
    'l': (2, parse_art([
        '#.',
        '#.',
        '#.',
        '#.',
        '##',
    ])),
    'm': (5, parse_art([
        '##.#.',
        '#.#.#',
        '#.#.#',
        '#.#.#',
    ])),
    'n': (4, parse_art([
        '###.',
        '#..#',
        '#..#',
        '#..#',
    ])),
    'o': (4, parse_art([
        '.##.',
        '#..#',
        '#..#',
        '.##.',
    ])),
    'p': (4, parse_art([
        '###.',
        '#..#',
        '#..#',
        '###.',
        '#...',
    ], bottom_row=-1)),
    'q': (4, parse_art([
        '.###',
        '#..#',
        '#..#',
        '.###',
        '...#',
    ], bottom_row=-1)),
    'r': (3, parse_art([
        '###',
        '#..',
        '#..',
        '#..',
    ])),
    's': (4, parse_art([
        '.###',
        '##..',
        '..##',
        '###.',
    ])),
    't': (3, parse_art([
        '.#.',
        '###',
        '.#.',
        '.#.',
        '.##',
    ])),
    'u': (4, parse_art([
        '#..#',
        '#..#',
        '#..#',
        '.###',
    ])),
    'v': (5, parse_art([
        '#...#',
        '#...#',
        '.#.#.',
        '..#..',
    ])),
    'w': (5, parse_art([
        '#...#',
        '#.#.#',
        '#.#.#',
        '.#.#.',
    ])),
    'x': (4, parse_art([
        '#..#',
        '.##.',
        '.##.',
        '#..#',
    ])),
    'y': (5, parse_art([
        '#...#',
        '.#.#.',
        '..#..',
        '.#...',
        '#....',
    ], bottom_row=-1)),
    'z': (4, parse_art([
        '####',
        '..#.',
        '.#..',
        '####',
    ])),

    # --- DIGITS 0-9 (5x5 Tabular Matrix) ---
    '0': (5, parse_art([
        '.###.',
        '#...#',
        '#.#.#',
        '#...#',
        '.###.',
    ])),
    '1': (5, parse_art([
        '..#..',
        '.##..',
        '..#..',
        '..#..',
        '.###.',
    ])),
    '2': (5, parse_art([
        '####.',
        '....#',
        '.###.',
        '#....',
        '#####',
    ])),
    '3': (5, parse_art([
        '####.',
        '....#',
        '.###.',
        '....#',
        '####.',
    ])),
    '4': (5, parse_art([
        '#..#.',
        '#..#.',
        '#####',
        '...#.',
        '...#.',
    ])),
    '5': (5, parse_art([
        '#####',
        '#....',
        '####.',
        '....#',
        '####.',
    ])),
    '6': (5, parse_art([
        '.###.',
        '#....',
        '####.',
        '#...#',
        '.###.',
    ])),
    '7': (5, parse_art([
        '#####',
        '....#',
        '...#.',
        '..#..',
        '.#...',
    ])),
    '8': (5, parse_art([
        '.###.',
        '#...#',
        '.###.',
        '#...#',
        '.###.',
    ])),
    '9': (5, parse_art([
        '.###.',
        '#...#',
        '.####',
        '....#',
        '.###.',
    ])),

    # --- PUNCTUATION & SYMBOLS ---
    ' ': (0, []),
    '!': (1, parse_art([
        '#',
        '#',
        '#',
        '.',
        '#',
    ])),
    '"': (3, parse_art([
        '#.#',
        '#.#',
        '...',
        '...',
        '...',
    ])),
    '#': (6, parse_art([
        '.#..#.',
        '######',
        '.#..#.',
        '######',
        '.#..#.',
    ])),
    '$': (5, parse_art([
        '..#..',
        '.####',
        '#....',
        '.###.',
        '....#',
        '####.',
        '..#..',
    ], bottom_row=-1)),
    '%': (5, parse_art([
        '#...#',
        '...#.',
        '..#..',
        '.#...',
        '#...#',
    ])),
    '&': (5, parse_art([
        '.##..',
        '#..#.',
        '.##.#',
        '#..#.',
        '.##.#',
    ])),
    "'": (1, parse_art([
        '#',
        '#',
        '.',
        '.',
        '.',
    ])),
    '(': (2, parse_art([
        '.#',
        '#.',
        '#.',
        '#.',
        '.#',
    ])),
    ')': (2, parse_art([
        '#.',
        '.#',
        '.#',
        '.#',
        '#.',
    ])),
    '*': (5, parse_art([
        '.#.#.',
        '#.#.#',
        '.#.#.',
        '.....',
        '.....',
    ])),
    '+': (3, parse_art([
        '...',
        '.#.',
        '###',
        '.#.',
        '...',
    ])),
    ',': (2, parse_art([
        '.#',
        '#.',
    ], bottom_row=-1)),
    '-': (3, parse_art([
        '...',
        '...',
        '###',
        '...',
        '...',
    ])),
    '.': (1, parse_art([
        '#',
    ])),
    '/': (5, parse_art([
        '....#',
        '...#.',
        '..#..',
        '.#...',
        '#....',
    ])),
    ':': (1, parse_art([
        '.',
        '#',
        '.',
        '#',
        '.',
    ])),
    ';': (2, parse_art([
        '.#',
        '..',
        '..',
        '.#',
        '#.',
    ], bottom_row=-1)),
    '<': (3, parse_art([
        '..#',
        '.#.',
        '#..',
        '.#.',
        '..#',
    ])),
    '=': (4, parse_art([
        '....',
        '####',
        '....',
        '####',
        '....',
    ])),
    '>': (3, parse_art([
        '#..',
        '.#.',
        '..#',
        '.#.',
        '#..',
    ])),
    '?': (5, parse_art([
        '.###.',
        '#...#',
        '..##.',
        '.....',
        '..#..',
    ])),
    '@': (7, parse_art([
        '.#####.',
        '#.....#',
        '#.###.#',
        '#.#.#.#',
        '.####..',
    ])),
    '[': (2, parse_art([
        '##',
        '#.',
        '#.',
        '#.',
        '##',
    ])),
    '\\': (5, parse_art([
        '#....',
        '.#...',
        '..#..',
        '...#.',
        '....#',
    ])),
    ']': (2, parse_art([
        '##',
        '.#',
        '.#',
        '.#',
        '##',
    ])),
    '^': (3, parse_art([
        '.#.',
        '#.#',
        '...',
        '...',
        '...',
    ])),
    '_': (5, parse_art([
        '#####',
    ], bottom_row=-1)),
    '`': (2, parse_art([
        '#.',
        '.#',
        '..',
        '..',
        '..',
    ])),
    '{': (3, parse_art([
        '.##',
        '.#.',
        '#..',
        '.#.',
        '.##',
    ])),
    '|': (1, parse_art([
        '#',
        '#',
        '#',
        '#',
        '#',
        '#',
    ], bottom_row=-1)),
    '}': (3, parse_art([
        '##.',
        '.#.',
        '..#',
        '.#.',
        '##.',
    ])),
    '~': (6, parse_art([
        '......',
        '.##..#',
        '#..##.',
        '......',
        '......',
    ])),
    '–': (4, parse_art([
        '....',
        '....',
        '####',
        '....',
        '....',
    ])),
    '—': (6, parse_art([
        '......',
        '......',
        '######',
        '......',
        '......',
    ])),
    '‘': (2, parse_art([
        '.#',
        '#.',
        '..',
        '..',
        '..',
    ])),
    '’': (2, parse_art([
        '#.',
        '.#',
        '..',
        '..',
        '..',
    ])),
    '“': (5, parse_art([
        '.#..#',
        '#..#.',
        '.....',
        '.....',
        '.....',
    ])),
    '”': (5, parse_art([
        '#..#.',
        '.#..#',
        '.....',
        '.....',
        '.....',
    ])),
    '…': (5, parse_art([
        '#.#.#',
    ])),
    '·': (1, parse_art([
        '.',
        '.',
        '#',
        '.',
        '.',
    ])),
}

# ==============================================================================
# RIFT (FLAGSHIP) — Architectural Broken-Stroke Overrides
# Mechanisms:
#   - Crossbar Omission: A, H (floating symmetric core)
#   - Row-3 Horizon Cut: E, F, T, P, B, R, f
#   - Joint Aperture:    D, Q, a, r
#   - Column Detachment: K, M, W, k
# ==============================================================================
RIFT_OVERRIDES = {
    'A': (5, parse_art([
        '..#..',
        '.#.#.',
        '#...#',
        '#...#',
        '#...#',
    ])),
    'B': (5, parse_art([
        '####.',
        '....#',
        '####.',
        '#...#',
        '####.',
    ])),
    'D': (5, parse_art([
        '####.',
        '....#',
        '....#',
        '....#',
        '####.',
    ])),
    'E': (5, parse_art([
        '#####',
        '.....',
        '####.',
        '.....',
        '#####',
    ])),
    'F': (5, parse_art([
        '#####',
        '.....',
        '####.',
        '#....',
        '#....',
    ])),
    'H': (5, parse_art([
        '#...#',
        '#...#',
        '#.###',
        '#...#',
        '#...#',
    ])),
    'K': (5, parse_art([
        '#...#',
        '#..#.',
        '#.#..',
        '#..#.',
        '#...#',
    ])),
    'M': (7, parse_art([
        '#.....#',
        '#.#.#.#',
        '#..#..#',
        '#.....#',
        '#.....#',
    ])),
    'P': (5, parse_art([
        '####.',
        '....#',
        '####.',
        '#....',
        '#....',
    ])),
    'Q': (5, parse_art([
        '.###.',
        '#...#',
        '#...#',
        '#..#.',
        '.##.#',
    ])),
    'R': (5, parse_art([
        '####.',
        '....#',
        '####.',
        '#..#.',
        '#...#',
    ])),
    'T': (5, parse_art([
        '#####',
        '.....',
        '..#..',
        '..#..',
        '..#..',
    ])),
    'W': (7, parse_art([
        '#.....#',
        '#.....#',
        '#..#..#',
        '#.#.#.#',
        '#.....#',
    ])),
    # Lowercase subtle architectural harmonization (a kept closed-bowl + exit spur for zero confusion)
    'f': (3, parse_art([
        '.##',
        '...',
        '###',
        '#..',
        '#..',
    ])),
    'k': (5, parse_art([
        '#....',
        '#..#.',
        '#.#..',
        '#..#.',
        '#...#',
    ])),
    'r': (3, parse_art([
        '.##',
        '#..',
        '#..',
        '#..',
    ])),
}

# ==============================================================================
# PHANTOM (AVANT-GARDE) — Radical Anurati / Blanka Gestalt Closure Overrides
# Builds on Rift, adding sculpted cuts to B, G, J, L, N, S, X, Y, 2, 7
# ==============================================================================
PHANTOM_OVERRIDES = dict(RIFT_OVERRIDES)
PHANTOM_OVERRIDES.update({
    'B': (5, parse_art([
        '####.',
        '....#',
        '.###.',
        '#...#',
        '####.',
    ])),
    'G': (5, parse_art([
        '.####',
        '.....',
        '#..##',
        '#...#',
        '.###.',
    ])),
    'H': (6, parse_art([
        '#....#',
        '#....#',
        '#.##.#',
        '#....#',
        '#....#',
    ])),
    'J': (4, parse_art([
        '...#',
        '...#',
        '...#',
        '...#',
        '###.',
    ])),
    'L': (4, parse_art([
        '#...',
        '#...',
        '#...',
        '#...',
        '.###',
    ])),
    'N': (5, parse_art([
        '#...#',
        '.#..#',
        '..#..',
        '#..#.',
        '#...#',
    ])),
    'S': (5, parse_art([
        '.###.',
        '#....',
        '.###.',
        '....#',
        '.###.',
    ])),
    'X': (5, parse_art([
        '#...#',
        '.#.#.',
        '.....',
        '.#.#.',
        '#...#',
    ])),
    'Y': (5, parse_art([
        '#...#',
        '.#.#.',
        '.....',
        '..#..',
        '..#..',
    ])),
    '2': (5, parse_art([
        '####.',
        '....#',
        '.###.',
        '.....',
        '#####',
    ])),
    '7': (5, parse_art([
        '#####',
        '.....',
        '...#.',
        '..#..',
        '.#...',
    ])),
    'e': (4, parse_art([
        '.##.',
        '.###',
        '#...',
        '.###',
    ])),
})

# Audit metadata for Rift (Flagship) — every single uppercase, lowercase & digit audited
RIFT_AUDIT_NOTES = {
    'A': ('crossbar', 'Anurati / Azonix 经典无横杠尖拱；彻底移除横梁释放中央三角负空间，与 V 形成严格 180° 镜像对称。'),
    'B': ('horizon', 'Row-3 建筑水平断口：打开左上接缝形成通透气口，同时锁死左下主干，杜绝与数字 3 混淆（修正原稿瘦瘪畸变）。'),
    'C': ('anchor', '平切敞口几何 C，采用宽阔开口与四点顶底横梁，与 O/G 拉开强识别度，作为词内稳定锚点。'),
    'D': ('aperture', 'Abster / Anurati 开放左脊 D；移除左壁中段三点，保留上下满宽端点引导格式塔视觉闭合。'),
    'E': ('horizon', 'Anurati / Blanka 三道悬浮横梁；彻底省去左侧垂直脊柱，中横光学缩短 1 列，行距严格服从 150 单位扫描线节拍。'),
    'F': ('horizon', 'Row-3 建筑水平断口：顶横悬浮于第 3 行光缝之上，下部保持坚实 L 型锚定；彻底修复原稿 F/E 密度打架的问题。'),
    'G': ('anchor', '复刻 Nothing Ndot-55 标志性 G 骨架，右侧内横收束至 2 点以扩大内腔呼吸感。'),
    'H': ('detach', 'Col-1 建筑悬挑横梁 H（与 K 共用第 1 列分离气口）；3 点紧凑横梁锚定于右柱，杜绝单点悬核被误读为 |·| 或 M；Phantom 版则用 6 列对称双点悬梁。'),
    'I': ('anchor', '极简 1 列独立直柱，呼应现代工业无衬线美学，与带脚小写 l 和带旗数字 1 三维彻底区分。'),
    'J': ('anchor', '4 列紧凑收口 J，取消老式顶横以强化未来感，底部圆角削切与 U/O 同源。'),
    'K': ('detach', 'Abster / Blanka 独立悬臂 K；Col 1 保持整列纯净负空间通道，右侧 < 斜臂精准悬浮，彻底修正原稿错乱离散坐标。'),
    'L': ('anchor', '4 列光学收窄 L，避免 5 列版本右侧产生巨大视觉空洞，保持硬朗直角锚定。'),
    'M': ('detach', '7 列（√2 建筑比例）双柱悬 V 结构；Col 1 与 Col 5 形成双侧纵向气口，中央 V 徽章悬浮于上腔，彻底区别于 H。'),
    'N': ('anchor', '5×5 标准 45° 连续对角线锚点，确保 NOTHING / MINIMAL 等高频词 200ms 瞬时可读（Phantom 版提供 180° 中心对称断脊 N）。'),
    'O': ('anchor', '5×5 削角几何圆环（12 点），所有圆点严格归位正交网格，彻底清除原稿漂移椭圆串珠感。'),
    'P': ('horizon', 'Row-3 建筑水平断口：与 B/R/F/E/T 共用同一水平切光线，上碗轻盈悬挑，下竖稳健落地。'),
    'Q': ('aperture', 'Azonix / Abster 穿切尾 Q；精准切开右下碗口，让 45° 斜尾由内向外利落刺出，不越基线、不粘连。'),
    'R': ('horizon', '与 P/B 完全同源的 Row-3 开放上碗，衔接干脆利落的 45° 外踢斜腿，结构秩序零妥协。'),
    'S': ('anchor', '13 点空气动力学 5×5 S，回归标准 5 列满宽（修正原稿 S 缩水至 4 列瘦弱失衡的问题）。'),
    'T': ('horizon', 'Row-3 建筑水平断口：顶横悬空，与 E/F/P/B/R 在整词排版中连成一道贯通的水平建筑光缝。'),
    'U': ('anchor', '完整正交双柱与削角圆底，杜绝原稿无规则弧线漂移，稳定字词下缘节奏。'),
    'V': ('anchor', '9 点经典 5×5 V，与无横杠 A 形成绝对镜像呼应，在 AV / VA 组合中呈极强几何雕塑感。'),
    'W': ('detach', '7 列建筑双柱悬峰 W，与 M 呈严格 180° 倒置镜像，Col 1/5 纵向通道贯通全高，赋能 TMRRW 标志级气场。'),
    'X': ('anchor', '9 点纯净对角交叉 X，保留中心交点以守住小字号识别力（Phantom 版开放中心菱形气口）。'),
    'Y': ('anchor', '7 点对称倒叉 Y，严格中轴对齐，拒绝原稿单侧缺点的失衡残缺。'),
    'Z': ('anchor', '13 点等宽平行上下横与 45° 对角线，所有节点锁死在统一硬件点阵之上。'),
    'a': ('anchor', '5 列闭合圆腔单层几何 a，配备利落的基线右出脚（Col 4）；彻底消除 4 行网格下开口 a 与 o/u/d 混淆的问题，一秒瞬识。'),
    'b': ('anchor', '升部直抵 700 顶线，与 d/p/q 组成严格四向镜像小写家族。'),
    'c': ('anchor', '8 点平切敞口小写 c，与大写 C 比例同源。'),
    'd': ('anchor', '右升部镜像对应 b，与开放喉部 a 清晰分离。'),
    'e': ('anchor', '4 行紧凑高辨识度 e，利用 50 单位纵向气隙清晰界定上眼与下开口。'),
    'f': ('horizon', 'Row-3 水平断口：顶部弧钩悬于第 3 行光缝之上，与大写 F 呼应。'),
    'g': ('anchor', '单层字腔加左弯降部钩（底缘 -150），在 55 极简网格内最清晰优雅。'),
    'h': ('anchor', '升部与单拱圆肩，严格服从 150 单位统一行距。'),
    'i': ('horizon', '顶圆点落于 Row 4，Row 3 自然留空，与断笔基准线天衣无缝。'),
    'j': ('horizon', '顶圆点对齐 i，降部左钩直抵 Row -1（-150），与 i 清晰区分。'),
    'k': ('detach', '5 列独立悬臂小写 k，Col 1 完整通透，与大写 K 保持一致的分离语法。'),
    'l': ('anchor', '完整升部加 1 点短右脚，与大写 I、数字 1 零混淆。'),
    'm': ('anchor', '5 列双拱结构，中柱单列克制不拥挤。'),
    'n': ('anchor', '4 列单拱结构，左顶平切承接工业硬朗感。'),
    'o': ('anchor', '8 点正交削角圆腔，杜绝漂移坐标。'),
    'p': ('anchor', '左下伸部直抵 -150，与 q/b/d 严格对称。'),
    'q': ('anchor', '右下伸部镜像对应 p。'),
    'r': ('aperture', '3 列紧凑弧肩 r，左上削角留出优雅气口，收紧右侧留白。'),
    's': ('anchor', '10 点 180° 中心对称 4 行 S 曲线，极致紧凑而不粘连。'),
    't': ('anchor', '3 列独立升部与底右脚，横画对齐 x-height 顶线（Row 3）。'),
    'u': ('anchor', '4 列削角圆底与右竖收口，与 n 精准互补。'),
    'v': ('anchor', '5 列对称微缩 V，与大写 V 几何同构。'),
    'w': ('anchor', '5 列对称双谷 w，与 m 精准倒置互补。'),
    'x': ('anchor', '4×4 严密 45° 对角交叉。'),
    'y': ('anchor', '5 列纯粹 45° 斜线延伸至降部 Row -1，彻底告别与 g/u 的视觉纠缠。'),
    'z': ('anchor', '4 行等宽短横与 45° 斜笔，节奏利落。'),
    '0': ('anchor', '5×5 等宽表格数字；内置中心核点，与大写 O 一秒区分。'),
    '1': ('anchor', '等宽居中数字 1，带斜顶旗与底座，彻底区别于 I 与 l。'),
    '2': ('anchor', '5×5 削角顶弧、斜腰与满宽底横。'),
    '3': ('anchor', '双弧开口向左，与锁死左下主干的断笔 B 零混淆。'),
    '4': ('anchor', '现代工业开放顶 4，几何通透不拥挤。'),
    '5': ('anchor', '平直顶横与削角下碗，节奏硬朗。'),
    '6': ('anchor', '流畅左上弧衔接饱满闭合下碗。'),
    '7': ('anchor', '满宽顶横加 45° 阶梯斜腿，视觉挺拔。'),
    '8': ('anchor', '13 点上下对称削角双碗，腰部收束利落。'),
    '9': ('anchor', '与 6 严格 180° 旋转对称。'),
    ' ': ('punct', '标准词间空格（320 u），平衡 5×5 点阵节奏。'),
    '!': ('punct', '1 列 4 点结构，Row 1 留空区分竖杆与基线点。'),
    '"': ('punct', '3 列双直引号，占据 Row 4–3，与斜弯引号清晰区分。'),
    '#': ('punct', '6 列宽窗井号，中央留出 2 列充沛通透内窗，彻底告别 5 列版堆墨发糊的问题。'),
    '$': ('punct', '现代无衬线开放内腔 $：保留纯净 S 轮廓，仅在顶底（Row 5 / Row -1）伸出竖标，彻底避免内部粘连。'),
    '%': ('punct', 'Nothing 极简 7 点百分号：45° 对角斜杠配左上/右下独立大圆点，净隙充沛零糊点。'),
    '&': ('punct', '12 点经典交叉尾 &，右侧以 (4,2)→(3,1)→(4,0) 利落交叉，与数字 8 彻底分离。'),
    "'": ('punct', '1 列垂直直撇，与斜向弯单引号区分。'),
    '(': ('punct', '复刻 Ndot-55 的 2 列竖弧圆括号（·●/●·），与 3 列锐角小于号 < 彻底分离。'),
    ')': ('punct', '2 列竖弧右圆括号，与左括号严格镜像。'),
    '*': ('punct', '5 列 7 点六芒正六边形星号（中心核 + 6 放射星角），彻底修正旧版 5 点像骰子/小 x 的问题。'),
    '+': ('punct', '紧凑 3 列十字加号，精准居中于数学中轴 Row 2，与减号 - 同宽。'),
    ',': ('punct', '2 列基线斜垂逗号（Row 0 至 -1），与单点句号清晰区分。'),
    '-': ('punct', '3 列短连字符，对齐数学中轴 Row 2。'),
    '.': ('punct', '1 列单颗基线正圆点。'),
    '/': ('punct', '5×5 完整 45° 对角斜杠，每步严格锁定硬件晶格。'),
    ':': ('punct', '1 列双点冒号，分布于 Row 3 与 Row 1，适配时钟等宽排印。'),
    ';': ('punct', '上点严格对齐冒号 Row 3，下接 Row 0 至 -1 逗号尾。'),
    '<': ('punct', '3 列锐角 45° 小于号，与 2 列圆弧括号 ( 彻底区分。'),
    '=': ('punct', '4 列平行双横（Row 3 与 Row 1），围绕数学中轴 Row 2 对称。'),
    '>': ('punct', '3 列锐角 45° 大于号，与小于号严格镜像。'),
    '?': ('punct', '5 列居中拱顶问号，Row 1 独立气口隔开底点，重心稳健。'),
    '@': ('punct', '7 列大跨度 @（同宽于 M/W），左侧保留整列呼吸通道，内部 a 眼通透不糊墨。'),
    '[': ('punct', '2 列利落工业方括号，比 3 列旧版更挺拔紧凑。'),
    '\\': ('punct', '5×5 反斜杠，与正斜杠 / 严格镜像。'),
    ']': ('punct', '2 列右方括号，与左方括号严格镜像。'),
    '^': ('punct', '3 列上标尖折号，居于 Row 4–3。'),
    '_': ('punct', '5 列满宽下划线，落于降部 Row -1。'),
    '`': ('punct', '2 列重音符，左上至右下倾斜。'),
    '{': ('punct', '3 列花括号，中腰 Row 2 向左尖出。'),
    '|': ('punct', '1 列通高竖线（Row 4 至 -1），下探降部以区分大写 I。'),
    '}': ('punct', '3 列右花括号，与左花括号严格镜像。'),
    '~': ('punct', '6 列严格 180° 中心对称正弦波浪号，修正旧版波峰波谷失衡问题。'),
    '–': ('punct', '4 列短破折号，居于数学轴 Row 2。'),
    '—': ('punct', '6 列长破折号，居于数学轴 Row 2。'),
    '‘': ('punct', '2 列开单弯引号（右上向左下倾斜），与闭单引号方向明确区分。'),
    '’': ('punct', '2 列闭单弯引号（左上向右下收束），修正旧版开闭同形错误。'),
    '“': ('punct', '5 列双开弯引号，中间留出整列独立空隙避免粘连成波浪。'),
    '”': ('punct', '5 列双闭弯引号，与双开引号严格镜像且双笔分离清晰。'),
    '…': ('punct', '5 列三点等距省略号，点间留出 132 u 充沛节奏。'),
    '·': ('punct', '1 列中圆点，精准居中于 Row 2（y=350）。'),
}

# ==============================================================================
# KERNING PAIRS (Font Units, applied cleanly in `kern` table)
# ==============================================================================
KERN_PAIRS = [
    ('A', 'V', -90), ('V', 'A', -90),
    ('A', 'T', -80), ('T', 'A', -80),
    ('A', 'Y', -80), ('Y', 'A', -80),
    ('A', 'W', -60), ('W', 'A', -60),
    ('L', 'T', -85), ('L', 'V', -80), ('L', 'Y', -90), ('L', 'W', -55),
    ('F', 'A', -75), ('P', 'A', -75),
    ('T', 'O', -30), ('O', 'T', -30),
    ('T', 'a', -55), ('T', 'e', -55), ('T', 'o', -55), ('T', 'r', -50), ('T', 'u', -45),
    ('V', 'a', -50), ('V', 'e', -50), ('V', 'o', -50),
    ('Y', 'a', -60), ('Y', 'e', -60), ('Y', 'o', -60),
    ('F', 'a', -45), ('F', 'e', -45), ('F', 'o', -45),
    ('P', 'a', -40), ('P', 'e', -40), ('P', 'o', -40),
    ('A', 'v', -50), ('A', 'w', -40), ('A', 'y', -50),
    ('r', 'a', -25), ('r', 'e', -20), ('r', 'o', -20),
    ('f', 'a', -30), ('f', 'e', -25), ('f', 'o', -25),
    ('R', 'T', -25), ('T', 'R', -20),
    ('W', 'R', -20), ('R', 'W', -20),
    ('7', '4', -40), ('4', '7', -30),
]

# ==============================================================================
# PURE-PYTHON TRUETYPE (.TTF) COMPILER
# ==============================================================================
def pad4(b):
    rem = len(b) % 4
    return b + (b'\x00' * (4 - rem) if rem else b'')

def checksum(b):
    b = pad4(b)
    vals = struct.unpack(f'>{len(b)//4}I', b)
    return sum(vals) & 0xFFFFFFFF

def build_dot_glyph_bytes(radius=RADIUS):
    """Build a smooth 16-point circular simple glyph centered at (0, 0) with clockwise winding."""
    # 8 on-curve + 8 off-curve quadratic Bezier circle
    k = int(round(radius * math.tan(math.pi / 8)))       # ~21
    d = int(round(radius * math.cos(math.pi / 4)))       # ~35
    r = radius
    pts = [
        ( r,  0, True),
        ( r, -k, False),
        ( d, -d, True),
        ( k, -r, False),
        ( 0, -r, True),
        (-k, -r, False),
        (-d, -d, True),
        (-r, -k, False),
        (-r,  0, True),
        (-r,  k, False),
        (-d,  d, True),
        (-k,  r, False),
        ( 0,  r, True),
        ( k,  r, False),
        ( d,  d, True),
        ( r,  k, False),
    ]
    n = len(pts)
    header = struct.pack('>hhhhh', 1, -r, -r, r, r)
    end_pts = struct.pack('>H', n - 1)
    instr_len = struct.pack('>H', 0)
    flags = bytearray()
    x_bytes = bytearray()
    y_bytes = bytearray()
    prev_x, prev_y = 0, 0
    for x, y, on in pts:
        dx = x - prev_x
        dy = y - prev_y
        prev_x, prev_y = x, y
        f = 1 if on else 0
        if dx == 0:
            f |= 16  # X_IS_SAME
        elif -255 <= dx <= 255:
            f |= 2   # X_SHORT_VECTOR
            if dx > 0:
                f |= 16
            x_bytes.append(abs(dx))
        else:
            x_bytes.extend(struct.pack('>h', dx))
        if dy == 0:
            f |= 32  # Y_IS_SAME
        elif -255 <= dy <= 255:
            f |= 4   # Y_SHORT_VECTOR
            if dy > 0:
                f |= 32
            y_bytes.append(abs(dy))
        else:
            y_bytes.extend(struct.pack('>h', dy))
        flags.append(f)
    return pad4(header + end_pts + instr_len + bytes(flags) + bytes(x_bytes) + bytes(y_bytes))

def build_composite_glyph_bytes(xy_list, dot_gid):
    if not xy_list:
        return b''
    xs = [x for x, _ in xy_list]
    ys = [y for _, y in xy_list]
    xmin, ymin = min(xs) - RADIUS, min(ys) - RADIUS
    xmax, ymax = max(xs) + RADIUS, max(ys) + RADIUS
    out = bytearray(struct.pack('>hhhhh', -1, xmin, ymin, xmax, ymax))
    for i, (x, y) in enumerate(xy_list):
        flags = 0x0001 | 0x0002  # ARG_1_AND_2_ARE_WORDS | ARGS_ARE_XY_VALUES
        if i < len(xy_list) - 1:
            flags |= 0x0020      # MORE_COMPONENTS
        out.extend(struct.pack('>HHhh', flags, dot_gid, x, y))
    return pad4(bytes(out))

def build_notdef_glyph_bytes():
    """Simple hollow rectangle .notdef glyph."""
    # Outer clockwise (50,0)-(50,700)-(450,700)-(450,0), inner CCW (100,50)-(400,50)-(400,650)-(100,650)
    pts = [
        (50, 0), (50, 700), (450, 700), (450, 0),
        (100, 50), (400, 50), (400, 650), (100, 650),
    ]
    header = struct.pack('>hhhhh', 2, 50, 0, 450, 700)
    end_pts = struct.pack('>HH', 3, 7)
    instr_len = struct.pack('>H', 0)
    flags = bytes([1] * len(pts))
    xs, ys = bytearray(), bytearray()
    px, py = 0, 0
    for x, y in pts:
        xs.extend(struct.pack('>h', x - px))
        ys.extend(struct.pack('>h', y - py))
        px, py = x, y
    return pad4(header + end_pts + instr_len + flags + bytes(xs) + bytes(ys))

def compile_ttf(family_name, subfamily_name, ps_name, description, shapes):
    # Glyph ordering: 0=.notdef, 1..N=sorted chars, N+1=dot
    chars = sorted(shapes.keys(), key=lambda c: ord(c))
    dot_gid = len(chars) + 1
    num_glyphs = len(chars) + 2

    char_to_gid = {ch: i + 1 for i, ch in enumerate(chars)}
    glyph_blobs = []
    hmetrics = []  # (advanceWidth, lsb)
    all_xmin, all_ymin, all_xmax, all_ymax = 0, 0, 500, 700
    max_components = 1

    # GID 0: .notdef
    glyph_blobs.append(build_notdef_glyph_bytes())
    hmetrics.append((500, 50))

    # GID 1..N: Characters
    for ch in chars:
        cols, pts = shapes[ch]
        if ch == ' ':
            adv = 320
            lsb = 0
            glyph_blobs.append(b'')
            hmetrics.append((adv, lsb))
            continue
        # Calculate optical advance width strictly from grid column span
        if ch in '0123456789':
            # Strict tabular width for 5-col digits
            ink_w = (5 - 1) * DX + DIAM
            adv = ink_w + 2 * SIDE_BEARING
            x_off = SIDE_BEARING
        else:
            ink_w = max(0, cols - 1) * DX + DIAM
            sb = SIDE_BEARING
            if cols == 1:
                sb = 90
            elif cols == 2:
                sb = 78
            adv = ink_w + 2 * sb
            x_off = sb
        xy = [grid_to_xy(c, r, x_offset=x_off) for c, r in pts]
        blob = build_composite_glyph_bytes(xy, dot_gid)
        glyph_blobs.append(blob)
        if xy:
            xs = [x for x, _ in xy]
            ys = [y for _, y in xy]
            xmin, ymin = min(xs) - RADIUS, min(ys) - RADIUS
            xmax, ymax = max(xs) + RADIUS, max(ys) + RADIUS
            all_xmin = min(all_xmin, xmin)
            all_ymin = min(all_ymin, ymin)
            all_xmax = max(all_xmax, xmax)
            all_ymax = max(all_ymax, ymax)
            lsb = xmin
            max_components = max(max_components, len(xy))
        else:
            lsb = 0
        hmetrics.append((adv, lsb))

    # GID dot_gid: single circle dot
    glyph_blobs.append(build_dot_glyph_bytes(RADIUS))
    hmetrics.append((DIAM, -RADIUS))

    # Build glyf & loca (long format 1)
    glyf_buf = bytearray()
    loca_offsets = []
    for blob in glyph_blobs:
        loca_offsets.append(len(glyf_buf))
        glyf_buf.extend(blob)
    loca_offsets.append(len(glyf_buf))
    glyf = bytes(glyf_buf)
    loca = b''.join(struct.pack('>I', off) for off in loca_offsets)

    # Build hmtx
    hmtx = b''.join(struct.pack('>Hh', adv, lsb) for adv, lsb in hmetrics)
    max_adv = max(a for a, _ in hmetrics)
    min_lsb = min(l for _, l in hmetrics)
    min_rsb = 0
    max_x_ext = all_xmax

    # Build cmap (format 4, platform 3 encoding 1 + platform 0 encoding 3)
    cps = sorted(ord(c) for c in chars)
    segments = []
    seg_start = cps[0]
    seg_prev = cps[0]
    for cp in cps[1:]:
        if cp == seg_prev + 1 and (char_to_gid[chr(cp)] == char_to_gid[chr(seg_prev)] + 1):
            seg_prev = cp
        else:
            segments.append((seg_start, seg_prev, char_to_gid[chr(seg_start)] - seg_start))
            seg_start = cp
            seg_prev = cp
    segments.append((seg_start, seg_prev, char_to_gid[chr(seg_start)] - seg_start))
    segments.append((0xFFFF, 0xFFFF, 1))

    seg_count = len(segments)
    seg_count_x2 = seg_count * 2
    search_range = 2 * (2 ** int(math.floor(math.log2(seg_count))))
    entry_selector = int(math.floor(math.log2(seg_count)))
    range_shift = seg_count_x2 - search_range

    end_codes = b''.join(struct.pack('>H', e) for _, e, _ in segments)
    start_codes = b''.join(struct.pack('>H', s) for s, _, _ in segments)
    id_deltas = b''.join(struct.pack('>h', d) for _, _, d in segments)
    id_range_offsets = b'\x00\x00' * seg_count
    subtable_len = 16 + seg_count * 8
    fmt4 = struct.pack('>HHHHHHH', 4, subtable_len, 0, seg_count_x2, search_range, entry_selector, range_shift)
    fmt4 += end_codes + b'\x00\x00' + start_codes + id_deltas + id_range_offsets
    # Header with 2 encoding records pointing to same format 4 subtable
    cmap_header = struct.pack('>HH', 0, 2)
    cmap_rec1 = struct.pack('>HHI', 0, 3, 20)
    cmap_rec2 = struct.pack('>HHI', 3, 1, 20)
    cmap = cmap_header + cmap_rec1 + cmap_rec2 + fmt4

    # Build head (54 bytes)
    head = bytearray(struct.pack(
        '>IIIIHHQQhhhhHHhhh',
        0x00010000,   # version
        0x00030000,   # fontRevision 3.0
        0,            # checkSumAdjustment (patched later)
        0x5F0F3CF5,   # magicNumber
        0x000B,       # flags
        UPM,          # unitsPerEm
        0, 0,         # created, modified
        all_xmin, all_ymin, all_xmax, all_ymax,
        0,            # macStyle
        8,            # lowestRecPPEM
        2,            # fontDirectionHint
        1,            # indexToLocFormat (long)
        0,            # glyphDataFormat
    ))
    assert len(head) == 54

    # Build hhea
    hhea = struct.pack(
        '>IhhhHhhhhhhhhhhhH',
        0x00010000,
        ASCENT, DESCENT, 0,
        max_adv, min_lsb, min_rsb, max_x_ext,
        1, 0, 0,
        0, 0, 0, 0, 0,
        num_glyphs,
    )

    # Build maxp (version 1.0)
    maxp = struct.pack(
        '>IHHHHHHHHHHHHHH',
        0x00010000,
        num_glyphs,
        16,                    # maxPoints (dot circle has 16)
        2,                     # maxContours (.notdef has 2)
        16 * max_components,   # maxCompositePoints
        max_components,        # maxCompositeContours
        2, 0, 0, 0, 0, 0, 0,
        max_components,        # maxComponentElements
        1,                     # maxComponentDepth
    )

    # Build OS/2 (version 4, 96 bytes)
    avg_w = int(sum(a for a, _ in hmetrics[1:-1]) / max(1, len(chars)))
    os2 = struct.pack(
        '>HhHHHhhhhhhhhhhh10sIIII4sHHHhhhHHIIhhHHH',
        4,             # version
        avg_w,         # xAvgCharWidth
        400,           # usWeightClass (Regular)
        5,             # usWidthClass (Medium)
        0,             # fsType (Installable)
        650, 600, 0, 75,
        650, 600, 0, 350,
        50, 300,       # strikeout
        0,             # sFamilyClass
        b'\x02\x0b\x05\x03\x02\x02\x02\x02\x02\x04',  # panose
        1, 0, 0, 0,    # unicode ranges (Basic Latin)
        b'TMRW',       # achVendID
        0x0040,        # fsSelection (REGULAR)
        min(cps), max(cps),
        ASCENT, DESCENT, 0,
        ASCENT, abs(DESCENT),
        1, 0,          # codePageRanges
        X_HEIGHT, CAP_HEIGHT,
        0, 0x20, 1,
    )
    assert len(os2) == 96

    # Build name table
    full_name = f"{family_name} {subfamily_name}" if subfamily_name != 'Regular' else family_name
    records_src = [
        (0, f"Copyright 2026 TMRRW Studio. All rights reserved."),
        (1, family_name),
        (2, subfamily_name),
        (3, f"{ps_name};3.000"),
        (4, full_name),
        (5, "Version 3.000"),
        (6, ps_name),
        (8, "TMRRW Type Foundry"),
        (10, description),
        (16, "TMRRW 55"),
        (17, subfamily_name),
    ]
    name_records = []
    str_storage = bytearray()
    # Platform 3 (Windows Unicode BMP) + Platform 1 (Mac Roman)
    for plat, enc, lang in [(1, 0, 0), (3, 1, 0x0409)]:
        for nid, text in records_src:
            encoded = text.encode('utf-16-be') if plat == 3 else text.encode('ascii', 'replace')
            off = len(str_storage)
            str_storage.extend(encoded)
            name_records.append((plat, enc, lang, nid, len(encoded), off))
    name_records.sort(key=lambda r: (r[0], r[1], r[2], r[3]))
    str_offset = 6 + len(name_records) * 12
    name_tbl = bytearray(struct.pack('>HHH', 0, len(name_records), str_offset))
    for r in name_records:
        name_tbl.extend(struct.pack('>HHHHHH', *r))
    name_tbl.extend(str_storage)
    name = bytes(name_tbl)

    # Build post (format 3.0 — compact, universal)
    post = struct.pack('>IihhIIIII', 0x00030000, 0, -100, 50, 0, 0, 0, 0, 0)

    # Build kern (format 0)
    kern_entries = []
    for lch, rch, val in KERN_PAIRS:
        if lch in char_to_gid and rch in char_to_gid:
            kern_entries.append((char_to_gid[lch], char_to_gid[rch], val))
    kern_entries.sort(key=lambda e: (e[0] << 16) | e[1])
    np = len(kern_entries)
    k_sr = 6 * (2 ** int(math.floor(math.log2(np)))) if np else 0
    k_es = int(math.floor(math.log2(np))) if np else 0
    k_rs = 6 * np - k_sr
    kern_sub_len = 14 + 6 * np
    kern_buf = bytearray(struct.pack('>HH', 0, 1))
    kern_buf.extend(struct.pack('>HHHHHHH', 0, kern_sub_len, 1, np, k_sr, k_es, k_rs))
    for lg, rg, val in kern_entries:
        kern_buf.extend(struct.pack('>HHh', lg, rg, val))
    kern = bytes(kern_buf)

    tables = {
        'OS/2': os2,
        'cmap': cmap,
        'glyf': glyf,
        'head': bytes(head),
        'hhea': hhea,
        'hmtx': hmtx,
        'kern': kern,
        'loca': loca,
        'maxp': maxp,
        'name': name,
        'post': post,
    }
    tags = sorted(tables.keys())
    nt = len(tags)
    sr = 16 * (2 ** int(math.floor(math.log2(nt))))
    es = int(math.floor(math.log2(nt)))
    rs = nt * 16 - sr
    offset = 12 + nt * 16
    directory = bytearray(struct.pack('>IHHHH', 0x00010000, nt, sr, es, rs))
    body = bytearray()
    head_offset = 0
    for tag in tags:
        tbytes = tables[tag]
        if tag == 'head':
            head_offset = offset
        directory.extend(struct.pack('>4sIII', tag.encode('ascii'), checksum(tbytes), offset, len(tbytes)))
        padded = pad4(tbytes)
        body.extend(padded)
        offset += len(padded)

    full = bytearray(directory + body)
    total_cs = checksum(bytes(full))
    adj = (0xB1B0AFBA - total_cs) & 0xFFFFFFFF
    struct.pack_into('>I', full, head_offset + 8, adj)
    return bytes(full)

# ==============================================================================
# AUDIT ENGINE
# ==============================================================================
def audit_font(name, shapes):
    report = []
    min_global_clearance = 9999.0
    for ch in sorted(shapes.keys(), key=lambda c: ord(c)):
        cols, pts = shapes[ch]
        if ch == ' ':
            adv = 320
            x_off = 0
        elif ch in '0123456789':
            adv = (5 - 1) * DX + DIAM + 2 * SIDE_BEARING
            x_off = SIDE_BEARING
        else:
            sb = 90 if cols == 1 else (78 if cols == 2 else SIDE_BEARING)
            adv = max(0, cols - 1) * DX + DIAM + 2 * sb
            x_off = sb
        xy = [grid_to_xy(c, r, x_offset=x_off) for c, r in pts]
        # Verify uniqueness & min clearance
        assert len(pts) == len(set(pts)), f"Duplicate dot in {name} '{ch}'"
        min_clr = None
        if len(xy) >= 2:
            mc = 9999.0
            for i in range(len(xy)):
                for j in range(i + 1, len(xy)):
                    dist = math.hypot(xy[i][0] - xy[j][0], xy[i][1] - xy[j][1])
                    clr = dist - DIAM
                    if clr < mc:
                        mc = clr
            min_clr = round(mc, 1)
            min_global_clearance = min(min_global_clearance, mc)
            assert mc >= 15.9, f"Collision in {name} '{ch}': clearance={mc}"
        mech, note = RIFT_AUDIT_NOTES.get(ch, ('punct', '严格对齐 55 硬件网格的统一圆点标点符号。'))
        report.append({
            'char': ch,
            'code': f'U+{ord(ch):04X}',
            'cols': cols,
            'dots': len(pts),
            'adv': adv,
            'clearance': min_clr,
            'grid': [[c, r] for c, r in pts],
            'mechanism': mech,
            'note': note,
        })
    print(f"[AUDIT PASS] {name}: {len(report)} glyphs, min clearance = {min_global_clearance:.1f} u (100% grid-locked)")
    return report

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(base_dir, 'fonts')
    os.makedirs(out_dir, exist_ok=True)

    core_shapes = dict(CORE_SHAPES)
    rift_shapes = dict(CORE_SHAPES)
    rift_shapes.update(RIFT_OVERRIDES)
    phantom_shapes = dict(CORE_SHAPES)
    phantom_shapes.update(PHANTOM_OVERRIDES)

    fonts_spec = [
        ('rift', 'TMRRW 55 Rift', 'Regular', 'TMRRW55-Rift',
         'Flagship minimalist 5x5 dot-matrix typeface with architectural Row-3 broken strokes.', rift_shapes),
        ('phantom', 'TMRRW 55 Phantom', 'Regular', 'TMRRW55-Phantom',
         'Avant-garde ultra-minimal 5x5 dot-matrix typeface with radical Gestalt broken strokes.', phantom_shapes),
        ('core', 'TMRRW 55 Core', 'Regular', 'TMRRW55-Core',
         'Unbroken 5x5 large-dot matrix structural control baseline.', core_shapes),
    ]

    bundle = {}
    for key, fam, sub, ps, desc, shapes in fonts_spec:
        audit = audit_font(fam, shapes)
        ttf_bytes = compile_ttf(fam, sub, ps, desc, shapes)
        ttf_path = os.path.join(out_dir, f'{ps}.ttf')
        with open(ttf_path, 'wb') as f:
            f.write(ttf_bytes)
        print(f"  -> Wrote {ttf_path} ({len(ttf_bytes):,} bytes)")
        bundle[key] = {
            'name': fam,
            'ps': ps,
            'b64': base64.b64encode(ttf_bytes).decode('ascii'),
            'audit': audit,
        }

    bundle_path = os.path.join(base_dir, 'fonts', 'tmrrw55_audit.json')
    with open(bundle_path, 'w', encoding='utf-8') as f:
        json.dump({k: {'name': v['name'], 'ps': v['ps'], 'audit': v['audit']} for k, v in bundle.items()}, f, ensure_ascii=False, indent=2)
    print(f"Audit data saved to {bundle_path}")

    # Visual ASCII proof of Rift A-Z
    print("\n=== VISUAL PROOF: TMRRW 55 RIFT (A-Z) ===")
    for word in ['TMRRW', 'NOTHING', 'AXIIIOM', 'FUTURE', 'APEX', 'BLANKA', 'ABSTER', 'AZONIX']:
        rows_out = ['' for _ in range(5)]
        for ch in word:
            cols, pts = rift_shapes[ch]
            pset = set(pts)
            for r_idx, r in enumerate([4, 3, 2, 1, 0]):
                rows_out[r_idx] += ''.join('●' if (c, r) in pset else '·' for c in range(cols)) + '  '
        print(f"\nWord: {word}")
        for line in rows_out:
            print('  ' + line)

if __name__ == '__main__':
    main()

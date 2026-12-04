# TMRRW 55

**A minimalist 5×5 anisotropic dot-matrix display typeface system with architectural broken strokes.**  
一套融合极简 5×5 非等距硬件大点阵与建筑级断笔美学的开源展示字体系统。

---

## Family Cuts / 字库版本

| Cut | File | Character |
| :--- | :--- | :--- |
| **TMRRW 55 · Rift** *(Flagship)* | [`fonts/TMRRW55-Rift.ttf`](fonts/TMRRW55-Rift.ttf) | 旗舰平衡断笔版 — 统一 Row-3 水平光缝 + 悬臂 `H / K / M / W` + 开放气口 `D / Q`，兼顾 200ms 可读性与先锋工业气质 |
| **TMRRW 55 · Phantom** | [`fonts/TMRRW55-Phantom.ttf`](fonts/TMRRW55-Phantom.ttf) | 先锋极简闭合版 — 面向海报标题与品牌标志，在 Rift 基础上进一步对 `B / G / H / J / L / N / S / X / Y / 2 / 7 / e` 施加结构减法 |
| **TMRRW 55 · Core** | [`fonts/TMRRW55-Core.ttf`](fonts/TMRRW55-Core.ttf) | 本源无断笔基准版 — 同一 5×5 非等距晶格下的纯净完整点阵原型 |

---

## Visual Specimen / 视觉全表（239 Glyphs · 100% Ndot-55 / Ndot-57 Full Parity）

> Full **220 / 220 (100.0%)** Unicode coverage of Nothing `Ndot-55` & `Ndot-57` (Basic Latin, Latin-1 Supplement, Latin Extended-A `Ć Č ı Ł Š Ž`, Spacing Modifiers, Zero-Width Combining Marks `U+0300–U+0328`, European Quotes, `U+F8FF` Brand Mark) **+ 19 bonus hardware/UI/math glyphs** (`← → ↑ ↓ ↔ ↖ ↗ ↘ ↙ ✓ € £ ¥ ¢ ° ± × ÷ ≠ ≈ © ® ™ §`).

### Uppercase — Rift (`A–Z`)
![TMRRW 55 Rift Uppercase](assets/rift_upper.png)

### Uppercase — Phantom (`A–Z`)
![TMRRW 55 Phantom Uppercase](assets/phantom_upper.png)

### Lowercase (`a–z`)
![TMRRW 55 Lowercase](assets/rift_lower.png)

### Tabular Figures (`0–9`)
![TMRRW 55 Digits](assets/rift_digits.png)

### Symbols & Punctuation (`40 Glyphs`)
![TMRRW 55 Symbols](assets/rift_symbols.png)

### Extended Latin-1 Supplement (`54 Accented Glyphs: À–ÿ`)
![TMRRW 55 Extended Latin](assets/ext_latin.png)

### European Specials, Currencies, Math & UI Arrows (`40 Glyphs`)
![TMRRW 55 Extended Symbols and Arrows](assets/ext_symbols.png)

### Central European Latin Ext-A, Diacritic Modifiers & Combining Marks (`40 Glyphs: Ć Č ı Ł Š Ž …`)
![TMRRW 55 Ndot Parity Set](assets/ext_ndot_parity.png)

---

## Core Architecture / 核心架构规范

- **Sacred Anisotropic 5×5 Grid**: `UPM = 1000` · Dot Diameter `Ø 100` (`R = 50`) · Horizontal Pitch `DX = 116` (`16 u` tight bead fusion) · Vertical Pitch `DY = 150` (`50 u` crisp scanline air) · Aspect Ratio `W:H = 0.806`.
- **Unified Vertical Metrics**: `CapHeight = 700` (5 rows) · `xHeight = 550` (4 rows) · `Baseline = 0` · `Descender = -150` (Row -1). All 103 glyphs share the exact same dot diameter and orthogonal lattice with **minimum edge clearance ≥ 16.0 u** and **48 optical kerning pairs**.
- **Architectural Broken-Stroke Grammar**:
  1. **Row-3 Horizon Datum (`y = 500`)**: `E / F / T / P / B / R / f` share one continuous horizontal light channel.
  2. **Crossbar Omission**: Crossbarless chevron `A` mirroring `V` at 180°.
  3. **Joint Aperture**: Open-spine `D`, cut-gate diagonal tail `Q`, sculpted `r`.
  4. **Column Detachment**: Clean empty vertical channel separating vertical monoliths from cantilevered bars and chevrons (`H / K / M / W / k`).

See [`DESIGN_LANGUAGE.md`](DESIGN_LANGUAGE.md) for the full design research and broken-stroke methodology, or open [`index.html`](index.html) / [`TMRRW_55_SPECIMEN.html`](TMRRW_55_SPECIMEN.html) in any browser for the interactive type tester & blueprint microscope.

---

## Build from Source / 从源码编译

Zero external dependencies — requires only Python 3 standard library:

```bash
python3 build_tmrrw55.py
```

Compiled TrueType binaries are emitted directly to `fonts/`.

---

## License / 开源协议

Released under the **[SIL Open Font License 1.1](LICENSE)** — free for personal, editorial, hardware, and commercial use.

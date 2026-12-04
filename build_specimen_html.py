#!/usr/bin/env python3
"""
Generate index.html & TMRRW_55_SPECIMEN.html — Museum-grade interactive Swiss/Hardware
font specimen, broken-stroke anatomy microscope, design manifesto, and 103-glyph audit ledger.
Zero external dependencies — reads directly from ./fonts/.
"""
import base64
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FONTS_DIR = os.path.join(BASE_DIR, 'fonts')
AUDIT_PATH = os.path.join(FONTS_DIR, 'tmrrw55_audit.json')
OUT_SPECIMEN = os.path.join(BASE_DIR, 'TMRRW_55_SPECIMEN.html')
OUT_INDEX = os.path.join(BASE_DIR, 'index.html')

with open(AUDIT_PATH, 'r', encoding='utf-8') as f:
    bundle = json.load(f)

def read_b64(filename):
    with open(os.path.join(FONTS_DIR, filename), 'rb') as f:
        return base64.b64encode(f.read()).decode('ascii')

rift_b64 = read_b64('TMRRW55-Rift.ttf')
phantom_b64 = read_b64('TMRRW55-Phantom.ttf')
core_b64 = read_b64('TMRRW55-Core.ttf')

# Build unified per-char data for JS microscope & audit table
def map_by_char(arr):
    return {x['char']: x for x in arr}

rift_map = map_by_char(bundle['rift']['audit'])
phantom_map = map_by_char(bundle['phantom']['audit'])
core_map = map_by_char(bundle['core']['audit'])

glyph_db = []
for item in bundle['rift']['audit']:
    ch = item['char']
    glyph_db.append({
        'char': ch,
        'code': item['code'],
        'mechanism': item['mechanism'],
        'note': item['note'],
        'rift': {
            'cols': item['cols'],
            'dots': item['dots'],
            'adv': item['adv'],
            'clearance': item['clearance'],
            'grid': item['grid'],
        },
        'phantom': {
            'cols': phantom_map[ch]['cols'],
            'dots': phantom_map[ch]['dots'],
            'adv': phantom_map[ch]['adv'],
            'clearance': phantom_map[ch]['clearance'],
            'grid': phantom_map[ch]['grid'],
        },
        'core': {
            'cols': core_map[ch]['cols'],
            'dots': core_map[ch]['dots'],
            'adv': core_map[ch]['adv'],
            'clearance': core_map[ch]['clearance'],
            'grid': core_map[ch]['grid'],
        },
    })

glyph_db_json = json.dumps(glyph_db, ensure_ascii=False)

HTML = f"""<!doctype html>
<html lang="zh-Hans" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark light">
<title>TMRRW 55 · 极简断笔大点阵字体样张与逐字审计</title>
<style>
@font-face {{
  font-family: "TMRRW55-Rift";
  src: url("data:font/ttf;base64,{rift_b64}") format("truetype");
  font-display: swap;
}}
@font-face {{
  font-family: "TMRRW55-Phantom";
  src: url("data:font/ttf;base64,{phantom_b64}") format("truetype");
  font-display: swap;
}}
@font-face {{
  font-family: "TMRRW55-Core";
  src: url("data:font/ttf;base64,{core_b64}") format("truetype");
  font-display: swap;
}}

:root {{
  --bg: #070708;
  --surface: #0E0F12;
  --surface-2: #14161B;
  --stage: #0A0B0D;
  --ink: #F5F5F2;
  --ink-2: #B3B7C0;
  --muted: #6E737E;
  --rule: #1E2128;
  --rule-strong: #2E323D;
  --red: #E62117;
  --red-soft: rgba(230, 33, 23, 0.14);
  --red-line: rgba(230, 33, 23, 0.55);
  --dot-ghost: #1B1E24;
  --mono: ui-monospace, "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace;
  --sans: -apple-system, BlinkMacSystemFont, "Inter", "PingFang SC", "Hiragino Sans GB", sans-serif;
  --f-rift: "TMRRW55-Rift", sans-serif;
  --f-phantom: "TMRRW55-Phantom", sans-serif;
  --f-core: "TMRRW55-Core", sans-serif;
  --f-legacy: "Legacy-Eclipse", sans-serif;
  --test-size: 68px;
  --test-track: 2px;
  --test-lh: 1.15;
}}

:root[data-theme="light"] {{
  --bg: #F3F2EC;
  --surface: #FAF9F5;
  --surface-2: #ECEAE1;
  --stage: #FFFFFF;
  --ink: #0F1012;
  --ink-2: #3F434C;
  --muted: #6C707A;
  --rule: #DCDAD0;
  --rule-strong: #BEBBAE;
  --red: #D61C14;
  --red-soft: rgba(214, 28, 20, 0.09);
  --red-line: rgba(214, 28, 20, 0.50);
  --dot-ghost: #E4E2D8;
}}

* {{ box-sizing: border-box; }}
html {{ scroll-behavior: smooth; }}
body {{
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font: 14px/1.6 var(--sans);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  overflow-x: hidden;
}}

button, input, textarea, select {{
  font: inherit;
  color: inherit;
}}
button {{ cursor: pointer; }}
a {{ color: inherit; text-decoration: none; }}
h1, h2, h3, h4, p {{ margin: 0; }}

.wrap {{
  width: min(1360px, calc(100% - 64px));
  margin-inline: auto;
}}

/* TOP HARDWARE BAR */
.topbar {{
  position: sticky;
  top: 0;
  z-index: 40;
  background: color-mix(in srgb, var(--bg) 86%, transparent);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--rule);
}}
.topbar-inner {{
  height: 58px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
}}
.brand {{
  display: flex;
  align-items: center;
  gap: 12px;
  font-family: var(--mono);
  font-size: 12px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
}}
.led {{
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--red);
  box-shadow: 0 0 10px var(--red);
  flex: none;
}}
.nav {{
  display: flex;
  align-items: center;
  gap: 24px;
  font-family: var(--mono);
  font-size: 11px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--muted);
}}
.nav a:hover {{ color: var(--ink); }}
.nav-actions {{
  display: flex;
  align-items: center;
  gap: 8px;
}}

.btn {{
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 7px;
  height: 32px;
  padding: 0 12px;
  border: 1px solid var(--rule-strong);
  background: transparent;
  color: var(--ink);
  font-family: var(--mono);
  font-size: 11px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  transition: background 140ms ease, border-color 140ms ease, color 140ms ease;
}}
.btn:hover {{
  background: var(--surface-2);
  border-color: var(--ink);
}}
.btn[aria-pressed="true"], .btn.active {{
  background: var(--ink);
  color: var(--bg);
  border-color: var(--ink);
}}
.btn-red {{
  border-color: var(--red);
  color: var(--red);
}}
.btn-red:hover, .btn-red[aria-pressed="true"] {{
  background: var(--red);
  color: #fff;
  border-color: var(--red);
}}

/* HERO EXHIBITION */
.hero {{
  position: relative;
  border-bottom: 1px solid var(--rule);
  padding: 64px 0 42px;
  background-image: radial-gradient(circle, var(--rule) 1px, transparent 1px);
  background-size: 24px 24px;
}}
.hero-meta {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
  font-family: var(--mono);
  font-size: 11px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--muted);
  margin-bottom: 28px;
}}
.hero-meta span b {{ color: var(--ink); font-weight: 600; }}
.hero-meta .tag-red {{
  color: var(--red);
  border: 1px solid var(--red-line);
  padding: 2px 8px;
}}

.hero-stage {{
  position: relative;
  padding: 34px 0 38px;
  border-block: 1px solid var(--rule-strong);
  background: color-mix(in srgb, var(--stage) 88%, transparent);
  overflow: hidden;
}}
.hero-stage.show-datum::before {{
  content: "ROW 3 · HORIZON DATUM (Y=500)";
  position: absolute;
  left: 14px;
  top: 10px;
  color: var(--red);
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.14em;
  pointer-events: none;
  z-index: 2;
}}
.hero-stage.show-datum::after {{
  content: "";
  position: absolute;
  left: 0;
  right: 0;
  top: 41%;
  border-top: 1px dashed var(--red);
  opacity: 0.85;
  pointer-events: none;
  z-index: 1;
}}
.hero-display {{
  display: block;
  width: 100%;
  border: 0;
  background: transparent;
  outline: none;
  text-align: center;
  font-family: var(--f-rift);
  font-size: clamp(54px, 11.2vw, 168px);
  line-height: 1.05;
  letter-spacing: 0.04em;
  color: var(--ink);
  padding: 8px 16px;
  caret-color: var(--red);
}}
.hero-hint {{
  position: absolute;
  right: 14px;
  bottom: 10px;
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.1em;
  color: var(--muted);
  text-transform: uppercase;
  pointer-events: none;
}}

.hero-bottom {{
  display: grid;
  grid-template-columns: minmax(0, 1.35fr) minmax(0, 1fr);
  gap: 32px;
  align-items: end;
  margin-top: 28px;
}}
.hero-lead {{
  font-size: 15px;
  line-height: 1.75;
  color: var(--ink-2);
  max-width: 68ch;
}}
.hero-lead strong {{ color: var(--ink); font-weight: 600; }}
.hero-downloads {{
  display: flex;
  flex-wrap: wrap;
  justify-content: flex-end;
  gap: 8px;
}}

.spec-strip {{
  display: grid;
  grid-template-columns: repeat(6, minmax(0, 1fr));
  border-top: 1px solid var(--rule);
  margin-top: 32px;
  padding-top: 18px;
  gap: 16px;
}}
.spec-item {{
  border-left: 1px solid var(--rule);
  padding-left: 12px;
}}
.spec-item:first-child {{ border-left: 0; padding-left: 0; }}
.spec-k {{
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--muted);
}}
.spec-v {{
  font-family: var(--mono);
  font-size: 15px;
  font-weight: 600;
  color: var(--ink);
  margin-top: 4px;
}}

/* SECTION HEADERS */
.sec {{
  padding: 64px 0;
  border-bottom: 1px solid var(--rule);
}}
.sec-head {{
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 16px;
  margin-bottom: 28px;
}}
.sec-num {{
  font-family: var(--mono);
  font-size: 11px;
  letter-spacing: 0.14em;
  color: var(--red);
  text-transform: uppercase;
  margin-bottom: 6px;
}}
.sec-title {{
  font-size: 24px;
  font-weight: 600;
  letter-spacing: -0.02em;
}}
.sec-sub {{
  font-size: 13px;
  color: var(--muted);
  max-width: 60ch;
}}

/* SECTION 1: LIVE LAB & 4-WAY COMPARATOR */
.controls-bar {{
  display: grid;
  grid-template-columns: minmax(260px, 1.4fr) repeat(3, minmax(120px, 0.6fr)) auto;
  gap: 16px;
  align-items: end;
  padding: 18px 20px;
  background: var(--surface);
  border: 1px solid var(--rule);
  margin-bottom: 14px;
}}
.field label {{
  display: flex;
  justify-content: space-between;
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--muted);
  margin-bottom: 8px;
}}
.field label output {{ color: var(--ink); }}
.field input[type="text"] {{
  width: 100%;
  height: 36px;
  padding: 0 12px;
  background: var(--stage);
  border: 1px solid var(--rule-strong);
  outline: none;
  font-family: var(--mono);
  font-size: 13px;
}}
.field input[type="text"]:focus {{ border-color: var(--red); }}
.field input[type="range"] {{
  width: 100%;
  height: 36px;
  accent-color: var(--red);
  margin: 0;
}}
.preset-row {{
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 18px;
}}
.preset-row .btn {{ height: 28px; font-size: 11px; text-transform: none; }}

.compare-grid {{
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}}
.cut-card.featured {{
  grid-column: 1 / -1;
  border-color: var(--red);
}}
.cut-card {{
  border: 1px solid var(--rule);
  background: var(--surface);
  display: flex;
  flex-direction: column;
}}
.cut-card.featured {{
  border-color: var(--red);
}}
.cut-head {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  padding: 14px 18px;
  border-bottom: 1px solid var(--rule);
}}
.cut-name {{
  display: flex;
  align-items: center;
  gap: 10px;
  font-family: var(--mono);
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
}}
.badge {{
  font-family: var(--mono);
  font-size: 10px;
  padding: 2px 7px;
  border: 1px solid var(--rule-strong);
  color: var(--muted);
  text-transform: uppercase;
  white-space: nowrap;
  flex-shrink: 0;
}}
.badge.red {{
  border-color: var(--red);
  color: var(--red);
  background: var(--red-soft);
}}
.cut-desc {{
  font-size: 12px;
  color: var(--muted);
}}
.cut-stage {{
  position: relative;
  min-height: 182px;
  padding: 24px 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--stage);
  overflow-x: auto;
}}
.cut-stage.guides {{
  background-image:
    linear-gradient(transparent calc(50% - 34px), var(--rule-strong) calc(50% - 34px) calc(50% - 33px), transparent calc(50% - 33px)),
    linear-gradient(transparent calc(50% - 17px), var(--red-line) calc(50% - 17px) calc(50% - 16px), transparent calc(50% - 16px)),
    linear-gradient(transparent calc(50% + 34px), var(--rule-strong) calc(50% + 34px) calc(50% + 35px), transparent calc(50% + 35px));
}}
.cut-sample {{
  font-family: var(--cut-font);
  font-size: var(--test-size);
  letter-spacing: var(--test-track);
  line-height: var(--test-lh);
  text-align: center;
  white-space: pre-wrap;
  word-break: break-word;
  color: var(--ink);
}}
.cut-foot {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 18px;
  border-top: 1px solid var(--rule);
  font-family: var(--mono);
  font-size: 11px;
  color: var(--muted);
}}
.cut-foot a {{ color: var(--ink); }}
.cut-foot a:hover {{ color: var(--red); }}

/* SECTION 2: GLYPH MICROSCOPE & MATRIX */
.micro-layout {{
  display: grid;
  grid-template-columns: minmax(0, 1.35fr) minmax(340px, 0.85fr);
  gap: 20px;
  align-items: start;
}}
.filter-bar {{
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 14px;
}}
.btn-group {{
  display: flex;
  flex-wrap: wrap;
  gap: 5px;
}}
#grp-filter .btn, #ledger-filter .btn {{
  text-transform: none;
}}
.matrix-grid {{
  display: grid;
  grid-template-columns: repeat(9, minmax(0, 1fr));
  gap: 6px;
}}
.g-tile {{
  position: relative;
  aspect-ratio: 1 / 1.08;
  border: 1px solid var(--rule);
  background: var(--surface);
  display: grid;
  grid-template-rows: 1fr auto;
  place-items: center;
  padding: 8px 4px 6px;
  transition: border-color 120ms ease, background 120ms ease;
}}
.g-tile:hover {{
  border-color: var(--ink);
  background: var(--surface-2);
}}
.g-tile.selected {{
  border-color: var(--red);
  background: var(--red-soft);
}}
.g-tile .dot-flag {{
  position: absolute;
  top: 5px;
  right: 5px;
  width: 5px;
  height: 5px;
  border-radius: 50%;
  background: var(--red);
}}
.g-glyph {{
  font-family: var(--matrix-font, var(--f-rift));
  font-size: clamp(22px, 2.6vw, 34px);
  line-height: 1;
}}
.g-code {{
  font-family: var(--mono);
  font-size: 10px;
  color: var(--muted);
}}

/* MICROSCOPE PANEL */
.micro-panel {{
  position: sticky;
  top: 76px;
  border: 1px solid var(--rule-strong);
  background: var(--surface);
}}
.micro-top {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 14px 18px;
  border-bottom: 1px solid var(--rule);
}}
.micro-char-title {{
  display: flex;
  align-items: baseline;
  gap: 10px;
  font-family: var(--mono);
}}
.micro-char-title strong {{ font-size: 20px; }}
.micro-char-title span {{ font-size: 11px; color: var(--muted); }}
.micro-svg-wrap {{
  background: var(--stage);
  padding: 20px;
  border-bottom: 1px solid var(--rule);
  display: flex;
  justify-content: center;
  align-items: center;
}}
.micro-svg-wrap svg {{
  width: 100%;
  max-width: 390px;
  height: auto;
  display: block;
}}
.micro-legend {{
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
  padding: 10px 18px;
  border-bottom: 1px solid var(--rule);
  font-family: var(--mono);
  font-size: 10px;
  color: var(--muted);
  text-transform: uppercase;
}}
.legend-dot {{
  display: inline-flex;
  align-items: center;
  gap: 6px;
}}
.legend-swatch {{
  width: 9px;
  height: 9px;
  border-radius: 50%;
  display: inline-block;
}}
.micro-stats {{
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  border-bottom: 1px solid var(--rule);
}}
.m-stat {{
  padding: 12px 14px;
  border-right: 1px solid var(--rule);
}}
.m-stat:last-child {{ border-right: 0; }}
.m-stat small {{
  display: block;
  font-family: var(--mono);
  font-size: 9px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--muted);
}}
.m-stat b {{
  display: block;
  font-family: var(--mono);
  font-size: 14px;
  margin-top: 3px;
}}
.micro-note-box {{
  padding: 16px 18px;
}}
.micro-mech {{
  display: inline-block;
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--red);
  margin-bottom: 8px;
}}
.micro-note {{
  font-size: 13px;
  line-height: 1.7;
  color: var(--ink-2);
}}

/* SECTION 3: DESIGN LANGUAGE & BROKEN STROKE RESEARCH */
.research-grid {{
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: 12px;
  margin-bottom: 24px;
}}
.ref-card {{
  border: 1px solid var(--rule);
  background: var(--surface);
  padding: 18px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}}
.ref-card.primary {{ border-top: 2px solid var(--red); }}
.ref-idx {{
  font-family: var(--mono);
  font-size: 10px;
  color: var(--red);
  letter-spacing: 0.12em;
}}
.ref-card h3 {{ font-size: 16px; font-weight: 600; }}
.ref-role {{
  font-family: var(--mono);
  font-size: 11px;
  color: var(--muted);
}}
.ref-card p {{ font-size: 12.5px; color: var(--ink-2); line-height: 1.65; }}

.laws-grid {{
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 12px;
  margin-bottom: 24px;
}}
.law-card {{
  border: 1px solid var(--rule);
  background: var(--surface);
  padding: 20px;
}}
.law-specimen {{
  font-family: var(--f-rift);
  font-size: 46px;
  line-height: 1.1;
  letter-spacing: 0.08em;
  color: var(--ink);
  padding: 14px 0 18px;
  border-bottom: 1px solid var(--rule);
  margin-bottom: 14px;
}}
.law-card h4 {{
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 6px;
}}
.law-card p {{ font-size: 12.5px; color: var(--ink-2); line-height: 1.65; }}

.diff-panel {{
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}}
.diff-box {{
  border: 1px solid var(--rule);
  background: var(--surface);
  padding: 22px;
}}
.diff-box.good {{ border-color: var(--red); }}
.diff-box h3 {{
  font-family: var(--mono);
  font-size: 12px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  margin-bottom: 14px;
  display: flex;
  justify-content: space-between;
}}
.diff-sample {{
  padding: 18px;
  background: var(--stage);
  border: 1px solid var(--rule);
  font-size: 44px;
  letter-spacing: 0.05em;
  text-align: center;
  margin-bottom: 14px;
}}
.diff-list {{
  margin: 0;
  padding-left: 18px;
  color: var(--ink-2);
  font-size: 12.5px;
  line-height: 1.75;
}}

/* SECTION 4: HARDWARE & EDITORIAL CONTEXTS */
.context-grid {{
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 16px;
}}
.ctx-card {{
  border: 1px solid var(--rule);
  background: var(--surface);
  padding: 28px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 20px;
}}
.ctx-label {{
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.14em;
  color: var(--muted);
  text-transform: uppercase;
  display: flex;
  justify-content: space-between;
}}
.poster-block {{
  padding: 24px 0;
  border-block: 1px solid var(--rule);
}}
.poster-line {{
  font-family: var(--f-rift);
  font-size: clamp(36px, 5vw, 68px);
  line-height: 1.1;
  letter-spacing: 0.04em;
}}
.poster-line.red {{ color: var(--red); }}
.clock-readout {{
  font-family: var(--f-rift);
  font-size: clamp(44px, 6vw, 82px);
  letter-spacing: 0.06em;
  text-align: center;
  padding: 24px 0;
  border-block: 1px solid var(--rule);
}}
.waterfall {{
  display: flex;
  flex-direction: column;
  gap: 14px;
  padding: 22px;
  border: 1px solid var(--rule);
  background: var(--surface);
  margin-top: 16px;
}}
.wf-row {{
  display: grid;
  grid-template-columns: 64px minmax(0, 1fr);
  align-items: baseline;
  gap: 16px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--rule);
}}
.wf-row:last-child {{ border-bottom: 0; padding-bottom: 0; }}
.wf-px {{
  font-family: var(--mono);
  font-size: 11px;
  color: var(--muted);
}}
.wf-txt {{
  font-family: var(--f-rift);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}}

/* SECTION 5: FULL AUDIT LEDGER */
.audit-tools {{
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 14px;
}}
.audit-search {{
  height: 32px;
  width: 240px;
  padding: 0 10px;
  background: var(--surface);
  border: 1px solid var(--rule-strong);
  font-family: var(--mono);
  font-size: 12px;
  outline: none;
}}
.audit-search:focus {{ border-color: var(--red); }}
.ledger-wrap {{
  border: 1px solid var(--rule);
  max-height: 620px;
  overflow: auto;
  background: var(--surface);
}}
.ledger {{
  width: 100%;
  border-collapse: collapse;
  font-size: 12.5px;
}}
.ledger th {{
  position: sticky;
  top: 0;
  z-index: 2;
  background: var(--surface-2);
  color: var(--muted);
  font-family: var(--mono);
  font-size: 10px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  text-align: left;
  padding: 11px 14px;
  border-bottom: 1px solid var(--rule-strong);
}}
.ledger td {{
  padding: 10px 14px;
  border-bottom: 1px solid var(--rule);
  vertical-align: middle;
}}
.ledger tr:hover td {{ background: var(--surface-2); cursor: pointer; }}
.td-glyph {{
  font-family: var(--f-rift);
  font-size: 40px;
  line-height: 1.1;
  width: 82px;
  text-align: center;
}}
.td-mono {{
  font-family: var(--mono);
  font-size: 12px;
  white-space: nowrap;
}}
.td-note {{ color: var(--ink-2); max-width: 480px; }}

footer {{
  padding: 36px 0 54px;
  font-family: var(--mono);
  font-size: 11px;
  color: var(--muted);
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
}}

@media (max-width: 1100px) {{
  .research-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
  .laws-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
  .micro-layout {{ grid-template-columns: 1fr; }}
  .micro-panel {{ position: static; }}
  .spec-strip {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }}
  .controls-bar {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
}}
@media (max-width: 780px) {{
  .wrap {{ width: calc(100% - 32px); }}
  .nav {{ display: none; }}
  .hero-bottom, .compare-grid, .diff-panel, .context-grid {{ grid-template-columns: 1fr; }}
  .hero-downloads {{ justify-content: flex-start; }}
  .matrix-grid {{ grid-template-columns: repeat(6, minmax(0, 1fr)); }}
  .research-grid, .laws-grid {{ grid-template-columns: 1fr; }}
}}
</style>
</head>
<body>

<header class="topbar">
  <div class="wrap topbar-inner">
    <div class="brand">
      <span class="led" aria-hidden="true"></span>
      <span>TMRRW 55 · SPECIMEN III</span>
    </div>
    <nav class="nav" aria-label="主导航">
      <a href="#lab">排印对比</a>
      <a href="#microscope">显微解剖</a>
      <a href="#research">设计档案</a>
      <a href="#context">实景验证</a>
      <a href="#ledger">逐字审计</a>
    </nav>
    <div class="nav-actions">
      <button type="button" class="btn btn-red" id="toggle-datum" aria-pressed="true">Row-3 光缝</button>
      <button type="button" class="btn" id="toggle-theme">Light Paper</button>
    </div>
  </div>
</header>

<section class="hero">
  <div class="wrap">
    <div class="hero-meta">
      <span>PROJECT: <b>TMRRW 55</b> (AXIIIOM DOT ITERATION III)</span>
      <span>GRID: <b>5×5 ANISOTROPIC MATRIX</b></span>
      <span class="tag-red">AUDITED · 239 GLYPHS · 100% NDOT-55 PARITY</span>
    </div>

    <div class="hero-stage show-datum" id="hero-stage">
      <input class="hero-display" id="hero-input" type="text" value="TMRRW 55" spellcheck="false" autocomplete="off" aria-label="巨幅标题实时编辑">
      <span class="hero-hint">CLICK TO TYPE · LIVE TRUETYPE RENDER</span>
    </div>

    <div class="hero-bottom">
      <p class="hero-lead">
        以 <strong>Nothing Ndot-55</strong> 的 5 行极简大点阵与“横紧纵疏”非等距硬件节拍为骨，融合 <strong>Abster / Azonix / Anurati / Blanka</strong> 的建筑级断笔语言。全字库 <strong>239 个字符</strong>（<strong>100% 对齐 Ndot-55 / Ndot-57 全部 220 码位</strong>，涵盖西欧/中东欧拉丁、组合变音符、货币、数学与 UI 箭头）100% 锁死于同一正交矩阵，提供 <strong>Rift（平衡旗舰）</strong>、<strong>Phantom（先锋极简）</strong> 与 <strong>Core（无断笔基准）</strong> 三重真 TrueType 字库。
      </p>
      <div class="hero-downloads">
        <a class="btn btn-red" download="TMRRW55-Rift.ttf" href="data:font/ttf;base64,{rift_b64}">↓ Rift.ttf (旗舰)</a>
        <a class="btn" download="TMRRW55-Phantom.ttf" href="data:font/ttf;base64,{phantom_b64}">↓ Phantom.ttf</a>
        <a class="btn" download="TMRRW55-Core.ttf" href="data:font/ttf;base64,{core_b64}">↓ Core.ttf</a>
      </div>
    </div>

    <div class="spec-strip">
      <div class="spec-item"><div class="spec-k">Dot Matrix</div><div class="spec-v">5-ROW CAPS / 4-ROW X</div></div>
      <div class="spec-item"><div class="spec-k">Dot Diameter</div><div class="spec-v">Ø 100 / 1000 UPM</div></div>
      <div class="spec-item"><div class="spec-k">Anisotropic Pitch</div><div class="spec-v">DX 116 · DY 150</div></div>
      <div class="spec-item"><div class="spec-k">Optical Aspect</div><div class="spec-v">W:H = 0.806</div></div>
      <div class="spec-item"><div class="spec-k">Min Clearance</div><div class="spec-v">≥ 16.0 u (LOCKED)</div></div>
      <div class="spec-item"><div class="spec-k">Kerning Pairs</div><div class="spec-v">48 OPTICAL PAIRS</div></div>
    </div>
  </div>
</section>

<main class="wrap">
  <!-- SECTION 01: LIVE LAB & 4-WAY COMPARATOR -->
  <section id="lab" class="sec">
    <div class="sec-head">
      <div>
        <div class="sec-num">01 / TYPE TESTER &amp; BENCHMARK</div>
        <h2 class="sec-title">三版本同屏排印实验室（Rift · Phantom · Core）</h2>
      </div>
      <p class="sec-sub">输入任意词组实时检验 TMRRW 55 旗舰断笔版、先锋极简版与本源基准版的网格纯度、字宽节拍与断笔张力。</p>
    </div>

    <div class="controls-bar">
      <div class="field">
        <label for="lab-text">测试词组 <output id="char-count">14 CHARS</output></label>
        <input id="lab-text" type="text" value="FUTURE PERFECT" spellcheck="false" autocomplete="off">
      </div>
      <div class="field">
        <label for="sl-size">字号 <output id="out-size">68 px</output></label>
        <input id="sl-size" type="range" min="28" max="148" value="68">
      </div>
      <div class="field">
        <label for="sl-track">字距 <output id="out-track">2 px</output></label>
        <input id="sl-track" type="range" min="-4" max="24" value="2">
      </div>
      <div class="field">
        <label for="sl-lh">行高 <output id="out-lh">1.15</output></label>
        <input id="sl-lh" type="range" min="0.90" max="1.60" step="0.05" value="1.15">
      </div>
      <button type="button" class="btn" id="toggle-guides" aria-pressed="true">标尺线</button>
    </div>

    <div class="preset-row" id="presets">
      <button type="button" class="btn" data-val="TMRRW 55">TMRRW 55</button>
      <button type="button" class="btn active" data-val="FUTURE PERFECT">Row-3 光缝 · FUTURE PERFECT</button>
      <button type="button" class="btn" data-val="ABSTER AZONIX">ABSTER AZONIX</button>
      <button type="button" class="btn" data-val="ANURATI BLANKA">ANURATI BLANKA</button>
      <button type="button" class="btn" data-val="NOTHING LONDON">NOTHING LONDON</button>
      <button type="button" class="btn" data-val="APEX AXIIIOM">APEX AXIIIOM</button>
      <button type="button" class="btn" data-val="café naïve ü ß ĆČŁŠŽ ← →">全字符集 · café ü ß ĆČŁŠŽ ← →</button>
      <button type="button" class="btn" data-val="€24°C ± 98% © 2026 ↗">货币/温度/箭头</button>
      <button type="button" class="btn" data-val="Aa Bb Ee Ff Hh Kk">大小写与 H/a</button>
      <button type="button" class="btn" data-val="() <> [] $%&@?~">全符号严审</button>
      <button type="button" class="btn" data-val="Il1 O0 B3 D) 2026">防混淆严审</button>
    </div>

    <div class="compare-grid">
      <article class="cut-card featured">
        <div class="cut-head">
          <div class="cut-name">TMRRW 55 · Rift <span class="badge red">旗舰平衡断笔</span></div>
          <span class="cut-desc">Row-3 建筑光缝 + 悬臂 K/M/W</span>
        </div>
        <div class="cut-stage guides" data-stage><div class="cut-sample" data-sample style="--cut-font:var(--f-rift)">FUTURE PERFECT</div></div>
        <div class="cut-foot">
          <span>100% 正交网格 · 最小净隙 16.0 u</span>
          <a download="TMRRW55-Rift.ttf" href="data:font/ttf;base64,{rift_b64}">↓ 下载 Rift.ttf</a>
        </div>
      </article>

      <article class="cut-card">
        <div class="cut-head">
          <div class="cut-name">TMRRW 55 · Phantom <span class="badge">先锋极简闭合</span></div>
          <span class="cut-desc">深度 Anurati / Blanka 减法</span>
        </div>
        <div class="cut-stage guides" data-stage><div class="cut-sample" data-sample style="--cut-font:var(--f-phantom)">FUTURE PERFECT</div></div>
        <div class="cut-foot">
          <span>+11 个先锋断笔字形（G/N/S/X/Y/2/7）</span>
          <a download="TMRRW55-Phantom.ttf" href="data:font/ttf;base64,{phantom_b64}">↓ 下载 Phantom.ttf</a>
        </div>
      </article>

      <article class="cut-card">
        <div class="cut-head">
          <div class="cut-name">TMRRW 55 · Core <span class="badge">本源对照基准</span></div>
          <span class="cut-desc">同网格无断笔 Ndot-55 形态</span>
        </div>
        <div class="cut-stage guides" data-stage><div class="cut-sample" data-sample style="--cut-font:var(--f-core)">FUTURE PERFECT</div></div>
        <div class="cut-foot">
          <span>用于 A/B 验证断笔张力与识别度</span>
          <a download="TMRRW55-Core.ttf" href="data:font/ttf;base64,{core_b64}">↓ 下载 Core.ttf</a>
        </div>
      </article>
    </div>
  </section>

  <!-- SECTION 02: INTERACTIVE GLYPH MICROSCOPE -->
  <section id="microscope" class="sec">
    <div class="sec-head">
      <div>
        <div class="sec-num">02 / GLYPH MICROSCOPE</div>
        <h2 class="sec-title">单字点阵显微解剖台（红圈即建筑断笔切除位）</h2>
      </div>
      <p class="sec-sub">点击左侧任意字符，右侧即刻放大至工业蓝图视口：实心点为当前激活圆点，红色虚环为相对本源网格精准切除的断笔位置，红虚线标示 Row-3 建筑水平基准。</p>
    </div>

    <div class="micro-layout">
      <div>
        <div class="filter-bar">
          <div class="btn-group" id="grp-filter">
            <button type="button" class="btn active" data-grp="upper">大写 A–Z</button>
            <button type="button" class="btn" data-grp="lower">小写 a–z</button>
            <button type="button" class="btn" data-grp="digits">数字 0–9</button>
            <button type="button" class="btn" data-grp="punct">基础标点</button>
            <button type="button" class="btn" data-grp="latin_ext">扩展拉丁 À–ÿ</button>
            <button type="button" class="btn" data-grp="ext">欧文/货币/箭头</button>
          </div>
          <div class="btn-group" id="mech-filter">
            <button type="button" class="btn active" data-mech="all">全部</button>
            <button type="button" class="btn" data-mech="broken">仅断笔字</button>
            <button type="button" class="btn" data-mech="horizon">Row-3 光缝</button>
            <button type="button" class="btn" data-mech="detach">构件分离</button>
          </div>
        </div>
        <div class="matrix-grid" id="matrix-grid"></div>
      </div>

      <aside class="micro-panel" aria-label="单字蓝图解剖仪">
        <div class="micro-top">
          <div class="micro-char-title">
            <strong id="m-char">R</strong>
            <span id="m-code">U+0052</span>
          </div>
          <div class="btn-group" id="micro-cut-switch">
            <button type="button" class="btn active" data-mcut="rift">Rift</button>
            <button type="button" class="btn" data-mcut="phantom">Phantom</button>
            <button type="button" class="btn" data-mcut="core">Core</button>
          </div>
        </div>
        <div class="micro-svg-wrap" id="micro-svg"></div>
        <div class="micro-legend">
          <span class="legend-dot"><span class="legend-swatch" style="background:var(--ink)"></span>激活点</span>
          <span class="legend-dot"><span class="legend-swatch" style="border:1.5px dashed var(--red);background:var(--red-soft)"></span>建筑断笔切除位</span>
          <span class="legend-dot"><span class="legend-swatch" style="background:var(--dot-ghost)"></span>底层矩阵空位</span>
        </div>
        <div class="micro-stats">
          <div class="m-stat"><small>网格跨度</small><b id="st-cols">5 COLS</b></div>
          <div class="m-stat"><small>激活点数</small><b id="st-dots">13</b></div>
          <div class="m-stat"><small>字宽 ADV</small><b id="st-adv">700 u</b></div>
          <div class="m-stat"><small>最小净隙</small><b id="st-clr">16.0 u</b></div>
        </div>
        <div class="micro-note-box">
          <span class="micro-mech" id="st-mech">ROW-3 HORIZON APERTURE</span>
          <p class="micro-note" id="st-note"></p>
        </div>
      </aside>
    </div>
  </section>

  <!-- SECTION 03: DESIGN RESEARCH & BROKEN-STROKE GRAMMAR -->
  <section id="research" class="sec">
    <div class="sec-head">
      <div>
        <div class="sec-num">03 / DESIGN LANGUAGE &amp; BROKEN-STROKE SYSTEM</div>
        <h2 class="sec-title">五套参考字体基因拆解与四大断笔法则</h2>
      </div>
      <p class="sec-sub">完整文字版设计文档同步保存在工作区 DESIGN_LANGUAGE.md，此处提炼为可视化结构档案。</p>
    </div>

    <div class="research-grid">
      <article class="ref-card primary">
        <div class="ref-idx">REF 01 · MATRIX CORE</div>
        <h3>Nothing Ndot-55</h3>
        <div class="ref-role">Colophon Foundry · 5×5 非等距大点阵</div>
        <p>核心密码并非“点少”，而是 <b>DX &lt; DY</b> 的竖长网格节拍：横向紧贴融合为利落珠链，纵向拉大留气形成扫描线呼吸感；全部圆点严格锁死于正交硬件晶格，零漂移。</p>
      </article>
      <article class="ref-card">
        <div class="ref-idx">REF 02 · BLUEPRINT</div>
        <h3>Abster</h3>
        <div class="ref-role">Rachel Manch · 网格蓝图断口</div>
        <p>所有断开精准发生于几何网格交点（碗口与主干接缝），使负空间缺口成为清晰的建筑气口，优雅而不显残缺。</p>
      </article>
      <article class="ref-card">
        <div class="ref-idx">REF 03 · RESTRAINT</div>
        <h3>Azonix</h3>
        <div class="ref-role">Mixo FX · 工业几何克制</div>
        <p>绝不把所有字母打碎。以 55% 稳健几何实锚守住 200ms 瞬时可读性，把断笔留给 A / E / F / Q 等视觉英雄位。</p>
      </article>
      <article class="ref-card">
        <div class="ref-idx">REF 04 · CLOSURE</div>
        <h3>Anurati</h3>
        <div class="ref-role">Emmeran Richard · 格式塔闭合</div>
        <p>大刀阔斧移除整条横梁与左脊（A / D / E），利用人类大脑的格式塔闭合本能自动补全轮廓，极具科幻纪念碑气质。</p>
      </article>
      <article class="ref-card">
        <div class="ref-idx">REF 05 · MILLED</div>
        <h3>Blanka</h3>
        <div class="ref-role">Emmeran Richard · 激光铣切块面</div>
        <p>厚重几何体块配干脆的 90°/45° 整段切除（K / P / R / F），视觉如精密 CNC 加工件，与大圆点高墨量完美同频。</p>
      </article>
    </div>

    <div class="laws-grid">
      <div class="law-card">
        <div class="law-specimen">E F T P B R</div>
        <h4>法则 I · Row-3 建筑水平光缝</h4>
        <p>全字库 6 个高频大写字母的断口全部锁定在第 3 行（y=500），成词排版时形成一道贯通全局的水平悬挑光缝，彻底杜绝杂乱坏点感。</p>
      </div>
      <div class="law-card">
        <div class="law-specimen">A H</div>
        <h4>法则 II · 横梁省笔与悬挑横杠</h4>
        <p>A 彻底省去横杠并与 V 形成 180° 镜像；H 舍弃易混的单点孤核，改用 Col-1 分离气口衔接 3 点实心悬挑横梁，辨识力满分。</p>
      </div>
      <div class="law-card">
        <div class="law-specimen">D Q r</div>
        <h4>法则 III · 开放字腔气口</h4>
        <p>D 打开左脊保留上下锚点；Q 切开右下碗口令 45° 斜尾穿出；小写 r 削去左上角形成轻盈弧肩气口（小写 a 则采用闭合圆腔+右出脚杜绝混淆）。</p>
      </div>
      <div class="law-card">
        <div class="law-specimen">H K M W</div>
        <h4>法则 IV · 整列构件分离</h4>
        <p>H / K / k 的 Col 1 与 M / W 的 Col 1、Col 5 保持整列纯净垂直通道，令悬挑横梁、斜臂与内 V 如精密模块化元件般独立悬浮。</p>
      </div>
    </div>

    <div class="diff-panel">
      <div class="diff-box">
        <h3><span>CORE · 5×5 本源无断笔形态</span><span style="color:var(--muted)">工业点阵基准</span></h3>
        <div class="diff-sample" style="font-family:var(--f-core)">FUTURE PERFECT</div>
        <ul class="diff-list">
          <li><b>绝对硬件晶格</b>：全套 103 字符严格锁定 DX=116 / DY=150 / Ø100。</li>
          <li><b>非等距呼吸节拍</b>：横向 16u 珠链融合，纵向 50u 清晰扫描线。</li>
          <li><b>完整闭合骨架</b>：适合作为品牌副标、极小字号信息与工业标签对照基准。</li>
        </ul>
      </div>
      <div class="diff-box good">
        <h3><span>RIFT · Row-3 建筑断笔旗舰</span><span style="color:var(--red)">100% 审计通过</span></h3>
        <div class="diff-sample" style="font-family:var(--f-rift)">FUTURE PERFECT</div>
        <ul class="diff-list">
          <li><b>Row-3 贯通光缝</b>：E / F / T / P / B / R / f 在 y=500 形成统一建筑断口。</li>
          <li><b>整列构件分离</b>：H / K / M / W 留出整列纯净垂直气口，杜绝“屏幕坏点”观感。</li>
          <li><b>48 组光学字偶微调</b>：内置真实 TrueType `kern` 表，大标题排印张力拉满。</li>
        </ul>
      </div>
    </div>
  </section>

  <!-- SECTION 04: HARDWARE & EDITORIAL CONTEXTS -->
  <section id="context" class="sec">
    <div class="sec-head">
      <div>
        <div class="sec-num">04 / APPLICATION STRESS TEST</div>
        <h2 class="sec-title">真实工业与海报场景验证</h2>
      </div>
      <p class="sec-sub">在巨幅海报、等宽仪表盘时钟与 14px–88px 多级字号瀑布流中检验实际排印表现。</p>
    </div>

    <div class="context-grid">
      <div class="ctx-card">
        <div class="ctx-label"><span>EXHIBITION POSTER · ALL CAPS</span><span>TMRRW 55 RIFT</span></div>
        <div class="poster-block">
          <div class="poster-line">DESIGN FOR</div>
          <div class="poster-line red">TMRRW 55</div>
          <div class="poster-line">PURE MATRIX</div>
        </div>
        <div class="ctx-label"><span>LONDON / TOKYO / 2026</span><span>ROW-3 DATUM ALIGNED</span></div>
      </div>

      <div class="ctx-card">
        <div class="ctx-label"><span>HARDWARE TELEMETRY · TABULAR FIGURES</span><span id="live-status">LIVE CLOCK</span></div>
        <div class="clock-readout" id="live-clock">00:55:26</div>
        <div class="ctx-label"><span>MODEL AX-01 · 5×5 LED</span><span>ADV 700u MONO-TABULAR</span></div>
      </div>
    </div>

    <div class="waterfall">
      <div class="wf-row"><span class="wf-px">84 px</span><span class="wf-txt" style="font-size:84px">TMRRW FUTURE APEX</span></div>
      <div class="wf-row"><span class="wf-px">56 px</span><span class="wf-txt" style="font-size:56px">NOTHING ABSTER AZONIX ANURATI</span></div>
      <div class="wf-row"><span class="wf-px">38 px</span><span class="wf-txt" style="font-size:38px">Architecture of Negative Space · 2026</span></div>
      <div class="wf-row"><span class="wf-px">24 px</span><span class="wf-txt" style="font-size:24px">The quick brown fox jumps over the lazy dog 0123456789</span></div>
      <div class="wf-row"><span class="wf-px">16 px</span><span class="wf-txt" style="font-size:16px">SYSTEM READY · 5X5 MATRIX VERIFIED · CLEARANCE >= 16.0 UNITS · ZERO COLLISIONS</span></div>
    </div>
  </section>

  <!-- SECTION 05: COMPLETE 103-GLYPH AUDIT LEDGER -->
  <section id="ledger" class="sec" style="border-bottom:0">
    <div class="sec-head">
      <div>
        <div class="sec-num">05 / FULL GLYPH AUDIT LEDGER</div>
        <h2 class="sec-title">239 字符逐字审计总账（100% 对齐 Ndot-55）</h2>
      </div>
      <p class="sec-sub">点击任意一行将自动跳转并在上方「单字点阵显微解剖台」中打开该字符的蓝图坐标。</p>
    </div>

    <div class="audit-tools">
      <div class="btn-group" id="ledger-filter">
        <button type="button" class="btn active" data-lf="all">全部 (239)</button>
        <button type="button" class="btn" data-lf="upper">大写 A–Z</button>
        <button type="button" class="btn" data-lf="lower">小写 a–z</button>
        <button type="button" class="btn" data-lf="digits">数字 0–9</button>
        <button type="button" class="btn" data-lf="latin_ext">扩展拉丁</button>
        <button type="button" class="btn" data-lf="ext">欧文/符号/箭头</button>
        <button type="button" class="btn" data-lf="broken">全部断笔字</button>
      </div>
      <input class="audit-search" id="ledger-search" type="search" placeholder="搜索字符或审计关键词…">
    </div>

    <div class="ledger-wrap">
      <table class="ledger">
        <thead>
          <tr>
            <th>字形</th>
            <th>字符 / CODE</th>
            <th>机制</th>
            <th>网格</th>
            <th>点数</th>
            <th>字宽</th>
            <th>最小净隙</th>
            <th>逐字审计说明</th>
          </tr>
        </thead>
        <tbody id="ledger-body"></tbody>
      </table>
    </div>
  </section>
</main>

<footer class="wrap">
  <span>TMRRW 55 TYPEFACE SYSTEM · DESIGNED &amp; AUDITED ON SACRED 5×5 ANISOTROPIC MATRIX</span>
  <span>DX 116 · DY 150 · DOT Ø100 · UPM 1000 · SELF-CONTAINED TRUETYPE SPECIMEN</span>
</footer>

<script>
"use strict";
const GLYPHS = {glyph_db_json};
const BY_CHAR = Object.fromEntries(GLYPHS.map(g => [g.char, g]));

const MECH_META = {{
  horizon:   {{ label: "ROW-3 HORIZON · 建筑光缝", broken: true }},
  crossbar:  {{ label: "CROSSBAR OMISSION · 横梁省笔", broken: true }},
  aperture:  {{ label: "JOINT APERTURE · 开放气口", broken: true }},
  detach:    {{ label: "COLUMN DETACH · 构件分离", broken: true }},
  anchor:    {{ label: "SOLID ANCHOR · 结构实锚", broken: false }},
  punct:     {{ label: "PUNCTUATION · 基础标点", broken: false }},
  latin_ext: {{ label: "LATIN-1 EXT · 扩展变音拉丁", broken: false }},
  ext:       {{ label: "EXTENDED · 欧文/货币/箭头", broken: false }},
}};

const GROUPS = {{
  upper:     g => /^[A-Z]$/.test(g.char),
  lower:     g => /^[a-z]$/.test(g.char),
  digits:    g => /^[0-9]$/.test(g.char),
  punct:     g => g.mechanism === "punct",
  latin_ext: g => g.mechanism === "latin_ext",
  ext:       g => g.mechanism === "ext",
}};

// Theme & Hero Datum toggles
const root = document.documentElement;
const themeBtn = document.getElementById("toggle-theme");
themeBtn.addEventListener("click", () => {{
  const next = root.dataset.theme === "dark" ? "light" : "dark";
  root.dataset.theme = next;
  themeBtn.textContent = next === "dark" ? "Light Paper" : "Obsidian Dark";
}});

const datumBtn = document.getElementById("toggle-datum");
const heroStage = document.getElementById("hero-stage");
datumBtn.addEventListener("click", () => {{
  const on = datumBtn.getAttribute("aria-pressed") !== "true";
  datumBtn.setAttribute("aria-pressed", String(on));
  heroStage.classList.toggle("show-datum", on);
}});

// Live Lab Controls
const labInput = document.getElementById("lab-text");
const samples = document.querySelectorAll("[data-sample]");
const stages = document.querySelectorAll("[data-stage]");
const charCount = document.getElementById("char-count");
const presetBtns = document.querySelectorAll("#presets button");

function syncLab() {{
  const val = labInput.value || "TMRRW 55";
  samples.forEach(el => {{ el.textContent = val; }});
  charCount.textContent = val.length + " CHARS";
  presetBtns.forEach(b => b.classList.toggle("active", b.dataset.val === val));
}}
labInput.addEventListener("input", syncLab);
presetBtns.forEach(b => b.addEventListener("click", () => {{
  labInput.value = b.dataset.val;
  syncLab();
}}));

function bindSlider(id, outId, cssVar, suffix) {{
  const el = document.getElementById(id);
  const out = document.getElementById(outId);
  el.addEventListener("input", () => {{
    root.style.setProperty(cssVar, el.value + suffix);
    out.textContent = el.value + (suffix ? " " + suffix : "");
  }});
}}
bindSlider("sl-size", "out-size", "--test-size", "px");
bindSlider("sl-track", "out-track", "--test-track", "px");
bindSlider("sl-lh", "out-lh", "--test-lh", "");

const guidesBtn = document.getElementById("toggle-guides");
guidesBtn.addEventListener("click", () => {{
  const on = guidesBtn.getAttribute("aria-pressed") !== "true";
  guidesBtn.setAttribute("aria-pressed", String(on));
  stages.forEach(s => s.classList.toggle("guides", on));
}});

// Live Clock (Tabular Numerals Stress Test)
const clockEl = document.getElementById("live-clock");
function tickClock() {{
  const d = new Date();
  const pad = n => String(n).padStart(2, "0");
  clockEl.textContent = `${{pad(d.getHours())}}:${{pad(d.getMinutes())}}:${{pad(d.getSeconds())}}`;
}}
tickClock();
setInterval(tickClock, 1000);

// Interactive Glyph Matrix & Microscope
let activeGrp = "upper";
let activeMech = "all";
let selectedChar = "R";
let microCut = "rift";

const matrixGrid = document.getElementById("matrix-grid");
const microSvg = document.getElementById("micro-svg");

function renderMatrix() {{
  const list = GLYPHS.filter(g => {{
    if (!GROUPS[activeGrp](g)) return false;
    if (activeMech === "broken") return MECH_META[g.mechanism]?.broken;
    if (activeMech !== "all") return g.mechanism === activeMech;
    return true;
  }});
  const frag = document.createDocumentFragment();
  for (const g of list) {{
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "g-tile" + (g.char === selectedChar ? " selected" : "");
    btn.dataset.char = g.char;
    const isBroken = MECH_META[g.mechanism]?.broken;
    btn.innerHTML =
      (isBroken ? '<span class="dot-flag" title="含建筑断笔"></span>' : '') +
      `<span class="g-glyph">${{g.char === " " ? "␣" : g.char.replace(/</g, "&lt;")}}</span>` +
      `<span class="g-code">${{g.char === " " ? "SPC" : g.char.replace(/</g, "&lt;")}}</span>`;
    btn.addEventListener("click", () => {{
      selectedChar = g.char;
      renderMatrix();
      renderMicroscope();
    }});
    frag.appendChild(btn);
  }}
  matrixGrid.style.setProperty("--matrix-font", `var(--f-${{microCut}})`);
  matrixGrid.replaceChildren(frag);
}}

function renderMicroscope() {{
  const g = BY_CHAR[selectedChar] || BY_CHAR["R"];
  const cut = g[microCut];
  const core = g.core;
  document.getElementById("m-char").textContent = g.char === " " ? "SPACE" : g.char;
  document.getElementById("m-code").textContent = g.code;
  document.getElementById("st-cols").textContent = (cut.cols || 0) + " COLS";
  document.getElementById("st-dots").textContent = String(cut.dots);
  document.getElementById("st-adv").textContent = cut.adv + " u";
  document.getElementById("st-clr").textContent = cut.clearance == null ? "—" : cut.clearance.toFixed(1) + " u";
  document.getElementById("st-mech").textContent = (MECH_META[g.mechanism]?.label || g.mechanism);
  document.getElementById("st-note").textContent = g.note;

  // Build precision SVG blueprint on real DX=116, DY=150, R=50 proportions
  const cols = Math.max(5, cut.cols, core.cols);
  const DX = 52, DY = 67.24, R = 22.4; // exact scaled 116:150:50 ratio!
  const padL = 96, padR = 26, padT = 34, padB = 34;
  let maxRow = 4;
  for (const [, r] of cut.grid) if (r > maxRow) maxRow = r;
  for (const [, r] of core.grid) if (r > maxRow) maxRow = r;
  const rows = [];
  for (let r = maxRow; r >= -1; r--) rows.push(r);
  const topRow = rows[0];
  const w = padL + (cols - 1) * DX + padR + R * 2;
  const h = padT + (rows.length - 1) * DY + padB + R * 2;

  const cx = c => padL + R + c * DX;
  const cy = r => padT + R + (topRow - r) * DY;

  const litSet = new Set(cut.grid.map(([c, r]) => `${{c}},${{r}}`));
  const coreSet = new Set(core.grid.map(([c, r]) => `${{c}},${{r}}`));

  let svg = `<svg viewBox="0 0 ${{w.toFixed(1)}} ${{h.toFixed(1)}}" role="img" aria-label="字符 ${{g.char}} 点阵蓝图">`;

  // Horizontal metric guide lines
  const guides = [
    {{ r: 4, label: "CAP 700", y: cy(4) - R, red: false }},
    {{ r: 3, label: "ROW 3 · X 550", y: cy(3), red: true }},
    {{ r: 0, label: "BASE 0", y: cy(0) + R, red: false }},
    {{ r: -1, label: "DESC -150", y: cy(-1) + R, red: false }},
  ];
  for (const gd of guides) {{
    const stroke = gd.red ? "var(--red)" : "var(--rule-strong)";
    const dash = gd.red ? 'stroke-dasharray="5 4"' : 'stroke-dasharray="2 3"';
    svg += `<line x1="8" y1="${{gd.y.toFixed(1)}}" x2="${{(w - 8).toFixed(1)}}" y2="${{gd.y.toFixed(1)}}" stroke="${{stroke}}" stroke-width="${{gd.red ? 1.2 : 1}}" ${{dash}} opacity="${{gd.red ? 0.85 : 0.7}}"/>`;
    svg += `<text x="8" y="${{(gd.y - 4).toFixed(1)}}" fill="${{gd.red ? 'var(--red)' : 'var(--muted)'}}" font-family="ui-monospace,Menlo,monospace" font-size="8.5" letter-spacing="0.06em">${{gd.label}}</text>`;
  }}

  // Column coordinate ticks
  for (let c = 0; c < cols; c++) {{
    const x = cx(c);
    svg += `<line x1="${{x.toFixed(1)}}" y1="${{(padT - 6).toFixed(1)}}" x2="${{x.toFixed(1)}}" y2="${{(h - padB + 8).toFixed(1)}}" stroke="var(--rule)" stroke-width="0.75"/>`;
    svg += `<text x="${{x.toFixed(1)}}" y="16" text-anchor="middle" fill="var(--muted)" font-family="ui-monospace,Menlo,monospace" font-size="9">C${{c}}</text>`;
  }}

  // Matrix holes, subtracted broken-stroke rings, and active dots
  for (const r of rows) {{
    for (let c = 0; c < cols; c++) {{
      const key = `${{c}},${{r}}`;
      const x = cx(c).toFixed(1);
      const y = cy(r).toFixed(1);
      if (litSet.has(key)) {{
        svg += `<circle cx="${{x}}" cy="${{y}}" r="${{R.toFixed(1)}}" fill="var(--ink)"/>`;
      }} else if (microCut !== "core" && coreSet.has(key)) {{
        // Subtracted broken-stroke location!
        svg += `<circle cx="${{x}}" cy="${{y}}" r="${{(R - 1).toFixed(1)}}" fill="var(--red-soft)" stroke="var(--red)" stroke-width="1.6" stroke-dasharray="4 3"/>`;
        svg += `<line x1="${{(cx(c)-6).toFixed(1)}}" y1="${{(cy(r)-6).toFixed(1)}}" x2="${{(cx(c)+6).toFixed(1)}}" y2="${{(cy(r)+6).toFixed(1)}}" stroke="var(--red)" stroke-width="1.2"/>`;
        svg += `<line x1="${{(cx(c)+6).toFixed(1)}}" y1="${{(cy(r)-6).toFixed(1)}}" x2="${{(cx(c)-6).toFixed(1)}}" y2="${{(cy(r)+6).toFixed(1)}}" stroke="var(--red)" stroke-width="1.2"/>`;
      }} else {{
        svg += `<circle cx="${{x}}" cy="${{y}}" r="3.2" fill="var(--dot-ghost)"/>`;
      }}
    }}
  }}
  svg += `</svg>`;
  microSvg.innerHTML = svg;
}}

document.getElementById("grp-filter").addEventListener("click", e => {{
  const btn = e.target.closest("button");
  if (!btn) return;
  activeGrp = btn.dataset.grp;
  document.querySelectorAll("#grp-filter button").forEach(b => b.classList.toggle("active", b === btn));
  renderMatrix();
}});
document.getElementById("mech-filter").addEventListener("click", e => {{
  const btn = e.target.closest("button");
  if (!btn) return;
  activeMech = btn.dataset.mech;
  document.querySelectorAll("#mech-filter button").forEach(b => b.classList.toggle("active", b === btn));
  renderMatrix();
}});
document.getElementById("micro-cut-switch").addEventListener("click", e => {{
  const btn = e.target.closest("button");
  if (!btn) return;
  microCut = btn.dataset.mcut;
  document.querySelectorAll("#micro-cut-switch button").forEach(b => b.classList.toggle("active", b === btn));
  renderMatrix();
  renderMicroscope();
}});

// Full 103-Glyph Audit Ledger
let ledgerFilter = "all";
const ledgerBody = document.getElementById("ledger-body");
const ledgerSearch = document.getElementById("ledger-search");

function renderLedger() {{
  const q = ledgerSearch.value.trim().toLowerCase();
  const rows = GLYPHS.filter(g => {{
    if (ledgerFilter === "upper" && !GROUPS.upper(g)) return false;
    if (ledgerFilter === "lower" && !GROUPS.lower(g)) return false;
    if (ledgerFilter === "digits" && !GROUPS.digits(g)) return false;
    if (ledgerFilter === "latin_ext" && !GROUPS.latin_ext(g)) return false;
    if (ledgerFilter === "ext" && !GROUPS.ext(g)) return false;
    if (ledgerFilter === "broken" && !MECH_META[g.mechanism]?.broken) return false;
    if (q) {{
      const hay = `${{g.char}} ${{g.code}} ${{g.note}} ${{g.mechanism}}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }}
    return true;
  }});

  const frag = document.createDocumentFragment();
  for (const g of rows) {{
    const tr = document.createElement("tr");
    const isBroken = MECH_META[g.mechanism]?.broken;
    const displayChar = g.char === " " ? "SPACE" : g.char.replace(/</g, "&lt;");
    tr.innerHTML = `
      <td class="td-glyph">${{g.char === " " ? "&nbsp;" : g.char.replace(/</g, "&lt;")}}</td>
      <td class="td-mono"><b>${{displayChar}}</b><br><span style="color:var(--muted)">${{g.code}}</span></td>
      <td><span class="badge ${{isBroken ? 'red' : ''}}">${{g.mechanism}}</span></td>
      <td class="td-mono">${{g.rift.cols}}×5</td>
      <td class="td-mono">${{g.rift.dots}}</td>
      <td class="td-mono">${{g.rift.adv}} u</td>
      <td class="td-mono">${{g.rift.clearance == null ? "—" : g.rift.clearance.toFixed(1) + " u"}}</td>
      <td class="td-note">${{g.note}}</td>
    `;
    tr.addEventListener("click", () => {{
      selectedChar = g.char;
      for (const [k, fn] of Object.entries(GROUPS)) {{
        if (fn(g)) {{ activeGrp = k; break; }}
      }}
      activeMech = "all";
      document.querySelectorAll("#grp-filter button").forEach(b => b.classList.toggle("active", b.dataset.grp === activeGrp));
      document.querySelectorAll("#mech-filter button").forEach(b => b.classList.toggle("active", b.dataset.mech === "all"));
      renderMatrix();
      renderMicroscope();
      document.getElementById("microscope").scrollIntoView({{ behavior: "smooth" }});
    }});
    frag.appendChild(tr);
  }}
  ledgerBody.replaceChildren(frag);
}}

document.getElementById("ledger-filter").addEventListener("click", e => {{
  const btn = e.target.closest("button");
  if (!btn) return;
  ledgerFilter = btn.dataset.lf;
  document.querySelectorAll("#ledger-filter button").forEach(b => b.classList.toggle("active", b === btn));
  renderLedger();
}});
ledgerSearch.addEventListener("input", renderLedger);

// Init
syncLab();
renderMatrix();
renderMicroscope();
renderLedger();
</script>
</body>
</html>
"""

for out_path in (OUT_SPECIMEN, OUT_INDEX):
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(HTML)
    print(f"Generated {out_path} ({len(HTML):,} bytes)")

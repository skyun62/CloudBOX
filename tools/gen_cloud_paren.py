"""Generate src/assets/css/cloud-paren.css — Pandora in the Cloud custom brackets.
Right bracket = the digit 3 outline (two outward arcs meeting at an inward cusp);
left bracket = its mirror image. Stroke widths are matched to Zev Hei TC stems."""
from urllib.parse import quote
import sys

W, H = 33, 100          # viewBox; 100 units == bracket height (0.96em)
EM_PER_UNIT = 0.957 / H
# measured Zev Hei TC stem widths (em) per font-weight
STEMS = {200: .037, 300: .060, 400: .090, 450: .100, 500: .113, 700: .142}

def right_path(sw):
    """數字 3 的骨架：上下兩段外凸圓弧，在中間向內收成一個淺凹點。
    凹點只收到寬度的 56%（數字 3 約收到 30%），兩端略往內勾，
    讀起來是柔和的雲朵邊緣，而不是數字。"""
    m = sw / 2 + 0.6
    x0, xmax = m + 2.5, W - m
    xc = x0 + (xmax - x0) * 0.56        # 中間的內收點（越小越像數字 3）
    ya, yb = 27.5, H - 27.5             # 兩朵雲的最高點
    k = 0.42
    return (f"M{x0:.2f} {m:.2f}"
            f"C{x0 + (xmax - x0) * k:.2f} {m + 1:.2f} {xmax:.2f} {ya - 12:.2f} {xmax:.2f} {ya:.2f}"
            f"C{xmax:.2f} {ya + 11:.2f} {xc + (xmax - xc) * .6:.2f} 46 {xc:.2f} 50"
            f"C{xc + (xmax - xc) * .6:.2f} 54 {xmax:.2f} {yb - 11:.2f} {xmax:.2f} {yb:.2f}"
            f"C{xmax:.2f} {yb + 12:.2f} {x0 + (xmax - x0) * k:.2f} {H - m - 1:.2f} {x0:.2f} {H - m:.2f}")

def svg(side, sw):
    tf = f" transform='matrix(-1 0 0 1 {W} 0)'" if side == 'l' else ''
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}'>"
            f"<path{tf} d='{right_path(sw)}' fill='none' stroke='#000' stroke-width='{sw:.2f}' "
            f"stroke-linecap='round' stroke-linejoin='round'/></svg>")

STATIC = """
/* ---------- 括號本體（元件 <CloudParen> 與 .cp-wrap 共用） ----------
   高度 .957em、底部落在基線下 .165em：與宙黑體原本的 ( ) 字框相同，
   所以會跟著字級與行高自動縮放；左右各留 --cp-gap 的距離，不壓字。 */
.cp,
.cp-wrap::before,
.cp-wrap::after {
    display: inline-block;
    flex: none;
    width: .316em;   /* = .957em × 33/100（viewBox 比例） */
    height: .957em;
    vertical-align: -.165em;
    background-color: currentColor;
    -webkit-mask: var(--cp-img) center / 100% 100% no-repeat;
    mask: var(--cp-img) center / 100% 100% no-repeat;
}

.cp--l,
.cp-wrap::before {
    --cp-img: var(--cp-l);
    margin-inline-start: .04em;
    margin-inline-end: var(--cp-gap, .12em);
}

.cp--r,
.cp-wrap::after {
    --cp-img: var(--cp-r);
    margin-inline-start: var(--cp-gap, .12em);
    margin-inline-end: .04em;
}

.cp-wrap::before,
.cp-wrap::after {
    content: '';
}

/* 讓螢幕閱讀器與複製文字時仍是一般括號 */
.cp-sr {
    position: absolute;
    width: 1px;
    height: 1px;
    overflow: hidden;
    clip: rect(0 0 0 0);
    clip-path: inset(50%);
    white-space: nowrap;
}

/* 括號與相鄰的字不分行 */
.cp-nw {
    white-space: nowrap;
}

@media (forced-colors: active) {
    .cp,
    .cp-wrap::before,
    .cp-wrap::after {
        background-color: CanvasText;
    }
}
"""

def url(s):
    return 'url("data:image/svg+xml,' + quote(s, safe=" =:/'") + '")'

lines = ["/* =========================================================",
         "   Pandora in the Cloud — 雲朵括號系統（自動產生，請勿手動修改 SVG）",
         "   產生器：tools/gen_cloud_paren.py",
         "   右括號＝數字 3 的輪廓（兩段外凸圓弧在中間向內收）；左括號＝水平鏡像。",
         "   線條粗細依宙黑體各字重的筆畫寬度換算。",
         "   ========================================================= */", "", ":root {"]
for w, stem in STEMS.items():
    sw = stem * 0.92 / EM_PER_UNIT      # curves read slightly heavier than stems
    lines.append(f"    --cp-l-{w}: {url(svg('l', sw))};")
    lines.append(f"    --cp-r-{w}: {url(svg('r', sw))};")
lines.append("    /* 預設字重 300（內文）；容器加 .cp-200 / .cp-400 / .cp-450 / .cp-500 / .cp-700 切換 */")
lines.append("    --cp-l: var(--cp-l-300);")
lines.append("    --cp-r: var(--cp-r-300);")
lines.append("}")
lines.append("")
for w in STEMS:
    lines.append(f".cp-{w} {{ --cp-l: var(--cp-l-{w}); --cp-r: var(--cp-r-{w}); }}")
lines.append(STATIC)
open(sys.argv[1], 'w').write('\n'.join(lines) + '\n')
print('ok')

"""Pandora in the Cloud 標誌：一組雲朵括號（左＝鏡像的 3、右＝3），
與全站括號共用 tools/gen_cloud_paren.py 的同一條路徑，確保造型一致。
用法：python tools/gen_logo.py <輸出.svg> [--inner dot|spark|none] [--bg none|#hex] [--color #hex]"""
import sys, argparse, os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'gen_cloud_paren.py'), encoding='utf-8').read().split("lines = [")[0]
ns = {}; exec(src, ns)
W, right_path = ns['W'], ns['right_path']

def logo(inner='none', bg='none', color='#141414', sw=9.0):
    d = right_path(sw)
    h = 74                       # 括號高度（在 100×100 畫布中）
    s = h / 100
    w = W * s
    gap = 22                     # 兩個括號之間的內距（太小在小尺寸會黏成 8）
    top = (100 - h) / 2
    xl = 50 - gap / 2 - w        # 左括號的左邊界
    xr = 50 + gap / 2            # 右括號的左邊界
    stroke = f"fill='none' stroke='{color}' stroke-width='{sw}' stroke-linecap='round' stroke-linejoin='round'"
    parts = []
    if bg != 'none':
        parts.append(f"<rect width='100' height='100' rx='22' fill='{bg}'/>")
    parts.append(f"<path transform='translate({xl:.2f} {top:.2f}) scale({s:.4f}) matrix(-1 0 0 1 {W} 0)' d='{d}' {stroke}/>")
    parts.append(f"<path transform='translate({xr:.2f} {top:.2f}) scale({s:.4f})' d='{d}' {stroke}/>")
    if inner == 'dot':
        parts.append(f"<circle cx='50' cy='50' r='5.2' fill='{color}'/>")
    elif inner == 'spark':
        r, k = 9, 2.2
        parts.append(f"<path d='M50 {50-r} Q{50+k/2} {50-k/2} {50+r} 50 Q{50+k/2} {50+k/2} 50 {50+r} Q{50-k/2} {50+k/2} {50-r} 50 Q{50-k/2} {50-k/2} 50 {50-r}Z' fill='{color}'/>")
    return ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>"
            "<title>Pandora in the Cloud</title>" + ''.join(parts) + "</svg>")

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('out'); ap.add_argument('--inner', default='none'); ap.add_argument('--sw', type=float, default=9.0); ap.add_argument('--bg', default='none'); ap.add_argument('--color', default='#141414')
    a = ap.parse_args()
    open(a.out, 'w', encoding='utf-8').write(logo(a.inner, a.bg, a.color, a.sw))
    print('ok', a.out)

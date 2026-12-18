#!/usr/bin/env python3
"""Generate assets/typing-cat.svg.

An ASCII cat, built out of monospace characters, typing Python code in an
infinite loop. Pure SVG + SMIL, no JavaScript, no external resources.
"""
import os

W, H = 760, 300
DUR = 11.0          # loop length in seconds
FADE_AT = 9.4       # when the typed code starts fading out
START = 0.45        # first keystroke
CHAR_DT = 0.042     # seconds per character
LINE_PAUSE = 0.32   # pause after each line

CODE_X0 = 66
CW = 10.0
FS = 16
Y0 = 80
LH = 27

FONT = "Consolas, 'Courier New', Menlo, monospace"
BG = "#0d1117"
BORDER = "#30363d"
CAT = "#79c0ff"
EYE = "#ffd866"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def f(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


# ---------------------------------------------------------------- code lines
lines = [
    [("$ ", "#7ee787"), ("python cat.py", "#e6edf3")],
    [("while ", "#c586c0"), ("True", "#569cd6"), (":", "#e6edf3")],
    [("    ", "#e6edf3"), ("paws", "#9cdcfe"), (".", "#8b949e"),
     ("type", "#dcdcaa"), ("(", "#e6edf3"), ('"meow"', "#ce9178"), (")", "#e6edf3")],
    [("    ", "#e6edf3"), ("tail", "#9cdcfe"), (".", "#8b949e"),
     ("wag", "#dcdcaa"), ("()", "#e6edf3")],
    [("    ", "#e6edf3"), ("brain", "#9cdcfe"), (".", "#8b949e"),
     ("purr", "#dcdcaa"), ("()", "#e6edf3")],
]

parts = []
char_index = 0
t = START
steps = [(0.0, CODE_X0, Y0 - 14)]      # (time, cursor x, cursor y)

for li, line in enumerate(lines):
    y = Y0 + li * LH
    col = 0
    steps.append((t, CODE_X0, y - 14))  # cursor jumps to the start of the line
    for txt, color in line:
        for ch in txt:
            ta = t
            if ch.strip():
                tf = FADE_AT + char_index * 0.012
                ka = ta / DUR
                kf = tf / DUR
                parts.append(
                    '<text x="%s" y="%s" fill="%s" opacity="0">%s'
                    '<animate attributeName="opacity" dur="%ss" repeatCount="indefinite" '
                    'keyTimes="0;%s;%s;%s;%s;1" values="0;0;1;1;0;0"/></text>'
                    % (f(CODE_X0 + col * CW), f(y), color, esc(ch), f(DUR),
                       f(ka), f(ka), f(kf), f(kf))
                )
                char_index += 1
            steps.append((ta, CODE_X0 + (col + 1) * CW, y - 14))
            col += 1
            t += CHAR_DT
    t += LINE_PAUSE

code_chars = "".join(parts)

# 离散关键帧的时间点必须严格递增：同一时刻的多个步骤只保留最后一个
dedup = []
for step in steps:
    if dedup and abs(dedup[-1][0] - step[0]) < 1e-9:
        dedup[-1] = step
    else:
        dedup.append(step)
steps = dedup

# ---------------------------------------------------------------- cursor
# 用 animateTransform translate 定位光标（Chromium 下对 rect 的 x/y SMIL 动画不可靠）。
# 线性动画 + 重复 keyTimes 实现“阶梯式”跳格。
kt = ["0"]
vl = ["%s %s" % (f(steps[0][1]), f(steps[0][2]))]
prev = vl[0]
for s in steps[1:]:
    k = f(s[0] / DUR)
    cur = "%s %s" % (f(s[1]), f(s[2]))
    kt += [k, k]
    vl += [prev, cur]
    prev = cur
# 线性 SMIL 动画要求 keyTimes 首项为 0、末项为 1，否则整段动画会被浏览器丢弃
kt.append("1")
vl.append(prev)

cursor = (
    '<rect width="9" height="17" fill="#e6edf3" opacity="1">'
    '<animateTransform attributeName="transform" type="translate" dur="%ss" '
    'repeatCount="indefinite" keyTimes="%s" values="%s"/>'
    '<animate attributeName="opacity" dur="1s" repeatCount="indefinite" '
    'keyTimes="0;0.5;0.5;1" values="1;1;0;0"/>'
    '</rect>' % (f(DUR), ";".join(kt), ";".join(vl))
)

# ---------------------------------------------------------------- cat
CAT_X = 560
CAT_FS = 20
CAT_CW = 12
CAT_LH = 25
CAT_Y0 = 80

row_text = [
    "   /\\_/\\",
    "  ( o.o )",
    "   > ^ <",
    "  /|   |\\",
    " (_|   |_)",
]

cat_el = []
for i, row in enumerate(row_text):
    y = CAT_Y0 + i * CAT_LH
    if i == 1:
        # eyes in amber, braces in blue
        for ci, ch in enumerate(row):
            if ch == " ":
                continue
            color = EYE if ch in "o." else CAT
            cat_el.append('<text x="%s" y="%s" fill="%s">%s</text>'
                          % (f(CAT_X + ci * CAT_CW), f(y), color, esc(ch)))
    else:
        cat_el.append('<text x="%s" y="%s" fill="%s">%s</text>'
                      % (f(CAT_X), f(y), CAT, esc(row)))
cat_svg = "\n    ".join(cat_el)

# tail: characters, swaying
tail_svg = (
    '<text x="%s" y="%s" fill="%s">~~~\\'
    '<animateTransform attributeName="transform" type="translate" dur="2.4s" '
    'repeatCount="indefinite" values="0,0;4,-1;0,0"/></text>'
    % (f(CAT_X + 108), f(CAT_Y0 + 3 * CAT_LH + 8), CAT)
)

# paws (separate layers so they can tap), alternate every 0.42s
PAW_DUR = "0.42s"
paws_svg = (
    '<text x="590" y="224" fill="%s">(o)'
    '<animateTransform attributeName="transform" type="translate" dur="%s" '
    'repeatCount="indefinite" keyTimes="0;0.5;1" values="0,-5;0,0;0,-5"/></text>'
    '<text x="636" y="224" fill="%s">(o)'
    '<animateTransform attributeName="transform" type="translate" dur="%s" '
    'repeatCount="indefinite" begin="-%s" keyTimes="0;0.5;1" values="0,-5;0,0;0,-5"/></text>'
    % (CAT, PAW_DUR, CAT, PAW_DUR, "0.21s")
)

# keyboard: 7 keys, two pairs flash under each paw
keys = []
KX, KY, KW, KH, KG = 558, 228, 16, 13, 4
for i in range(7):
    x = KX + i * (KW + KG)
    keys.append('<rect x="%s" y="%s" width="%s" height="%s" rx="2.5" fill="#161b22" stroke="#30363d"/>'
                % (f(x), f(KY), f(KW), f(KH)))


def key_flash(x, begin=None):
    attr = ' begin="-%s"' % begin if begin else ""
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="2.5" fill="#58a6ff" opacity="0">'
            '<animate attributeName="opacity" dur="%s"%s keyTimes="0;0.5;1" values="0;0.9;0"/>'
            '</rect>' % (f(x), f(KY), f(KW), f(KH), PAW_DUR, attr))


for idx in (2, 3):
    keys.append(key_flash(KX + idx * (KW + KG)))
for idx in (4, 5):
    keys.append(key_flash(KX + idx * (KW + KG), "0.21s"))

keyboard_svg = "\n    ".join(keys)

# ---------------------------------------------------------------- assemble
svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="An ASCII cat typing Python code in an infinite loop">
  <defs>
    <clipPath id="body"><rect x="0" y="41" width="{W}" height="{ch}"/></clipPath>
  </defs>
  <rect x="10" y="10" width="740" height="280" rx="13" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>
  <circle cx="32" cy="26" r="5" fill="#ff5f56"/>
  <circle cx="50" cy="26" r="5" fill="#ffbd2e"/>
  <circle cx="68" cy="26" r="5" fill="#27c93f"/>
  <text x="380" y="30" text-anchor="middle" fill="#8b949e" font-size="13" font-family="{FONT}">cat.py — while True: (∞ loop)</text>
  <line x1="10" y1="40" x2="750" y2="40" stroke="#21262d"/>
  <text x="44" y="80" text-anchor="end" fill="#484f58" font-size="{FS}" font-family="{FONT}">1</text>
  <text x="44" y="107" text-anchor="end" fill="#484f58" font-size="{FS}" font-family="{FONT}">2</text>
  <text x="44" y="134" text-anchor="end" fill="#484f58" font-size="{FS}" font-family="{FONT}">3</text>
  <text x="44" y="161" text-anchor="end" fill="#484f58" font-size="{FS}" font-family="{FONT}">4</text>
  <text x="44" y="188" text-anchor="end" fill="#484f58" font-size="{FS}" font-family="{FONT}">5</text>
  <g clip-path="url(#body)" font-family="{FONT}" font-size="{FS}">
    {cursor}
    {code_chars}
  </g>
  <line x1="506" y1="52" x2="506" y2="268" stroke="#161b22"/>
  <g font-family="{FONT}" font-size="{CAT_FS}" letter-spacing="0">
    {tail_svg}
    {cat_svg}
    {paws_svg}
    {keyboard_svg}
    <line x1="524" y1="253" x2="728" y2="253" stroke="{BORDER}" stroke-width="1.5"/>
  </g>
</svg>
""".format(W=W, H=H, ch=H - 41, BG=BG, BORDER=BORDER, FONT=FONT, FS=FS,
           cursor=cursor, code_chars=code_chars, CAT_FS=CAT_FS,
           tail_svg=tail_svg, cat_svg=cat_svg, paws_svg=paws_svg,
           keyboard_svg=keyboard_svg)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "typing-cat.svg")
out = os.path.abspath(out)
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8", newline="\n") as fp:
    fp.write(svg)
print("wrote", out, len(svg), "bytes")

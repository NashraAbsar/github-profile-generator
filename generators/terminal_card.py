import os
from xml.sax.saxutils import escape

from config import NAME


WIDTH = 900
HEIGHT = 700

BG_COLOR = "#0d1117"
TERMINAL_BG = "#161b22"
TITLE_BG = "#21262d"
TEXT_COLOR = "#c9d1d9"
ASCII_COLOR = "#7dd3fc"


def generate_terminal_svg(ascii_lines, output_file):

    svg = []

    svg.append(f'''<svg xmlns="http://www.w3.org/2000/svg"
width="{WIDTH}"
height="{HEIGHT}"
viewBox="0 0 {WIDTH} {HEIGHT}">
''')

    svg.append("""
<defs>

<!-- Background Gradient -->
<linearGradient id="bgGradient"
x1="0%"
y1="0%"
x2="100%"
y2="100%">

<stop offset="0%" stop-color="#0d1117"/>
<stop offset="100%" stop-color="#161b22"/>

</linearGradient>

<!-- Terminal Gradient -->
<linearGradient id="terminalGradient"
x1="0%"
y1="0%"
x2="0%"
y2="100%">

<stop offset="0%"
stop-color="#1f2937"
stop-opacity="0.92"/>

<stop offset="100%"
stop-color="#111827"
stop-opacity="0.86"/>

</linearGradient>

<!-- Cyan Glow -->
<filter id="cyanGlow">

<feGaussianBlur
stdDeviation="4"
result="blur"/>

<feMerge>

<feMergeNode in="blur"/>

<feMergeNode in="SourceGraphic"/>

</feMerge>

</filter>

<!-- Shadow -->
<filter id="shadow">

<feDropShadow
dx="0"
dy="8"
stdDeviation="12"
flood-color="#000000"
flood-opacity="0.45"/>

</filter>

</defs>
""")

    # Background
    svg.append("""
<rect
width="100%"
height="100%"
fill="url(#bgGradient)"/>
""")

    # Animated Cyan Glow
    svg.append("""
<circle
cx="120"
cy="120"
r="170"
fill="#00f7ff"
opacity="0.06">

<animate
attributeName="opacity"
values="0.03;0.09;0.03"
dur="6s"
repeatCount="indefinite"/>

</circle>
""")

    # Animated Purple Glow
    svg.append("""
<circle
cx="760"
cy="560"
r="220"
fill="#7c3aed"
opacity="0.05">

<animate
attributeName="opacity"
values="0.02;0.07;0.02"
dur="8s"
repeatCount="indefinite"/>

</circle>
""")

    # Terminal Shadow
    svg.append("""
<rect
x="35"
y="35"
rx="22"
width="830"
height="620"
fill="#000000"
opacity="0.35"
filter="url(#shadow)"/>
""")

    # Main Terminal
    svg.append("""
<rect
x="30"
y="30"
rx="22"
width="830"
height="620"
fill="url(#terminalGradient)"
stroke="#30363d"
stroke-width="1.2"/>
""")

    # Title Bar
    svg.append("""
<rect
x="30"
y="30"
width="830"
height="48"
rx="22"
fill="#1b2129"/>
""")

    # macOS Buttons
    svg.append("""
<circle cx="55" cy="54" r="7" fill="#ff5f56"/>
<circle cx="80" cy="54" r="7" fill="#ffbd2e"/>
<circle cx="105" cy="54" r="7" fill="#27c93f"/>
""")

    # Title
    svg.append("""
<text
x="445"
y="58"
text-anchor="middle"
font-family="Segoe UI"
font-size="15"
fill="#8b949e">

Terminal

</text>
""")

    # Animated Scan Line
    svg.append("""
<rect
x="30"
y="90"
width="830"
height="2"
fill="#00f7ff"
opacity="0.20">

<animate
attributeName="y"
values="90;620;90"
dur="7s"
repeatCount="indefinite"/>

</rect>
""")
    
    # ---------- ASCII Portrait ----------

    start_x = 55
    start_y = 105

    font_size = 8.8
    line_height = 10

    for index, line in enumerate(ascii_lines):

        y = start_y + index * line_height

        delay = round(index * 0.06, 2)

        svg.append(f'''
<g
opacity="0"
transform="translate(0,8)">

<animate
attributeName="opacity"
from="0"
to="1"
begin="{delay}s"
dur="0.35s"
fill="freeze"/>

<animateTransform
attributeName="transform"
type="translate"
from="0 8"
to="0 0"
begin="{delay}s"
dur="0.35s"
fill="freeze"/>

<text
x="{start_x}"
y="{y}"
font-family="Consolas, Monaco, monospace"
font-size="{font_size}"
fill="{ASCII_COLOR}">

{escape(line)}

</text>

</g>
''')

    # ---------- Cursor ----------

    cursor_y = start_y + len(ascii_lines) * line_height + 18

    svg.append(f'''
<rect
x="{start_x}"
y="{cursor_y-9}"
width="9"
height="12"
rx="1"
fill="#7ee787">

<animate
attributeName="opacity"
values="1;0;1"
dur="0.8s"
repeatCount="indefinite"/>

</rect>
''')

    # ---------- Prompt ----------

    svg.append(f'''
<text
x="{start_x+18}"
y="{cursor_y}"
font-family="Consolas, Monaco, monospace"
font-size="16"
fill="#7ee787">

$

</text>
''')

    svg.append(f'''
<text
x="{start_x+34}"
y="{cursor_y}"
font-family="Consolas, Monaco, monospace"
font-size="16"
fill="#7ee787">

whoami

</text>
''')

    # ---------- Username ----------

    username_y = cursor_y + 30

    svg.append(f'''
<text
x="{start_x}"
y="{username_y}"
font-family="Consolas, Monaco, monospace"
font-size="16"
fill="#ffffff"
opacity="0">

<animate
attributeName="opacity"
from="0"
to="1"
begin="2.2s"
dur="0.5s"
fill="freeze"/>

{NAME}

</text>
''')

    # ---------- Blinking Cursor ----------

    name_width = len(NAME) * 9

    svg.append(f'''
<rect
x="{start_x + name_width + 8}"
y="{username_y-11}"
width="9"
height="14"
fill="#7ee787">

<animate
attributeName="opacity"
values="1;0;1"
dur="0.8s"
repeatCount="indefinite"/>

</rect>
''')

    # ---------- Footer Line ----------

    svg.append("""
<line
x1="45"
y1="610"
x2="845"
y2="610"
stroke="#30363d"
stroke-width="1"/>
""")

    # ---------- Footer Left ----------

    svg.append("""
<text
x="55"
y="635"
font-family="Segoe UI"
font-size="12"
fill="#8b949e">

Generated using Python + SVG

</text>
""")

    # ---------- Footer Right ----------

    svg.append("""
<text
x="835"
y="635"
text-anchor="end"
font-family="Segoe UI"
font-size="12"
fill="#8b949e">

GitHub Profile Generator

</text>
""")

    # ---------- Bottom Glow ----------

    svg.append("""
<line
x1="45"
y1="608"
x2="845"
y2="608"
stroke="#00f7ff"
stroke-width="1"
opacity="0.25">

<animate
attributeName="opacity"
values="0.15;0.5;0.15"
dur="4s"
repeatCount="indefinite"/>

</line>
""")
    # ---------- SVG Closing ----------

    svg.append("""
</svg>
""")

    # ---------- Create Output Folder ----------

    output_dir = os.path.dirname(output_file)

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    # ---------- Save SVG ----------

    with open(output_file, "w", encoding="utf-8") as file:
        file.write("".join(svg))

    print("========================================")
    print("Premium Terminal SVG Created!")
    print(f"Saved to: {output_file}")
    print("========================================")
from xml.sax.saxutils import escape
import os
from config import NAME


def generate_terminal_svg(ascii_lines, output_file):

    width = 900
    height = 720

    svg = []

    svg.append(f'''<svg xmlns="http://www.w3.org/2000/svg"
width="{width}"
height="{height}"
viewBox="0 0 {width} {height}">
''')

    # Background
    svg.append("""
<rect width="100%" height="100%" fill="#0d1117"/>
""")

    # Terminal Window
    svg.append("""
<rect
x="30"
y="30"
width="840"
height="650"
rx="18"
fill="#161b22"
stroke="#30363d"
stroke-width="1.5"/>
""")

    # Title Bar
    svg.append("""
<rect
x="30"
y="30"
width="840"
height="45"
rx="18"
fill="#21262d"/>
""")

    # macOS Buttons
    svg.append("""
<circle cx="55" cy="52" r="7" fill="#ff5f56"/>
<circle cx="80" cy="52" r="7" fill="#ffbd2e"/>
<circle cx="105" cy="52" r="7" fill="#27c93f"/>
""")

    # Title
    svg.append("""
<text
x="450"
y="56"
text-anchor="middle"
font-family="Segoe UI"
font-size="15"
fill="#8b949e">
Terminal
</text>
""")

    font_size = 10
    line_height = 11

    y = 95

    # ASCII Art
    for line in ascii_lines:

        svg.append(
            f'<text x="45" y="{y}" '
            f'font-family="Consolas,monospace" '
            f'font-size="{font_size}" '
            f'fill="#58a6ff">{escape(line)}</text>'
        )

        y += line_height

    # Footer
    svg.append(f'''
<text
x="45"
y="{y+25}"
font-family="Consolas"
font-size="15"
fill="#7ee787">
$ whoami
</text>
''')

    svg.append(f'''
<text
x="45"
y="{y+48}"
font-family="Consolas"
font-size="15"
fill="white">
{NAME}
</text>
''')

    svg.append("</svg>")

    os.makedirs("output", exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as file:
        file.write("\n".join(svg))
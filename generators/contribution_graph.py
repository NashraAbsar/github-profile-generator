import os
import random

WIDTH = 920
HEIGHT = 170

CELL = 14
GAP = 4

ROWS = 7
COLS = 53


def generate_contribution_graph(output_file):

    svg = []

    svg.append(f'''<svg xmlns="http://www.w3.org/2000/svg"
width="{WIDTH}"
height="{HEIGHT}"
viewBox="0 0 {WIDTH} {HEIGHT}">
''')

    svg.append("""

<defs>

<linearGradient
id="bg"
x1="0%"
y1="0%"
x2="100%"
y2="100%">

<stop offset="0%" stop-color="#161b22"/>
<stop offset="100%" stop-color="#0d1117"/>

</linearGradient>

<filter id="glow">

<feGaussianBlur
stdDeviation="3"
result="blur"/>

<feMerge>

<feMergeNode in="blur"/>

<feMergeNode in="SourceGraphic"/>

</feMerge>

</filter>

</defs>

""")

    svg.append("""

<rect
width="100%"
height="100%"
rx="18"
fill="url(#bg)"
stroke="#30363d"/>

""")

    svg.append("""

<text
x="30"
y="35"
font-family="Segoe UI"
font-size="20"
fill="white"
font-weight="bold">

Contribution Graph

</text>

""")
    # ---------------------------------------
    # Contribution Color Levels
    # ---------------------------------------

    colors = [
        "#161b22",   # Level 0
        "#0e4429",   # Level 1
        "#006d32",   # Level 2
        "#26a641",   # Level 3
        "#39d353"    # Level 4
    ]

    start_x = 30
    start_y = 55

    random.seed(42)  # Keeps the graph consistent every run

    # ---------------------------------------
    # Generate 53 x 7 Grid
    # ---------------------------------------

    for col in range(COLS):

        for row in range(ROWS):

            x = start_x + col * (CELL + GAP)
            y = start_y + row * (CELL + GAP)

            level = random.randint(0, 4)

            color = colors[level]

            # Diagonal reveal timing
            delay = round((col + (ROWS - row)) * 0.03, 2)

            glow = 'filter="url(#glow)"' if level >= 3 else ""

            svg.append(f'''
<g opacity="0">

<animate
attributeName="opacity"
from="0"
to="1"
begin="{delay}s"
dur="0.25s"
fill="freeze"/>

<rect
x="{x}"
y="{y}"
width="{CELL}"
height="{CELL}"
rx="2"
fill="{color}"
{glow}/>

''')

            # White/green glint effect
            if level >= 2:

                svg.append(f'''
<rect
x="{x}"
y="{y}"
width="{CELL}"
height="{CELL}"
rx="2"
fill="#ffffff"
opacity="0">

<animate
attributeName="opacity"
values="0;0.9;0"
begin="{delay}s"
dur="0.22s"
fill="freeze"/>

</rect>
''')

            svg.append("</g>\n")
    # ---------------------------------------
    # Legend
    # ---------------------------------------

    legend_x = WIDTH - 170
    legend_y = HEIGHT - 28

    svg.append(f'''
<text
x="{legend_x-40}"
y="{legend_y+11}"
font-family="Segoe UI"
font-size="11"
fill="#8b949e">

Less

</text>
''')

    for i, color in enumerate(colors):

        glow = 'filter="url(#glow)"' if i >= 3 else ""

        svg.append(f'''
<rect
x="{legend_x + i*20}"
y="{legend_y}"
width="12"
height="12"
rx="2"
fill="{color}"
{glow}/>
''')

    svg.append(f'''
<text
x="{legend_x+112}"
y="{legend_y+11}"
font-family="Segoe UI"
font-size="11"
fill="#8b949e">

More

</text>
''')

    # ---------------------------------------
    # Animated Title Glow
    # ---------------------------------------

    svg.append("""
<rect
x="28"
y="42"
width="185"
height="2"
fill="#39d353"
opacity="0.25">

<animate
attributeName="opacity"
values="0.15;0.8;0.15"
dur="3s"
repeatCount="indefinite"/>

</rect>
""")

    # ---------------------------------------
    # Background Pulse
    # ---------------------------------------

    svg.append("""
<circle
cx="820"
cy="40"
r="60"
fill="#39d353"
opacity="0.04">

<animate
attributeName="opacity"
values="0.02;0.07;0.02"
dur="6s"
repeatCount="indefinite"/>

</circle>
""")

    svg.append("""
<circle
cx="90"
cy="145"
r="45"
fill="#00f7ff"
opacity="0.03">

<animate
attributeName="opacity"
values="0.01;0.05;0.01"
dur="7s"
repeatCount="indefinite"/>

</circle>
""")

    # ---------------------------------------
    # Footer
    # ---------------------------------------

    svg.append("""
<text
x="30"
y="155"
font-family="Segoe UI"
font-size="11"
fill="#8b949e">

Premium GitHub Contribution Animation

</text>
""")
    # ---------------------------------------
    # Close SVG
    # ---------------------------------------

    svg.append("</svg>")

    # ---------------------------------------
    # Create Output Folder
    # ---------------------------------------

    output_dir = os.path.dirname(output_file)

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    # ---------------------------------------
    # Save SVG
    # ---------------------------------------

    with open(output_file, "w", encoding="utf-8") as file:
        file.write("".join(svg))

    print("=" * 40)
    print("Contribution Graph SVG Created!")
    print(f"Saved to: {output_file}")
    print("=" * 40)
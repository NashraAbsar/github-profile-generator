import os
from config import NAME

WIDTH = 330
HEIGHT = 620


def generate_info_card(output_file):

    svg = []

    svg.append(f'''<svg xmlns="http://www.w3.org/2000/svg"
width="{WIDTH}"
height="{HEIGHT}"
viewBox="0 0 {WIDTH} {HEIGHT}">
''')

    svg.append("""
<defs>

<linearGradient id="bg"
x1="0%"
y1="0%"
x2="100%"
y2="100%">

<stop offset="0%" stop-color="#161b22"/>
<stop offset="100%" stop-color="#0d1117"/>

</linearGradient>

<filter id="shadow">

<feDropShadow
dx="0"
dy="6"
stdDeviation="10"
flood-color="#000000"
flood-opacity="0.45"/>

</filter>

</defs>
""")

    svg.append("""
<rect
width="100%"
height="100%"
rx="20"
fill="url(#bg)"
filter="url(#shadow)"
stroke="#30363d"/>
""")

    svg.append("""
<text
x="25"
y="40"
font-size="22"
font-family="Segoe UI"
fill="#ffffff"
font-weight="bold">

About

</text>
""")
    # -------------------------------
    # About Section
    # -------------------------------

    info = [
        ("👤 Name", NAME, "#ffffff"),
        ("💻 Role", "Python Developer", "#58a6ff"),
        ("📚 Learning", "DSA & Web Dev", "#7ee787"),
        ("🎯 Goal", "Open Source", "#f2cc60"),
    ]

    y = 80

    for i, (title, value, color) in enumerate(info):

        delay = round(i * 0.12, 2)

        svg.append(f'''
<g opacity="0" transform="translate(0,8)">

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
x="25"
y="{y}"
font-family="Consolas"
font-size="14"
fill="{color}">

{title}

</text>

<text
x="150"
y="{y}"
font-family="Consolas"
font-size="14"
fill="#c9d1d9">

{value}

</text>

</g>
''')

        y += 34

    # Divider

    svg.append(f'''
<line
x1="20"
y1="{y}"
x2="310"
y2="{y}"
stroke="#30363d"/>
''')

    y += 35

    # Stack Title

    svg.append(f'''
<text
x="25"
y="{y}"
font-family="Segoe UI"
font-size="20"
font-weight="bold"
fill="#ffffff">

Stack

</text>
''')

    y += 35

    # -------------------------------
    # Stack Section
    # -------------------------------

    stack = [
        ("🐍 Python", "#58a6ff"),
        ("🌐 HTML", "#f97316"),
        ("🎨 CSS", "#38bdf8"),
        ("🔧 Git", "#f43f5e"),
        ("⚡ VS Code", "#22c55e"),
    ]

    for i, (tech, color) in enumerate(stack):

        delay = round(0.6 + i * 0.08, 2)

        svg.append(f'''
<g opacity="0" transform="translate(0,8)">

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
x="40"
y="{y}"
font-family="Consolas"
font-size="14"
fill="{color}">

• {tech}

</text>

</g>
''')

        y += 30

    # Divider

    svg.append(f'''
<line
x1="20"
y1="{y}"
x2="310"
y2="{y}"
stroke="#30363d"/>
''')

    y += 35

    # -------------------------------
    # Highlights
    # -------------------------------

    svg.append(f'''
<text
x="25"
y="{y}"
font-family="Segoe UI"
font-size="20"
font-weight="bold"
fill="#ffffff">

Highlights

</text>
''')

    y += 35

    highlights = [
        "✔ Netflix Clone",
        "✔ GitHub Profile Generator",
        "✔ Learning Data Structures",
        "✔ Open Source Journey"
    ]

    for i, item in enumerate(highlights):

        delay = round(1.2 + i * 0.08, 2)

        svg.append(f'''
<g opacity="0" transform="translate(0,8)">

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
x="40"
y="{y}"
font-family="Consolas"
font-size="14"
fill="#7ee787">

{item}

</text>

</g>
''')

        y += 28

    # -------------------------------
    # Bottom Decoration
    # -------------------------------

    svg.append("""
<line
x1="20"
y1="585"
x2="310"
y2="585"
stroke="#00f7ff"
stroke-width="1"
opacity="0.35">

<animate
attributeName="opacity"
values="0.15;0.6;0.15"
dur="4s"
repeatCount="indefinite"/>

</line>
""")

    svg.append("""
<text
x="25"
y="608"
font-family="Segoe UI"
font-size="11"
fill="#8b949e">

Generated with Python • SVG • SMIL

</text>
""")

    svg.append(f"""
<text
x="305"
y="608"
text-anchor="end"
font-family="Segoe UI"
font-size="11"
fill="#8b949e">

{NAME}

</text>
""")

    # -------------------------------
    # Close SVG
    # -------------------------------

    svg.append("</svg>")

    # -------------------------------
    # Create Output Folder
    # -------------------------------

    output_dir = os.path.dirname(output_file)

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    # -------------------------------
    # Save File
    # -------------------------------

    with open(output_file, "w", encoding="utf-8") as file:
        file.write("".join(svg))

    print("========================================")
    print("Info Card SVG Created!")
    print(f"Saved to: {output_file}")
    print("========================================")
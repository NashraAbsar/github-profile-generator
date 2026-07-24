import os

from config import NAME


def generate_readme(output_file):

    readme = []

    readme.append(f"""# 👋 Hi, I'm {NAME}

Welcome to my GitHub Profile!

---

""")

    readme.append("## About Me\n\n")

    readme.append(
        "Python Developer • DSA Learner • Web Development Enthusiast\n\n"
    )

    # ---------------------------------------
    # Terminal + Info Card
    # ---------------------------------------

    readme.append("""
<table>
<tr>

<td width="70%" align="center">

<img src="./output/terminal-card.svg" width="100%">

</td>

<td width="30%" align="center">

<img src="./output/info-card.svg" width="100%">

</td>

</tr>
</table>

---

""")

    # ---------------------------------------
    # Contribution Graph
    # ---------------------------------------

    readme.append("""
<div align="center">

<img src="./output/github-contribution-animation.svg" width="95%">

</div>

---

""")

    # ---------------------------------------
    # Skills
    # ---------------------------------------

    readme.append("""## 🚀 Tech Stack

- 🐍 Python
- 🌐 HTML
- 🎨 CSS
- 🔧 Git
- 💻 VS Code

---

""")
    
    # ---------------------------------------
    # Featured Projects
    # ---------------------------------------

    readme.append(f"""## 📂 Featured Projects

### 🎬 Netflix Clone
- HTML
- CSS
- Responsive Layout

### ⚡ GitHub Profile Generator
- Python
- SVG
- SMIL Animation

---

""")

    # ---------------------------------------
    # Connect
    # ---------------------------------------

    readme.append(f"""## 📫 Connect

- GitHub: https://github.com/{NAME}

---

⭐ Thanks for visiting my profile!

""")

    # ---------------------------------------
    # Create Output Folder
    # ---------------------------------------

    output_dir = os.path.dirname(output_file)

    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    # ---------------------------------------
    # Save README
    # ---------------------------------------

    with open(output_file, "w", encoding="utf-8") as file:
        file.write("".join(readme))

    print("=" * 40)
    print("README Generated Successfully!")
    print(f"Saved to: {output_file}")
    print("=" * 40)
from generators.avatar import download_avatar
from generators.ascii_generator import image_to_ascii
from generators.terminal_card import generate_terminal_svg
from generators.info_card import generate_info_card
from generators.contribution_graph import generate_contribution_graph
from generators.readme_generator import generate_readme

print("=" * 40)
print("GitHub Profile Generator")
print("=" * 40)

# Download Avatar
download_avatar()

# Convert Avatar → ASCII
ascii_art = image_to_ascii("assets/avatar.png")

# Generate SVG Files
generate_terminal_svg(
    ascii_art,
    "output/terminal-card.svg"
)

generate_info_card(
    "output/info-card.svg"
)

generate_contribution_graph(
    "output/github-contribution-animation.svg"
)

generate_readme(
    "README.md"
)

print("=" * 40)
print("🎉 ALL FILES GENERATED SUCCESSFULLY!")
print("=" * 40)
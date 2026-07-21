from generators.avatar import download_avatar
from generators.ascii_generator import image_to_ascii
from generators.terminal_card import generate_terminal_svg

print("=" * 40)
print("GitHub Profile Generator")
print("=" * 40)

download_avatar()

ascii_art = image_to_ascii("assets/avatar.png")

generate_terminal_svg(
    ascii_art,
    "output/terminal-card.svg"
)

print("Terminal Card Created Successfully!")
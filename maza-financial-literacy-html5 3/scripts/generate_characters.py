#!/usr/bin/env python3
"""
generate_characters.py — builds the standalone character SVG files in
assets/illustrations/characters/ from a small set of parameters, so every
character shares the same proportions/pose mechanics and only skin tone,
hair, and expression differ. Keeps the library consistent as it grows.

Usage:
    python3 generate_characters.py
Regenerates all files in assets/illustrations/characters/.

To add a new character: add an entry to CHARACTERS below (name, skin tone,
hair color, hair style) and re-run. Pose→shirt-colour mapping is fixed on
purpose (blue=neutral, orange=thinking, green=celebrating) so every
character in the library reads consistently across lessons.

Each character's shirt carries a simple capulana-inspired diamond trim band
near the collar — a nod to Mozambican wax-print fabric, kept geometric and
flat rather than an attempt at a literal, specific print pattern.
"""

import os

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "assets", "illustrations", "characters")

POSE_SHIRT_COLOR = {
    "neutral": "#1CABE2",
    "thinking": "#F26A21",
    "celebrating": "#4CAF50",
}

CHARACTERS = [
    {"name": "nelson", "skin": "#A9714A", "hair": "#2B1B12", "hair_style": "crop"},
    {"name": "baraka", "skin": "#6B4226", "hair": "#1F140D", "hair_style": "afro"},
    {"name": "ana",    "skin": "#C48A5B", "hair": "#3A2415", "hair_style": "ponytail"},
    {"name": "fatima", "skin": "#8B5A2B", "hair": "#1F140D", "hair_style": "headwrap",
     "wrap_color": "#E2574C"},
]


def darken(hex_color, factor=0.72):
    hex_color = hex_color.lstrip("#")
    r, g, b = (int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    r, g, b = (max(0, int(c * factor)) for c in (r, g, b))
    return f"#{r:02X}{g:02X}{b:02X}"


def hair_shape(style, hair_color, wrap_color=None):
    if style == "crop":
        return f'<ellipse cx="80" cy="68" rx="50" ry="40" fill="{hair_color}"/>'
    if style == "afro":
        return f'<ellipse cx="80" cy="62" rx="56" ry="48" fill="{hair_color}"/>'
    if style == "ponytail":
        return (
            f'<ellipse cx="80" cy="68" rx="48" ry="38" fill="{hair_color}"/>'
            f'<ellipse cx="138" cy="100" rx="14" ry="22" fill="{hair_color}"/>'
        )
    if style == "headwrap":
        dark = darken(wrap_color)
        # Wrap covers the crown, with a small knotted fold on one side and a
        # simple diamond-trim accent echoing the shirt's capulana band.
        return (
            f'<ellipse cx="80" cy="60" rx="58" ry="46" fill="{wrap_color}"/>'
            f'<path d="M118,52 Q140,50 136,72 Q126,66 118,68 Z" fill="{dark}"/>'
            f'<rect x="46" y="42" width="10" height="10" fill="{dark}" transform="rotate(45 51 47)"/>'
            f'<rect x="76" y="34" width="10" height="10" fill="{dark}" transform="rotate(45 81 39)"/>'
            f'<rect x="106" y="42" width="10" height="10" fill="{dark}" transform="rotate(45 111 47)"/>'
        )
    raise ValueError(f"unknown hair_style: {style}")


def ears(skin):
    return (
        f'<ellipse cx="34" cy="94" rx="8" ry="12" fill="{skin}"/>'
        f'<ellipse cx="126" cy="94" rx="8" ry="12" fill="{skin}"/>'
    )


def neck(skin):
    return f'<rect x="62" y="120" width="36" height="30" fill="{skin}"/>'


def capulana_band(shirt_color):
    """A row of small alternating diamonds near the collar, evoking a
    wax-print trim without depicting a specific real textile design."""
    accent = darken(shirt_color, 0.6)
    colors = ["#FFFFFF", accent] * 3
    centers = [42, 58, 74, 90, 106, 122]
    diamonds = "".join(
        f'<rect x="{cx-6}" y="148" width="12" height="12" fill="{c}" transform="rotate(45 {cx} 154)"/>'
        for cx, c in zip(centers, colors)
    )
    return diamonds


def face_features(pose):
    eyes = '<circle cx="66" cy="88" r="4.5" fill="#2B1B12"/><circle cx="94" cy="88" r="4.5" fill="#2B1B12"/>'
    if pose == "neutral":
        mouth = '<path d="M64,108 Q80,116 96,108" stroke="#2B1B12" stroke-width="3" fill="none" stroke-linecap="round"/>'
        eyebrows = ""
    elif pose == "thinking":
        mouth = '<path d="M68,110 L92,110" stroke="#2B1B12" stroke-width="3" stroke-linecap="round"/>'
        eyebrows = (
            '<path d="M58,76 L74,80" stroke="#2B1B12" stroke-width="3" stroke-linecap="round"/>'
            '<path d="M102,76 L86,80" stroke="#2B1B12" stroke-width="3" stroke-linecap="round"/>'
        )
    elif pose == "celebrating":
        mouth = '<path d="M60,104 Q80,122 100,104" stroke="#2B1B12" stroke-width="4" fill="none" stroke-linecap="round"/>'
        eyebrows = ""
    else:
        raise ValueError(f"unknown pose: {pose}")
    return eyebrows + eyes + mouth


def arms(pose, skin):
    if pose == "thinking":
        return (
            f'<path d="M112,150 Q142,128 132,98" stroke="{skin}" stroke-width="20" fill="none" stroke-linecap="round"/>'
            f'<circle cx="128" cy="94" r="13" fill="{skin}"/>'
        )
    if pose == "celebrating":
        return (
            f'<path d="M40,150 Q8,112 22,58" stroke="{skin}" stroke-width="20" fill="none" stroke-linecap="round"/>'
            f'<circle cx="20" cy="54" r="13" fill="{skin}"/>'
            f'<path d="M120,150 Q152,112 138,58" stroke="{skin}" stroke-width="20" fill="none" stroke-linecap="round"/>'
            f'<circle cx="140" cy="54" r="13" fill="{skin}"/>'
        )
    return ""  # neutral has no visible arms in this bust-style crop


def build_svg(name, pose, skin, hair_color, hair_style, wrap_color=None):
    shirt = POSE_SHIRT_COLOR[pose]
    return f'''<svg width="100%" viewBox="0 0 160 240" xmlns="http://www.w3.org/2000/svg" role="img">
<title>{name}, {pose}</title>
{hair_shape(hair_style, hair_color, wrap_color)}
{arms(pose, skin)}
{neck(skin)}
<rect x="30" y="140" width="100" height="90" rx="28" fill="{shirt}"/>
{capulana_band(shirt)}
{ears(skin)}
<circle cx="80" cy="90" r="44" fill="{skin}"/>
{face_features(pose)}
</svg>
'''


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for char in CHARACTERS:
        for pose in POSE_SHIRT_COLOR:
            svg = build_svg(
                char["name"], pose, char["skin"], char["hair"], char["hair_style"],
                wrap_color=char.get("wrap_color"),
            )
            path = os.path.join(OUT_DIR, f'{char["name"]}-{pose}.svg')
            with open(path, "w", encoding="utf-8") as f:
                f.write(svg)
            print(f"wrote {path}")


if __name__ == "__main__":
    main()


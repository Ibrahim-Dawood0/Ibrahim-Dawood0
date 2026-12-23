import os
from svg_theme import (
    BG_CARD,
    BG_PANEL,
    BORDER_SUBTLE,
    GOLD,
    GOLD_DIM,
    GOLD_LIGHT,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    esc,
    wrap_svg_card,
)

OUTPUT_PATH = "assets/footer.svg"

QUOTE = "Clean architecture isn't about more files — it's about making change predictable."


def build_footer_svg() -> str:
    extra_defs = f"""  <linearGradient id="arcFill-footer" x1="0%" y1="0%" x2="0%" y2="100%">
    <stop offset="0%" stop-color="#151821" stop-opacity="0.9"/>
    <stop offset="100%" stop-color="{BG_CARD}" stop-opacity="1"/>
  </linearGradient>
  <linearGradient id="arcStroke-footer" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="{GOLD}" stop-opacity="0"/>
    <stop offset="25%" stop-color="{GOLD}" stop-opacity="0.22"/>
    <stop offset="50%" stop-color="{GOLD}" stop-opacity="0.5"/>
    <stop offset="75%" stop-color="{GOLD}" stop-opacity="0.22"/>
    <stop offset="100%" stop-color="{GOLD}" stop-opacity="0"/>
  </linearGradient>"""

    body = f"""  <path d="M -40 112 Q 480 62 1000 112 L 1000 148 L -40 148 Z" fill="url(#arcFill-footer)"/>
  <path d="M -40 112 Q 480 62 1000 112" fill="none" stroke="url(#arcStroke-footer)" stroke-width="1.2"/>

  <text x="480" y="52" text-anchor="middle" class="serif" font-style="italic" font-size="16" fill="{TEXT_PRIMARY}">
    "{esc(QUOTE)}"
  </text>

  <!-- Language & Meta Chips -->
  <rect x="32" y="96" width="128" height="24" rx="6" fill="{BG_PANEL}" stroke="{GOLD_DIM}" stroke-width="0.9"/>
  <text x="96" y="111.5" text-anchor="middle" class="mono" font-size="10" fill="{GOLD_LIGHT}" font-weight="700">ARABIC · NATIVE</text>

  <rect x="168" y="96" width="212" height="24" rx="6" fill="{BG_PANEL}" stroke="{BORDER_SUBTLE}" stroke-width="1"/>
  <text x="274" y="111.5" text-anchor="middle" class="mono" font-size="10" fill="{TEXT_SECONDARY}">ENGLISH · WORKING PROFICIENCY</text>

  <text x="928" y="111.5" text-anchor="end" class="mono" font-size="10" fill="{TEXT_MUTED}" letter-spacing="1.4">
    ISMAILIA, EGYPT · OBSIDIAN &amp; WARM GOLD
  </text>"""

    return wrap_svg_card(
        uid="footer",
        height=140,
        aria_label="Closing Quote and Spoken Languages",
        body=body,
        extra_defs=extra_defs,
        spine=False,
        glow_cx="50%",
        glow_cy="40%",
    )


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_footer_svg())
    print(f"Generated {OUTPUT_PATH} successfully!")


if __name__ == "__main__":
    main()

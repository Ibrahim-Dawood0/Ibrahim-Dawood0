import os
from svg_theme import (
    BG_CARD,
    BG_ELEV,
    BG_HOVER,
    GOLD,
    GOLD_DIM,
    GOLD_LIGHT,
    GREEN,
    TEAL,
    TEAL_LIGHT,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    esc,
    render_brand_mark,
    wrap_svg_card,
)

OUTPUT_PATH = "assets/footer.svg"

QUOTE = "Clean architecture isn't about more files — it's about making change predictable."


def build_footer_svg() -> str:
    extra_styles = """
    @keyframes rimGlintF{0%{transform:translateX(-220px)}60%,100%{transform:translateX(1120px)}}
    .rim-glint-f{animation:rimGlintF 5.8s cubic-bezier(.4,0,.2,1) infinite 1.2s}
    """.strip()

    extra_defs = f"""  <linearGradient id="arcFill-footer" x1="0%" y1="0%" x2="0%" y2="100%">
    <stop offset="0%" stop-color="#141E26" stop-opacity="0.9"/>
    <stop offset="100%" stop-color="{BG_CARD}" stop-opacity="1"/>
  </linearGradient>
  <linearGradient id="arcGlow-footer" x1="50%" y1="0%" x2="50%" y2="100%">
    <stop offset="0%" stop-color="{GOLD}" stop-opacity="0.14"/>
    <stop offset="48%" stop-color="{TEAL}" stop-opacity="0.10"/>
    <stop offset="100%" stop-color="{BG_CARD}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="arcStroke-footer" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="{GOLD}" stop-opacity="0"/>
    <stop offset="22%" stop-color="{TEAL_LIGHT}" stop-opacity="0.28"/>
    <stop offset="50%" stop-color="{GOLD}" stop-opacity="0.58"/>
    <stop offset="78%" stop-color="{TEAL_LIGHT}" stop-opacity="0.28"/>
    <stop offset="100%" stop-color="{GOLD}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="rimGlintGrad-footer" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="{GOLD_LIGHT}" stop-opacity="0"/>
    <stop offset="50%" stop-color="{GOLD_LIGHT}" stop-opacity="0.9"/>
    <stop offset="100%" stop-color="{GOLD_LIGHT}" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="rimClip-footer">
    <path d="M -40 118 Q 480 68 1000 118 L 1000 122 Q 480 72 -40 122 Z"/>
  </clipPath>"""

    body = f"""  <!-- Subtle Portfolio Orbital Dial in Corner -->
  <g transform="translate(880, 36)">
    <circle cx="0" cy="0" r="78" fill="none" stroke="{TEXT_PRIMARY}" stroke-opacity="0.045" stroke-width="1"/>
    <circle cx="0" cy="0" r="60" fill="none" stroke="{GOLD}" stroke-opacity="0.16" stroke-width="1" stroke-dasharray="4 7" class="spin-slow"/>
  </g>

  <!-- Sweeping Horizon Crescent Arc + Travelling Glint -->
  <path d="M -40 118 Q 480 68 1000 118 L 1000 160 L -40 160 Z" fill="url(#arcFill-footer)"/>
  <path d="M -40 118 Q 480 68 1000 118 L 1000 160 L -40 160 Z" fill="url(#arcGlow-footer)"/>
  <path d="M -40 118 Q 480 68 1000 118" fill="none" stroke="url(#arcStroke-footer)" stroke-width="1.3"/>
  <g clip-path="url(#rimClip-footer)">
    <rect x="0" y="66" width="210" height="58" fill="url(#rimGlintGrad-footer)" class="rim-glint-f"/>
  </g>

  <!-- Quote -->
  <text x="480" y="54" text-anchor="middle" class="serif" font-style="italic" font-size="16" fill="{TEXT_PRIMARY}">
    "{esc(QUOTE)}"
  </text>

  <!-- Language & Studio Mark Row -->
  {render_brand_mark(32, 98, "footer", size=24)}

  <rect x="68" y="98" width="128" height="24" rx="12" fill="{BG_ELEV}" stroke="{GOLD_DIM}" stroke-width="0.9"/>
  <text x="132" y="113.5" text-anchor="middle" class="mono" font-size="9.8" fill="{GOLD_LIGHT}" font-weight="700">ARABIC · NATIVE</text>

  <rect x="204" y="98" width="214" height="24" rx="12" fill="{BG_HOVER}" stroke="{TEAL}" stroke-opacity="0.7" stroke-width="0.9"/>
  <text x="311" y="113.5" text-anchor="middle" class="mono" font-size="9.8" fill="{TEXT_SECONDARY}">ENGLISH · WORKING PROFICIENCY</text>

  <g transform="translate(682, 110)">
    <circle cx="0" cy="0" r="3" fill="{GREEN}" class="ping-ring"/>
    <circle cx="0" cy="0" r="3" fill="{GREEN}"/>
  </g>
  <text x="928" y="113.5" text-anchor="end" class="mono" font-size="9.8" fill="{TEXT_SECONDARY}" letter-spacing="0.8">
    ISMAILIA, EGYPT · PORTFOLIO STUDIO
  </text>"""

    return wrap_svg_card(
        uid="footer",
        height=146,
        aria_label="Closing Quote and Spoken Languages",
        body=body,
        extra_styles=extra_styles,
        extra_defs=extra_defs,
        spine=False,
        glow_cx="76%",
        glow_cy="42%",
        teal_cx="24%",
        teal_cy="42%",
        top_sheen=False,
    )


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_footer_svg())
    print(f"Generated {OUTPUT_PATH} successfully!")


if __name__ == "__main__":
    main()

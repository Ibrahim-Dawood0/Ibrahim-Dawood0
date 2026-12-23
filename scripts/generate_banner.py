import os
from svg_theme import (
    BG_CARD,
    BG_INNER,
    GOLD,
    GOLD_LIGHT,
    GREEN,
    TEAL,
    TEAL_LIGHT,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    live_badge,
    render_brand_mark,
    wrap_svg_card,
)

OUTPUT_PATH = "assets/banner.svg"


def build_banner_svg() -> str:
    extra_styles = """
    @keyframes rimGlint{0%{transform:translateX(-260px)}55%,100%{transform:translateX(1320px)}}
    .rim-glint{animation:rimGlint 5.6s cubic-bezier(.4,0,.2,1) infinite 0.8s}
    """.strip()

    extra_defs = f"""  <linearGradient id="nameGrad-banner" x1="0%" y1="0%" x2="0%" y2="100%">
    <stop offset="0%" stop-color="#FFFFFF"/>
    <stop offset="100%" stop-color="#E6E1D8"/>
  </linearGradient>
  <linearGradient id="arcFill-banner" x1="0%" y1="0%" x2="0%" y2="100%">
    <stop offset="0%" stop-color="#141E26" stop-opacity="0.92"/>
    <stop offset="100%" stop-color="{BG_CARD}" stop-opacity="1"/>
  </linearGradient>
  <linearGradient id="arcGlow-banner" x1="50%" y1="0%" x2="50%" y2="100%">
    <stop offset="0%" stop-color="{GOLD}" stop-opacity="0.16"/>
    <stop offset="45%" stop-color="{TEAL}" stop-opacity="0.10"/>
    <stop offset="100%" stop-color="{BG_CARD}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="arcStroke-banner" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="{GOLD}" stop-opacity="0"/>
    <stop offset="22%" stop-color="{TEAL_LIGHT}" stop-opacity="0.28"/>
    <stop offset="50%" stop-color="{GOLD}" stop-opacity="0.62"/>
    <stop offset="78%" stop-color="{TEAL_LIGHT}" stop-opacity="0.28"/>
    <stop offset="100%" stop-color="{GOLD}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="rimGlintGrad-banner" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="{GOLD_LIGHT}" stop-opacity="0"/>
    <stop offset="50%" stop-color="{GOLD_LIGHT}" stop-opacity="0.92"/>
    <stop offset="100%" stop-color="{GOLD_LIGHT}" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="rimClip-banner">
    <path d="M -60 326 Q 600 264 1260 326 L 1260 330 Q 600 268 -60 330 Z"/>
  </clipPath>
  <linearGradient id="eyebrowL-banner" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="{GOLD}" stop-opacity="0"/>
    <stop offset="100%" stop-color="{GOLD}" stop-opacity="0.58"/>
  </linearGradient>
  <linearGradient id="eyebrowR-banner" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="{GOLD}" stop-opacity="0.58"/>
    <stop offset="100%" stop-color="{GOLD}" stop-opacity="0"/>
  </linearGradient>"""

    body = f"""  <!-- Architectural Concentric Orbital Rings (Rotating Dashed Inner Dial) -->
  <g transform="translate(600, 195)">
    <circle cx="0" cy="0" r="158" fill="none" stroke="{TEXT_PRIMARY}" stroke-opacity="0.055" stroke-width="1"/>
    <circle cx="0" cy="0" r="128" fill="none" stroke="{GOLD}" stroke-opacity="0.20" stroke-width="1" stroke-dasharray="5 9" class="spin-rev"/>
  </g>

  <!-- Brand Monogram & Wordmark -->
  {render_brand_mark(36, 25, "banner", size=32)}
  <text x="80" y="46" class="serif" font-size="16" font-weight="700" fill="{TEXT_PRIMARY}">
    Ibrahim <tspan fill="{GOLD}">Dawood</tspan>
  </text>

  <!-- Live Availability Pill -->
  {live_badge(1164, 27, "Open to Software Engineer Roles & Freelance", GREEN, BG_INNER)}

  <!-- Architectural Eyebrow with Drawing Gold Hairlines -->
  <line x1="305" y1="108" x2="395" y2="108" stroke="url(#eyebrowL-banner)" stroke-width="1.1"/>
  <text x="600" y="112" text-anchor="middle" class="mono" font-size="11.2" fill="{TEXT_SECONDARY}" letter-spacing="3.2">
    FLUTTER · DESKTOP POS · WEB &amp; .NET
  </text>
  <line x1="805" y1="108" x2="895" y2="108" stroke="url(#eyebrowR-banner)" stroke-width="1.1"/>

  <!-- Monumental Hero Display Title -->
  <text x="600" y="186" text-anchor="middle" class="serif" font-size="74" font-weight="700" letter-spacing="5" fill="url(#nameGrad-banner)">
    IBRAHIM DAWOOD
  </text>

  <!-- Split Role Subtitle (Ivory + Petrol Teal Accent Dot + Italic Champagne Gold) -->
  <text x="600" y="229" text-anchor="middle" class="serif" font-size="22">
    <tspan fill="{TEXT_PRIMARY}" letter-spacing="8">SOFTWARE</tspan>
    <tspan fill="{TEAL_LIGHT}" dx="14">&#8226;</tspan>
    <tspan fill="{GOLD}" font-style="italic" letter-spacing="6" dx="14">ENGINEER</tspan>
  </text>

  <!-- Sweeping Golden-Teal Horizon Crescent Arc + Travelling Rim Glint -->
  <path d="M -60 326 Q 600 264 1260 326 L 1260 370 L -60 370 Z" fill="url(#arcFill-banner)"/>
  <path d="M -60 326 Q 600 264 1260 326 L 1260 370 L -60 370 Z" fill="url(#arcGlow-banner)"/>
  <path d="M -60 326 Q 600 264 1260 326" fill="none" stroke="url(#arcStroke-banner)" stroke-width="1.4"/>
  <g clip-path="url(#rimClip-banner)">
    <rect x="0" y="262" width="240" height="72" fill="url(#rimGlintGrad-banner)" class="rim-glint"/>
  </g>

  <!-- Horizon Telemetry Strip -->
  <text x="38" y="337" class="mono" font-size="10.2" fill="{TEXT_SECONDARY}" letter-spacing="2.2">
    ISMAILIA · EGYPT (EET)
  </text>
  <text x="600" y="337" text-anchor="middle" class="serif" font-style="italic" font-size="13" fill="#C4BFB4">
    "Clean code. Offline-ready. Built for real use."
  </text>
  <text x="1162" y="337" text-anchor="end" class="mono" font-size="10.2" fill="{GOLD_LIGHT}" letter-spacing="1.4">
    3+ SHIPPED · 16.6K+ RECORDS · 60 FPS
  </text>"""

    return wrap_svg_card(
        uid="banner",
        width=1200,
        height=360,
        aria_label="Ibrahim Dawood — Software Engineer",
        body=body,
        extra_styles=extra_styles,
        extra_defs=extra_defs,
        spine=False,
        glow_cx="76%",
        glow_cy="44%",
        teal_cx="24%",
        teal_cy="46%",
        top_sheen=False,
    )


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_banner_svg())
    print(f"Generated {OUTPUT_PATH} successfully!")


if __name__ == "__main__":
    main()

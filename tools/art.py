"""Original line-art cover illustrations for JessyLife pages (no third-party images).
Each motif is drawn in a 200x200 box with stroke = currentColor."""
import hashlib, math

PAL = {  # c1, c2, accent
 "teal": ("#0CA7A9", "#064E52", "#F28C28"), "ocean": ("#0A7C8C", "#0B2E44", "#FFB067"),
 "orange": ("#E2791A", "#7B3D00", "#FFE1B8"), "plum": ("#7E4A8C", "#2E1838", "#F2A65A"),
 "sage": ("#6E9C80", "#1F3D33", "#F7C77E"), "indigo": ("#4D5FB3", "#1A2150", "#F2A65A"),
 "sky": ("#3BA7D6", "#0E3E5C", "#FFD08A"), "slate": ("#5C7486", "#1C2833", "#F28C28"),
 "green": ("#4F9D4C", "#173B1F", "#FFC56B"), "rose": ("#C8566F", "#4A1626", "#FFD3A1"),
 "amber": ("#C98B2B", "#4B2A06", "#FFE7C2"), "violet": ("#7462C9", "#251C55", "#FFC27A"),
 "navy": ("#2D5C8F", "#0D1C33", "#F28C28"), "terracotta": ("#C2663E", "#4A1E0D", "#FFE0B0"),
 "deep": ("#0E8C8E", "#14203A", "#F28C28"),
}

M = {
# --- clinic motifs
"runner": '<circle cx="118" cy="38" r="14"/><path d="M110 60 92 110l30 18 6 46M92 110l-30 22-22-4M106 72l26 20 24-6M100 66 70 74 58 96"/>',
"icu": '<rect x="24" y="112" width="152" height="18" rx="6"/><path d="M36 130v32M164 130v32M44 112c0-16 14-22 30-22h40"/><circle cx="58" cy="94" r="12"/><rect x="118" y="26" width="58" height="42" rx="6"/><path d="M126 50h10l6-12 8 22 6-10h12M147 68v44"/>',
"ot": '<path d="M52 150c-10-30 0-56 14-74l20-24c6-8 16-2 12 6l-12 22 40-30c8-6 16 4 9 11l-28 26 34-18c8-4 14 6 7 12l-30 22 24-8c8-2 11 8 4 12l-34 18c-16 10-30 22-36 30z"/><path d="M128 120h40v40a10 10 0 0 1-10 10h-20a10 10 0 0 1-10-10zM168 132h10a8 8 0 0 1 0 16h-10"/>',
"speech": '<path d="M28 44h104a14 14 0 0 1 14 14v52a14 14 0 0 1-14 14H76l-30 26v-26H28a14 14 0 0 1-14-14V58a14 14 0 0 1 14-14z"/><path d="M46 84h12M72 72v24M90 64v40M108 76v16"/><path d="M160 66c10 10 10 30 0 40M176 54c18 18 18 46 0 64"/>',
"mind": '<path d="M70 176v-30c-22-10-34-30-34-56 0-36 28-62 64-62s62 24 62 58c0 12-4 20-4 28l14 26-16 4v16c0 10-8 16-18 16h-14v20"/><path d="M100 120V72M100 96c-16 0-26-10-26-26 16 0 26 10 26 26zM100 86c14 0 22-8 22-22-14 0-22 8-22 22z"/>',
"ear": '<path d="M64 76c0-32 24-52 50-52 30 0 50 22 50 50 0 22-12 32-24 42-10 8-12 18-14 30-2 16-14 26-30 26-14 0-24-8-28-20"/><path d="M90 78c0-14 10-24 24-24s24 10 24 24c0 10-6 16-14 20"/><path d="M34 80c-8 16-8 36 0 52M18 70c-14 26-14 52 0 78"/>',
"lungs": '<path d="M100 26v66M100 62c-10 10-22 14-34 14M100 62c10 10 22 14 34 14"/><path d="M78 74c-26-8-50 30-50 72 0 18 8 26 22 22l32-10c6-2 8-6 8-12V82c0-4-6-8-12-8zM122 74c26-8 50 30 50 72 0 18-8 26-22 22l-32-10c-6-2-8-6-8-12V82c0-4 6-8 12-8z"/>',
"bone": '<path d="M62 58 142 138M58 74a16 16 0 1 1 8-30 16 16 0 1 1 30 8l66 66a16 16 0 1 1 8 30 16 16 0 1 1-30-8l-66-66z" transform="rotate(-6 100 100)"/><path d="M150 40l14 14M164 40l-14 14"/>',
"leaf": '<path d="M38 112h124c0 34-26 58-62 58s-62-24-62-58z"/><path d="M100 104c-6-36 16-66 52-74 4 36-18 66-52 74zM100 104c4-22 16-40 34-54M82 104c-4-18-18-30-36-32 0 18 14 32 36 32z"/><path d="M26 112h148"/>',
"bandage": '<rect x="30" y="72" width="140" height="56" rx="28" transform="rotate(-35 100 100)"/><rect x="78" y="78" width="44" height="44" rx="6" transform="rotate(-35 100 100)"/><path d="M92 96h2M106 96h2M92 106h2M106 106h2" transform="rotate(-35 100 100)"/><path d="M150 32v24M138 44h24"/>',
"massage": '<path d="M24 150h152M40 150c0-18 14-26 30-26h70c14 0 22 8 22 26"/><circle cx="52" cy="112" r="12"/><path d="M84 96c6-14 18-20 30-14 8 4 10 12 6 20M120 70c10-16 26-20 38-10 8 8 6 18-2 24"/><path d="M64 46c8 6 8 14 0 20s-8 14 0 20M94 34c8 6 8 14 0 20s-8 14 0 20"/>',
"pill": '<rect x="34" y="78" width="120" height="48" rx="24" transform="rotate(-30 94 102)"/><path d="M94 76v52" transform="rotate(-30 94 102)"/><circle cx="156" cy="150" r="22"/><path d="M140 166l32-32"/>',
"briefcase": '<rect x="26" y="66" width="148" height="96" rx="10"/><path d="M74 66V50a10 10 0 0 1 10-10h32a10 10 0 0 1 10 10v16M26 104h148"/><rect x="88" y="94" width="24" height="20" rx="4"/><path d="M100 128v18M91 137h18"/>',
"house": '<path d="M24 98 100 34l76 64M44 82v82h112V82"/><path d="M82 164v-40h36v40"/><path d="M100 64c-6-8-20-4-18 6 2 8 18 18 18 18s16-10 18-18c2-10-12-14-18-6z"/>',
"brain": '<path d="M100 40c-6-12-26-14-34-2-14-2-24 10-20 22-14 6-14 24-2 30-6 14 4 28 18 26 4 14 22 18 32 8 4-2 6-6 6-10V40zM100 40c6-12 26-14 34-2 14-2 24 10 20 22 14 6 14 24 2 30 6 14-4 28-18 26-4 14-22 18-32 8"/><path d="M100 124v44M76 168h48M70 70c8 0 14 6 14 14M130 70c-8 0-14 6-14 14M74 104c6 4 14 4 20 0M126 104c-6 4-14 4-20 0"/>',
# --- article motifs
"pain": '<circle cx="100" cy="100" r="18"/><circle cx="100" cy="100" r="42" stroke-dasharray="10 12"/><circle cx="100" cy="100" r="68" stroke-dasharray="4 14"/><path d="M100 18v20M100 162v20M18 100h20M162 100h20"/>',
"brain2": '<path d="M70 50c-22 0-36 16-34 36-12 8-12 26 2 34 0 18 18 30 36 24 8 12 28 14 40 2"/><path d="M130 50c22 0 36 16 34 36 12 8 12 26-2 34 0 18-18 30-36 24"/><path d="M70 50c4-12 16-18 30-18s26 6 30 18M100 32v114M64 84c10 0 18 8 18 18M136 84c-10 0-18 8-18 18"/><path d="M146 150l8 10 22-26"/>',
"stitch": '<path d="M30 150 170 50"/><path d="M50 122l18 22M74 104l18 22M98 88l18 22M122 70l18 22M146 54l18 22"/><circle cx="174" cy="46" r="6"/>',
"balance": '<path d="M100 30v120M60 160h80M100 54 40 70M100 54l60 16"/><path d="M40 70 22 112h36zM160 70l-18 42h36z"/><path d="M22 112a18 10 0 0 0 36 0M142 112a18 10 0 0 0 36 0"/><circle cx="100" cy="30" r="8"/>',
"shoe": '<path d="M24 132c0-18 8-30 20-40l22 8 20-28c8 6 18 10 30 12l40 22c12 6 20 16 20 28v8H24z"/><path d="M24 140h152M72 104l10 8M84 92l10 8"/><path d="M150 50c0-12 8-20 14-28 6 8 14 16 14 28a14 14 0 0 1-28 0z"/>',
"knuckles": '<path d="M40 172v-58c0-10 8-16 16-16s16 6 16 16v-30c0-10 8-16 16-16s16 6 16 16v20c0-10 8-16 16-16s16 6 16 16v14c0-10 8-16 16-16s14 6 14 16v28c0 30-20 52-50 52H72"/><circle cx="88" cy="72" r="22" stroke-dasharray="6 8"/>',
"muscle": '<path d="M28 156h84c34 0 54-16 58-46l4-40c1-10-8-16-17-13l-16 6c-8 3-9 12-4 18l8 10-6 26c-10-18-30-26-50-20-18 6-30 20-36 34"/><path d="M28 156v-26M96 122c10 6 16 16 16 30"/>',
"bubble": '<path d="M30 46h86a12 12 0 0 1 12 12v40a12 12 0 0 1-12 12H66l-22 20v-20H30a12 12 0 0 1-12-12V58a12 12 0 0 1 12-12z"/><path d="M96 124h62a12 12 0 0 1 12 12v22a12 12 0 0 1-12 12h-6v16l-18-16H96a12 12 0 0 1-12-12v-22a12 12 0 0 1 12-12z"/><path d="M44 78h12M66 78h12M88 78h12"/>',
"cup": '<path d="M52 80h84l-10 86H62z"/><path d="M136 96h14a14 14 0 0 1 0 28h-18"/><path d="M76 54c-6-8 6-14 0-22M96 54c-6-8 6-14 0-22M116 54c-6-8 6-14 0-22"/><path d="M58 112h72"/>',
"lotus": '<path d="M100 150c-18-20-22-48 0-76 22 28 18 56 0 76zM100 150c-30-2-52-24-56-56 30 2 48 24 56 56zM100 150c30-2 52-24 56-56-30 2-48 24-56 56zM100 150c-36 8-62-4-76-24M100 150c36 8 62-4 76-24"/><circle cx="100" cy="44" r="12"/>',
"flame": '<path d="M100 172c-30 0-50-20-50-48 0-30 24-42 28-74 22 14 30 34 28 52 8-6 12-16 12-26 18 14 32 32 32 52 0 26-20 44-50 44z"/><path d="M100 172c-12 0-20-8-20-20 0-14 12-20 16-34 14 10 24 20 24 34 0 12-8 20-20 20z"/>',
"blocks": '<rect x="28" y="116" width="48" height="48" rx="6"/><rect x="82" y="116" width="48" height="48" rx="6"/><rect x="56" y="62" width="48" height="48" rx="6" transform="rotate(-8 80 86)"/><path d="M42 140h20M96 132l20 20M116 132l-20 20M74 78l14 14"/><circle cx="154" cy="70" r="18"/><path d="M154 88v40M140 104h28M146 140l8-12 8 12"/>',
"shield": '<path d="M100 22 160 44v46c0 40-26 70-60 88-34-18-60-48-60-88V44z"/><path d="M100 68v56M72 96h56"/>',
"hand": '<path d="M70 176c-14-20-26-44-30-64-2-10 10-16 16-8l14 20V46c0-10 14-10 14 0v54-70c0-10 14-10 14 0v70-62c0-10 14-10 14 0v62-48c0-10 14-10 14 0v80c0 28-10 46-24 54"/><circle cx="150" cy="150" r="16" stroke-dasharray="6 6"/>',
"wheel": '<circle cx="100" cy="100" r="70"/><circle cx="100" cy="100" r="16"/><path d="M30 92c24-8 46-12 70-12s46 4 70 12M100 116v54M86 112l-40 42M114 112l40 42"/>',
"hearingaid": '<path d="M120 40c26 0 40 20 40 42 0 30-24 40-34 64-6 14-16 24-30 24"/><path d="M120 40c-20 0-34 14-34 34 0 14 8 22 16 30"/><rect x="88" y="150" width="22" height="30" rx="8"/><path d="M40 70c-10 20-10 44 0 64M58 82c-6 12-6 28 0 40"/>',
"clipboard": '<rect x="46" y="38" width="108" height="138" rx="10"/><rect x="76" y="26" width="48" height="24" rx="6"/><path d="M68 84l8 8 16-16M104 84h32M68 116l8 8 16-16M104 116h32M68 148l8 8 16-16M104 148h32"/>',
"fracture": '<path d="M44 44a14 14 0 1 1 18-10l30 30-10 14 16 6-6 16 10 4 34 34a14 14 0 1 1 10 18 14 14 0 1 1-18 10l-36-36 6-12-16-6 8-16-12-4-28-28a14 14 0 1 1-10-18z"/><path d="M150 30v20M140 40h20"/>',
"talk": '<circle cx="62" cy="64" r="22"/><path d="M26 160c0-30 16-50 36-50s36 20 36 50"/><path d="M110 46h52a10 10 0 0 1 10 10v30a10 10 0 0 1-10 10h-30l-16 14V96h-6a10 10 0 0 1-10-10V56a10 10 0 0 1 10-10z"/><path d="M124 70h8M140 70h8M156 70h4"/><path d="M120 150c6-12 6-24 0-36M138 160c12-20 12-46 0-66"/>',
"bed": '<path d="M20 150V70M20 126h160v24M180 150v-48c0-12-8-20-20-20H86v44"/><circle cx="56" cy="104" r="14"/><path d="M110 60c8-6 8-14 0-20M130 60c8-6 8-14 0-20"/><path d="M146 40l14 12-14 12"/>',
"waves": '<path d="M70 26v92c0 30 12 50 30 50s30-20 30-50V26"/><path d="M24 70c12-8 24-8 36 0M24 94c12-8 24-8 36 0M140 70c12-8 24-8 36 0M140 94c12-8 24-8 36 0M140 118c12-8 24-8 36 0M24 118c12-8 24-8 36 0"/>',
"desk": '<path d="M20 120h120M36 120v52M124 120v52"/><rect x="50" y="62" width="60" height="42" rx="4"/><path d="M80 104v16"/><circle cx="160" cy="54" r="12"/><path d="M160 66c-4 20-4 36 4 52M152 82l-20 10M164 118l-14 52M164 118h18l4 52"/>',
"knee": '<path d="M76 20v60c0 14 8 22 24 22s24-8 24-22V20"/><path d="M80 180v-56c0-14 8-20 20-20s20 6 20 20v56"/><path d="M84 106h32"/><path d="M146 92c10 6 10 18 0 24M160 82c18 12 18 34 0 46M54 92c-10 6-10 18 0 24M40 82c-18 12-18 34 0 46"/>',
"pencil": '<path d="M44 156 140 60l20 20-96 96H44z"/><path d="M128 72l20 20M140 60l10-10c6-6 14-6 20 0s6 14 0 20l-10 10"/><circle cx="56" cy="62" r="18"/><path d="M50 62l4 4 8-8"/>',
"stairs": '<path d="M20 170h40v-34h40v-34h40V68h40"/><path d="M40 136V60h120V30"/><circle cx="74" cy="34" r="10"/><path d="M74 44v32l-12 24M74 58l16 10"/>',
"pill2": '<rect x="30" y="56" width="70" height="104" rx="12"/><path d="M30 84h70M44 40h42v16H44z"/><path d="M48 110h34M48 128h24"/><rect x="118" y="86" width="64" height="30" rx="15" transform="rotate(-40 150 101)"/><circle cx="148" cy="154" r="16"/><path d="M136 166l24-24"/>',
"road": '<path d="M70 180 92 20M130 180 108 20"/><path d="M100 30v14M100 60v18M100 96v22M100 136v28"/><path d="M150 56h28v28h-28zM164 62v16M156 70h16"/><path d="M24 120c8-10 20-10 28 0"/>',
"childear": '<circle cx="86" cy="90" r="50"/><path d="M66 82h2M100 82h2M70 108c10 8 24 8 34 0"/><path d="M136 80c8 0 14 6 14 14s-6 14-14 14"/><path d="M162 72c10 14 10 30 0 44M176 60c16 22 16 46 0 68"/><path d="M70 42c6-10 22-14 30-4"/>',
"hardhat": '<path d="M38 116c0-36 28-62 62-62s62 26 62 62"/><path d="M26 116h148v14H26zM100 54v-14M84 60l-4 50M116 60l4 50"/><path d="M60 170h80M70 150h60"/>',
"lungs2": '<path d="M100 30v54M100 70c-8 8-18 12-30 12M100 70c8 8 18 12 30 12"/><path d="M80 80c-22-6-42 26-42 60 0 14 6 20 18 18l26-8c4-2 6-4 6-10V86c0-4-4-6-8-6zM120 80c22-6 42 26 42 60 0 14-6 20-18 18l-26-8c-4-2-6-4-6-10V86c0-4 4-6 8-6z"/><path d="M150 30c10 0 18 8 18 18M168 18c18 0 30 14 30 30"/>',
"moon": '<path d="M120 36c-40 4-68 36-66 76 2 40 36 70 76 66 18-2 34-10 44-22-40 6-74-22-76-60-2-24 8-46 22-60z"/><path d="M146 40h22l-22 26h22M170 80h14l-14 16h14"/>',
}


def cover(key, motif, pal, label="", w=1200, h=630):
    """Return an SVG string. Layout varies by a hash of the key so no two covers look alike."""
    c1, c2, ac = PAL[pal]
    hv = int(hashlib.md5(key.encode()).hexdigest(), 16)
    ang = 25 + hv % 60
    side = (hv >> 4) % 2              # motif left or right
    cx = 820 if side == 0 else 380
    r1 = 220 + (hv >> 8) % 90
    bx, by = (180 + (hv >> 12) % 260) if side == 0 else (900 + (hv >> 12) % 200), 120 + (hv >> 16) % 380
    dots = ''.join(f'<circle cx="{x}" cy="{y}" r="2.2"/>' for x in range(40 + (hv >> 20) % 30, w, 46) for y in range(40, h, 46))
    rings = ''.join(f'<circle cx="{cx}" cy="315" r="{rr}" fill="none" stroke="#fff" stroke-opacity="{op}" stroke-width="2"/>'
                    for rr, op in ((r1 + 60, .10), (r1 + 120, .06)))
    sc = 2.05 + ((hv >> 24) % 20) / 100
    tx, ty = cx - 100 * sc, 315 - 100 * sc
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">
<defs><linearGradient id="g" gradientTransform="rotate({ang} .5 .5)"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<radialGradient id="r" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>
<rect width="{w}" height="{h}" fill="url(#g)"/>
<g fill="#fff" fill-opacity=".08">{dots}</g>
<circle cx="{bx}" cy="{by}" r="{150 + (hv >> 28) % 120}" fill="#fff" fill-opacity=".07"/>
<circle cx="{cx}" cy="315" r="{r1}" fill="url(#r)"/>{rings}
<circle cx="{cx}" cy="315" r="{r1 - 30}" fill="#fff" fill-opacity=".06" stroke="#fff" stroke-opacity=".25" stroke-width="2"/>
<rect x="{60 if side == 0 else w - 150}" y="{h - 92}" width="90" height="8" rx="4" fill="{ac}"/>
<g transform="translate({tx:.0f} {ty:.0f}) scale({sc:.2f})" fill="none" stroke="#fff" stroke-width="{6 / sc * 1.9:.2f}" stroke-linecap="round" stroke-linejoin="round" color="#fff">{M[motif]}</g>
<circle cx="{cx + r1 * .62:.0f}" cy="{315 - r1 * .62:.0f}" r="16" fill="{ac}"/>
</svg>'''


def icon(motif, size=48):
    return f'<svg viewBox="0 0 200 200" width="{size}" height="{size}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="10" stroke-linecap="round" stroke-linejoin="round">{M[motif]}</svg>'

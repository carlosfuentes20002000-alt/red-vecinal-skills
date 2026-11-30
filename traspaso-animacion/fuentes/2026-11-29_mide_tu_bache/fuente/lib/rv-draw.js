// Dibujos compartidos de Red Vecinal (calle, baches, casa, poste, combi, ciudad, salpicón, manchas, patito).
function rng(seed) { let a = seed >>> 0; return function () { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1);
  t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function holeSVG(water) {
  return '<svg viewBox="0 0 600 220" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">' +
    '<path d="M40 112 C30 70 120 34 210 40 C270 22 360 30 420 46 C500 56 576 86 562 124 C552 168 470 190 380 184 C320 198 220 196 150 184 C80 176 46 150 40 112 Z" fill="#2E474D"/>' +
    '<path d="M70 112 C64 80 140 56 216 60 C276 46 352 52 410 66 C478 76 534 98 526 126 C518 156 456 170 380 164 C320 176 228 176 160 166 C102 160 74 138 70 112 Z" fill="#061A1F"/>' +
    (water
      ? '<path d="M96 118 C110 90 190 78 260 80 C330 72 420 80 480 100 C510 112 500 140 460 148 C380 160 260 162 180 154 C120 148 90 136 96 118 Z" fill="#2F6A70"/>' +
        '<path d="M170 104 C230 96 300 96 350 100" stroke="#CFE6E4" stroke-width="6" stroke-linecap="round" opacity=".55" fill="none"/>' +
        '<path d="M300 130 C340 128 380 128 410 132" stroke="#CFE6E4" stroke-width="4" stroke-linecap="round" opacity=".35" fill="none"/>'
      : '<path d="M150 132 C200 118 300 120 360 128 C420 136 440 150 400 156 C330 166 230 166 170 156 C130 150 120 140 150 132 Z" fill="#0F7C86" opacity=".28"/>' +
        '<path d="M228 140 C260 136 300 137 330 141" stroke="#F2F6F5" stroke-width="4" stroke-linecap="round" opacity=".25" fill="none"/>') +
    '<path d="M560 110 L600 98 M562 128 L598 140 M44 118 L4 104 M50 140 L10 160 M300 34 L292 4 M318 194 L330 218" stroke="#2E474D" stroke-width="5" stroke-linecap="round"/>' +
  '</svg>';
}
function giantSVG() {
  return '<svg viewBox="0 0 1400 640" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">' +
    '<path d="M1340 330 L1420 300 M1350 470 L1416 520 M60 300 L-10 270 M120 520 L50 590 M640 40 L626 -14 M820 620 L840 660 M300 90 L270 30 M1100 590 L1140 650 M980 50 L1010 0" stroke="#2E474D" stroke-width="10" stroke-linecap="round"/>' +
    '<path d="M40 330 C20 190 260 70 560 60 C760 30 1000 40 1180 110 C1360 170 1420 300 1360 420 C1300 540 1080 610 800 600 C600 630 340 610 200 540 C90 490 50 420 40 330 Z" fill="#2E474D"/>' +
    '<path d="M92 330 C80 220 290 116 570 108 C770 84 990 96 1150 156 C1310 210 1350 310 1300 404 C1250 500 1060 560 800 552 C610 576 360 560 236 500 C140 456 100 400 92 330 Z" fill="#061A1F"/>' +
    '<path d="M170 350 C190 260 360 190 600 186 C780 170 980 186 1120 236 C1240 280 1260 350 1210 410 C1150 476 980 506 790 500 C600 516 400 500 290 456 C210 424 168 392 170 350 Z" fill="#17434A"/>' +
    '<path d="M360 290 C470 270 600 262 720 268" stroke="#CFE6E4" stroke-width="9" stroke-linecap="round" opacity=".38" fill="none"/>' +
    '<path d="M760 420 C860 414 960 414 1040 422" stroke="#CFE6E4" stroke-width="7" stroke-linecap="round" opacity=".26" fill="none"/>' +
    '<path d="M300 400 C360 396 420 396 470 400" stroke="#CFE6E4" stroke-width="6" stroke-linecap="round" opacity=".2" fill="none"/>' +
    '<g fill="#3B5A60"><path d="M210 150 L260 128 L280 160 L236 176 Z"/><path d="M1060 520 L1120 506 L1130 540 L1076 552 Z"/><path d="M700 70 L744 58 L752 84 Z"/><path d="M420 560 L470 552 L466 584 L428 586 Z"/><path d="M1260 230 L1300 220 L1306 250 Z"/></g>' +
  '</svg>';
}
function duckSVG() {
  return '<svg viewBox="0 0 120 100" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:100%;overflow:visible">' +
    '<ellipse cx="62" cy="90" rx="52" ry="8" fill="#CFE6E4" opacity=".35"/>' +
    '<path d="M14 62 C10 40 30 34 50 44 C60 48 80 46 96 40 C110 36 116 52 108 66 C98 84 70 90 44 88 C26 86 16 76 14 62 Z" fill="#F4B740" stroke="#0B2A30" stroke-width="4"/>' +
    '<circle cx="34" cy="30" r="22" fill="#F4B740" stroke="#0B2A30" stroke-width="4"/>' +
    '<path d="M12 30 L-8 34 L12 40 Z" fill="#E07A3A" stroke="#0B2A30" stroke-width="3.5" stroke-linejoin="round"/>' +
    '<circle cx="28" cy="25" r="4.5" fill="#061A1F"/><circle cx="29.5" cy="23.5" r="1.5" fill="#fff"/>' +
    '<path d="M62 56 C72 64 86 62 92 54" stroke="#D99A1E" stroke-width="5" fill="none" stroke-linecap="round"/>' +
  '</svg>';
}
function houseSVG() {
  return '<svg viewBox="0 0 640 700" xmlns="http://www.w3.org/2000/svg">' +
    '<rect x="560" y="-8" width="70" height="78" rx="10" fill="#0B1418"/><rect x="556" y="-14" width="78" height="14" rx="7" fill="#1E2A2E"/>' +
    '<rect x="572" y="70" width="46" height="12" fill="#1E2A2E"/>' +
    '<rect x="0" y="80" width="640" height="620" fill="#C9A577"/>' +
    '<rect x="0" y="80" width="640" height="34" fill="#A9855A"/>' +
    '<rect x="0" y="640" width="640" height="60" fill="#B8935F"/>' +
    '<rect x="44" y="250" width="186" height="190" rx="6" fill="#F4B740" opacity=".9"/>' +
    '<rect x="44" y="250" width="186" height="190" rx="6" fill="none" stroke="#5A4228" stroke-width="10"/>' +
    '<g stroke="#2A1E12" stroke-width="7"><line x1="90" y1="250" x2="90" y2="440"/><line x1="137" y1="250" x2="137" y2="440"/><line x1="184" y1="250" x2="184" y2="440"/><line x1="44" y1="345" x2="230" y2="345"/></g>' +
    '<rect x="263" y="138" width="234" height="562" fill="#5A4228"/>' +
    '<rect x="270" y="146" width="220" height="554" fill="#061A1F"/>' +
    '<rect x="270" y="146" width="220" height="554" fill="#F4B740" opacity=".12"/>' +
    '<circle cx="530" cy="190" r="14" fill="#F4B740"/><circle cx="530" cy="190" r="40" fill="#F4B740" opacity=".22"/>' +
    '<path d="M70 520 L120 600 M520 470 L560 560 L548 610" stroke="#A9855A" stroke-width="5" fill="none" stroke-linecap="round"/>' +
    '<g id="door"><rect x="270" y="146" width="220" height="554" fill="#0B4F57"/>' +
      '<rect x="296" y="176" width="168" height="220" rx="8" fill="none" stroke="#0F7C86" stroke-width="10"/>' +
      '<rect x="296" y="430" width="168" height="230" rx="8" fill="none" stroke="#0F7C86" stroke-width="10"/>' +
      '<circle cx="460" cy="420" r="12" fill="#F4B740"/></g>' +
  '</svg>';
}
function lampSVG() {
  return '<svg viewBox="0 0 260 600" xmlns="http://www.w3.org/2000/svg">' +
    '<defs><linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F4B740" stop-opacity=".34"/><stop offset="1" stop-color="#F4B740" stop-opacity="0"/></linearGradient></defs>' +
    '<polygon points="176,58 214,58 300,600 90,600" fill="url(#cone)"/>' +
    '<rect x="44" y="40" width="12" height="560" fill="#0B2A30"/>' +
    '<path d="M50 46 Q50 20 120 24 L196 30" stroke="#0B2A30" stroke-width="10" fill="none"/>' +
    '<rect x="170" y="28" width="52" height="20" rx="8" fill="#0B2A30"/><rect x="176" y="44" width="40" height="10" rx="4" fill="#FFE3A3"/>' +
    '<circle cx="196" cy="50" r="38" fill="#F4B740" opacity=".28"/>' +
  '</svg>';
}
function combiSVG() {
  return '<svg viewBox="0 0 640 330" xmlns="http://www.w3.org/2000/svg">' +
    '<ellipse cx="320" cy="324" rx="300" ry="12" fill="#061A1F" opacity=".45"/>' +
    '<path d="M70 70 Q84 30 140 28 L596 28 Q624 28 626 60 L630 272 Q630 286 616 286 L30 286 Q14 286 14 270 L14 196 Q16 150 40 128 Z" fill="#F2F6F5"/>' +
    '<path d="M14 214 L630 214 L630 240 L14 240 Z" fill="#F4B740"/>' +
    '<path d="M14 244 L630 244 L630 252 L14 252 Z" fill="#0F7C86"/>' +
    '<path d="M48 128 L86 62 Q94 48 112 48 L150 48 L150 134 Z" fill="#123A42"/>' +
    '<path d="M64 120 L96 66 L112 66" stroke="#CFE6E4" stroke-width="6" opacity=".5" fill="none" stroke-linecap="round"/>' +
    '<rect x="88" y="52" width="64" height="24" rx="4" fill="#F2F6F5"/><text x="120" y="70" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-weight="900" font-size="14" fill="#0B2A30">CENTRO</text>' +
    '<g fill="#123A42"><rect x="170" y="48" width="96" height="86" rx="8"/><rect x="280" y="48" width="96" height="86" rx="8"/><rect x="390" y="48" width="96" height="86" rx="8"/><rect x="500" y="48" width="104" height="86" rx="8"/></g>' +
    '<path d="M186 60 L214 60" stroke="#CFE6E4" stroke-width="5" opacity=".4" stroke-linecap="round"/><path d="M406 60 L440 60" stroke="#CFE6E4" stroke-width="5" opacity=".4" stroke-linecap="round"/>' +
    '<path d="M276 148 L276 284 M386 148 L386 284" stroke="#B9C9C8" stroke-width="4"/>' +
    '<rect x="16" y="168" width="22" height="26" rx="6" fill="#FFE3A3"/>' +
    '<rect x="6" y="262" width="60" height="22" rx="8" fill="#0B2A30"/><rect x="600" y="262" width="36" height="22" rx="8" fill="#0B2A30"/>' +
    '<g id="cw1"><circle cx="140" cy="280" r="46" fill="#061A1F"/><circle cx="140" cy="280" r="22" fill="#9FB4B3"/><path d="M140 262 L140 298 M122 280 L158 280" stroke="#061A1F" stroke-width="6"/></g>' +
    '<g id="cw2"><circle cx="500" cy="280" r="46" fill="#061A1F"/><circle cx="500" cy="280" r="22" fill="#9FB4B3"/><path d="M500 262 L500 298 M482 280 L518 280" stroke="#061A1F" stroke-width="6"/></g>' +
  '</svg>';
}
function crownSVG() {
  return '<svg viewBox="0 0 380 290" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:100%;overflow:visible">' +
    '<path d="M20 280 C40 200 30 150 70 90 C80 150 100 170 120 120 C128 60 150 20 170 0 C186 60 200 110 220 70 C240 30 262 40 270 10 C282 80 300 140 330 110 C346 170 350 230 366 280 Z" fill="#6FA3A3" opacity=".92"/>' +
    '<path d="M60 280 C76 220 80 190 100 160 C110 200 130 210 150 170 C160 120 176 90 190 60 C200 120 220 150 240 120 C256 160 280 190 300 170 C310 220 320 250 330 280 Z" fill="#CFE6E4" opacity=".55"/>' +
  '</svg>';
}
function citySVG() {
  const r = rng(7);
  let s = '<svg viewBox="0 0 5000 420" width="5000" height="420" xmlns="http://www.w3.org/2000/svg">' +
    '<path d="M0 210 C300 100 520 120 800 180 C1100 70 1400 90 1700 160 C2000 80 2300 100 2600 170 C2900 70 3200 100 3500 160 C3800 80 4100 110 4400 170 C4600 120 4800 110 5000 150 L5000 420 L0 420 Z" fill="#0B4F57" opacity=".85"/>';
  let x = 0, win = '';
  while (x < 5000) {
    const w = 90 + r() * 120, h = 110 + r() * 170, y = 420 - h;
    s += '<rect x="' + x.toFixed(0) + '" y="' + y.toFixed(0) + '" width="' + w.toFixed(0) + '" height="' + h.toFixed(0) + '" fill="#0B2A30" opacity=".7"/>';
    if (r() < .45) s += '<rect x="' + (x + w * .55).toFixed(0) + '" y="' + (y - 22).toFixed(0) + '" width="28" height="24" rx="4" fill="#0B2A30" opacity=".7"/>';
    for (let wy = y + 24; wy < 400; wy += 46) for (let wx = x + 16; wx < x + w - 24; wx += 40)
      if (r() < .22) win += '<rect x="' + wx.toFixed(0) + '" y="' + wy.toFixed(0) + '" width="18" height="18" fill="#F4B740" opacity="' + (.45 + r() * .4).toFixed(2) + '"/>';
    x += w + 6 + r() * 16;
  }
  return s + win + '</svg>';
}
function stainSVG() {
  return '<svg viewBox="0 0 400 760" xmlns="http://www.w3.org/2000/svg">' +
    '<g fill="#4F6E62" opacity=".88">' +
      '<path d="M150 330 C170 318 196 326 192 346 C210 352 206 378 186 376 C182 396 156 392 158 372 C138 370 136 342 150 330 Z"/>' +
      '<path d="M226 376 C246 366 262 380 254 398 C270 410 252 430 236 418 C222 430 206 412 216 398 C204 386 214 372 226 376 Z"/>' +
      '<path d="M136 430 C150 424 162 434 156 446 C166 456 150 468 140 458 C128 464 120 448 130 442 Z"/>' +
      '<circle cx="250" cy="456" r="12"/><circle cx="174" cy="456" r="8"/><circle cx="206" cy="318" r="7"/>' +
      '<ellipse cx="236" cy="216" rx="14" ry="10"/><circle cx="166" cy="232" r="6"/>' +
      '<path d="M150 560 C162 552 178 560 172 574 C178 588 160 594 152 582 C140 584 138 566 150 560 Z"/><circle cx="242" cy="600" r="10"/>' +
    '</g></svg>';
}


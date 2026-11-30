// Personaje de marca de Red Vecinal Ixtapaluca: vecina o vecino animado, con chaleco de la Red y cinta métrica.
// Paleta: TEAL #0F7C86, TEAL_D #0B4F57, INK #0B2A30, INK2 #061A1F, AMBER #F4B740, OFF #F2F6F5.
// viewBox 0 0 400 760. Ids con prefijo p- para animar (p-head, p-armL, p-armR, p-legL, p-legR, p-eyes, p-pupL, p-pupR,
// p-brows, p-mouth, p-mouthO, p-strip). Pivotes: hombros (128,312) y (272,312); caderas (169,470) y (231,470); cuello (200,290). Pies en y ~680.
window.personajeSVG = function (opts) {
  opts = opts || {};
  var tipo = opts.tipo || 'vecina';
  var tape = opts.tapeLen == null ? 70 : opts.tapeLen;
  var skin = tipo === 'vecina' ? '#C68A5E' : '#A8714A';
  var skinD = tipo === 'vecina' ? '#A9704A' : '#8C5A38';
  var hair = '#2A1A12', ink = '#0B2A30', ink2 = '#061A1F', teal = '#0F7C86', tealD = '#0B4F57', amber = '#F4B740', off = '#F2F6F5';
  var pants = tipo === 'vecina' ? '#1D3D4A' : '#24343B';
  var ticks = '';
  for (var x = 380; x < 372 + tape - 4; x += 9) {
    ticks += '<line x1="' + x + '" y1="463" x2="' + x + '" y2="' + ((x - 380) % 27 === 0 ? 472 : 468) + '" stroke="' + ink + '" stroke-width="2"/>';
  }
  var leg = function (id, cx, shoeDx) {
    return '<g id="' + id + '">' +
      '<rect x="' + (cx - 27) + '" y="452" width="54" height="205" rx="24" fill="' + pants + '"/>' +
      '<path d="M' + (cx - 34 + shoeDx) + ' 667 Q' + (cx - 36 + shoeDx) + ' 645 ' + (cx - 4 + shoeDx) + ' 645 L' + (cx + 22 + shoeDx) + ' 647 Q' + (cx + 50 + shoeDx) + ' 653 ' + (cx + 46 + shoeDx) + ' 671 Z" fill="' + off + '" stroke="' + ink + '" stroke-width="4" stroke-linejoin="round"/>' +
      '<rect x="' + (cx - 38 + shoeDx) + '" y="667" width="' + 88 + '" height="13" rx="6.5" fill="' + teal + '" stroke="' + ink + '" stroke-width="3.5"/>' +
    '</g>';
  };
  var hairBack = tipo === 'vecina'
    ? '<g id="p-pony"><ellipse cx="284" cy="132" rx="30" ry="52" transform="rotate(18 284 132)" fill="' + hair + '"/><circle cx="268" cy="98" r="11" fill="' + amber + '" stroke="' + ink + '" stroke-width="3"/></g>' +
      '<path d="M126 178 Q114 74 200 70 Q288 74 276 178 Q268 116 200 110 Q134 116 126 178 Z" fill="' + hair + '"/>'
    : '<path d="M130 168 Q122 84 200 80 Q280 84 272 168 Q262 118 200 114 Q140 118 130 168 Z" fill="' + hair + '"/>';
  var hairFront = tipo === 'vecina'
    ? '<path d="M132 150 Q150 92 214 96 Q262 100 272 150 Q244 122 206 124 Q176 126 160 140 Q146 150 132 150 Z" fill="' + hair + '"/>'
    : '<path d="M128 136 Q128 74 200 72 Q272 74 272 136 Q200 124 128 136 Z" fill="' + amber + '" stroke="' + ink + '" stroke-width="3.5"/>' +
      '<path d="M196 132 Q262 120 304 140 Q300 152 284 152 Q240 140 196 142 Z" fill="#D99A1E" stroke="' + ink + '" stroke-width="3.5" stroke-linejoin="round"/>' +
      '<circle cx="200" cy="74" r="6" fill="' + tealD + '"/>' +
      '<text x="196" y="116" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-weight="900" font-size="22" fill="' + ink + '">RV</text>';
  var extras = tipo === 'vecina'
    ? '<circle cx="131" cy="196" r="8" fill="none" stroke="' + amber + '" stroke-width="4"/><circle cx="269" cy="196" r="8" fill="none" stroke="' + amber + '" stroke-width="4"/>'
    : '';
  return '' +
  '<svg viewBox="0 0 400 760" xmlns="http://www.w3.org/2000/svg" overflow="visible">' +
    '<ellipse id="p-shadow" cx="200" cy="693" rx="118" ry="14" fill="' + ink2 + '" opacity=".35"/>' +
    '<g id="p-all">' +
      leg('p-legL', 169, -8) + leg('p-legR', 231, 8) +
      '<g id="p-torso">' +
        '<path d="M130 300 Q200 282 270 300 L282 482 Q200 498 118 482 Z" fill="' + off + '"/>' +
        '<path d="M130 300 Q160 292 182 292 L178 488 Q142 486 118 482 Z" fill="' + teal + '"/>' +
        '<path d="M270 300 Q240 292 218 292 L222 488 Q258 486 282 482 Z" fill="' + teal + '"/>' +
        '<rect x="123" y="408" width="56" height="18" fill="' + amber + '"/><rect x="221" y="408" width="56" height="18" fill="' + amber + '"/>' +
        '<circle cx="153" cy="346" r="18" fill="' + amber + '" stroke="' + tealD + '" stroke-width="3"/>' +
        '<text x="153" y="352" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-weight="900" font-size="15" fill="' + ink + '">RV</text>' +
        '<path d="M184 292 L200 318 L216 292 Z" fill="' + skin + '"/>' +
      '</g>' +
      '<g id="p-head"><g transform="translate(0 20)">' +
        '<rect x="183" y="236" width="34" height="46" rx="12" fill="' + skinD + '"/>' +
        hairBack +
        '<ellipse cx="131" cy="178" rx="14" ry="17" fill="' + skin + '"/><ellipse cx="269" cy="178" rx="14" ry="17" fill="' + skin + '"/>' +
        '<ellipse cx="200" cy="170" rx="70" ry="80" fill="' + skin + '"/>' +
        extras +
        hairFront +
        '<ellipse cx="160" cy="204" rx="13" ry="8" fill="#E07A5F" opacity=".4"/><ellipse cx="240" cy="204" rx="13" ry="8" fill="#E07A5F" opacity=".4"/>' +
        '<g id="p-eyes">' +
          '<ellipse cx="176" cy="176" rx="12.5" ry="15" fill="#FFFFFF"/><g id="p-pupL"><circle cx="178" cy="179" r="7.5" fill="' + ink2 + '"/><circle cx="180.5" cy="175.5" r="2.6" fill="#FFFFFF"/></g>' +
          '<ellipse cx="224" cy="176" rx="12.5" ry="15" fill="#FFFFFF"/><g id="p-pupR"><circle cx="226" cy="179" r="7.5" fill="' + ink2 + '"/><circle cx="228.5" cy="175.5" r="2.6" fill="#FFFFFF"/></g>' +
        '</g>' +
        '<g id="p-brows">' +
          '<path d="M161 152 Q175 144 189 151" stroke="' + hair + '" stroke-width="6" stroke-linecap="round" fill="none"/>' +
          '<path d="M211 151 Q225 144 239 152" stroke="' + hair + '" stroke-width="6" stroke-linecap="round" fill="none"/>' +
        '</g>' +
        '<path d="M197 186 Q193 198 201 200" stroke="' + skinD + '" stroke-width="4" stroke-linecap="round" fill="none"/>' +
        '<g id="p-mouth"><path d="M178 212 Q200 238 222 212 Q200 220 178 212 Z" fill="#5A1F1A"/><path d="M188 224 Q200 232 212 224 Q200 220 188 224 Z" fill="#E07A5F"/></g>' +
        '<g id="p-mouthO" opacity="0"><ellipse cx="200" cy="220" rx="10" ry="13" fill="#5A1F1A"/></g>' +
      '</g></g>' +
      '<g id="p-armL">' +
        '<path d="M130 314 L106 398" stroke="' + off + '" stroke-width="36" stroke-linecap="round"/>' +
        '<path d="M106 400 L96 476" stroke="' + skin + '" stroke-width="27" stroke-linecap="round"/>' +
        '<circle cx="95" cy="488" r="19" fill="' + skin + '"/>' +
      '</g>' +
      '<g id="p-armR">' +
        '<path d="M270 314 L294 396" stroke="' + off + '" stroke-width="36" stroke-linecap="round"/>' +
        '<path d="M294 398 L314 452" stroke="' + skin + '" stroke-width="27" stroke-linecap="round"/>' +
        '<g id="p-tape">' +
          '<g id="p-strip"><rect x="372" y="460" width="' + tape + '" height="15" fill="' + amber + '" stroke="#B9851C" stroke-width="2"/>' + ticks +
          '<rect x="' + (370 + tape) + '" y="455" width="7" height="25" rx="2" fill="' + ink + '"/></g>' +
          '<rect x="312" y="432" width="62" height="56" rx="16" fill="' + teal + '" stroke="' + tealD + '" stroke-width="3.5"/>' +
          '<circle cx="343" cy="460" r="15" fill="' + off + '"/><circle cx="343" cy="460" r="5" fill="' + ink + '"/>' +
        '</g>' +
        '<circle cx="318" cy="468" r="19" fill="' + skin + '"/>' +
      '</g>' +
    '</g>' +
  '</svg>';
};

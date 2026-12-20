// Independent artwork for the first Osmo 360. No photographic texture inputs.
import sharp from 'sharp'

const out = 'output/dji/osmo-360-'
const size = 1024
const pixels = Buffer.alloc(3 * size * size)
const bell = v => Math.exp(-v * v)
const step = t => Math.min(1, Math.max(0, t))
// Radial falloff, internal stops and off-axis ghosts under the physical dome.
// The actual specular reflections follow the viewer and studio lighting.
for (let i = 0; i < size * size; i++) {
  const x = ((i % size + .5) * 2 - size) / size
  const y = ((Math.floor(i / size) + .5) * 2 - size) / size
  const r = Math.hypot(x, y), side = x * .87 + y * .5
  const cell = Math.hypot(x + .008, y - .019)
  const stop = step((.665 - cell) * 135) * step((cell - .617) * 120)
  const edge = bell((r - .73) / .125) * step((x + .04) * 4)
  const haze = (bell((x + .69) / .39) * bell((y + .47) / .48)
    + .24 * bell((x + .35) / .48) * bell((y + .25) / .5)) * step((r - .07) * 6)
  const green = bell((r - .407) / .115) * step(-side * 1.8)
    + .31 * bell((r - .24) / .08) * step(-x * 4)
  const inner = .37 * bell((r - .35) / .009) + .21 * bell((r - .56) / .016)
  const pupil = Math.hypot(x + .013, y + .003)
  const ghost = bell((pupil - .083) / .006) * (.32 + 1.4 * Math.abs(side) / .09)
    + bell((pupil - .041) / .003) + .53 * bell((pupil - .025) / .004)
  const glint = bell((x + .033) / .023) * bell((y + .022) / .028)
    + .26 * bell((x + .14) / .041) * bell((y + .079) / .056)
  const rim = 6 + (6 + 6 * Math.cos(13 * r)) * (1 - r)
  const components = [
    rim + 75*stop + 35*edge + 121*haze + 24*green + 30*inner + 110*ghost + 157*glint,
    rim + 3 + 87*stop + 67*edge + 182*haze + 53*green + 63*inner + 155*ghost + 166*glint,
    rim + 5 + 87*stop + 67*edge + 171*haze + 36*green + 55*inner + 142*ghost + 106*glint,
  ]
  for (let k = 0; k < 3; k++) pixels[3*i+k] = Math.round(Math.min(255, components[k]))
}
await sharp(pixels, { raw: { width: size, height: size, channels: 3 } }).png().toFile(out + 'ar.png')

let seed = 360
function random() {
  seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0
  return seed / 4294967296
}

// Cylindrical horizon with ridges at several depths and fine water reflections.
function ridge(heights, colour, detail) {
  let noise = 0, curve = 'M0 750'
  for (let x = 0; x < 1332; x += 2) {
    const k = x * (heights.length - 1) / 1332
    const j = Math.floor(k)
    noise = noise * .86 + (random() - .5) * detail
    const y = Math.round(heights[j] * (j+1-k) + heights[j+1] * (k-j) + noise)
    curve += 'L' + x + ' ' + y
  }
  return '<path fill="' + colour + '" d="' + curve + ' L1332 750Z"/>'
}
const land = [
  ridge([45,126,184,271,248,298,304,351,320,340,231,160,15,0], '#b3d5e7', 11),
  ridge([69,159,220,292,263,317,299,365,320,359,264,182,92,0], '#6988a3', 9),
  ridge([82,215,265,313,370,369,414,432,405,337,290,181,130,42,0], '#374e70', 17),
  ridge([94,238,300,353,393,438,460,503,479,399,315,148,125,102,54], '#213955', 12),
  ridge([365,452,466,503,516,520,473,350,282,-80,-100], 'url(#rocks)', 13),
]
let detail = ''
for (let i = 0; i < 2100; i++) {
  const x = random() * 1330, y = random() * 730
  if (x > 886 && y > 408 - Math.pow((x-875)/25, 2) * 2.17) {
    const w = random()*13 + 1
    detail += `<path d="M${x} ${y}l${w} -${w*1.3}l${w*.35} ${w*.4}z" fill="${i%3 ? '#dcc49a' : '#213120'}" opacity=".31"/>`
  }
}
for (let i = 0; i < 3500; i++) {
  const x = random()*1332, y = 411+random()*343
  detail += `<path d="M${x} ${y}l${random()*50+1} ${(600-x)/108}" stroke="${i%3 ? '#c3ffff' : '#042938'}" stroke-width="${random()*3.3}" opacity="${random()*.29}" clip-path="url(#lake)"/>`
}
const art = `<svg xmlns="http://www.w3.org/2000/svg" width="1332" height="752">
<defs>
  <linearGradient id="sky" x1="0" y1=".6" x2=".56" y2=".08"><stop stop-color="#ebf9ff"/><stop offset=".44" stop-color="#73b5ec"/><stop offset="1" stop-color="#1e5dc1"/></linearGradient>
  <linearGradient id="rocks" x2=".6" y2="1"><stop stop-color="#7f552b"/><stop offset=".56" stop-color="#665038"/><stop offset="1" stop-color="#263523"/></linearGradient>
  <linearGradient id="water" x2=".55" y2="1"><stop stop-color="#0e3d43"/><stop offset=".61" stop-color="#056580"/><stop offset="1" stop-color="#00bed5"/></linearGradient>
  <linearGradient id="sup" x1="0" x2=".9" y2=".7"><stop stop-color="#0194bc"/><stop offset="1" stop-color="#004585"/></linearGradient>
  <pattern id="tread" width="10" height="8" patternUnits="userSpaceOnUse"><path d="M0 0L5 8L10 0" fill="none" stroke="#aedce6" stroke-width="1.5"/></pattern>
  <path id="surface" d="M0 368Q543 679 1026 426Q1235 310 1332 207V752H0Z"/>
  <clipPath id="lake"><use href="#surface"/></clipPath>
  <linearGradient id="vest" x2="1" y2=".4"><stop stop-color="#252535"/><stop offset=".2" stop-color="#ea7147"/><stop offset=".85" stop-color="#d44220"/><stop offset="1" stop-color="#612f2c"/></linearGradient>
</defs>
<path fill="url(#sky)" d="M0 0H1332V752H0Z"/>
${land.join('')}
<use href="#surface" fill="url(#water)" stroke="#e4d4ba" stroke-width="8"/>
${detail}
<g>
  <path d="M-120 763Q643 408 1440 776Z" fill="url(#sup)" stroke="#c8d9ec" stroke-width="7"/>
  <path d="M0 719L237 752H31Z M161 687L389 748L327 700L491 752H351Z" fill="#d8eaf7"/>
  <path d="M265 708L584 587H719L1028 700L911 752H334Z" fill="url(#tread)" opacity=".55"/>
  <path d="M341 680Q687 757 1013 672 M416 647Q673 717 923 635 M485 620Q688 670 851 615" stroke-width="15" fill="none" stroke="#082345"/>
  <path d="M341 676Q687 753 1013 668 M416 643Q673 713 923 631 M485 616Q688 666 851 611" stroke-width="8" fill="none" stroke="#e5302d"/>
  <ellipse cx="632" cy="611" rx="89" ry="10" fill="#06354a" opacity=".82"/>
  <path d="M591 598L611 491L615 421L685 414L707 600L721 607L720 612H682L658 488L641 470L630 507L614 611H573V604Z" fill="#c38c6a"/>
  <path d="M615 410L681 405L705 504L667 509L648 453L633 514L595 512Z" fill="#0f2132"/>
  <path d="M629 340L623 305L651 301L658 332L704 341L673 429H613L603 365L573 383L548 351L554 340L575 360L612 332Z" fill="#c28962"/>
  <path d="M619 332Q640 344 666 330L695 338L684 424L611 424L601 349Z" fill="url(#vest)"/>
  <path d="M617 340L632 392L655 399L676 337 M606 394L685 401" stroke="#152531" stroke-width="11" fill="none"/>
  <circle cx="638" cy="300" r="21" fill="#bc825a"/>
  <path d="M617 310Q604 270 647 276L676 287L626 289Z" fill="#081529"/>
  <path d="M626 295L658 292L656 301L632 302Z" fill="#11253a"/>
  <path d="M696 343L681 401L655 406" stroke-width="15" stroke-linecap="round" stroke="#c88f70" fill="none"/>
  <path d="M537 339L899 489" stroke-width="8" stroke="#142333"/>
  <path d="M893 485L980 499L957 552L884 499Z" fill="#2c96cf"/>
  <circle cx="555" cy="346" r="8" fill="#f8c49a"/><circle cx="669" cy="397" r="9" fill="#dda17d"/>
</g>
<g fill="white" font-family="Arial,sans-serif" font-size="62" font-weight="bold" stroke-linejoin="round">
  <path d="M29 43L42 30H91V112H29Z"/><text x="32" y="91" font-size="38" fill="#2a4f71">SD</text>
  <text x="112" y="97" textLength="161">3h15m</text>
  <rect x="1188" y="35" width="99" height="62" rx="9" stroke="white" stroke-width="6" fill="none"/>
  <path d="M1295 52h9v29h-9z"/><text x="1236" y="82" font-size="42" text-anchor="middle">100</text>
  <circle cx="1110" cy="67" r="25"/><path d="M1068 46Q1047 67 1068 88M1051 34Q1020 67 1051 100" stroke="white" stroke-width="6" fill="none"/>
  <rect x="34" y="338" width="98" height="72" rx="14"/><path d="M67 356l40 18-40 19Z" fill="#273c53"/>
  <path d="M1194 355h99m-99 38h99" stroke="white" stroke-width="9"/><circle cx="1223" cy="355" r="12"/><circle cx="1260" cy="393" r="12"/>
  <g stroke="white" stroke-width="6" fill="none"><circle cx="74" cy="676" r="38"/><ellipse cx="74" cy="676" rx="18" ry="38"/><path d="M36 676h76M1200 663a43 40 0 0 1 79-5M1282 685a43 40 0 0 1-79 5"/></g>
  <path d="M1252 658L1290 664L1283 629ZM1229 688L1192 683L1195 719Z"/>
  <text x="666" y="702" text-anchor="middle" stroke="#06192e" stroke-width="10">8K30/UW</text>
  <text x="666" y="702" text-anchor="middle">8K30/UW</text>
</g>
</svg>`
await sharp(Buffer.from(art)).png().toFile(out + 'view.png')

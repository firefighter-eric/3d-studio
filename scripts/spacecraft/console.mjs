// Original illustrations shared by the control room and the webcast sets. An explicit simulation
// caption distinguishes the invented display content from real flight data.
import sharp from 'sharp'

const ink = '#182635', cyan = '#158696', gold = '#cb7a2c', paper = '#e4edef'
const type = (x,y,label,size=20,fill=ink) =>
  '<text x="'+x+'" y="'+y+'" font-size="'+size+'" fill="'+fill+'">'+label+'</text>'
const rect = (x,y,w,h,c) => '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+c+'"/>'
const path = (d,stroke,w=2) => '<path fill="none" stroke-width="'+w+'" stroke="'+stroke+'" d="'+d+'"/>'
const repeat = (n,draw) => Array.from({length:n}, (_,i) => draw(i)).join('')
const dot = (x,y,r,c) => '<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'"/>'

function profile(col) {
  const line = j => 'M' + repeat(80, i => {
    const x=i/79
    return (i?' L':'')+(38+688*x)+' '+(320-116*Math.sin(Math.PI*x)**(1+col)
      -37*j+Math.sin(x*18+j)*Math.sin(x*8)*7)
  })
  return repeat(12,k=>rect(39+k*62,90,2,242,'#c5d3db')) +
    repeat(8,k=>rect(39,90+k*34,684,2,'#c5d3db')) +
    [ink,cyan,gold].map((colour,j) => path(line(j),colour,4)).join('') +
    repeat(3,j=>dot(38+228*j,379,7,[ink,cyan,gold][j])+type(58+228*j,386,['ASCENT','COAST','RETURN'][j]))
}

function orbiter() {
  return rect(12,63,744,356,ink) + dot(384,240,145,'#224368') +
    repeat(9,k => '<ellipse cx="384" cy="240" rx="'+(144*Math.cos(k*.174))+'" ry="145" stroke="#447194" fill="none"/>') +
    repeat(9,k => path('M'+(384-145*Math.cos((k-4)*.284))+' '+(240+145*Math.sin((k-4)*.284))+'h'+(290*Math.cos((k-4)*.284)),'#447194',1)) +
    '<ellipse cx="384" cy="240" rx="319" ry="74" fill="none" stroke="#74dee5" stroke-width="3" transform="rotate(-22,384,240)"/>' +
    dot(614,106,9,'#f4c169') + type(563,391,'S43   /   V3',23,paper) +
    repeat(12,k=>dot(39+k*13,390,4,'#7fddca')+dot(39+k*13,403,4,'#9fcee7'))
}

function bars(row) {
  return repeat(7,k => {
    const y=96+44*k
    return type(27,y+15,['STAGE 1','BOOST','ENTRY','CATCH','STAGE 2','PAYLOAD','RETURN'][k]) +
      repeat(21,i=>rect(194+i*24,y,20,18,i < 13+6*Math.cos(row*6.4+k) ? (k===row?gold:cyan) : '#c5d3db')) +
      type(705,y+15,'0'+(1+k),17)
  })
}

function channel(i) {
  const title=['PROFILE','SEQUENCE','TRACK','VEHICLE','ORBIT','GUIDANCE','ARRAY','CAPTURE','RADIO'][i]
  return '<g transform="translate('+(768*(i%3))+','+(432*Math.floor(i/3))+')">'+
    rect(5,5,758,422,paper)+rect(12,13,744,46,ink)+
    type(31,45,'F16    /    '+title,25,paper)+type(554,44,'SIMULATION',21,'#91c6ce')+
    dot(727,35,8,'#72dfbb')+([0,5,6].includes(i) ? profile(i%3) : [2,4].includes(i) ? orbiter() : bars(i))+'</g>'
}

export async function consoleMap(folder) {
  const plate = folder+'/mcc-simulation.jpg'
  const svg='<svg xmlns="http://www.w3.org/2000/svg" width="2304" height="1296" font-family="Arial, sans-serif" font-weight="600">'+
    rect(0,0,2304,1296,ink)+repeat(9,channel)+'</svg>'
  await sharp(Buffer.from(svg)).jpeg({quality:94, chromaSubsampling:'4:4:4'}).toFile(plate)
  return plate
}

// Match the six rows of independent key tops in on_air.py. Every legend
// has an equal cell width, including the ones on long keys.
export async function keyLegends(folder) {
  const labels = [
    ['Esc', ...Array.from({length:12}, (_,i) => 'F'+(i+1)), 'Ins', 'Del', 'On'],
    [...'`1234567890-=', 'Back'],
    ['Tab', ...'QWERTYUIOP[]', '\\'],
    ['Caps', ...'ASDFGHJKL', ';', "'", 'Enter'],
    ['Shift', ...'ZXCVBNM,./', 'Shift'],
    ['Ctrl', 'Fn', 'Alt', 'Cmd', '', 'Cmd', 'Alt', 'Fn', 'Ctrl'],
  ]
  const width=2048, height=768
  const svg='<svg xmlns="http://www.w3.org/2000/svg" width="'+width+'" height="'+height+'">'+
    rect(0,0,width,height,'#272c31')+
    '<g font-family="sans-serif" text-anchor="middle">'+
    labels.map((row,j)=>row.map((key,i)=>
      type(64+128*i,74+128*j,key,key.length>2?26:38,'#f0eeeb')).join('')).join('')+'</g></svg>'
  const plate=folder+'/webcast-legends.jpg'
  await sharp(Buffer.from(svg)).jpeg({quality:94,chromaSubsampling:'4:4:4'}).toFile(plate)
  return plate
}

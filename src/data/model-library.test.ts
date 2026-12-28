import { test } from 'node:test'
import assert from 'node:assert/strict'
import { existsSync } from 'node:fs'
import { assets } from './catalog'
import { SPACECRAFT } from '../spacecraft/specs'
import { pageTitle, readRoute, sections, tabLabels } from './navigation'
import type { Tab } from './navigation'
import { DEFAULT_MODEL_FILTERS, filterModels, libraryModels, modelFilterOptions, MODEL_BRANDS, MODEL_TYPES, MODEL_SOURCES, modelLibraryHash, readModelFilters } from './model-library'

test('the unified library includes each registered model once with a valid classification and local assets', () => {
  assert.deepEqual(new Set(libraryModels.map(model => model.id)), new Set(assets.map(model => model.id)))
  assert.equal(libraryModels.length, assets.length)
  for (const model of libraryModels) {
    assert.ok(Object.hasOwn(MODEL_BRANDS, model.brand), model.id)
    assert.ok(Object.hasOwn(MODEL_TYPES, model.type), model.id)
    assert.ok(Object.hasOwn(MODEL_SOURCES, model.source), model.id)
    for (const file of [model.preview, model.download].filter(Boolean)) assert.ok(existsSync(`public${file}`), `${model.id}: ${file}`)
  }
})

test('an original decorated fir is discoverable in nature without inheriting the basalt aliases', () => {
  for (const query of ['五米圣诞树', 'Christmas tree', '诺德曼冷杉', '5m', 'Xmas']) {
    const matches = filterModels({ ...DEFAULT_MODEL_FILTERS, query, type: 'nature', source: 'original' })
    assert.deepEqual(matches.map(m => m.id), ['christmas-tree-5m'])
    assert.equal(matches[0].triangles, 18458504)
  }
  assert.deepEqual(filterModels({ ...DEFAULT_MODEL_FILTERS, query: '岩石', type: 'nature' }).map(m => m.id), ['basalt'])
})

test('standalone ships can be filtered independently from their assembled rockets', () => {
  const ships = filterModels({ ...DEFAULT_MODEL_FILTERS, type: 'spacecraft' }).map(m => m.id)
  assert.ok(ships.includes('starship-hls') && ships.includes('its-spaceship'))
  assert.ok(!ships.includes('its-2016'))
  assert.deepEqual(filterModels({ ...DEFAULT_MODEL_FILTERS, query: 'ITS', type: 'rocket' }).map(m => m.id), ['its-2016'])
})

test('satellites have a shareable filter distinct from spacecraft and launchers', () => {
  const state = readModelFilters('#models?brand=spacex&type=satellite')
  assert.equal(modelLibraryHash(state), '#models?brand=spacex&type=satellite')
  const matches = filterModels(state)
  assert.ok(matches.some(m => m.id === 'starlink-tintin'))
  assert.ok(matches.every(m => m.type === 'satellite' && m.brand === 'spacex'))
})

test('Chinese, English, spelling variants and model aliases search across collections', () => {
  const search = (query: string) => filterModels({ ...DEFAULT_MODEL_FILTERS, query })
  const apple = filterModels({ ...DEFAULT_MODEL_FILTERS, brand: 'apple' })
  assert.ok(apple.length > 0)
  assert.deepEqual(new Set(search('苹果').map(m => m.id)), new Set([...apple.map(m => m.id), 'apple-park']))
  assert.deepEqual(search('苹果总部').map(m => m.id), ['apple-park'])
  assert.ok(!apple.some(m=>m.id==='apple-park'))
  for (const query of ['英伟达总部', 'NVIDIA Endeavor', '奋进大楼']) {
    assert.deepEqual(search(query).map(m => m.id), ['nvidia-endeavor'])
    assert.equal(filterModels({ ...DEFAULT_MODEL_FILTERS, brand: 'nvidia', query }).length, 0)
  }
  for (const query of ['Grasshopper','蚱蜢','草蜢','固定腿']) {
    assert.deepEqual(search(query).map(model => model.id), ['grasshopper'])
  }
  for (const query of ['F9R','F9R Dev 1','千米试飞']) {
    assert.deepEqual(search(query).map(model => model.id), ['f9r-dev1'])
  }
  assert.deepEqual(search('Falcon 9 Reusable').map(model => model.id), ['f9r-dev1', 'falcon-reusable-2011'])
  for (const query of ['Starhopper','星虫','星跳者']) {
    assert.deepEqual(search(query).map(model => model.id), ['starhopper', 'starhopper-nose'])
  }
  for (const query of ['尖顶星虫','Starhopper January','原型鼻锥']) {
    assert.deepEqual(search(query).map(model => model.id), ['starhopper-nose'])
  }
  for (const query of ['MK1','星舰马克一号','Starship MK 1']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-mk1'])
  }
  for (const query of ['SN5','星舰 SN5','Raptor SN27']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-sn5'])
  }
  for (const query of ['SN8','星舰 SN8','Starship SN8']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-sn8'])
  }
  for (const query of ['SN10','Starship SN10','星舰 SN10']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-sn10'])
  }
  for (const query of ['SN15','星舰 SN15','Starship SN15']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-sn15'])
  }
  for (const query of ['SN9','星舰 SN9','Starship SN9']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-sn9'])
  }
  for (const query of ['SN11','星舰 SN11','Starship SN11']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-sn11'])
  }
  for (const query of ['SN6','星舰 SN6','Raptor SN29']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-sn6'])
  }
  for (const query of ['S20','Booster 4','B4','星舰 S20','SN20','Starship 20','Ship 20','星舰20号','助推器4号']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-420'])
  }
  for (const query of ['S24','B7','IFT-1','IFT 1','IFT1','Booster 7','Starship 24','星舰 24号','星舰首飞']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-flight-1'])
  }
  for (const query of ['S25','B9','Booster 9','Starship 25','IFT-2','星舰次飞','星舰 25号']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-flight-2'])
  }
  for (const query of ['S30','Starship 30','IFT-5','星舰五飞','星舰 30号']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-v1'])
  }
  assert.deepEqual(search('星舰三代').map(model => model.id), ['starship-v3', 'starship-s39-1'])
  for (const query of ['S39','B19','IFT-12','IFT 12','IFT12','星舰 IFT 12','Starship 39','Booster 19']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-v3'])
  }
  for (const query of ['B12','Booster 12','助推器12号']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-v1', 'super-heavy'])
  }
  for (const query of ['回收后','超级重型 B12','回收助推器']) {
    assert.deepEqual(search(query).map(model => model.id), ['super-heavy'])
  }
  assert.deepEqual(search('Artemis').map(model => model.id), ['nasa-vab', 'starship-hls', 'dragon-xl'])
  for (const query of ['VAB', 'NASA KSC', '火箭装配大楼']) {
    assert.deepEqual(search(query).map(model => model.id), ['nasa-vab'])
  }
  for (const query of ['登月星舰','HLS','月球着陆器']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-hls'])
  }
  for (const query of ['火星运输整箭','42台猛禽','2016年IAC']) {
    assert.deepEqual(search(query).map(model => model.id), ['its-2016'])
  }
  for (const query of ['木星飞船','行星际飞船','双扇形太阳翼']) {
    assert.deepEqual(search(query).map(model => model.id), ['its-spaceship'])
  }
  for (const query of ['BFR2017','三角翼飞船','阿德莱德方案','BFS 2017']) {
    assert.deepEqual(search(query).map(model => model.id), ['bfr-2017'])
  }
  for (const query of ['BFR2018','绕月旅客','BFS 2018','dearMoon 2018']) {
    assert.deepEqual(search(query).map(model => model.id), ['bfr-2018'])
  }
  for (const query of ['在轨货龙','龙飞船一代','Dragon v1']) {
    assert.deepEqual(search(query).map(model => model.id), ['dragon-1'])
  }
  for (const query of ['Demo-2','奋进号','C206']) {
    assert.deepEqual(search(query).map(model => model.id), ['crew-dragon'])
  }
  for (const query of ['CRS-22','iROSA','C209']) {
    assert.deepEqual(search(query).map(model => model.id), ['cargo-dragon'])
  }
  for (const query of ['红龙','Red Dragon','火星着陆器']) {
    assert.deepEqual(search(query).map(model => model.id), ['red-dragon'])
  }
  for (const query of ['Dragon XL','近月货船','Gateway Logistics','龙飞船 XL']) {
    assert.deepEqual(search(query).map(model => model.id), ['dragon-xl'])
  }
  assert.deepEqual(search('Hawthorne').map(model => model.id), ['dragon-v2', 'hawthorne-mission-control'])
  assert.deepEqual(search('霍桑发布会').map(model => model.id), ['bfr-2018', 'dragon-v2'])
  for (const query of ['Dragon V2 2014','七座展示舱','霍桑发布会 2014']) {
    assert.deepEqual(search(query).map(model => model.id), ['dragon-v2'])
  }
  for (const query of ['DragonFly','悬停试验舱']) {
    assert.deepEqual(search(query).map(model => model.id), ['dragonfly'])
  }
  for (const query of ['Pad Abort','发射台逃逸','PAT 2015']) {
    assert.deepEqual(search(query).map(model => model.id), ['dragon-pad-abort'])
  }
  for (const query of ['Inspiration4','观景穹顶','Cupola']) {
    assert.deepEqual(search(query).map(model => model.id), ['dragon-cupola'])
  }
  for (const query of ['北极星黎明','Polaris Dawn','Skywalker']) {
    assert.deepEqual(search(query).map(model => model.id), ['dragon-polaris'])
  }
  for (const query of ['USDV','离轨飞行器','空间站离轨']) {
    assert.deepEqual(search(query).map(model => model.id), ['dragon-usdv'])
  }
  for (const query of ['MicroSat-2a','Tintin A','Tintin B','丁丁试验星']) {
    assert.deepEqual(search(query).map(model => model.id), ['starlink-tintin'])
  }
  for (const query of ['Starlink v0.9','星链 0.9','Starlink 2019-029']) {
    assert.deepEqual(search(query).map(model => model.id), ['starlink-v0-9'])
  }
  for (const query of ['Starlink 2019-074','星链 v1.0 量产星','Starlink L1']) {
    assert.deepEqual(search(query).map(model => model.id), ['starlink-v1'])
  }
  for (const query of ['DarkSat','Starlink 1130','减光试验星']) {
    assert.deepEqual(search(query).map(model => model.id), ['starlink-darksat'])
  }
  for (const query of ['VisorSat','Starlink 1436','遮阳试验星']) {
    assert.deepEqual(search(query).map(model => model.id), ['starlink-visorsat'])
  }
  for (const query of ['Starlink v1.5','LISL','激光星链']) {
    assert.deepEqual(search(query).map(model => model.id), ['starlink-v1-5'])
  }
  assert.deepEqual(search('Starlink V2 Mini').map(model => model.id).sort(), ['starlink-direct', 'starlink-v2-mini'])
  for (const query of ['F9-2','迷你星链']) {
    assert.deepEqual(search(query).map(model => model.id), ['starlink-v2-mini'])
  }
  for (const query of ['Starlink Direct to Cell','手机直连卫星','DTC','Starlink Mobile']) {
    assert.deepEqual(search(query).map(model => model.id), ['starlink-direct','starlink-mobile-2'])
  }
  for (const query of ['Starlink 7-9','Starlink Mobile V1','手机直连一代']) {
    assert.deepEqual(search(query).map(model => model.id), ['starlink-direct'])
  }
  for (const query of ['Starlink V3','第三代星链','Starlink 3.0','星链3.0']) {
    assert.deepEqual(search(query).map(model => model.id), ['starlink-v3', 'starlink-group-31-3'])
  }
  for (const query of ['Starlink Mobile V2','Starlink Direct to Cell V2','DTC V2','Mobile Gen2','星链直连二代']) {
    assert.deepEqual(search(query).map(model => model.id), ['starlink-mobile-2'])
  }
  for (const query of ['Starlink V2.0','Starlink Full Size','星链 2.0','星链二代全尺寸','星舰版星链']) {
    assert.deepEqual(search(query).map(model => model.id), ['starlink-v2'])
  }
  for (const query of ['Falcon X', '猎鹰 X', 'FalconX', '猎鹰X']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-x', 'falcon-x-heavy'])
  }
  for (const query of ['Falcon X single core','猎鹰 X 单芯']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-x'])
  }
  for (const query of ['Falcon X Heavy','猎鹰 X 重型','FXH']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-x-heavy'])
  }
  for (const query of ['Falcon XX','猎鹰 XX','猎鹰XX','FXX']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-xx'])
  }
  for (const query of ['猎鹰九号单机','Falcon 9 single Merlin 2','单发梅林二号']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-9-merlin-2'])
  }
  for (const query of ['猎鹰九号重型三机','Falcon 9 Heavy M2','F9H M2']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-9-heavy-merlin-2'])
  }
  for (const query of ['猎鹰九号2010九机','黑裙九机','Falcon 9 study M1D']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-9-2010-study'])
  }
  for (const query of ['猎鹰9重型27机','F9H 1D','黑裙三芯']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-9-heavy-2010-study'])
  }
  for (const query of ['星链模拟载荷','Starlink simulator','Starlink dummy','星舰模拟卫星']) {
    assert.deepEqual(search(query).map(model => model.id), ['starlink-simulator'])
  }
  for (const query of ['全回收猎鹰','Reusable Falcon 9 2011','二级回收设想']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-reusable-2011'])
  }
  for (const query of ['哈利法塔', '迪拜塔', 'Burj Khalifa', 'Khalif', 'Burj Dubai']) {
    assert.deepEqual(search(query).map(model => model.id), ['burj-khalifa'])
  }
  for (const query of ['帆船酒店', '阿拉伯塔', 'Burj Al Arab', 'Burj-Al-Arab', 'Jumeirah Dubai']) {
    assert.deepEqual(search(query).map(model => model.id), ['burj-al-arab'])
  }
  for (const query of ['Dubai', '迪拜']) {
    const ids = search(query).map(model => model.id)
    assert.ok(ids.includes('burj-khalifa') && ids.includes('burj-al-arab'))
  }
  for (const query of ['空中逃逸试验','In-flight Abort','C205','B1046.4','IFA','ifa','Dragon IFA']) {
    assert.deepEqual(search(query).map(model => model.id), ['dragon-inflight-abort'])
  }
  assert.deepEqual(search('PEZ').map(model => model.id), ['starship-flight-10', 'starship-s24-2', 'starship-s43-1', 'starship-pez-dispenser'])
  for (const query of ['S37','Starship 37','IFT-10','星舰十飞','星舰二代']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-flight-10'])
  }
  for (const query of ['BN3','Booster 3','超级重型 B3','助推器3号']) {
    assert.deepEqual(search(query).map(model => model.id), ['super-heavy-b3'])
  }
  // Across brands, B3 is also a prefix of the NVIDIA B300 family.
  assert.deepEqual(search('B3').filter(m => m.brand === 'spacex').map(m => m.id), ['super-heavy-b3'])
  assert.ok(search('B3').some(m => m.id === 'nvidia-b300-sxm'))
  for (const query of ['SN4','Starship 4','星舰4号','猛禽18号']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-sn4'])
  }
  for (const query of ['SN3','星舰 SN3','Starship 3','星舰3号']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-sn3'])
  }
  for (const query of ['SN1','SN 1','SN-1','Starship SN1','星舰 SN1','星舰 1 号']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-sn1'])
  }
  for (const query of ['SN2','SN 2','星舰 2号','Starship SN2','星舰 SN2']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-sn2'])
  }
  for (const query of ['SN7','Starship SN7','星舰 SN7','SN 7','星舰7号']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-sn7'])
  }
  for (const query of ['SN7.1','Starship SN7.1','SN 7.1','星舰 7.1 号','SN7-1']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-sn7-1'])
  }
  for (const query of ['SN7.2','SN 7.2','SN7-2','星舰7.2号','Starship SN7.2']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-sn7-2'])
  }
  for (const query of ['January Tank 1','Starship Test Tank 1','Test Tank #1','Test-Tank-1','一月首罐','1月上旬试验罐']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-test-tank-1'])
  }
  for (const query of ['January Tank 2','Test Tank 2','Starship Test Tank #2','一月二罐','1月下旬试验罐']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-test-tank-2'])
  }
  for (const query of ['Mk2','Mk-2','Starship Mk 2','星舰 Mk2','佛罗里达星舰','Cocoa']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-mk2'])
  }
  assert.deepEqual(search('B1').filter(model => model.brand === 'spacex').map(model => model.id), ['super-heavy-bn1'])
  for (const query of ['BN1','Booster 1','助推器1号','Super Heavy BN1']) {
    assert.deepEqual(search(query).map(model => model.id), ['super-heavy-bn1'])
  }
  for (const query of ['BN2.1','BN 2.1','BN2-1','超级重型 BN2.1','BN21']) {
    assert.deepEqual(search(query).map(model => model.id), ['super-heavy-bn2-1'])
  }
  for (const query of ['B2.1','B 2.1','B-2.1','混合试验贮箱']) {
    assert.deepEqual(search(query).map(model => model.id), ['super-heavy-b2-1'])
  }
  for (const query of ['B7.1','B 7.1','B-7.1','压缩试验罐']) {
    assert.deepEqual(search(query).map(model => model.id), ['super-heavy-b7-1'])
  }
  for (const query of ['EDOME 1','椭圆封头一号罐']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-edome'])
  }
  for (const query of ['EDOME 2','EDOME2','TT14','TT-14','TT 14','Test Tank 14','Test-Tank-14','Test Tank #14','TestTank14']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-edome-2'])
  }
  for (const query of ['B6.1','B61','六号助推器试验罐']) {
    assert.deepEqual(search(query).map(model => model.id), ['super-heavy-b6-1'])
  }
  assert.deepEqual(search('Can Crusher').map(model => model.id), ['super-heavy-b7-1', 'starship-s24-1'])
  for (const query of ['S24.1','S-24.1','S24-1','S 24.1','Ship 24.1','星舰 24.1','尾裙试验件']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-s24-1'])
  }
  for (const query of ['S26.1','Ship 26.1','TT13','TT 13','Test Tank 13','Test-Tank-13']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-s26-1'])
  }
  assert.deepEqual(search('载荷舱试验件').map(model => model.id), ['starship-s24-2', 'starship-s43-1'])
  for (const query of ['S24.2','S-24.2','S24-2','星舰 24.2','Ship 24.2']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-s24-2'])
  }
  for (const query of ['HSR','Hot Stage Load Head','热分离环试验件']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-hot-stage-test'])
  }
  for (const query of ['B14.1','B-14.1','B14-1','Booster 14.1','捕获试验筒']) {
    assert.deepEqual(search(query).map(model => model.id), ['super-heavy-b14-1'])
  }
  for (const query of ['TT16','TT-16','Test Tank 16','Test Article 16','试验罐16']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-tt16'])
  }
  for (const query of ['B18.1','TT17','TT-17','Booster 18.1','Test Tank 17','试验罐17']) {
    assert.deepEqual(search(query).map(model => model.id), ['super-heavy-b18-1'])
  }
  for (const query of ['B18.3','Booster 18.3','B183','热分离桁架试验罐','三代助推器前段']) {
    assert.deepEqual(search(query).map(model => model.id), ['super-heavy-b18-3'])
  }
  for (const query of ['S39.1','Ship 39.1','S391','星舰三代尾段','低温加载架']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-s39-1'])
  }
  for (const query of ['S43.1','S-43.1','S43-1','星舰 43.1','Ship 43.1','鼻锥与载荷舱试验件']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-s43-1'])
  }
  for (const query of ['NC12','SN12','NC-12','星舰 12','12 号鼻锥','六柱试验笼']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-nc12'])
  }
  for (const query of ['NC31','NC-31','鼻锥31号','短筒鼻锥试验件','三十一号鼻锥']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-nc31'])
  }
  for (const query of ['TT20','TT-20','BLT-TA','液氧着陆罐','试验罐20']) {
    assert.deepEqual(search(query).map(model => model.id), ['super-heavy-landing-tank'])
  }
  for (const query of ['S26','S-26','Ship 26','SN26','Starship 26','星舰26号','无翼试车舰']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-s26'])
  }
  const mission = SPACECRAFT.filter(spec => 'flight' in spec && spec.flight === 16)
  assert.ok(mission.length > 0)
  for (const query of ['IFT-16', 'Flight 16', '星舰第16飞', '双回收']) {
    assert.deepEqual(search(query).map(model => model.id), mission.map(model => model.id))
  }
  for (const query of ['B23', 'Booster 23', '助推器23号']) {
    assert.deepEqual(search(query).map(model => model.id), ['super-heavy-b23', 'starbase-booster-transport'])
  }
  for (const query of ['S43', 'Ship 43', '星舰43号', 'S-43']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-s43', 'starbase-ship-transport'])
  }
  assert.deepEqual(search('SPMT').map(model => model.id), ['starbase-booster-transport', 'starbase-ship-transport'])
  for (const query of ['星基地二号塔', 'OLIT-2', '固定塔身']) {
    assert.deepEqual(search(query).map(model => model.id), ['starbase-tower-2'])
  }
  assert.deepEqual(search('Mechazilla').map(model => model.id), ['starbase-tower-2', 'starbase-chopsticks'])
  for (const query of ['CS-2', '筷子臂']) {
    assert.deepEqual(search(query).map(model => model.id), ['starbase-chopsticks'])
  }
  for (const query of ['SQD-2', '飞船快断臂', '飞船快拆臂']) {
    assert.deepEqual(search(query).map(model => model.id), ['starbase-ship-qd'])
  }
  for (const query of ['海岸取景地', '木桩围绳', 'McCarthy']) {
    assert.deepEqual(search(query).map(model => model.id), ['starbase-viewpoint'])
  }
  for (const query of ['BQD', '2号发射台', '发射支臂']) {
    assert.deepEqual(search(query).map(model => model.id), ['starbase-mount-2'])
  }
  assert.deepEqual(search('导流槽').map(model => model.id), ['starbase-pad-2', 'starbase-trench-1', 'starbase-coast'])
  assert.deepEqual(search('分流脊').map(model => model.id), ['starbase-pad-2', 'starbase-trench-1'])
  assert.deepEqual(search('flame diverter').map(model => model.id), ['starbase-pad-2'])
  for (const query of ['低温罐区', '储罐区', 'tank farm']) {
    assert.deepEqual(search(query).map(model => model.id), ['starbase-tank-farm'])
  }
  for (const query of ['喷淋供水区', 'deluge yard', '蓄水区']) {
    assert.deepEqual(search(query).map(model => model.id), ['starbase-deluge-yard'])
  }
  for (const query of ['一号塔改造', '原一号发射塔', 'tower 1 retrofit']) {
    assert.deepEqual(search(query).map(model => model.id), ['starbase-pad-1'])
  }
  for (const query of ['星基地履带吊', '履带吊', 'crawler crane']) {
    assert.deepEqual(search(query).map(model => model.id), ['starbase-crawler-crane'])
  }
  for (const query of ['一号台工地', '一号台导流槽', 'pad 1 flame trench']) {
    assert.deepEqual(search(query).map(model => model.id), ['starbase-trench-1'])
  }
  for (const query of ['Starlink 31-3', '星链31-3', 'V3载荷组']) {
    assert.deepEqual(search(query).map(model => model.id), ['starlink-group-31-3'])
  }
  for (const query of ['星舰投放架', 'Starlink Dispenser', '星链发射器']) {
    assert.deepEqual(search(query).map(model => model.id), ['starship-pez-dispenser'])
  }
  assert.deepEqual(search('4号公路').map(model => model.id), ['starbase-coast', 'starbase-build-site'])
  for (const query of ['Boca Chica wetlands', '星基地湿地']) {
    assert.deepEqual(search(query).map(model => model.id), ['starbase-coast'])
  }
  for (const query of ['Texas Gigabay', 'Mega Bay 2', '星基地总装区', 'Starfactory']) {
    assert.deepEqual(search(query).map(model => model.id), ['starbase-build-site'])
  }
  for (const query of ['BTR', '转运环', 'B23 助推器转运架']) {
    assert.deepEqual(search(query).map(model => model.id), ['starbase-booster-transport'])
  }
  for (const query of ['S43 飞船转运架', '转运托架', '舰体运输车']) {
    assert.deepEqual(search(query).map(model => model.id), ['starbase-ship-transport'])
  }
  for (const query of ['C101', 'COTS 1', 'COTS-1', '霍桑展品', '龙飞船首飞']) {
    assert.deepEqual(search(query).map(model => model.id), ['dragon-c101'])
  }
  for (const query of ['MCC-X', '霍桑任务控制室', '监控室']) {
    assert.deepEqual(search(query).map(model => model.id), ['hawthorne-mission-control'])
  }
  for (const query of ['Blue Marble', '星舰航迹', '地球仪']) {
    assert.deepEqual(search(query).map(model => model.id), ['flight16-earth'])
  }
  for (const query of ['单人播报台', 'F16-Desk']) {
    assert.deepEqual(search(query).map(model => model.id), ['flight16-webcast-studio'])
  }
  for (const query of ['猛禽展厅', 'F16-Lobby']) {
    assert.deepEqual(search(query).map(model => model.id), ['starbase-raptor-gallery'])
  }
  assert.deepEqual(search('STARSHIP').map(model => model.id), ['starship', 'starhopper', 'starhopper-nose', 'starship-mk1', 'starship-sn5', 'starship-sn8', 'starship-sn10', 'starship-sn15', 'starship-sn9', 'starship-sn11', 'starship-sn6', 'starship-420', 'starship-flight-1', 'starship-flight-2', 'starship-v1', 'starship-v3', 'starship-hls', 'starship-flight-10', 'super-heavy-b3', 'starship-sn4', 'starship-sn3', 'starship-sn1', 'starship-sn2', 'starship-sn7', 'starship-sn7-1', 'starship-sn7-2', 'starship-test-tank-1', 'starship-test-tank-2', 'starship-mk2', 'super-heavy-bn1', 'super-heavy-bn2-1', 'super-heavy-b2-1', 'super-heavy-b7-1', 'starship-edome', 'starship-edome-2', 'super-heavy-b6-1', 'starship-s24-1', 'starship-s26-1', 'starship-s24-2', 'starship-hot-stage-test', 'super-heavy-b14-1', 'starship-tt16', 'super-heavy-b18-1', 'super-heavy-b18-3', 'starship-s39-1', 'starship-s43-1', 'starship-nc12', 'starship-nc31', 'super-heavy-landing-tank', 'starship-s26', 'super-heavy-b23', 'starship-s43', 'starbase-tower-2', 'starbase-chopsticks', 'starbase-ship-qd', 'starbase-viewpoint', 'starbase-mount-2', 'starbase-pad-2', 'starbase-tank-farm', 'starbase-deluge-yard', 'starbase-pad-1', 'starbase-crawler-crane', 'starbase-trench-1', 'starlink-group-31-3', 'starship-pez-dispenser', 'starbase-coast', 'starbase-build-site', 'starbase-booster-transport', 'starbase-ship-transport', 'dragon-c101', 'hawthorne-mission-control', 'flight16-earth', 'flight16-webcast-studio', 'starbase-raptor-gallery'])
  assert.deepEqual(new Set(search('nv72').map(model => model.id)), new Set(['nvidia-gb200-nvl72', 'nvidia-gb300-nvl72']))
  assert.deepEqual(search('NV Studio').map(model => model.id), ['nvidia-dgx-station'])
  for (const query of ['猎鹰一号', '猎鹰 1 号', 'Falcon 1', 'RatSat']) {
    assert.equal(search(query)[0]?.id, 'falcon-1')
  }
  for (const query of ['猎鹰一号增强型', 'Falcon 1e', 'Falcon1e', '猎鹰 1e']) {
    assert.equal(search(query)[0]?.id, 'falcon-1e')
  }
  for (const query of ['猎鹰五号', 'Falcon V', 'Falcon 5', '猎鹰 5', 'Falcon-5']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-5'])
  }
  assert.deepEqual(search('猎鹰 9').map(model => model.id), ['falcon-9', 'falcon-9-v1-0', 'falcon-9-v1-1', 'falcon-9-ft', 'falcon-9-2005', 'falcon-9-2005-wide', 'falcon-9-s5', 'falcon-9-s9', 'falcon-9-air', 'falcon-9-air-dragon', 'falcon-9-merlin-2', 'falcon-9-heavy-merlin-2', 'falcon-9-2010-study', 'falcon-9-heavy-2010-study', 'falcon-reusable-2011', 'dragon-inflight-abort'])
  for (const query of ['Falcon 9 Air Dragon','空射龙飞船','五机演示','Stratolaunch 2011']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-9-air-dragon'])
  }
  for (const query of ['Stratolaunch', 'Falcon 9 Air', '空射']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-9-air', 'falcon-9-air-dragon'])
  }
  for (const query of ['四机方案', '猎鹰 4','Falcon 4','空射型','F9A']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-9-air'])
  }
  for (const query of ['S9', 'Falcon 9 S9','猎鹰 9 S9','S9 方案','九机侧芯']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-9-s9'])
  }
  for (const query of ['S5', 'Falcon 9 S5','猎鹰 9 S5','S5 方案','五机侧芯']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-9-s5'])
  }
  for (const query of ['Falcon 9 2005 5.2m','猎鹰 9 宽体单芯']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-9-2005-wide'])
  }
  for (const query of ['Falcon 9 2005 3.6m','猎鹰 9 窄罩','早期九机']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-9-2005'])
  }
  for (const query of ['B1019', 'ORBCOMM-2', '猎鹰 9 号 FT', 'Falcon 9 FT', 'F9 FT', 'FT', 'Falcon 9 Full Thrust']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-9-ft'])
  }
  for (const query of ['CASSIOPE', 'Falcon 9 v1.1', '猎鹰 9 号 v1.1']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-9-v1-1'])
  }
  for (const query of ['COTS 2', 'Dragon 1', 'Dragon-1', 'Dragon1']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-9-v1-0', 'dragon-1'])
  }
  for (const query of ['Falcon 9 v1.0', '猎鹰 9 号 v1.0']) {
    assert.deepEqual(search(query).map(model => model.id), ['falcon-9-v1-0'])
  }
  for (const query of ['重型猎鹰', '猎鹰重型', 'Falcon Heavy', '双助推器']) assert.deepEqual(search(query).map(model => model.id), ['falcon-heavy'])
  assert.deepEqual(search('ＧＢ３００　ＮＶＬ７２').map(model => model.id), ['nvidia-gb300-nvl72'])
})

test('model types are independent of brand and combine with search and provenance', () => {
  const computers = filterModels({ ...DEFAULT_MODEL_FILTERS, type: 'computer' })
  assert.ok(computers.some(model => model.id === 'apple-macbook-pro'))
  assert.ok(computers.some(model => model.id === 'nvidia-dgx-spark'))
  assert.ok(filterModels({ ...DEFAULT_MODEL_FILTERS, query: '电脑' }).some(model => model.id === 'nvidia-dgx-spark'))
  const drones = filterModels({ ...DEFAULT_MODEL_FILTERS, query: '大疆 无人机' })
  assert.ok(drones.length > 0)
  assert.ok(drones.every(model => model.brand === 'dji' && model.type === 'drone'))
  assert.deepEqual(filterModels({ ...DEFAULT_MODEL_FILTERS, brand: 'dji', type: 'drone', source: 'official' }).map(model => model.id), ['dji-inspire-3'])
  assert.equal(filterModels({ ...DEFAULT_MODEL_FILTERS, brand: 'apple', type: 'drone' }).length, 0)
  assert.equal(filterModels({ ...DEFAULT_MODEL_FILTERS, query: 'this-model-does-not-exist' }).length, 0)
})

test('GeForce model aliases combine with NVIDIA, GPU and provenance filters', () => {
  const search = (query: string) => filterModels({ ...DEFAULT_MODEL_FILTERS, query })
  for (const [query, id] of [['1080Ti', 'nvidia-gtx-1080-ti'], ['GTX 1080 Ti', 'nvidia-gtx-1080-ti'], ['２０８０Ｔｉ', 'nvidia-rtx-2080-ti'], ['3090', 'nvidia-rtx-3090'], ['RTX 4090', 'nvidia-rtx-4090'], ['英伟达 5090', 'nvidia-rtx-5090']]) {
    assert.deepEqual(search(query).map(model => model.id), [id])
  }
  assert.equal(search('GeForce').length, 5)
  assert.equal(filterModels({ ...DEFAULT_MODEL_FILTERS, brand: 'nvidia' }).length, 11)
  assert.equal(filterModels({ ...DEFAULT_MODEL_FILTERS, brand: 'nvidia', type: 'gpu', source: 'reconstructed' }).length, 6)
  assert.equal(filterModels({ ...DEFAULT_MODEL_FILTERS, brand: 'nvidia', source: 'official' }).length, 0)
  assert.deepEqual(search('SXM').map(model => model.id), ['nvidia-b300-sxm'])
})

test('Unitree derivatives have distinct provenance, names and working filters', () => {
  const filters = { ...DEFAULT_MODEL_FILTERS, brand: 'unitree', type: 'robot', source: 'derived' } as const
  for (const query of ['G1', '宇树 G1', 'Unitree G1', '固定橡胶手']) {
    assert.deepEqual(filterModels({ ...filters, query }).map(m => m.id), ['unitree-g1'])
  }
  for (const query of ['Go2', 'Go 2', '宇树 Go2', '四足机器人', '机器狗', 'Robot Dog']) {
    assert.deepEqual(filterModels({ ...filters, query }).map(m => m.id), ['unitree-go2'])
  }
  assert.deepEqual(filterModels({ ...filters, query: '宇树' }).map(m => m.id).sort(), ['unitree-g1', 'unitree-go2'])
  assert.deepEqual(readModelFilters('#models?brand=unitree&type=robot&source=derived'), filters)
  for (const source of ['official', 'reconstructed'] as const) {
    assert.equal(filterModels({ ...filters, source }).length, 0)
  }
})

test('Optimus is a robot and Tesla vehicle queries stay limited to cars', () => {
  const search = (query: string) => filterModels({ ...DEFAULT_MODEL_FILTERS, brand: 'tesla', query })
  for (const query of ['Tesla Bot', 'Optimus', '特斯拉机器人', '擎天柱', 'Gen 2']) {
    assert.deepEqual(search(query).map(m => [m.id, m.type]), [['tesla-optimus', 'robot']])
  }
  assert.deepEqual(search('电动车').map(m => m.id), search('').filter(m => m.type === 'car').map(m => m.id))
})

test('AirPods Max is a reconstruction and keeps the official AirPods entry separate', () => {
  const headphones = { ...DEFAULT_MODEL_FILTERS, type: 'headphones', brand: 'apple' } as const
  const search = (query: string) => filterModels({ ...headphones, query })
  for (const query of ['AirPods Max', 'AirPods Max 2', '大耳机']) {
    assert.deepEqual(search(query).map(m => [m.id, m.source]), [['apple-airpods-max', 'reconstructed']])
  }
  assert.deepEqual(search('AirPods Pro 3').map(m => [m.id, m.source]), [['apple-airpods-pro', 'official']])
})

test('Osmo 360 generations have distinct views and downloads, separate from Avata 360', () => {
  const search = (query: string) => filterModels({ ...DEFAULT_MODEL_FILTERS, query })
  const cameras = search('大疆 Osmo 360')
  assert.deepEqual(cameras.map(m => m.id).sort(), ['dji-360-2', 'dji-osmo-360'])
  assert.ok(cameras.every(m => m.brand === 'dji' && m.type === 'camera' && m.source === 'reconstructed'))
  assert.equal(new Set(cameras.map(m => m.download)).size, 2)
  assert.equal(new Set(cameras.map(m => m.preview)).size, 2)
  for (const query of ['初代 Osmo 360', 'Osmo360 第一代', 'Osmo 360 一代']) {
    assert.deepEqual(search(query).map(m => m.id), ['dji-osmo-360'])
  }
  for (const query of ['Osmo 360 II', 'Osmo360 二代', 'Osmo 360 第二代', 'Osmo 360 2']) {
    assert.deepEqual(search(query).map(m => m.id), ['dji-360-2'])
  }
})

test('selected models include both Neo generations, ROMO P and two kinds of eyewear', () => {
  const search = (query: string) => filterModels({ ...DEFAULT_MODEL_FILTERS, query }).map(m => m.id)
  for (const query of ['Neo1', '初代 Neo']) assert.ok(search(query).includes('dji-neo'))
  assert.ok(search('Neo 2').includes('dji-neo-2'))
  assert.ok(search('大疆 扫地机').includes('dji-romo-p'))
  assert.ok(search('飞行眼镜 3').includes('dji-goggles-3'))
  for (const query of ['雷朋', 'Ray-Ban Meta', 'AI眼镜', 'RW4012']) assert.ok(search(query).includes('meta-ray-ban-wayfarer-gen-2'), query)
})

test('Quest aliases resolve to the Meta headset independently of Apple headsets', () => {
  for (const query of ['Quest 3', 'MetaQuest3', 'Oculus', '脸书']) {
    const matches = filterModels({ ...DEFAULT_MODEL_FILTERS, type: 'headset', query })
    assert.deepEqual(matches.map(m => m.id), ['meta-quest-3'])
    assert.equal(matches[0].brand, 'meta')
  }
})

test('Console and camera search by brand, console type and precise model variants', () => {
  const search = (query: string) => filterModels({ ...DEFAULT_MODEL_FILTERS, query })
  for (const query of ['Xbox', '微软', 'Microsoft']) assert.equal(search(query).length, 2)
  for (const query of ['PS5', 'ＰＳ５', 'PlayStation 5']) assert.equal(search(query).length, 2)
  for (const query of ['索尼', 'Sony']) {
    assert.equal(filterModels({ ...DEFAULT_MODEL_FILTERS, type: 'console', query }).length, 2)
    assert.deepEqual(filterModels({ ...DEFAULT_MODEL_FILTERS, type: 'camera', query }).map(m => m.id), ['sony-alpha-1-ii'])
  }
  for (const query of ['A1 II', 'ILCE-1M2', 'Sony Alpha']) assert.deepEqual(search(query).map(m => m.id), ['sony-alpha-1-ii'])
  for (const [query, id] of [['Xbox Series X', 'microsoft-xbox-series-x'], ['Xbox Series S', 'microsoft-xbox-series-s'], ['Series X', 'microsoft-xbox-series-x'], ['XSS', 'microsoft-xbox-series-s'], ['PS5 Slim', 'sony-ps5-slim'], ['PS5 Pro', 'sony-ps5-pro']]) assert.deepEqual(search(query).map(model => model.id), [id])
  const consoles = filterModels({ ...DEFAULT_MODEL_FILTERS, type: 'console' })
  assert.deepEqual(consoles.map(m => m.id).sort(), [
    'microsoft-xbox-series-s', 'microsoft-xbox-series-x', 'nintendo-switch-2', 'sony-ps5-pro', 'sony-ps5-slim', 'valve-steam-deck-oled',
  ])
  for (const query of ['Steam Deck', 'SteamDeck', 'V社', 'Valve']) {
    assert.deepEqual(search(query).map(model => model.id), ['valve-steam-deck-oled'])
  }
  for (const query of ['任天堂', 'Nintendo Switch 2', 'Switch2', 'Joy-Con 2']) {
    assert.deepEqual(search(query).map(model => model.id), ['nintendo-switch-2'])
  }
  assert.equal(filterModels({ ...DEFAULT_MODEL_FILTERS, brand: 'sony', type: 'console', query: '光驱' }).length, 1)
  assert.equal(filterModels({ ...DEFAULT_MODEL_FILTERS, brand: 'microsoft', type: 'console' }).length, 2)
  assert.equal(filterModels({ ...DEFAULT_MODEL_FILTERS, type: 'console', source: 'official' }).length, 0)
  const filters = { ...DEFAULT_MODEL_FILTERS, brand: 'microsoft', type: 'console', query: 'Xbox Series X' } as const
  assert.deepEqual(readModelFilters(modelLibraryHash(filters)), filters)
})

test('sorting retains all matches and does not mutate the default library order', () => {
  const before = libraryModels.map(model => model.id)
  const sorted = filterModels({ ...DEFAULT_MODEL_FILTERS, sort: 'name' })
  assert.equal(sorted.length, before.length)
  const collator = new Intl.Collator('zh-CN', { numeric: true, sensitivity: 'base' })
  for (let i = 1; i < sorted.length; i++) assert.ok(collator.compare(sorted[i - 1].name, sorted[i].name) <= 0)
  assert.deepEqual(libraryModels.map(model => model.id), before)
})

test('library URLs round-trip combined filters and reject invalid parameters', () => {
  const state = { ...DEFAULT_MODEL_FILTERS, query: '大疆 & camera / 4?', brand: 'dji', type: 'camera', source: 'reconstructed', sort: 'name' } as const
  assert.deepEqual(readModelFilters(modelLibraryHash(state)), state)
  assert.equal(modelLibraryHash(DEFAULT_MODEL_FILTERS), '#models')
  assert.deepEqual(readModelFilters('#models?brand=__proto__&type=nope&sort=missing&source=unknown'), DEFAULT_MODEL_FILTERS)
  assert.deepEqual(readModelFilters('#models/starship'), DEFAULT_MODEL_FILTERS)
})

test('sidebar totals preview a change in one dimension while keeping the remaining criteria', () => {
  const combined = { ...DEFAULT_MODEL_FILTERS, query: '无人机', brand: 'dji', type: 'drone', source: 'official', sort: 'brand' } as const
  for (const state of [DEFAULT_MODEL_FILTERS, combined, { ...combined, brand: 'bmw' } as const]) {
    for (const group of ['brand', 'type'] as const) {
      const [all, ...options] = modelFilterOptions(state, group)
      assert.equal(all.value, 'all')
      assert.equal(options.reduce((total, option) => total + option.count, 0), all.count)
      for (const option of [all, ...options]) {
        assert.equal(option.count, filterModels({ ...state, [group]: option.value }).length, option.label)
      }
    }
  }
})

test('navigation labels, shortcuts and model links resolve to their own section and title', () => {
  for (const tab of Object.keys(tabLabels) as Tab[]) {
    assert.deepEqual(readRoute(`#${tab}/__proto__`), { tab, detail: undefined })
    for (const item of sections[tab]) {
      const route = readRoute(`#${tab}/${item.id}`)
      assert.deepEqual(route, { tab, detail: item.id })
      assert.equal(pageTitle(route), `${item.name} · ${tabLabels[tab]} · 3D Studio`)
    }
  }
  assert.deepEqual(readRoute('#models?brand=bmw&type=car'), { tab: 'models', detail: undefined })
  assert.equal(pageTitle(readRoute('#__proto__')), '模型 · 3D Studio')
})

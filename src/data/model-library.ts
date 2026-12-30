import { aircraft, isAircraft, aircraftPath, airAsset, airframe } from '../aviation/specs'
import { buildings, isBuilding, buildingPath, study, envelope } from '../architecture/specs'
import { findProduct, isProduct, modelPath } from '../collection/products'
import collection from '../collection/manifest.json'
import tesla from '../tesla/manifest.json'
import spacecraft from '../spacecraft/manifest.json'
import { MODEL_BRANDS, MODEL_TYPES } from './model-labels'
import { isTesla, teslaPath, teslaProduct } from '../tesla/products'
import { assets } from './catalog'
import type { AssetId, ModelAsset } from './catalog'
import { appleProduct, applePreviewUrl, appleModelInfo, appleModelUrl, isAppleProductId } from '../apple/specs'
import { djiProduct, djiFile, isDjiId } from '../dji/specs'
import { nvidiaProduct, nvidiaPreviewUrl, nvidiaModelInfo, nvidiaModelUrl, isGeForceProductId, isNvidiaProductId } from '../nvidia/specs'
import { consoleProduct, consolePreviewUrl, consoleModelInfo, consoleModelUrl, isConsoleProductId } from '../consoles/specs'
import { isSpacecraftId, spacecraftSpec } from '../spacecraft/specs'
import { isCarId } from '../racing/cars'

export { MODEL_BRANDS, MODEL_TYPES } from './model-labels'
export const MODEL_SOURCES = { official: '官网展示', derived: '官方网格改编', reconstructed: '外观重建', original: '原创设计' } as const
export const MODEL_SORTS = {
  recommended: '推荐顺序', name: '名称 A–Z', brand: '按品牌',
  'faces-asc': '面数从少到多', 'faces-desc': '面数从多到少',
} as const
export type ModelBrand = keyof typeof MODEL_BRANDS
export type ModelType = keyof typeof MODEL_TYPES
export type ModelSource = keyof typeof MODEL_SOURCES
export interface ModelLibraryState {
  query: string
  brand: ModelBrand | 'all'
  type: ModelType | 'all'
  source: ModelSource | 'all'
  sort: keyof typeof MODEL_SORTS
}
export const DEFAULT_MODEL_FILTERS: ModelLibraryState = { query: '', brand: 'all', type: 'all', source: 'all', sort: 'recommended' }
export interface LibraryModel extends ModelAsset {
  triangles: number
  brand: ModelBrand
  type: ModelType
  source: ModelSource
  aliases: readonly string[]
  preview?: string
  download?: string
}

const brandAliases: Record<ModelBrand, string> = {
  aviation: '航空 航空器 aviation',
  architecture: '建筑地标 architecture landmarks',
  porsche: 'Porsche 保时捷', tesla: 'Tesla 特斯拉', spacex: 'SpaceX 太空探索技术公司', apple: 'Apple 苹果', dji: 'DJI 大疆', nvidia: 'NVIDIA 英伟达 辉达 NV', original: '原创 3D Studio',
  bmw: 'BMW 宝马 巴伐利亚',
  mercedes: 'Mercedes-Benz 奔驰 梅赛德斯 AMG',
  canon: 'Canon 佳能 EOS',
  hasselblad: 'Hasselblad 哈苏 XCD',
  nintendo: 'Nintendo 任天堂',
  valve: 'Valve Steam V社',
  meta: 'Meta Oculus 脸书',
  unitree: 'Unitree 宇树 宇树科技',
  microsoft: 'Microsoft 微软', sony: 'Sony 索尼',
}
const typeAliases: Record<ModelType, string> = {
  aircraft: '飞机 plane aircraft airplane aeroplane',
  building: '建筑 地标 landmark architecture building',
  rocket: 'rocket spacecraft 航天 太空', spacecraft: 'spacecraft spaceship 航天 太空 飞船', satellite: 'satellite 卫星 航天 太空',
  computer: 'computer desktop laptop 计算机 笔记本 台式机 工作站',
  phone: 'phone smartphone 智能手机', tablet: 'tablet', drone: 'drone UAV 飞行器', camera: 'camera 摄影 摄像机',
  stabilizer: 'gimbal 云台', microphone: 'microphone mic 收音', headphones: 'headphones earbuds', watch: 'watch 可穿戴',
  headset: 'headset VR AR 空间计算', glasses: 'smart glasses AI 眼镜', rack: 'rack NV72 NVL72 液冷', server: 'server 算力', gpu: 'GPU 显卡 芯片',
  console: 'console gaming 游戏机 游戏主机 家用游戏机 电玩',
  lens: 'lens optics 镜头',
  robot: 'robot robotics 机器人',
  car: 'car vehicle 汽车 车辆', facility: 'facility 建筑 基地', nature: 'nature 自然',
}

// These originals have no export manifest. The geometry tests verify the three
// race GLBs and mount the four procedural assets without the studio environment.
const originalTriangles = {
  'formula-r1': 23548, 'formula-r2': 23800, 'formula-r3': 23382,
  rocket: 22962, basalt: 1440, launchpad: 720, antenna: 3880,
}

function describeModel(asset: ModelAsset): LibraryModel {
  if (isAircraft(asset.id)) {
    const model = airframe(asset.id), path = aircraftPath(asset.id)
    return { ...asset, triangles: airAsset(asset.id).triangles, type: 'aircraft', brand:'aviation',
      source: 'reconstructed', aliases: [model.maker, model.category, ...model.aliases],
      preview: path + '.webp', download: path + '.glb' }
  }
  if (isBuilding(asset.id)) {
    const model = study(asset.id), path = buildingPath(asset.id)
    return { ...asset, triangles: envelope(asset.id).triangles, type: 'building', brand:'architecture',
      source: 'reconstructed', aliases: [model.place, model.author, ...model.aliases],
      preview: path + '.webp', download: path + '.glb' }
  }
  if (isProduct(asset.id)) {
    const item = findProduct(asset.id)
    return { ...asset, triangles: collection[asset.id].triangles, brand: item.brand, type: item.type, source: item.brand === 'original' ? 'original' : 'meshSource' in item ? 'derived' : 'reconstructed',
      aliases: [item.edition, ...item.aliases, ...item.features],
      preview: modelPath(item.id) + '.webp', download: modelPath(item.id) + '.glb' }
  }
  if (isTesla(asset.id)) {
    const car = teslaProduct(asset.id)
    return { ...asset, triangles: tesla[asset.id].triangles, brand: 'tesla', type: 'car', source: 'reconstructed', aliases: ['电动车', car.edition, ...car.features],
      preview: teslaPath(asset.id) + '.webp', download: teslaPath(asset.id) + '.glb' }
  }
  if (isConsoleProductId(asset.id)) {
    const product = consoleProduct(asset.id)
    return { ...asset, triangles: consoleModelInfo(asset.id).triangles, brand: product.brand, type: 'console', source: 'reconstructed', aliases: [product.family, product.edition, ...product.aliases, ...product.features], preview: consolePreviewUrl(asset.id), download: consoleModelUrl(asset.id) }
  }
  if (isAppleProductId(asset.id)) {
    const product = appleProduct(asset.id)
    const types: Record<string, ModelType> = { iPhone: 'phone', Mac: 'computer', iPad: 'tablet', Vision: 'headset', Watch: 'watch', AirPods: 'headphones' }
    const type = types[product.family]
    if (!type) throw new Error(`Missing model type: ${asset.id}`)
    return { ...asset, triangles: appleModelInfo(asset.id).triangles, brand: 'apple', type, source: 'official', aliases: [product.family], preview: applePreviewUrl(asset.id), download: appleModelUrl(asset.id) }
  }
  if (isDjiId(asset.id)) {
    const product = djiProduct(asset.id)
    const types: Record<typeof product.category, ModelType> = { 'Osmo 相机': 'camera', '无人机': 'drone', '稳定器': 'stabilizer', '麦克风': 'microphone', '飞行眼镜': 'headset', '扫地机器人': 'robot' }
    const file = djiFile(asset.id)
    return { ...asset, triangles: file.triangles, brand: 'dji', type: product.id === 'dji-ronin-4d' ? 'camera' : types[product.category], source: product.quality,
      aliases: [product.family, product.category, ...product.features, ...(product.aliases ?? [])], preview: `/models/dji/thumbnails/${product.slug}.webp`, download: file.file }
  }
  if (isNvidiaProductId(asset.id)) {
    const product = nvidiaProduct(asset.id)
    const types: Record<typeof product.family, ModelType> = { '机柜': 'rack', '服务器': 'server', GPU: 'gpu', '桌面': 'computer' }
    return { ...asset, triangles: nvidiaModelInfo(asset.id).triangles, brand: 'nvidia', type: types[product.family], source: 'reconstructed',
      aliases: [...product.features, ...(isGeForceProductId(asset.id) ? ['GeForce', 'FE', '创始版', '公版显卡'] : []), ...(asset.id === 'nvidia-dgx-station' ? ['NV Studio', 'NVIDIA Studio'] : [])],
      preview: nvidiaPreviewUrl(asset.id), download: nvidiaModelUrl(asset.id) }
  }
  if (isSpacecraftId(asset.id)) {
    const item = spacecraftSpec(asset.id)
    return { ...asset, triangles: spacecraft[asset.id].triangles, brand: 'spacex', type: 'kind' in item ? item.kind : 'rocket', source: 'reconstructed', aliases: item.aliases,
      preview: `/models/thumbnails/${asset.id}.webp`, download: `/models/${asset.id}.glb` }
  }
  const triangles = originalTriangles[asset.id]
  if (isCarId(asset.id)) return { ...asset, triangles, brand: 'original', type: 'car', source: 'original', aliases: ['方程式赛车', 'racing', 'F1'], preview: `/models/thumbnails/${asset.id}.webp`, download: `/models/${asset.id}.glb` }
  const types = { rocket: 'rocket', basalt: 'nature', launchpad: 'facility', antenna: 'facility' } as const
  return { ...asset, triangles, brand: 'original', type: types[asset.id], source: 'original', aliases: asset.id === 'basalt' ? ['rock', '岩石'] : [], preview: `/models/thumbnails/${asset.id}.webp` }
}

const featured: AssetId[] = [
  ...aircraft.slice(-1),
  ...buildings.slice(-1),
  'christmas-tree-5m',
  'bmw-m4-competition', 'dji-mavic-4-pro', 'apple-iphone-17-pro', 'nvidia-rtx-5090',
  'sony-alpha-1-ii', 'porsche-911-carrera', 'unitree-go2', 'sony-ps5-pro',
  'falcon-heavy', 'apple-airpods-max', 'tesla-cybertruck', 'nintendo-switch-2',
  'starship', 'dji-osmo-pocket-4p', 'nvidia-gb300-nvl72', 'microsoft-xbox-series-x',
  'apple-macbook-pro', 'nvidia-dgx-spark', 'falcon-9',
]
export const libraryModels = assets.map(describeModel).sort((a, b) => {
  const rank = (id: AssetId) => featured.includes(id) ? featured.indexOf(id) : featured.length
  return rank(a.id) - rank(b.id)
})
export const libraryModelById = Object.fromEntries(libraryModels.map(model => [model.id, model])) as Record<AssetId, LibraryModel>
const normalize = (value: string) => value.normalize('NFKC').toLocaleLowerCase().replace(/[\s\p{P}\p{S}]+/gu, '')
// Keep the full tank number, even when the query uses a hyphen or a number sign.
const tankNames = (value: string) => value
  .replace(/\b(tt|tank|edome)[\s#-]+(?=\d+\b)/giu, '$1')
  .replace(/\btest-?(?=tank\d+\b)/giu, 'test ')
const searchIndex = new Map(libraryModels.map(model => {
  const fields = [model.name, model.id, model.english, model.description, brandAliases[model.brand], MODEL_TYPES[model.type], typeAliases[model.type], ...model.aliases]
  // Keep IFT-1 distinct from IFT-12, and SN1 from SN10 and SN11.
  const text = tankNames(fields.join(' ').normalize('NFKC').toLocaleLowerCase())
    .replace(/\b(ift|sn?|mk|bn?)[\s-]+(?=\d)/gu, '$1')
    // Keep S24 separate from S24.1, as for SN7 and SN7.1. Cover both the printed number and dashed ID.
    .replace(/\b((?:sn?|bn?)\d+)[.-](\d+)\b/gu, '$1$2')
    .replace(/\bdragon[\s-]+(?=v?[12]\b)/gu, 'dragon')
  // Preserve field boundaries so "Series X" followed by "Microsoft" cannot
  // produce the unrelated GPU search term "SXM" when whitespace is removed.
  return [model.id, { compact: fields.map(normalize), words: new Set(text.match(/[\p{L}\p{N}]+/gu) || []) }]
}))
const collator = new Intl.Collator('zh-CN', { numeric: true, sensitivity: 'base' })

export function filterModels(state: ModelLibraryState): LibraryModel[] {
  // Keep the vehicle number attached. A free-standing 5 also matches
  // Block 5 in the names of both Falcon 9 and Falcon Heavy.
  const compact = normalize(state.query)
  // Serial numbers are separate words. "Starship 20" should not match
  // every prototype whose description includes the year 2020.
  const serial = /^(starship|ship|星舰|booster|助推器)(\d{1,3})(?:号)?$/.exec(compact)
  // Keep Falcon Heavy distinct from the three-core Falcon X Heavy proposal.
  const family = compact === 'falconheavy' || /^(?:falcon|猎鹰)\d+(?:e|号)?$/.test(compact)
  const falconX = /^(falcon|猎鹰)x$/.exec(compact)
  // Burj Dubai is the former name of Burj Khalifa. Separating its words
  // would also match Burj Al Arab through the shared Dubai location.
  const phrase = family || compact === 'burjdubai'
  const terms = serial ? [serial[1]] : falconX ? [falconX[1], 'x'] : phrase ? [compact]
    : tankNames(state.query.trim().normalize('NFKC')).replace(/\b(ift|sn?|mk|bn?)[\s-]+(?=\d)/giu, '$1')
      // A decimal generation such as Starlink 3.0 would otherwise also match satellite 1130.
      .replace(/(starlink|星链)\s*v?(\d+\.\d+)\b/giu, '$1 v$2')
      // The first Mobile satellite also carries a V2 Mini platform alias.
      .replace(/\b(mobile|d[2t]c|direct[\s-]*to[\s-]*cell)[\s-]+(?=v[12]\b)/giu, '$1')
      // Both Osmo 360 generations have a 2-inch display.
      .replace(/(osmo\s*360)[\s-]+(?=2\b)/giu, '$1')
      // Keep the pad number attached in the two Flight 16 trench studies.
      .replace(/\bpad[\s-]+(?=[12]\b)/giu, 'pad')
      // "COTS 2" is a mission number. COTS 1 also has a year starting with 2.
      .replace(/\bcots[\s-]+(?=[12]\b)/giu, 'cots')
      // Keep the Dragon generation attached so years like 2011 do not match.
      .replace(/\bdragon[\s-]+(?=v?[12]\b)/giu, 'dragon').split(/\s+/u).map(normalize).filter(Boolean)
  const result = libraryModels.filter(model => (state.brand === 'all' || model.brand === state.brand)
    && (state.type === 'all' || model.type === state.type)
    && (state.source === 'all' || model.source === state.source)
    // Match standalone variants as words. Xbox contains X, while both
    // spacecraft and Microsoft end in FT, obscuring Falcon 9 Full Thrust.
    // IFA identifies Dragon's in-flight abort, and is also the end of Khalifa.
    // Single-digit identifiers are whole words for aircraft and boosters.
    // B-919A must not match B9. Keep NVIDIA B3 prefix searches.
    && terms.every(term => (/^(?:[a-z]|ft|ifa|dragonv?[12]|(?:s|sn|ift|tt|tank|edome)\d+)$/.test(term)
      || ((model.brand === 'spacex' || model.brand === 'aviation') && /^b\d$/.test(term)))
      ? searchIndex.get(model.id)!.words.has(term)
      : searchIndex.get(model.id)!.compact.some(field => field.includes(term)))
    && (!serial || (/^(booster|助推器)$/.test(serial[1]) ? ['b'] : ['s', 'sn'])
      .some(prefix => searchIndex.get(model.id)!.words.has(prefix + serial[2]))))
  if (state.sort === 'name') result.sort((a, b) => collator.compare(a.name, b.name))
  if (state.sort === 'faces-asc') result.sort((a, b) => a.triangles - b.triangles)
  if (state.sort === 'faces-desc') result.sort((a, b) => b.triangles - a.triangles)
  if (state.sort === 'brand') result.sort((a, b) => collator.compare(MODEL_BRANDS[a.brand], MODEL_BRANDS[b.brand]) || collator.compare(a.name, b.name))
  return result
}

// Each count previews the result of changing only this group of filters.
export function modelFilterOptions(state: ModelLibraryState, group: 'brand' | 'type') {
  const labels = group === 'brand' ? MODEL_BRANDS : MODEL_TYPES
  const matches = filterModels({ ...state, [group]: 'all', sort: 'recommended' })
  const counts = new Map<string, number>()
  for (const model of matches) counts.set(model[group], (counts.get(model[group]) ?? 0) + 1)
  return [
    { value: 'all', label: group === 'brand' ? '全部品牌' : '全部类型', count: matches.length },
    ...Object.entries(labels).map(([value, label]) => ({ value, label, count: counts.get(value) ?? 0 })),
  ]
}

export function readModelFilters(hash: string): ModelLibraryState {
  const [route, query] = hash.replace(/^#/, '').split('?')
  if (route !== 'models') return { ...DEFAULT_MODEL_FILTERS }
  const params = new URLSearchParams(query)
  const brand = params.get('brand') ?? '', type = params.get('type') ?? '', source = params.get('source') ?? '', sort = params.get('sort') ?? ''
  return { query: params.get('q') ?? '', brand: Object.hasOwn(MODEL_BRANDS, brand) ? brand as ModelBrand : 'all',
    type: Object.hasOwn(MODEL_TYPES, type) ? type as ModelType : 'all', source: Object.hasOwn(MODEL_SOURCES, source) ? source as ModelSource : 'all',
    sort: Object.hasOwn(MODEL_SORTS, sort) ? sort as ModelLibraryState['sort'] : 'recommended' }
}

export function modelLibraryHash(state: ModelLibraryState): string {
  const params = new URLSearchParams()
  if (state.query) params.set('q', state.query)
  for (const key of ['brand', 'type', 'source', 'sort'] as const) if (state[key] !== DEFAULT_MODEL_FILTERS[key]) params.set(key, state[key])
  return `#models${params.size ? `?${params}` : ''}`
}

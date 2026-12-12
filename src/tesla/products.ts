// Lengths in millimetres. Width excludes mirrors, track is measured at wheel centres.
export const TESLA = [
  {
    id: 'tesla-model-3', name: 'Model 3', edition: 'Highland · 后轮驱动',
    description: '珍珠白焕新版。低车头与狭长头灯相接，玻璃车顶向后延伸至短尾厢。',
    features: ['18 英寸 Photon', 'C 形尾灯', '全景玻璃车顶'],
    length: 4720, width: 1850, mirrors: 2089, height: 1440, wheelbase: 2875, front: 868,
    track: [1584, 1584], clearance: 138, tires: [[235, 45, 18], [235, 45, 18]],
    source: 'https://www.tesla.com/ownersmanual/model3/en_us/GUID-56562137-FC31-4110-A13C-9A9FC6657BF0.html',
  },
  {
    id: 'tesla-model-y', name: 'Model Y', edition: 'Juniper · Premium 五座',
    description: '焕新版跨界车。冰蓝车身配黑色轮眉，前灯分为贯穿日行灯与下置灯组，尾部以间接照明灯带收尾。',
    features: ['19 英寸轮组', '分体前灯', '贯穿式尾灯'],
    length: 4790, width: 1920, mirrors: 2129, height: 1624, wheelbase: 2890, front: 889,
    track: [1636, 1636], clearance: 167, tires: [[255, 45, 19], [255, 45, 19]],
    source: 'https://www.tesla.com/ownersmanual/modely/en_us/GUID-1E76B638-7B12-4D9A-8767-94B7F1E92A0E.html',
  },
  {
    id: 'tesla-model-s', name: 'Model S', edition: '双电机 · 中等悬架高度',
    description: '红色五门掀背轿车。低矮车顶延伸至上翘的尾缘，前翼子板与后轮拱外扩，前后轮胎采用不同宽度。',
    features: ['19 英寸轮组', '掀背尾门', '双电机 AWD'],
    length: 5021, width: 1987, mirrors: 2189, height: 1430, wheelbase: 2960, front: 961,
    track: [1690, 1690], clearance: 126, tires: [[255, 45, 19], [285, 40, 19]],
    source: 'https://www.tesla.com/ownersmanual/models/en_us/GUID-91E5877F-3CD2-4B3B-B2B8-B5DB4A6C0A05.html',
  },
  {
    id: 'tesla-model-x', name: 'Model X', edition: '双电机 · 中等悬架高度',
    description: '银灰色 SUV。前风挡向上延伸至车顶，鹰翼门以闭合姿态展示，后扰流板横跨尾窗下沿。',
    features: ['20 英寸轮组', '全景风挡', '鹰翼门轮廓'],
    length: 5057, width: 1999, mirrors: 2271, height: 1680, wheelbase: 2965, front: 988,
    track: [1705, 1710], clearance: 166, tires: [[265, 45, 20], [275, 45, 20]],
    source: 'https://www.tesla.com/ownersmanual/modelx/en_us/GUID-91E5877F-3CD2-4B3B-B2B8-B5DB4A6C0A05.html',
  },
] as const

export type TeslaId = typeof TESLA[number]['id']
export const isTesla = (id: string): id is TeslaId => TESLA.some(item => item.id === id)
export const teslaProduct = (id: TeslaId) => TESLA.find(item => item.id === id)!
export const teslaPath = (id: TeslaId) => '/models/tesla/' + id

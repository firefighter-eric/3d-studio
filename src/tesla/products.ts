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
] as const

export type TeslaId = typeof TESLA[number]['id']
export const isTesla = (id: string): id is TeslaId => TESLA.some(item => item.id === id)
export const teslaProduct = (id: TeslaId) => TESLA.find(item => item.id === id)!
export const teslaPath = (id: TeslaId) => '/models/tesla/' + id

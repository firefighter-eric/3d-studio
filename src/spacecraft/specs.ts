export const SPACECRAFT = [
  {
    id: 'falcon-heavy', name: '猎鹰重型', english: 'FALCON HEAVY / BLOCK 5',
    configuration: '三芯组合 · 双侧助推器', height: 70, diameter: 3.7,
    engines: '27 × Merlin 1D + 1 × MVac',
    description: '三芯并联，两枚侧助推器可独立分离。',
    detail: '三根直径 3.7 米的芯级并排安装。侧芯顶部是白色鼻锥，中央芯级上方为黑色级间段、二级和标准整流罩。分级展开后可查看上下连接座，每枚一级均有四片栅格翼和四条可展开着陆腿。',
    features: ['三芯与侧助推器独立分离', '27 台 Merlin 1D 与真空发动机', '侧芯鼻锥与连接支架', '铰接栅格翼与着陆腿'],
    aliases: ['重型猎鹰 猎鹰重型 Falcon Heavy FH 双助推器 双芯回收'],
    source: 'https://www.spacex.com/vehicles/falcon-heavy/', sourceLabel: 'SpaceX · Falcon Heavy',
  },
  {
    id: 'falcon-9', name: '猎鹰 9 号', english: 'FALCON 9 / BLOCK 5',
    configuration: 'Block 5 · 标准整流罩', height: 70, diameter: 3.7,
    engines: '9 × Merlin 1D + 1 × MVac',
    description: 'Block 5 可回收一级，搭载标准双瓣整流罩。',
    detail: '整箭高 70 米。展开级段可以看到直径 5.2 米的整流罩内侧、载荷适配器和真空发动机。黑色级间段下方是四片可回收一级使用的栅格翼。',
    features: ['Octaweb 九机布局与泵体管线', '镂空栅格翼与铰链', '着陆腿伸缩支柱', '双瓣整流罩与内部加强筋'],
    aliases: ['猎鹰9号 Falcon 9'],
    source: 'https://www.spacex.com/vehicles/falcon-9/',
    sourceLabel: 'SpaceX · Falcon 9',
  },
  {
    id: 'starship', name: '星舰', english: 'STARSHIP / SUPER HEAVY',
    configuration: '52 m 星舰 + 72 m 超级重型', height: 124, diameter: 9,
    engines: '33 × Raptor + 3 × Raptor / 3 × RVac',
    description: '四片助推器栅格翼，独立热分级环。',
    detail: '按 52 米星舰和 72 米超级重型的组合重建。迎风面铺设六边形隔热瓦，背风面可见不锈钢环缝、推进剂管线和前襟翼护罩。展开后可观察热分级环的通风孔及飞船下方两种尺寸的喷口。',
    features: ['逐片隔热瓦与拉丝钢面', '33 + 6 台发动机与独立摆动支点', '通风热分级环与捕获支点', '栅格翼执行机构与襟翼铰链'],
    aliases: ['星舰 超级重型 Starship Super Heavy'],
    source: 'https://www.spacex.com/vehicles/starship/',
    sourceLabel: 'SpaceX · Starship',
  },
  {
    id: 'falcon-1', name: '猎鹰 1 号', english: 'FALCON 1 / FLIGHT 4',
    configuration: '2008 · 第四次飞行', height: 21.3, diameter: 1.68,
    engines: '1 × Merlin 1C + 1 × Kestrel',
    description: '单台梅林发动机与黑色级间段。',
    detail: '参考第四次飞行的外观，一级下方露出单台梅林发动机。展开后可看到黑色级间段内的穹顶、二级 Kestrel 喷口与载荷适配器。箭体颜色随地面准备和飞行时的结霜状态而变化。',
    features: ['单台 Merlin 1C 与外露管线', '复合材料级间段', 'Kestrel 二级喷口', '双瓣小型整流罩'],
    aliases: ['Falcon I 猎鹰一号 猎鹰1号 猎鹰一 RatSat Omelek'],
    source: 'https://www.nasa.gov/wp-content/uploads/2025/04/expansion-wff-launch-range-final-ea-fonsi.pdf#page=71', sourceLabel: 'NASA · Wallops 公开资料',
  },
  {
    id: 'falcon-5', name: '猎鹰 5 号', english: 'FALCON 5 / 2005 PROPOSAL',
    configuration: '2005 年方案 · 未飞行', height: 47, diameter: 3.66,
    engines: '5 × Merlin 1B + 1 × 真空型 Merlin 1B',
    description: '按 2005 年方案图还原蓝色箭体与五机布局。',
    detail: '这款提案采用蓝色贮箱、黑色级间段和直径 3.6 米的银色整流罩。一级在中央发动机周围布置四台梅林。展开可观察二级的长喷口及整流罩内侧。箭体直径、喷口位置和内部支架参考同年代插画估算。',
    features: ['历史方案 · 未飞行', '五台梅林与独立支点', '开放式尾部支架', '3.6 米双瓣整流罩'],
    aliases: ['Falcon V 猎鹰五号 猎鹰5号 Falcon5 2005 方案'],
    source: 'https://spacex.explorist.io/documents/2005-09-30-june-september-2005-update', sourceLabel: 'SpaceX · 2005 年 9 月方案存档',
  },
  {
    id: 'falcon-1e', name: '猎鹰 1e', english: 'FALCON 1e / ENHANCED',
    configuration: '加长方案 · 未飞行', height: 27.4, diameter: 1.68,
    engines: '1 × Merlin 1C + 1 × Kestrel',
    description: '加长的银灰色一级，搭配弧面复合材料整流罩。',
    detail: '以 SpaceX 在 2008 年公布的插画重建。与猎鹰 1 号第四次飞行相比，一级更长，整流罩也从双锥面改为平滑的弧面。分级展开可看到罩内加强筋与 Kestrel 喷口。涂装和级间段位置依据方案图估计。',
    features: ['历史方案 · 未飞行', '加长银色一级', '4.4 米复合材料整流罩', '外露斜撑与单台梅林'],
    aliases: ['Falcon 1e Falcon1e 猎鹰一号增强型 猎鹰1号增强型 猎鹰一号E'],
    source: 'https://selenianboondocks.com/wp-content/uploads/2008/11/s12-11.pdf#page=3', sourceLabel: 'SpaceX · 2008 年亚洲航天会议论文',
  },
  {
    id: 'falcon-9-v1-0', name: '猎鹰 9 号 v1.0', english: 'FALCON 9 v1.0 / COTS 2',
    configuration: '2012 · COTS 2 任务', height: 48.1, diameter: 3.66,
    engines: '9 × Merlin 1C + 1 × Merlin Vacuum',
    description: '九台梅林排成方阵，顶部搭载第一代龙飞船。',
    detail: '以 2012 年 5 月升空的第三枚猎鹰 9 号为参考。早期一级有四个向外凸出的尾部整流包，白色级间段上印着红色猎鹰图案。切换到龙飞船可查看鼻锥、舱门和太阳翼保护罩，展开后可看见货舱底部及二级喷管。',
    features: ['3 × 3 方形九机布局', '白色级间段与红色猎鹰标记', '第一代龙飞船发射构型', '独立鼻锥与货舱'],
    aliases: ['猎鹰九号初代 Falcon 9 v1.0 F9 v1.0 COTS 2 C2+ Dragon 1 龙飞船'],
    source: 'https://www.nasa.gov/wp-content/uploads/2015/06/649910main_cots2_presskit_051412.pdf', sourceLabel: 'SpaceX · NASA 收录 COTS 2 任务手册',
  },
] as const

export type SpacecraftId = typeof SPACECRAFT[number]['id']
export type SpacecraftView = 'full' | 'upper' | 'engines' | 'fins' | 'mounts' | 'tiles' | 'ring' | 'coupling'
export const isSpacecraftId = (id: string): id is SpacecraftId => SPACECRAFT.some(item => item.id === id)
export const spacecraftSpec = (id: SpacecraftId) => SPACECRAFT.find(item => item.id === id)!
// GLBs retain metres. The studio uses a shared scale for the launch vehicles.
export const SPACECRAFT_SCENE_SCALE = 0.08

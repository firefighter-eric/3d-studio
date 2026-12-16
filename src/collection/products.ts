// Published dimensions refer to the specified configuration. boundsMm is
// the display envelope including attached parts (X width, Y height, Z depth).
export const products = [
  {
    id: 'porsche-911-carrera', brand: 'porsche', type: 'car', name: '911 Carrera',
    edition: '992.2 · Coupé', description: '白色双门跑车。圆形矩阵大灯立在前翼子板上，后窗下的竖向格栅延伸到贯穿式尾灯。',
    features: ['19 / 20 英寸 Carrera 轮圈', '四点式日行灯', '双侧排气'],
    aliases: ['保时捷', '992', '卡雷拉', 'Carrera Coupé'],
    dimension: '4,542 × 1,852 × 1,302 mm', dimensionLabel: '长 × 宽 × 高',
    note: '轴距 2,450 mm，车宽不含后视镜，车高采用 PASM −10 DIN 数据。按官网白色双门版重建。座舱仅还原车窗内可见部分，灯腔、底盘和小字按图估算。',
    source: 'https://www.porsche.com/uk/models/911/carrera-models/911-carrera/',
    photos: 'https://configurator.porsche.com/en-GB/mode/model/9921B2',
    axleMm: [1016, 3466], trackMm: [1568, 1540],
    boundsMm: [2033, 1302, 4542], landmarks: ['Carrera white', 'Windscreen', 'Daytime LED', 'Disc face', 'Light strip'],
  },
  {
    id: 'bmw-m4-competition', brand: 'bmw', type: 'car', name: 'M4 Competition M xDrive',
    edition: 'G82 LCI · Coupé',
    description: '蓝色双门轿跑。纵向双肾格栅延伸到前唇，后轮上方的宽肩接入带有细线光导的尾灯。',
    features: ['双竖条日行灯', '碳纤维纹理车顶', '双边四出排气'],
    aliases: ['宝马', 'BMW M4', 'G82', 'M4 Competition Coupé', 'M4 雷霆版'],
    dimension: '4,801 × 1,887 × 1,398 mm',
    dimensionLabel: '长 × 宽 × 高',
    note: '轴距 2,857 mm，含外后视镜宽 2,081 mm。按英国官网蓝色双门版外观重建。轮距、尾灯光导、座舱、排气内部和车底结构按照片估算。',
    source: 'https://www.bmw.co.uk/en_GB/all-models/m-series/m4-series/m4-series-coupe-2024-g82-technical-data.html/bmw-m4-competition-m-xdrive-coup%C3%A9.bmw',
    photos: 'https://www.bmw.co.uk/en/all-models/m-models/bmw-4-series-m-models/bmw-m4-coupe.html',
    axleMm: [862, 3719],
    trackMm: [1610, 1598],
    boundsMm: [2081, 1398, 4801],
    landmarks: ['Portimao blue', 'Disc face', 'Carbon twill', 'Daytime LED', 'Light strip'],
  },
  {
    id: 'mercedes-amg-g63', brand: 'mercedes', type: 'car', name: 'AMG G 63',
    edition: 'G-Class · 2027 美规',
    description: '银色方正车身保留外露门铰链、高位转向灯和侧排气。车尾的圆形备胎罩偏向左侧，银色前护杠环绕下格栅。',
    features: ['20 英寸 AMG 双五辐轮圈', '圆形 LED 灯组', '外置备胎'],
    aliases: ['奔驰', '大G', 'G级', 'Mercedes-Benz G-Class', 'G63', 'AMG G 63', 'G Wagen', 'Mercedes-AMG G 63'],
    dimension: '4,874 × 1,984 × 1,966 mm',
    dimensionLabel: '长 × 宽 × 高',
    note: '按美国官网英寸数据换算，长含备胎、不含前护杠，宽不含后视镜。轴距约 2,891 mm。展示版包含前护杠，伸出量、底盘、内饰与铭牌细节依据照片估算。',
    source: 'https://www.mbusa.com/en/vehicles/model/g-class/suv/g63w4',
    photos: 'https://www.mbusa.com/en/vehicles/model/g-class/suv/g63w4',
    axleMm: [914, 3804.5],
    trackMm: [1653.54, 1653.54],
    boundsMm: [2187, 1966, 4969],
    landmarks: ['Iridium silver', 'Disc face', 'AMG guard', 'Daytime LED', 'Spare cover'],
  },
] as const

export type ProductId = typeof products[number]['id']
export const isProduct = (id: string): id is ProductId => products.some(p => p.id === id)
export const findProduct = (id: ProductId) => products.find(p => p.id === id)!
export const modelPath = (id: ProductId) => '/models/collection/' + id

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
] as const

export type ProductId = typeof products[number]['id']
export const isProduct = (id: string): id is ProductId => products.some(p => p.id === id)
export const findProduct = (id: ProductId) => products.find(p => p.id === id)!
export const modelPath = (id: ProductId) => '/models/collection/' + id

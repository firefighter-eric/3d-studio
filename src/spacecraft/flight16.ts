import type { Object3D } from 'three'
import type { SPACECRAFT, SpacecraftId, SpacecraftView } from './specs'

type MissionAsset = Extract<typeof SPACECRAFT[number], { flight: 16 }>['id']
type Camera = readonly [
  view: SpacecraftView, label: string, target: [number, number, number],
  azimuth: number, elevation: number, height: number, horizontalDistance: number, alternate?: boolean,
]
type Study = {
  control: { open: string; close: string; view: SpacecraftView } | null
  cameras: readonly Camera[]
  expandedOverview?: Camera
}

// Metre coordinates use the source Blender frame. Optional last flag requests
// a specific pose only where the other pose would hide the subject.
const studies = {
  'super-heavy-b23': {
    control: { open: '查看返场', close: '恢复起飞', view: 'full' },
    cameras: [
      ['full', '全貌', [0, 0, 36.15], 163, -3, 72.3, 34],
      ['upper', '热分级桁架', [0, 0, 70.8], 194, 13, 8.54, 18.02],
      ['ring', '穹顶', [0, 0, 70.58], 204, 46, 11.43, 20.4, true],
      ['fins', '栅格翼', [6.91, 0, 65.12], 110, 47, 5.57, 10.92],
      ['mounts', '捕获接口', [5.1, 0, 64.93], 123, -29, 3.42, 7.65, true],
      ['tiles', '边条翼', [1.96, 5.01, 16.35], 149, -4, 28.68, 16.98],
      ['legs', '尾部接口', [0, -4.48, 4.72], 8, -4, 4.94, 9.98, true],
      ['coupling', '双快断面板', [0, -4.47, 5.229], 0, -1, 2.37, 8.52],
      ['engines', '33 台猛禽', [0, 0, 1.1], 12, -80, 11.36, 20.08],
    ],
  },
  'starship-s43': {
    control: { open: '查看返场', close: '恢复起飞', view: 'full' },
    cameras: [
      ['full', '全貌', [0, 0, 26.05], -123, -6, 52.2, 35],
      ['upper', '前襟翼', [0, 0.41, 44.94], 159, 9, 15.6, 29.48, false],
      ['mounts', '捕获接点', [4.69, 0, 39.21], 109, -17, 4.753, 8.49, true],
      ['tiles', '隔热瓦', [0, -4.36, 43.143], -11, 14, 6.76, 11.63, true],
      ['stowed', '在轨开舱', [0, 3.365, 34.155], 175, 2, 6.11, 16.31, false],
      ['ring', '舰号', [-4.322, 1.17, 30.936], -109, -4, 3.51, 6.78],
      ['fins', '后襟翼', [0, 0, 7.3], -6, 8, 16.726, 29.56],
      ['legs', '供给接口', [0, 4.061, 1.704], 191, 1, 4.21, 9.96, true],
      ['engines', '发动机组', [0, 0, 0.847], 11, -74, 11.12, 18.93],
    ],
  },
  'starbase-tower-2': {
    control: { open: '隐藏护板', close: '显示护板', view: 'full' },
    cameras: [
      ['full', '全貌', [0, 1.15, 72.5], -42, 3, 146, 67],
      ['upper', '顶部机房', [0, -3.4, 138.86], -49, 18, 21.8, 48.9, false],
      ['ring', '吊索滑轮', [4.63, -8.566, 137.96], 46, 6, 7.4, 15.24, true],
      ['fins', '导轨', [5.552, -6.32, 103.62], 43, 13, 11.98, 20.96],
      ['mounts', '桁架', [-4.15, -2.84, 98.89], -117, 8, 21.93, 37.66],
      ['tiles', '楼梯与升降井', [-1.21, -1.23, 41.58], 6, 4, 8.2, 16.27, true],
      ['engines', '立管', [0.113, 5.621, 63.5], 172, -4, 13.117, 23.58],
      ['legs', '塔基', [0, 6.1, 6.58], 148, 17, 25.61, 57.68],
    ],
  },
  'starbase-chopsticks': {
    control: { open: '张开双臂', close: '合拢双臂', view: 'full' },
    expandedOverview: ['full', '全貌', [3.02, -0.28, 11.34], -32, 12, 34.92, 94.4],
    cameras: [
      ['full', '全貌', [2.58, -0.83, 11.47], -34, 13, 30.49, 72.18],
      ['upper', '承力托轨', [5.26, -12.05, 18.197], -48, 19, 4.943, 9.74, false],
      ['mounts', '缓冲支座', [5.135, -12.05, 17.829], -81, -6, 1.965, 4.116, false],
      ['fins', '枢轴', [-7.94, 11.43, 13.58], -122, 7, 4.6, 11.17, true],
      ['ring', '导轮', [5.552, 15.05, 16.184], 155, 14, 4.37, 9.13],
      ['tiles', '检修道', [-7.543, -5.331, 17.937], -168, 52, 9.628, 18.641, false],
      ['legs', '下弦斜撑', [8, -9.08, 10.2], 59, -15, 13, 27, false],
      ['engines', '捕获通道', [0, -1.77, 13.4], 0, 49, 38.37, 99.34, true],
    ],
  },
  'starbase-ship-qd': {
    control: { open: '收起摆臂', close: '接回飞船', view: 'full' },
    expandedOverview: ['full', '全貌', [-15.233, 5.45, 5.57], 14, 16, 22.81, 57.21],
    cameras: [
      ['full', '全貌', [1.072, -0.695, 5.791], -56, 14, 21.66, 59.68],
      ['upper', '对接面', [5.356, -13.870999999999999, 8.083], -15, 12, 3.859, 9.62, false],
      ['mounts', '连接头', [6.296, -13.966999999999999, 8.385], 7, 5, 1.115, 2.66, false],
      ['fins', '回转轴', [-4.423, 12.866, 8.931], -101, 28, 4.925, 10.54, false],
      ['ring', '供给管', [0.407, -10.39, 5.74], -19, -10, 2.252, 5.23, false],
      ['tiles', '检修走道', [-2.431, -6.256, 7.498], -46, 49, 11.04, 22.67, false],
      ['legs', '滑座', [5.022, -11.573, 8.14], 169, 25, 4.951, 9.68, false],
      ['engines', '回摆', [-14.513, 5.32, 5.683], 18, 54, 24.72, 56.35, true],
    ],
  },
  'starbase-viewpoint': {
    control: null,
    cameras: [
      ['full', '全貌', [0, 0, 0.34], 44, 36, 21, 50],
      ['upper', '贴地机位', [0.09, -4, 0.72], 1, 4, 3.89, 7.84],
      ['mounts', '木桩', [2.82, -6, 0.72], -25, 9, 1.13, 1.97],
      ['coupling', '挂环', [2.76, -6.03, 0.888], -43, 6, 0.226, 0.413],
      ['ring', '围绳', [2.29, -4.415, 0.81], -75, 10, 1.96, 6.68],
      ['fins', '草丛', [1.24, -4.25, 0.402], -51, 8, 0.714, 1.4],
      ['tiles', '路肩', [0.11, -10.8, 0.21], 34, 23, 1.72, 3.16],
      ['legs', '俯视', [0, 0, 0.34], 77, 82, 20, 48],
    ],
  },
  'starbase-mount-2': {
    control: { open: '离台收回', close: '恢复对接', view: 'full' },
    cameras: [
      ['full', '全貌', [0.35, 0.51, 3.75], 145, 31, 25.72, 58.24],
      ['upper', '水冷顶板', [0, 0, 7.98], 175, 76, 25.78, 48.1],
      ['mounts', '支臂', [0, -5.41, 8.531], 155, 36, 2.6, 6.41],
      ['coupling', '双快断', [0, -6.433, 10.653], 172, 7, 5.9, 12.98],
      ['tiles', '接头', [1.582, -4.796, 11.118], -169, 2, 2.16, 3.39],
      ['fins', '保护罩', [2.31, -7.807, 10.509], 89, 22, 7.54, 17.15],
      ['legs', '孔阵', [7.501, 2.496, 8.42], -17, 32, 1.197, 2.731],
      ['engines', '台底', [0, 0, 2.38], 47, -56, 26.8, 58.83],
    ],
  },
  'starbase-pad-2': {
    control: { open: '查看剖面', close: '恢复外墙', view: 'full' },
    expandedOverview: ['full', '全貌', [0, 0, 9.45], -3, 10, 38.64, 127.48],
    cameras: [
      ['full', '全貌', [-0.56, 0.41, 7.06], -51, 19, 41.26, 118.44],
      ['upper', '外墙', [0, -15.794, 12.497], -9, 9, 24.54, 83.56, false],
      ['legs', '防护门', [4.234, -20.864, 6.877], 24, 6, 7.61, 12.441, false],
      ['fins', '排气罩', [-7.504, -20.051, 9.524], -25, -12, 2.36, 6.273, false],
      ['mounts', '槽口', [15.746, 0, 7.14], 88, 9, 15.97, 38.7],
      ['coupling', '喷水口', [1.81, 5.305, 11.974], 15, 1, 1.843, 4.352, true],
      ['tiles', '分流脊', [0, 0, 6.33], -21, 17, 21.808, 67.7, true],
      ['ring', '钢衬板', [13.936, 3.515, 2.607], -20, 26, 7.18, 21.6, true],
      ['engines', '双向出口', [0, 0, 9.34], 0, 47, 39.28, 131.127, true],
    ],
  },
  'starbase-tank-farm': {
    control: { open: '隐藏屏障', close: '恢复屏障', view: 'full' },
    cameras: [
      ['full', '全貌', [0, -1, 4.17], 19, 38, 184, 595],
      ['upper', '俯视', [0, 0, 4.23], 0, 88, 167.44, 574.9],
      ['mounts', '卧罐', [-48.07, -19.716, 4.34], -15, 52, 56.39, 132.86, true],
      ['legs', '托座', [72.297, -35.823, 1.54], 84, 3, 4.51, 9.33, true],
      ['coupling', '检修口', [-77.69, -39.774, 8.723], -14, 63, 2.439, 4.792, true],
      ['fins', '罐顶', [-91.07, 27.114, 28.22], -39, 24, 8.945, 15.966, true],
      ['engines', '换热器', [-146.207, 2.865, 5.92], -29, 54, 18.66, 48.4, true],
      ['tiles', '管廊', [109.76, 14.771, 4.581], -16, 11, 12.52, 36.43, true],
      ['ring', '防护屏障', [-29.883, -48.994, 6.476], 26, 8, 19.03, 48.119, false],
    ],
  },
  'starbase-deluge-yard': {
    control: { open: '移开屏障', close: '放回屏障', view: 'full' },
    cameras: [
      ['full', '全貌', [1.45, -1.29, 3.274], -18, 31, 86.08, 230.4],
      ['upper', '俯视', [0, 0, 4], 0, 88, 86, 214.1],
      ['mounts', '卧罐', [13.651, -16.868, 2.873], -8, 48, 34.481, 113.76, true],
      ['engines', '回弯管', [11.673, -29.152, 1.497], 13, 32, 9.18, 18.24, true],
      ['legs', '钢架', [-40.68, -2.223, 3.9], -14, 39, 33.361, 64.52, true],
      ['coupling', '阀组', [-49.766, -17.708, 5.385], 7, 9, 2.638, 5.732, true],
      ['ring', '管桥', [36.717, 7.067, 5.203], 32, 43, 12.784, 36.192, true],
      ['fins', '立罐', [30.196, 14.226, 9.487], 164, 12, 22.641, 57.764, false],
      ['tiles', '检修盖', [-10.51, -29.812, 4.853], -29, 54, 2.384, 4.538, true],
    ],
  },
  'starbase-pad-1': {
    control: { open: '移开脚手架与斜撑', close: '还原外侧结构', view: 'full' },
    cameras: [
      ['full', '全貌', [-2, 2, 68], -81, -3, 135.9, 82],
      ['upper', '敞开塔顶', [0, 0, 132.24], -84, 27, 14.84, 36.399, false],
      ['mounts', '截短臂架', [-9.383, 10.379, 24.167], -104, 12, 23.07, 53.021, false],
      ['coupling', '截口', [-11.3, 21.766, 27.447], -160, 21, 5.419, 11.467, true],
      ['ring', '铰座', [-9.024, 2.654, 28.117], -106, 31, 5.617, 13.917, true],
      ['fins', '腰部平台', [0, 0, 72.634], -81, 17, 18.18, 45.526],
      ['tiles', '塔内梯', [-0.709, -0.519, 87.118], 36, 8, 10.07, 23.71, true],
      ['legs', '原塔基', [0, 0, 6.198], -76, 6, 14.655, 46.39, false],
    ],
  },
  'starbase-crawler-crane': {
    control: { open: '移开履带板', close: '装回履带板', view: 'full' },
    cameras: [
      ['full', '全貌', [-33.983, 16.584, 17.151], -43, 8, 57.224, 237.639],
      ['upper', '桅杆头', [23.977, -11.701, 36.335], -7, 9, 5.884, 11.388, false],
      ['mounts', '桁架', [-19.291, 9.414, 5.263], -42, 15, 13.893, 39.288],
      ['coupling', '驾驶室', [-5.148, -1.016, 6.542], -56, 13, 4.091, 9.572, false],
      ['legs', '履带', [-2.017, -4.134, 1.235], -39, 9, 5.764, 25.6, false],
      ['fins', '轮组', [2.499, -6.338, 1.235], -1, 12, 3.417, 7.431, true],
      ['tiles', '转台', [1.456, -0.71, 4.89], -54, 11, 12.881, 34.776, false],
      ['ring', '配重盘', [24.112, -11.767, 2.781], 35, 14, 8.702, 23.142],
      ['engines', '主臂支架', [-44.917, 21.919, 2.342], -24, 21, 6.894, 16.58],
    ],
  },
  'starbase-trench-1': {
    control: { open: '移开斜面', close: '装回斜面', view: 'full' },
    cameras: [
      ['full', '全貌', [-1.421, -1.019, 3.655], 5, 36, 45.253, 126.5],
      ['upper', '俯视', [0, 0.473, 4.15], 42, 79, 31.67, 132.645],
      ['mounts', '支腿', [8.855, -1.967, 12.761], 12, 46, 3.183, 6.31],
      ['ring', '分流脊', [0, 0, 8.614], -19, 37, 13.04, 28.9, false],
      ['fins', '支架', [2.327, -2.574, 5.536], 23, 11, 13.991, 31, true],
      ['legs', '围网', [25.781, 11.132, 4.73], 64, 18, 1.74, 5.9],
      ['coupling', '供水管', [-0.02, -13.392, 5.649], -7, 17, 2.43, 4.769],
      ['engines', '坡道', [17.547, 15.861, 2.432], 131, 22, 19.84, 39.4],
    ],
  },
} satisfies Record<MissionAsset, Study>

export function flight16Study(id: SpacecraftId): Study | undefined {
  if (Object.hasOwn(studies, id)) return studies[id as MissionAsset]
}

// Apply once, before batching. The GLB stores local offsets and XYZ rotations
// in the exported Y-up basis so the same file works in a DCC or in the viewer.
export function inspectFlight16(root: Object3D, stowed: boolean) {
  root.traverse(part => {
    const data = part.userData
    const offset = stowed ? data.stowedOffset : data.inspectionOffset
    const inspectionTurn = stowed ? undefined : data.inspectionTurn
    if (stowed ? data.hideWhenStowed : data.hideOnInspection) part.visible = false
    if (offset) {
      const [x, y, z] = offset
      part.position.x += x
      part.position.y += y
      part.position.z += z
    }
    if (inspectionTurn) {
      const [x, y, z] = inspectionTurn
      part.rotateX(x)
      part.rotateY(y)
      part.rotateZ(z)
    }
  })
}

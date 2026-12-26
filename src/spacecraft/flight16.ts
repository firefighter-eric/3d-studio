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
      ['legs', '尾部接口', [0, 4.48, 4.72], 188, -4, 4.94, 9.98, true],
      ['engines', '33 台猛禽', [0, 0, 1.1], 12, -80, 11.36, 20.08],
    ],
  },
} satisfies Record<MissionAsset, Study>

export function flight16Study(id: SpacecraftId): Study | undefined {
  if (Object.hasOwn(studies, id)) return studies[id as MissionAsset]
}

// Apply once, before batching. The GLB stores local offsets and XYZ rotations
// in the exported Y-up basis so the same file works in a DCC or in the viewer.
export function inspectFlight16(root: Object3D) {
  root.traverse(part => {
    const { hideOnInspection, inspectionOffset, inspectionTurn } = part.userData
    if (hideOnInspection) part.visible = false
    if (inspectionOffset) {
      const [x, y, z] = inspectionOffset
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

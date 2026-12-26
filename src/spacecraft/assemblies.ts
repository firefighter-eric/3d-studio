import type { Object3D } from 'three'
import { flight16Study, inspectFlight16 } from './flight16'
import { isHeavyFalconStudy, isSingleFalconStudy, spacecraftSpec, type SpacecraftId, type SpacecraftView } from './specs'

// Room for the below-ship camera at phone aspect ratios. Inspection only.
export const BFR_GAP = { 'bfr-2017': 62, 'bfr-2018': 82 } as const

type Control = { open: string; close: string; view: SpacecraftView }

/** Only change the current pose when the selected detail would be hidden. */
export function inspectionPoseForView(id: SpacecraftId, view: SpacecraftView): boolean | undefined {
  const study = flight16Study(id)
  if (study) return study.cameras.find(([name]) => name === view)?.[7]
  if (view === 'coupling') return true
  if (id === 'starship-s26' && view === 'ring') return false
  if (id === 'starlink-direct' && view === 'stowed') return false
  if (id === 'starlink-darksat' && view === 'ring') return false
  if (id === 'dragon-polaris' && view === 'ring') return true
  if ((id === 'starlink-direct' || id === 'starlink-v2') && view === 'fins') return true
  if (id === 'starlink-tintin' && view === 'tiles') return true
  if (id === 'starship-nc12' || id === 'starship-nc31' || id === 'super-heavy-landing-tank') {
    if (view === 'upper' || view === 'legs' || view === 'ring' || view === 'fins') return false
    if (view === 'mounts' || view === 'tiles' || view === 'engines') return true
  }
  if (id === 'starship-s39-1') {
    if (view === 'upper' || view === 'legs' || view === 'fins') return false
    if (view === 'mounts' || view === 'ring' || view === 'tiles' || view === 'engines') return true
  }
  if (id === 'super-heavy-b18-1') {
    if (view === 'fins') return false
    if (view === 'ring') return true
  }
  if (id === 'starship-tt16') {
    if (view === 'fins') return false
    if (view === 'upper' || view === 'ring') return true
  }
  if (id === 'starship-s24-1') {
    if (view === 'upper' || view === 'legs' || view === 'fins') return false
    if (view === 'tiles' || view === 'ring' || view === 'engines') return true
  }
  if (id === 'starship-edome') {
    if (view === 'engines') return true
    if (view === 'fins' || view === 'legs') return false
  }
  if (id === 'super-heavy-bn2-1' || id === 'super-heavy-b2-1' || id === 'super-heavy-b7-1') {
    if (view === 'legs' || view === 'fins') return false
    if (id === 'super-heavy-b2-1' && view === 'engines') return true
    if (id === 'super-heavy-b7-1') {
      if (view === 'upper') return false
      if (view === 'tiles' || view === 'ring' || view === 'engines') return true
    }
  }
}

export function inspectionControl(id: SpacecraftId): Control | null {
  const study = flight16Study(id)
  if (study) return study.control
  if ('fixed' in spacecraftSpec(id)) return null
  if (id === 'starship-mk2') return { open: '对齐三段', close: '恢复分放', view: 'full' }
  if (id === 'super-heavy-b7-1' || id === 'starship-s24-1') return { open: '拆下工装', close: '装回工装', view: 'full' }
  if (id === 'starship-s26-1') return { open: '拆下尾裙', close: '装回尾裙', view: 'full' }
  if ('midPart' in spacecraftSpec(id)) return { open: '分开三段', close: '合拢三段', view: 'full' }
  if ('lidRise' in spacecraftSpec(id)) return { open: '查看吊装', close: '合拢罐体', view: 'full' }
  if (id === 'starship-s26') return { open: '隐藏霜层', close: '显示霜层', view: 'full' }
  if ('iceLayer' in spacecraftSpec(id)) return { open: '查看裸罐', close: '恢复结霜状态', view: 'full' }
  if ('serviceCover' in spacecraftSpec(id)) return { open: '拆下支架和盖板', close: '装回支架和盖板', view: 'full' }
  if (id === 'starship-tt16') return { open: '拆下吊具', close: '装回吊具', view: 'full' }
  if (id === 'super-heavy-b18-1') return { open: '拆下支臂', close: '装回支臂', view: 'full' }
  if ('removableStand' in spacecraftSpec(id)) return { open: '隐藏支架', close: '显示支架', view: 'engines' }
  if (id === 'falcon-reusable-2011') return { open: '展示着陆', close: '返回发射构型', view: 'full' }
  if (id === 'starship-flight-10') return { open: '释放载荷', close: '收回载荷', view: 'upper' }
  if (id === 'starlink-simulator') return { open: '八件堆叠', close: '单件查看', view: 'full' }
  if (id === 'starlink-v2') return { open: '展开太阳翼', close: '收起太阳翼', view: 'full' }
  if (id === 'starlink-v3') return { open: '偏转天线', close: '复位天线', view: 'mounts' }
  if (id === 'starlink-direct') return { open: '拆开面板', close: '装回面板', view: 'coupling' }
  if (id === 'starlink-v2-mini' || id === 'starlink-mobile-2') return { open: '转动太阳翼', close: '复位太阳翼', view: 'full' }
  if (id === 'starlink-v1-5') return { open: '偏转光学头', close: '复位光学头', view: 'ring' }
  if (id === 'starlink-visorsat') return { open: '收起遮阳板', close: '放下遮阳板', view: 'ring' }
  if (id === 'starlink-darksat') return { open: '对照白色天线', close: '恢复深色天线', view: 'ring' }
  if (id === 'starlink-v1') return { open: '平放太阳翼', close: '立起太阳翼', view: 'full' }
  if (id === 'starlink-v0-9') return { open: '折叠太阳翼', close: '展开太阳翼', view: 'full' }
  if (id === 'starlink-tintin') return { open: '展开太阳翼', close: '收拢太阳翼', view: 'full' }
  if (id === 'dragon-polaris') return { open: '打开出舱口', close: '关闭出舱口', view: 'coupling' }
  if (id === 'dragon-inflight-abort') return { open: '模拟逃逸', close: '复位飞船', view: 'full' }
  if (id === 'dragon-pad-abort') return { open: '分离尾舱', close: '合拢尾舱', view: 'full' }
  if (id === 'dragon-v2') return { open: '抬起舱门', close: '关闭舱门', view: 'upper' }
  if (id === 'red-dragon') return { open: '收起支腿', close: '放下支腿', view: 'legs' }
  if (id === 'crew-dragon' || id === 'cargo-dragon' || id === 'dragon-cupola') return { open: '打开鼻罩', close: '关闭鼻罩', view: 'coupling' }
  if (id === 'dragon-1' || id === 'dragon-xl' || id === 'dragon-usdv') return { open: '旋转太阳翼', close: '还原太阳翼', view: 'fins' }
  if (id === 'starship-hls') return { open: '升起平台', close: '降下平台', view: 'tiles' }
  if (id === 'super-heavy') return { open: '偏转栅翼', close: '复位栅翼', view: 'fins' }
  if (id === 'starship-sn9') return { open: '地面姿态', close: '复位襟翼', view: 'full' }
  if ('foldingFlaps' in spacecraftSpec(id)) return { open: '偏转襟翼', close: '复位襟翼', view: 'legs' }
  if ('foldingLegs' in spacecraftSpec(id)) return { open: '收起支腿', close: '展开支腿', view: 'legs' }
  if (id === 'f9r-dev1') return { open: '展开栅格翼', close: '收起栅格翼', view: 'fins' }
  return { open: '分级展开', close: '合拢级段', view: 'full' }
}

/** Apply once to a fresh clone. Never mutate the shared GLB or the scene instance. */
export function applyInspectionPose(clone: Object3D, id: SpacecraftId, stowed = false) {
  if (!inspectionControl(id)) return
  if (flight16Study(id)) return inspectFlight16(clone, stowed)
  if (id === 'starship-mk2') {
    // Diagram only. Leave space between all three unjoined sections.
    clone.getObjectByName('cocoa-stands')!.visible = false
    for (const name of ['cocoa-barrel', 'cocoa-shoulder', 'cocoa-nose']) {
      const part = clone.getObjectByName(name)!
      part.position.set(0, part.userData.spreadZ, 0)
    }
    return
  }
  const tank = spacecraftSpec(id)
  if ('lidRise' in tank) {
    if ('midPart' in tank) clone.getObjectByName(tank.midPart)!.position.y += tank.lidRise / 2
    clone.getObjectByName(tank.liftPart)!.position.y += tank.lidRise
    return
  }
  if ('iceLayer' in tank) {
    clone.getObjectByName(tank.iceLayer)!.visible = false
    // S26 is the free-standing ship. The proof tanks also shed their rigs.
    if (!('removableStand' in tank)) return
    clone.getObjectByName('proof-equipment')!.visible = false
  }
  if ('removableStand' in tank) {
    clone.getObjectByName('test-stand')!.visible = false
    if ('serviceCover' in tank) clone.getObjectByName(tank.serviceCover)!.visible = false
    return
  }
  if (id === 'falcon-reusable-2011') {
    // In the 2011 film the two stages return independently. Compare their
    // landed silhouettes at the same scale, with the capsule to the right.
    clone.traverse(part => {
      const { landQuat, landPos, travel, jettison } = part.userData
      if (jettison) part.visible = false
      if (landQuat) part.quaternion.fromArray(landQuat)
      if (travel !== undefined) part.position.y += travel
      if (landPos) part.position.fromArray(landPos)
    })
    return
  }
  if (id === 'starship-flight-10') {
    const door = clone.getObjectByName('sliding-payload-door')!
    door.position.y += 1.153
    door.position.z += .36
    clone.getObjectByName('flight-article-1')!.position.z -= 4.973
    return
  }
  if (id === 'starlink-simulator') {
    // Only the display copies are stacked. The download and scene library
    // keep the single article. Geometry and materials remain shared.
    const unit = clone.getObjectByName('mass-article')!
    for (let i = 1; i < 8; i++) {
      const next = unit.clone()
      next.name = 'mass-article-' + (i + 1)
      next.position.z -= .227 * i
      unit.parent!.add(next)
    }
    return
  }
  if (id === 'starlink-v2') {
    // Two end poses only. Blender +Z maps to glTF +Y and the deployed
    // leaves lie flat, with their longitudinal rotation removed.
    clone.traverse(part => {
      const { spreadX, spreadZ, spreadYaw } = part.userData
      if (spreadX !== undefined) part.position.x = spreadX
      if (spreadZ !== undefined) part.position.y = spreadZ
      if (spreadYaw !== undefined) part.rotation.set(0, spreadYaw, 0)
    })
    return
  }
  if (id === 'starlink-v3') {
    clone.traverse(part => {
      if (part.userData.rfPitch !== undefined) part.rotateX(part.userData.rfPitch)
    })
    return
  }
  if (id === 'starlink-direct') {
    // Blender's -Z points towards Earth, and +Y runs along the bus.
    const panel = clone.getObjectByName('cellular-face')!
    if (stowed) {
      // Plate-only comparison with the pre-launch photo. The other appendages stay out.
      panel.position.z = -panel.userData.stowedY
      clone.getObjectByName('mobile-bridge')!.visible = false
    } else panel.position.y -= panel.userData.inspectionLift
    return
  }
  if (id === 'starlink-v2-mini' || id === 'starlink-mobile-2') {
    clone.traverse(part => {
      if (part.userData.solarTurn !== undefined) part.rotateX(part.userData.solarTurn)
    })
    return
  }
  if (id === 'starlink-v1-5') {
    clone.traverse(part => {
      // Tilt about Blender -Y (glTF +Z), then turn the outboard elbow around its local vertical.
      const { tiltAngle, scanAngle } = part.userData
      if (tiltAngle !== undefined) part.rotateZ(tiltAngle)
      if (scanAngle !== undefined) part.rotateY(scanAngle)
    })
    return
  }
  if (id === 'starlink-visorsat') {
    for (const panel of ['notched', 'extended']) clone.getObjectByName(panel + '-shade')!.rotateX(Math.PI / 2)
    return
  }
  if (id === 'starlink-darksat') {
    // Only hide the independent coating meshes. Shared materials and the download stay intact.
    clone.traverse(part => { if (part.userData.darkTrial) part.visible = false })
    return
  }
  if (id === 'starlink-v1') {
    clone.getObjectByName('array-bearing')!.rotateX(-Math.PI / 2)
    return
  }
  if (id === 'starlink-v0-9') {
    clone.traverse(part => {
      const { halfY, halfZ, halfRoll } = part.userData
      if (halfRoll === undefined) return
      part.position.y = halfZ
      part.position.z = -halfY
      part.rotation.set(halfRoll, 0, 0)
    })
    return
  }
  if (id === 'starlink-tintin') {
    // Blender +Y maps to glTF -Z. The deployed pose is stored per joint in metres.
    clone.traverse(part => {
      const { extendedY, extendedRoll } = part.userData
      if (extendedY === undefined) return
      part.position.z = -extendedY
      part.rotation.set(extendedRoll ?? 0, 0, 0)
    })
    return
  }
  if (id === 'dragon-polaris') {
    clone.getObjectByName('nose-pivot')!.rotateX(-118 * Math.PI / 180)
    clone.getObjectByName('eva-hatch-pivot')!.rotateZ(107 * Math.PI / 180)
    return
  }
  if (id === 'dragon-inflight-abort') {
    // At the onset of escape the four-fin trunk is still attached.
    const craft = clone.getObjectByName('escape-vehicle')!
    craft.position.x += 1.85
    craft.position.y += 11
    craft.rotateZ(-.10472)
    craft.getObjectByName('escape-covers')!.visible = false
    return
  }
  if (id === 'dragon-pad-abort') {
    clone.getObjectByName('test-capsule')!.position.y += 6.35
    return
  }
  if (id === 'dragon-v2') {
    const angle = -125 * Math.PI / 180
    clone.getObjectByName('show-lift')!.rotateX(angle)
    clone.getObjectByName('show-hatch')!.rotateX(-angle)
    return
  }
  if (id === 'red-dragon') {
    clone.getObjectByName('landing-feet')!.position.y += .344
    return
  }
  if (id === 'crew-dragon' || id === 'cargo-dragon' || id === 'dragon-cupola') {
    clone.getObjectByName('nose-pivot')!.rotateX(-118 * Math.PI / 180)
    return
  }
  if (id === 'dragon-1' || id === 'dragon-xl' || id === 'dragon-usdv') {
    for (const side of ['port', 'starboard']) clone.getObjectByName('solar-pivot-' + side)!.rotateX(-.3 * Math.PI)
    return
  }
  if (id === 'starship-hls') {
    const car = clone.getObjectByName('lift-car')!
    const lines = clone.getObjectByName('hoist-lines')!
    const lineLength = lines.position.y - car.position.y - 2.29
    car.position.y = 35.1
    lines.scale.y = (lines.position.y - car.position.y - 2.29) / lineLength
    return
  }
  if (id === 'super-heavy') {
    for (let i = 1; i <= 4; i++) clone.getObjectByName('booster-grid-fin-' + i)!.rotateZ(i % 2 ? .41 : -.41)
    return
  }
  if ('foldingFlaps' in spacecraftSpec(id)) {
    // Local +Y follows each hinge, including the two slanted axes on the nose.
    for (const side of ['left', 'right']) {
      const sign = side === 'left' ? -1 : 1
      // The pad photograph of SN9 shows one of the two aft flaps still spread.
      const onPad = id === 'starship-sn9'
      clone.getObjectByName('forward-flap-' + side)!.rotateY(sign * (onPad ? 1.18 : .73))
      if (!onPad || side === 'right') clone.getObjectByName('rear-flap-' + side)!.rotateY(sign * (onPad ? 1.38 : 1.06))
    }
    return
  }
  if ('foldingLegs' in spacecraftSpec(id)) {
    for (let i = 1; i <= 6; i++) clone.getObjectByName('landing-strut-' + i)!.rotateX(Math.PI)
    return
  }
  if (id === 'f9r-dev1') {
    for (let i = 1; i <= 4; i++) clone.getObjectByName('grid-fin-' + i)!.rotateX(-Math.PI / 2)
    return
  }
  if (id === 'bfr-2017' || id === 'bfr-2018') {
    clone.getObjectByName('ship')!.position.y += BFR_GAP[id]
    return
  }
  if (id === 'its-2016') {
    for (let i = 1; i <= 4; i++) clone.getObjectByName('return-fin-' + i)!.rotateX(-Math.PI / 2)
    clone.getObjectByName('ship')!.position.y += 33
    return
  }
  if (id === 'starship-420' || id === 'starship-flight-1' || id === 'starship-flight-2' || id === 'starship-v1' || id === 'starship-v3') {
    if (id === 'starship-flight-2' || id === 'starship-v1') clone.getObjectByName('hotstage')!.position.y += 6
    clone.getObjectByName('ship')!.position.y += 24
  } else if (id === 'starship') {
    clone.getObjectByName('hotstage')!.position.y += 5
    clone.getObjectByName('ship')!.position.y += 13
  } else if (isSingleFalconStudy(id) || isHeavyFalconStudy(id)) {
    if (isHeavyFalconStudy(id)) {
      clone.getObjectByName('side-booster-left')!.position.x -= 4.9
      clone.getObjectByName('side-booster-right')!.position.x += 4.9
    }
    clone.getObjectByName('second-stage')!.position.y += 18
    for (const [name, x] of [['fairing-left', 3.19], ['fairing-right', -3.19]] as const) {
      const half = clone.getObjectByName(name)!
      half.position.x += x
      half.position.y += 21.7
    }
  } else if (id === 'falcon-x' || id === 'falcon-x-heavy' || id === 'falcon-xx') {
    if (id === 'falcon-x-heavy') {
      clone.getObjectByName('side-booster-left')!.position.x -= 8.4
      clone.getObjectByName('side-booster-right')!.position.x += 8.4
    }
    // Leave room to orbit below the enlarged upper bell on narrow screens.
    clone.getObjectByName('second-stage')!.position.y += 32
    for (const [name, x] of [['fairing-left', 6.38], ['fairing-right', -6.38]] as const) {
      const half = clone.getObjectByName(name)!
      half.position.x += x
      half.position.y += 38
    }
  } else if (id === 'falcon-9-v1-0' || id === 'falcon-9-air-dragon') {
    clone.getObjectByName('second-stage')!.position.y += id === 'falcon-9-air-dragon' ? 5.4 : 5.3
    clone.getObjectByName('dragon')!.position.y += 7.05
    clone.getObjectByName('dragon-capsule')!.position.y += 1.08
    clone.getObjectByName('nose-cover')!.position.y += 2.16
  } else {
    if (id === 'falcon-heavy' || id === 'falcon-9-s5' || id === 'falcon-9-s9') {
      clone.getObjectByName('side-booster-left')!.position.x -= 6
      clone.getObjectByName('side-booster-right')!.position.x += 6
    }
    // Give the short air-launch vehicle's upper bell enough clearance.
    const scale = id === 'falcon-9-air' ? .9 : spacecraftSpec(id).height / 70
    clone.getObjectByName('second-stage')!.position.y += 6 * scale
    for (const [name, x] of [['fairing-left', 4.5], ['fairing-right', -4.5]] as const) {
      const fairing = clone.getObjectByName(name)!
      fairing.position.x += x * scale
      fairing.position.y += 10 * scale
    }
  }
}

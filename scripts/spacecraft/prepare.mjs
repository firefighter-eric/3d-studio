// Assemble a self-contained script for Blender MCP safe mode. Never read or
// modify unrelated scenes. The editable copy is saved by a clean background run.
import { execFileSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { resolve } from 'node:path'
import { SPACECRAFT } from '../../src/spacecraft/specs.ts'

export const recipes = {
  'falcon-heavy': ['octaweb', 'falcon', 'heavy', 'falcon_heavy'],
  'starship': ['raptor', 'starship', 'reference_stack', 'starship'],
  'falcon-9': ['octaweb', 'falcon', 'falcon9'],
  'falcon-1': ['falcon', 'pioneer', 'falcon_one'],
  'falcon-5': ['falcon', 'pioneer', 'proposal', 'falcon_five'],
  'falcon-1e': ['falcon', 'pioneer', 'falcon_one_e'],
  'falcon-9-v1-0': ['falcon', 'pioneer', 'dragon_one', 'block_one', 'falcon_cots'],
  'falcon-9-v1-1': ['octaweb', 'falcon', 'legacy', 'cassiope'],
  'falcon-9-ft': ['octaweb', 'falcon', 'legacy', 'full_thrust', 'orbcomm'],
  'falcon-9-2005': ['falcon', 'pioneer', 'proposal', 'nine_narrow'],
  'falcon-9-2005-wide': ['falcon', 'pioneer', 'proposal', 'nine_wide'],
  'falcon-9-s5': ['falcon', 'pioneer', 'proposal', 'twin', 'nine_s5'],
  'falcon-9-s9': ['falcon', 'pioneer', 'proposal', 'twin', 'nine_s9'],
  'falcon-9-air': ['falcon', 'legacy', 'air', 'air_cargo'],
  'falcon-9-air-dragon': ['falcon', 'legacy', 'dragon_one', 'air', 'winged_dragon'],
  'grasshopper': ['falcon', 'struts', 'grasshopper', 'grasshopper'],
  'f9r-dev1': ['falcon', 'struts', 'dev1', 'dev_one'],
  'starhopper': ['raptor', 'struts', 'hopper', 'starhopper'],
  'starhopper-nose': ['raptor', 'struts', 'hopper', 'long_nose', 'january_hopper'],
  'starship-mk1': ['raptor', 'struts', 'bare', 'mk1', 'mark_one'],
  'starship-sn5': ['raptor', 'struts', 'bare', 'hop_legs', 'sn5', 'silo'],
  'starship-sn8': ['raptor', 'struts', 'bare', 'hop_legs', 'suborbital', 'patches', 'sn8', 'sn_eight'],
  'starship-sn10': ['raptor', 'struts', 'bare', 'hop_legs', 'suborbital', 'patches', 'sn10', 'sn_ten'],
  'starship-sn15': ['raptor', 'struts', 'bare', 'hop_legs', 'suborbital', 'patches', 'sn15', 'sn_fifteen'],
  'starship-sn9': ['raptor', 'struts', 'bare', 'hop_legs', 'suborbital', 'patches', 'sn9', 'sn_nine'],
  'starship-sn11': ['raptor', 'struts', 'bare', 'hop_legs', 'suborbital', 'patches', 'sn11', 'sn_eleven'],
  'starship-sn6': ['raptor', 'struts', 'bare', 'hop_legs', 'sn5', 'sn6', 'sn_six'],
  'starship-420': ['raptor', 'starship', 'orbital', 'first_stack', 'first_stack'],
  'starship-flight-1': ['raptor', 'starship', 'orbital', 'flight_one', 'first_flight'],
  'starship-flight-2': ['raptor', 'starship', 'orbital', 'vented', 'flight_two', 'second_flight'],
  'starship-v1': ['raptor', 'starship', 'orbital', 'vented', 'catch', 'flight_five', 'fifth_flight'],
  'starship-v3': ['starship', 'raptor_three', 'block_three', 'ship_39', 'flight_twelve'],
  'super-heavy': ['raptor', 'starship', 'orbital', 'catch', 'b12', 'returned_booster'],
  'starship-hls': ['raptor', 'struts', 'lunar', 'lunar_lander'],
  'its-2016': ['raptor', 'struts', 'transport', 'interplanetary'],
  'its-spaceship': ['raptor', 'struts', 'transport', 'cruise', 'cruise_ship'],
  'bfr-2017': ['raptor', 'struts', 'bfr', 'adelaide', 'adelaide_stack'],
  'bfr-2018': ['raptor', 'struts', 'bfr', 'dearmoon', 'bfr_moon'],
  'dragon-1': ['capsule_finish', 'd1_solar', 'freighter', 'cots_orbit'],
  'crew-dragon': ['capsule_finish', 'd2_trunk', 'docking', 'dragon_two', 'demo_two'],
  'cargo-dragon': ['capsule_finish', 'd2_trunk', 'docking', 'dragon_two', 'resupply', 'crs_22'],
  'red-dragon': ['capsule_finish', 'early_dragon', 'mars', 'mars_dragon'],
  'dragon-xl': ['capsule_finish', 'd1_solar', 'docking', 'logistics', 'gateway', 'near_moon'],
  'dragon-v2': ['capsule_finish', 'early_dragon', 'cabin', 'hawthorne', 'show_dragon'],
  'dragonfly': ['capsule_finish', 'early_dragon', 'dragonfly', 'hover_test'],
  'dragon-pad-abort': ['capsule_finish', 'early_dragon', 'dragonfly', 'pad_abort', 'escape_test'],
  'dragon-cupola': ['capsule_finish', 'd2_trunk', 'docking', 'dragon_two', 'c207', 'cupola', 'inspiration_four'],
  'dragon-polaris': ['capsule_finish', 'd2_trunk', 'docking', 'dragon_two', 'c207', 'polaris', 'polaris_dawn'],
  'dragon-usdv': ['capsule_finish', 'd2_trunk', 'docking', 'dragon_two', 'deorbit', 'us_deorbit'],
  'starlink-tintin': ['microsat', 'tintin', 'microsat_two'],
  'starlink-v0-9': ['solar_blanket', 'flat_bus', 'starlink_zero', 'batch_zero'],
  'starlink-v1': ['solar_blanket', 'flat_bus', 'starlink_one', 'commercial_link'],
  'starlink-darksat': ['solar_blanket', 'flat_bus', 'starlink_one', 'darksat', 'dark_trial'],
  'starlink-visorsat': ['solar_blanket', 'flat_bus', 'starlink_visor', 'sunshade', 'visor_trial'],
  'starlink-v1-5': ['solar_blanket', 'flat_bus', 'laser_terminal', 'starlink_laser', 'laser_link'],
  'starlink-v2-mini': ['solar_blanket', 'flat_bus', 'constellation_bus', 'mini_energy', 'mini_instruments', 'mini_surfaces', 'mini_broadband'],
  'starlink-direct': ['solar_blanket', 'flat_bus', 'constellation_bus', 'mini_energy', 'mini_instruments', 'mini_surfaces', 'direct_cell', 'cellular_link'],
  'starlink-v3': ['solar_blanket', 'flat_bus', 'terabit', 'terabit_array', 'terabit_rf', 'terabit_optics', 'terabit_satellite'],
  'starlink-mobile-2': ['solar_blanket', 'flat_bus', 'mobile_bus', 'mobile_aperture', 'mobile_array', 'mobile_satellite'],
  'starlink-v2': ['solar_blanket', 'flat_bus', 'wide_bus', 'wide_ends', 'wide_blankets', 'full_gen_two'],
  'falcon-x': ['falcon', 'merlin_two', 'future_core', 'future_shell', 'falcon_x'],
  'falcon-x-heavy': ['falcon', 'merlin_two', 'future_core', 'future_shell', 'future_twin', 'falcon_x_heavy'],
  'falcon-xx': ['falcon', 'merlin_two', 'future_core', 'future_shell', 'future_xx', 'falcon_xx'],
  'falcon-9-merlin-2': ['falcon', 'merlin_two', 'future_core', 'future_shell', 'future_nine', 'study_m2'],
  'falcon-9-heavy-merlin-2': ['falcon', 'merlin_two', 'future_core', 'future_shell', 'future_twin', 'future_nine', 'future_short_twin', 'study_m2_triple'],
  'falcon-9-2010-study': ['falcon', 'merlin_two', 'future_core', 'future_shell', 'future_nine', 'future_square', 'study_1d'],
  'falcon-9-heavy-2010-study': ['falcon', 'merlin_two', 'future_core', 'future_shell', 'future_twin', 'future_nine', 'future_short_twin', 'future_square', 'future_nine_heavy', 'study_1d_triple'],
  'starlink-simulator': ['flat_bus', 'simulator', 'mass_simulator'],
  'falcon-reusable-2011': ['falcon', 'dragon_one', 'return_booster', 'return_upper', 'return_dragon', 'reusable_2011'],
  'dragon-inflight-abort': ['octaweb', 'capsule_finish', 'd2_trunk', 'docking', 'dragon_two', 'abort_carrier', 'inflight_abort'],
  'starship-flight-10': ['raptor', 'starship', 'flat_bus', 'simulator', 'tenth_hull', 'payload_slot', 'flight_ten', 'tenth_flight'],
  'super-heavy-b3': ['raptor', 'struts', 'bare', 'barrel_windows', 'booster_three', 'booster_three'],
  'starship-sn4': ['raptor', 'struts', 'bare', 'hop_legs', 'sn5', 'patches', 'early_tank', 'sn4', 'fourth_ship'],
  'starship-sn3': ['raptor', 'struts', 'bare', 'hop_legs', 'sn5', 'early_tank', 'sn3', 'third_ship'],
  'starship-sn1': ['raptor', 'struts', 'bare', 'barrel_windows', 'sn1', 'first_tank'],
  'starship-sn2': ['struts', 'proof_tank', 'sn2', 'second_tank'],
  'starship-sn7': ['struts', 'proof_tank', 'sn7', 'seventh_tank'],
  'starship-sn7-1': ['struts', 'proof_tank', 'sn71', 'seven_one'],
  'starship-sn7-2': ['struts', 'proof_tank', 'sn72', 'seven_two'],
  'starship-test-tank-1': ['struts', 'proof_tank', 'january', 'jan_one', 'january_first'],
  'starship-test-tank-2': ['struts', 'proof_tank', 'january', 'jan_two', 'january_second'],
  'starship-mk2': ['struts', 'mk2', 'mark_two'],
  'super-heavy-bn1': ['struts', 'bn1', 'pathfinder'],
  'super-heavy-bn2-1': ['struts', 'proof_tank', 'booster_fixture', 'bn21', 'short_booster'],
  'super-heavy-b2-1': ['struts', 'proof_tank', 'b21_fixture', 'b21', 'hybrid_booster'],
  'super-heavy-b7-1': ['struts', 'proof_tank', 'b21_fixture', 'b71_cap', 'b71', 'compression_article'],
  'starship-edome': ['struts', 'proof_tank', 'elliptical', 'edome_frame', 'edome', 'edome'],
  'starship-edome-2': ['struts', 'elliptical', 'proof_tank', 'pierced', 'tt14_skin', 'tt14', 'test_tank_14'],
  'super-heavy-b6-1': ['struts', 'proof_tank', 'pierced', 'b61_ribs', 'b61', 'booster_six'],
  'starship-s24-1': ['struts', 'proof_tank', 'pierced', 'b21_fixture', 'skirt', 's241_rig', 's241', 'ship_skirt_test'],
  'starship-s26-1': ['struts', 'proof_tank', 'pierced', 'elliptical', 'skirt', 's261_ports', 's261', 'test_tank_13'],
  'starship-s24-2': ['struts', 'proof_tank', 'pierced', 's242_head', 's242_rack', 's242', 'payload_test'],
  'starship-hot-stage-test': ['struts', 'proof_tank', 'pierced', 'hsr_vents', 'hsr_dome', 'hsr', 'hot_stage_test'],
  'super-heavy-b14-1': ['struts', 'proof_tank', 'pierced', 'b141_mounts', 'b141_hull', 'b141', 'catch_trial'],
  'starship-tt16': ['struts', 'proof_tank', 'pierced', 'skirt', 'tt16_yoke', 'tt16_equipment', 'tt16', 'ship_tank_sixteen'],
  'super-heavy-b18-1': ['struts', 'proof_tank', 'pierced', 'b18_stock', 'b181_seats', 'b181', 'booster_aft_17'],
  'super-heavy-b18-3': ['struts', 'proof_tank', 'pierced', 'b18_stock', 'skirt', 'b183_truss', 'b183_socket', 'b183', 'truss_trial'],
  'starship-s39-1': ['struts', 'proof_tank', 'pierced', 'b18_stock', 'skirt', 's391', 's391_skin', 's391_press', 'v3_ship_aft'],
  'starship-s43-1': ['struts', 'proof_tank', 'pierced', 'b18_stock', 's431_nose', 's431_pez', 's431', 'header_trial'],
  'starship-nc12': ['struts', 'pierced', 'nose_cage', 'nc12_base', 'nc12', 'first_nose_proof'],
  'starship-nc31': ['struts', 'pierced', 'nose_cage', 'nc12_base', 'nc31_cap', 'nc31', 'nc31_cage', 'second_nose_proof'],
  'super-heavy-landing-tank': ['struts', 'nose_cage', 'landing_tank', 'tt20_instruments', 'tt20_fixture', 'landing_tank_trial'],
  'starship-s26': ['raptor', 'pierced', 'ship26', 's26_nose', 's26_hardware', 's26_frost', 'ship26_static_fire'],
  'super-heavy-b23': ['engines', 'steel_barrel', 'raptor_three', 'block_three', 'flight_sixteen', 'b23_catch', 'booster_23', 'flight16_booster'],
  'starship-s43': ['engines', 'steel_barrel', 'raptor_three', 'flight_sixteen', 's43_surfaces', 's43_body', 'ship_43', 'flight16_ship'],
  'starbase-tower-2': ['starbase', 'tower_frame', 'tower_two', 'flight16_tower'],
  'starbase-chopsticks': ['starbase', 'carriage', 'chopsticks', 'flight16_arms'],
  'starbase-ship-qd': ['starbase', 'qd_shoulder', 'ship_qd', 'flight16_ship_arm'],
  'starbase-viewpoint': ['camera_bank', 'flight16_camera_bank'],
  'starbase-mount-2': ['starbase', 'mount_two', 'launch_mount_two'],
  'starbase-pad-2': ['starbase', 'pad_two', 'pad_two'],
  'starbase-tank-farm': ['starbase', 'vessels', 'tank_farm', 'tank_farm'],
  'starbase-deluge-yard': ['starbase', 'vessels', 'deluge_yard', 'deluge_yard'],
  'starbase-pad-1': ['starbase', 'tower_frame', 'tower_one', 'tower_one'],
  'starbase-crawler-crane': ['starbase', 'crawler_crane', 'crawler_crane'],
  'starbase-trench-1': ['starbase', 'trench_one', 'trench_one'],
  'starlink-group-31-3': ['flat_bus', 'terabit', 'folded_v3', 'flight16_group'],
  'starship-pez-dispenser': ['starbase', 'pez', 's43_dispenser'],
  'starbase-coast': ['starbase', 'coast', 'starbase_coast'],
  'starbase-build-site': ['beams', 'sweep', 'production', 'starbase_build_site'],
  'starbase-booster-transport': ['starbase', 'spmt', 'booster_transport', 'booster_transport'],
  'starbase-ship-transport': ['beams', 'spmt', 'ship_transport', 'ship_transport'],
  'dragon-c101': ['marks', 'capsule_finish', 'c101', 'c101'],
  'hawthorne-mission-control': ['beams', 'marks', 'capsule_finish', 'c101', 'mission_control', 'hawthorne_control'],
  'flight16-earth': ['earth', 'flight_earth'],
  'flight16-webcast-studio': ['beams', 'sweep', 'consoles', 'on_air', 'webcast', 'webcast_studio'],
  'starbase-raptor-gallery': ['beams', 'sweep', 'consoles', 'on_air', 'gallery_engines', 'raptor_gallery', 'raptor_gallery'],
}

export async function prepare(id, action = 'prepare') {
  const spec = SPACECRAFT.find(s => s.id === id)
  const recipe = Object.hasOwn(recipes, id) && recipes[id]
  if (!spec || !recipe) throw new Error('Missing Blender recipe for ' + id)
  const dir = resolve('output/spacecraft', id)
  await mkdir(dir, { recursive: true })
  const target = resolve(dir, id)
  // Ship only the shared helpers used by the recipe to Blender MCP.
  // Standalone Dragon models have their own jets. Only the abort stack
  // includes a Falcon carrier and requires the shared engine array.
  // The six-post test rigs need neither launch markings nor engines.
  // Flight 16 recipes explicitly list just the launch helpers they use.
  // Avoid sending the entire lettering library for an unmarked booster.
  const needsLaunchParts = spec.flight !== 16 && spec.kind !== 'satellite' && !recipe.includes('nose_cage')
  const launchParts = !needsLaunchParts || recipe.includes('simulator') ? [] : ['marks']
  if (needsLaunchParts && (!recipe.includes('capsule_finish') || recipe.includes('octaweb'))) {
    launchParts.push('engines')
  }
  const shared = { mission_control: 'consoles', earth: 'atmosphere', starship: 'steel_barrel', starbase: 'beams', marks: 'sweep' }
  const sources = ['workshop', ...launchParts, ...recipe.slice(0, -1), 'deliver']
    .flatMap(source => shared[source] ? [shared[source], source] : [source])
  const scripts = await Promise.all(sources.map(s => readFile('scripts/spacecraft/' + s + '.py','utf8')))
  const literal = value => JSON.stringify(value)
  const terrain = id === 'starbase-coast' ? await (await import('./coast.mjs')).coastMaps(dir) : undefined
  const paint = recipe.includes('c101')
    ? await (await import('./scorch.mjs')).c101Maps(dir, id !== 'dragon-c101')
    : undefined
  const mccScreen = sources.includes('consoles')
    ? await (await import('./console.mjs')).consoleMap(dir)
    : undefined
  const bellPaint = recipe.includes('gallery_engines') ? await (await import('./gallery.mjs')).exhibitAtlas(dir) : undefined
  const keycaps = recipe.includes('on_air') ? await (await import('./console.mjs')).keyLegends(dir) : undefined
  const earth = id === 'flight16-earth' ? await (await import('./earth.mjs')).earthMaps(dir) : undefined
  const args = [id, spec.source, spec.height, ...('diameter' in spec ? [spec.diameter] : [])].map(literal).join(', ')
  const code = [
    action === 'archive' ? 'ARCHIVE_ONLY = True' : 'ARCHIVE_ONLY = False',
    ...(terrain ? ['COAST = ' + literal(terrain)] : []),
    ...(paint ? ['C101_MAPS = ' + literal(paint)] : []),
    ...(mccScreen ? ['MCC_SCREEN = ' + literal(mccScreen)] : []),
    ...(bellPaint ? ['GALLERY_MAP = ' + literal(bellPaint)] : []),
    ...(keycaps ? ['KEYCAPS = ' + literal(keycaps)] : []),
    ...(earth ? ['EARTH = ' + literal(earth)] : []),
    ...scripts,
    recipe.at(-1) + '(start_scene(' + args + '))',
    'deliver(' + literal(id) + ', ' + literal(target) + ')',
  ].join('\n\n')
  await writeFile(target + '.py', code + '\n')
  if (action !== 'prepare') {
    if (!['archive', 'build'].includes(action)) throw Error('Use archive or build')
    const app = '/Applications/Blender.app/Contents/MacOS/Blender'
    execFileSync(process.env.BLENDER_PATH || (existsSync(app) ? app : 'blender'),
      ['-b', '--factory-startup', '--python-exit-code', '1', '-P', target + '.py', '--', action],
      { stdio: 'inherit' })
  }
  return code
}

if (import.meta.main) await prepare(process.argv[2], process.argv[3])

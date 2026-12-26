import { flight16Study } from './flight16'
import { BFR_GAP } from './assemblies'
import { isHeavyFalconStudy, isSingleFalconStudy, spacecraftFrameHeight, spacecraftSpec, type SpacecraftId, type SpacecraftView } from './specs'

// At 286 × 600 a wide spacecraft needs the camera farther away to fit both arrays.
export function spacecraftMaxDistance(id: SpacecraftId) {
  // A low strip of coast is nearly twenty times as long as it is tall.
  if (id === 'starbase-raptor-gallery') return 141
  if (id === 'flight16-webcast-studio') return 199
  if (id === 'hawthorne-mission-control') return 118
  if (id === 'starbase-coast') return 850
  if (id === 'starbase-build-site') return 160
  if (id === 'starbase-ship-transport') return 174
  if (id === 'starbase-viewpoint') return 560
  if (id === 'starbase-pad-2') return 102
  if (id === 'starbase-tank-farm') return 280
  if (id === 'starbase-deluge-yard') return 185
  if (id === 'starbase-crawler-crane') return 116
  if (id === 'starbase-trench-1') return 163
  return ['starlink-tintin', 'starlink-v2-mini', 'starlink-direct', 'starlink-v3', 'starlink-mobile-2', 'starlink-v2'].includes(id) ? 240 : 72
}

type Shot = { fov?: number; target: [number, number, number]; offset: [number, number, number] }

const standard = [['full', '全貌'], ['upper', '上面级'], ['engines', '发动机']] as const
export function inspectionViews(id: SpacecraftId): ReadonlyArray<readonly [SpacecraftView, string]> {
  const study = flight16Study(id)
  if (study) return study.cameras.map(([value, label]) => [value, label] as const)
  if (id === 'starhopper') return [['full','全貌'], ['upper','圆顶'], ['mounts','侧舱盖'], ['legs','支腿'], ['engines','发动机']]
  if (id === 'starhopper-nose') return [['full','全貌'], ['upper','鼻锥'], ['mounts','旗标'], ['legs','支腿'], ['engines','发动机']]
  if (id === 'starship-mk1') return [['full','全貌'], ['upper','鼻锥'], ['fins','前翼'], ['legs','尾翼'], ['mounts','舱盖'], ['ring','内壁'], ['engines','喷口']]
  if (id === 'starship-sn6') return [['full','全貌'], ['upper','配重'], ['mounts','瓶架'], ['fins','蓝标'], ['ring','舱盖'], ['legs','支腿'], ['engines','喷口']]
  if (id === 'starship-sn5') return [['full','全貌'], ['upper','配重'], ['mounts','气瓶'], ['legs','支腿'], ['engines','发动机']]
  if (id === 'starship-sn11') return [['full','全貌'], ['upper','鼻锥'], ['tiles','瓦阵'], ['mounts','试样'], ['fins','前翼'], ['legs','尾翼'], ['engines','喷口']]
  if (id === 'starship-sn9') return [['full','全貌'], ['upper','鼻锥'], ['tiles','瓦阵'], ['mounts','卡扣'], ['fins','前翼'], ['legs','尾翼'], ['engines','喷口']]
  if (id === 'starship-sn15') return [['full','全貌'], ['upper','鼻锥'], ['tiles','瓦阵'], ['mounts','天线'], ['fins','前翼'], ['legs','尾翼'], ['engines','喷口']]
  if (id === 'starship-sn10' || id === 'starship-sn8') return [['full','全貌'], ['upper','鼻锥'], ['tiles','隔热瓦'], ['fins','前翼'], ['legs','尾翼'], ['engines','发动机']]
  if (id === 'f9r-dev1') return [['full','全貌'], ['legs','着陆腿'], ['fins','栅格翼'], ['engines','发动机'], ['upper','顶部']]
  if (id === 'grasshopper') return [['full','全貌'], ['legs','固定腿'], ['mounts','气瓶架'], ['engines','发动机'], ['upper','顶部']]
  if (id === 'falcon-9-air-dragon') return [['full', '全貌'], ['upper', '龙飞船'], ['engines', '发动机'], ['mounts', '翼面挂点'], ['coupling', '二级喷口']]
  if (id === 'falcon-9-air') return [...standard, ['mounts', '翼面挂点'], ['coupling', '二级喷口']]
  if (id === 'falcon-9-v1-0') return [['full','全貌'], ['upper','龙飞船'], ['engines','发动机'], ['coupling','二级喷口']]
  if (id === 'falcon-9-v1-1') return [...standard, ['coupling', '二级喷口']]
  if (id === 'falcon-9-ft') return [...standard, ['fins', '栅格翼'], ['legs', '着陆腿']]
  if (id === 'falcon-9') return [...standard, ['fins', '栅格翼']]
  if (id === 'falcon-9-s5' || id === 'falcon-9-s9') return [...standard, ['mounts', '侧芯连接'], ['coupling', '二级喷口']]
  if (id === 'falcon-heavy') return [...standard, ['mounts', '侧芯连接']]
  if (id === 'its-2016') return [
    ['full', '全貌'], ['upper', '飞船'], ['mounts', '观景窗'], ['tiles', '舷窗'],
    ['ring', '翼身'], ['fins', '栅格翼'], ['coupling', '船底'], ['engines', '箭底'],
  ]
  if (id === 'its-spaceship') return [
    ['full', '全貌'], ['upper', '船首'], ['mounts', '观景窗'], ['fins', '太阳翼'],
    ['tiles', '折面'], ['ring', '翼根'], ['legs', '腹面'], ['engines', '船尾'],
  ]
  if (id === 'bfr-2017') return [
    ['full', '全貌'], ['upper', '飞船'], ['mounts', '观景窗'], ['tiles', '舷窗'],
    ['fins', '三角翼'], ['ring', '级间段'], ['legs', '尾罩'], ['coupling', '船底'], ['engines', '箭底'],
  ]
  if (id === 'bfr-2018') return [
    ['full', '全貌'], ['upper', '飞船'], ['mounts', '观景窗'], ['tiles', '舷窗'],
    ['fins', '前翼'], ['legs', '尾翼'], ['ring', '脚垫'], ['coupling', '船底'], ['engines', '箭底'],
  ]
  if (id === 'dragon-1') return [
    ['full', '全貌'], ['upper', '停靠环'], ['mounts', '抓取点'], ['legs', '喷口'],
    ['fins', '太阳翼'], ['tiles', '电池片'], ['ring', '翼根'], ['engines', '货舱'],
  ]
  if (id === 'crew-dragon') return [
    ['full', '全貌'], ['coupling', '对接环'], ['upper', '鼻罩'], ['mounts', '舷窗'],
    ['legs', '逃逸口'], ['fins', '尾翼'], ['tiles', '电池片'], ['engines', '货舱'],
  ]
  if (id === 'cargo-dragon') return [
    ['full', '全貌'], ['coupling', '对接环'], ['upper', '鼻罩'], ['mounts', '侧喷口'],
    ['legs', '侧壁'], ['fins', '尾翼'], ['tiles', '电池片'], ['engines', '舱内载荷'], ['ring', '固定带'],
  ]
  if (id === 'red-dragon') return [
    ['full', '全貌'], ['upper', '前窗'], ['mounts', '侧壁'], ['tiles', '标识'],
    ['fins', '侧舱'], ['legs', '支腿'], ['ring', '热盾'], ['engines', '喷口'],
  ]
  if (id === 'dragon-xl') return [
    ['full', '全貌'], ['upper', '对接端'], ['mounts', '抓取点'], ['legs', '喷口组'],
    ['fins', '太阳翼'], ['tiles', '电池片'], ['ring', '翼根'], ['engines', '尾部货架'],
  ]
  if (id === 'dragon-v2') return [
    ['full', '全貌'], ['upper', '舱门'], ['coupling', '座舱'], ['mounts', '舷窗'],
    ['tiles', '标识'], ['engines', '侧舱'], ['legs', '支脚'], ['ring', '舱底'],
  ]
  if (id === 'dragonfly') return [
    ['full', '全貌'], ['upper', '吊点'], ['mounts', '舷窗'], ['tiles', '标识'],
    ['fins', '侧舱'], ['legs', '侧孔'], ['engines', '双喷口'], ['ring', '舱底'],
  ]
  if (id === 'dragon-pad-abort') return [
    ['full', '全貌'], ['upper', '试验舱'], ['mounts', '舷窗'], ['fins', '稳定翼'],
    ['tiles', '接口'], ['engines', '双喷口'], ['ring', '尾舱'], ['coupling', '舱底'],
  ]
  if (id === 'dragon-cupola') return [
    ['full', '全貌'], ['coupling', '穹顶'], ['upper', '鼻罩'], ['mounts', '任务标志'],
    ['tiles', '舷窗'], ['legs', '逃逸口'], ['fins', '尾翼'], ['engines', '货舱'],
  ]
  if (id === 'dragon-polaris') return [
    ['full', '全貌'], ['coupling', '出舱口'], ['ring', '舱内'], ['upper', '鼻罩'],
    ['mounts', '舷窗'], ['legs', '逃逸口'], ['fins', '尾翼'], ['engines', '舱底'], ['tiles', '终端'],
  ]
  if (id === 'dragon-usdv') return [
    ['full', '全貌'], ['upper', '对接端'], ['mounts', '货舱'], ['tiles', '电池片'],
    ['fins', '太阳翼'], ['ring', '翼根'], ['legs', '喷口'], ['engines', '尾部阵列'],
  ]
  if (id === 'starlink-tintin') return [
    ['full', '全貌'], ['upper', '通信面板'], ['ring', '背部筋板'], ['mounts', '光学头'],
    ['legs', '桁架'], ['fins', '收拢框'], ['coupling', '展开'], ['tiles', '电池片'],
  ]
  if (id === 'starlink-v0-9') return [
    ['full', '全貌'], ['upper', '星体'], ['ring', '对地面'], ['engines', '推进器'],
    ['mounts', '反射面'], ['fins', '翼根'], ['tiles', '电池片'], ['coupling', '半展'],
  ]
  if (id === 'starlink-v1') return [
    ['full', '全貌'], ['ring', '对地面'], ['upper', '设备面'], ['engines', '推进器'],
    ['mounts', '碟面'], ['legs', '星敏感器'], ['fins', '翼根'], ['tiles', '电池片'], ['coupling', '平展'],
  ]
  if (id === 'starlink-darksat') return [
    ['full', '全貌'], ['ring', '深色原版'], ['coupling', '白色对照'], ['mounts', '碟面'],
    ['upper', '设备面'], ['fins', '贴层'], ['engines', '推进器'], ['tiles', '电池片'],
  ]
  if (id === 'starlink-visorsat') return [
    ['full', '全貌'], ['ring', '遮阳板'], ['upper', '对地面'], ['fins', '铰链'],
    ['mounts', '端架'], ['legs', '星敏感器'], ['tiles', '电池片'], ['coupling', '收起'],
  ]
  if (id === 'starlink-v1-5') return [
    ['full', '全貌'], ['upper', '对地面'], ['ring', '激光终端'], ['coupling', '偏转'],
    ['mounts', '碟形天线'], ['tiles', '镜面膜'], ['legs', '支撑杆'], ['fins', '太阳翼'],
  ]
  if (id === 'starlink-v2-mini') return [
    ['full', '全貌'], ['upper', '对地面'], ['mounts', '碟形天线'], ['ring', '激光终端'],
    ['engines', '推进器'], ['tiles', '背面'], ['legs', '翼根'], ['fins', '反作用轮'], ['coupling', '转动双翼'],
  ]
  if (id === 'starlink-direct') return [
    ['full', '全貌'], ['stowed', '收纳位置'], ['upper', '直连天线'], ['ring', '阵元'], ['mounts', '支座'],
    ['engines', '推进器'], ['legs', '激光终端'], ['tiles', '星体背面'], ['coupling', '拆开查看'], ['fins', '天线背板'],
  ]
  if (id === 'starlink-v3') return [
    ['full', '全貌'], ['upper', '相控阵'], ['ring', '激光终端'], ['mounts', '回传天线'],
    ['engines', '端部设备'], ['tiles', '背面'], ['legs', '支臂'], ['fins', '太阳翼'], ['coupling', '偏转天线'],
  ]
  if (id === 'starlink-mobile-2') return [
    ['full', '全貌'], ['upper', '直连天线'], ['ring', '阵元'], ['mounts', '桁架'],
    ['tiles', '星体'], ['fins', '碟形天线'], ['engines', '端部设备'], ['legs', '翼根'], ['coupling', '转动双翼'],
  ]
  if (id === 'starlink-v2') return [
    ['full', '全貌'], ['upper', '中央纵梁'], ['engines', '端部'], ['ring', '支座'],
    ['mounts', '圆盘'], ['tiles', '星体背面'], ['legs', '翼根'], ['coupling', '展开双翼'], ['fins', '电池片'],
  ]
  if (id === 'falcon-x-heavy') return [
    ['full', '全貌'], ['upper', '整流罩'], ['engines', '发动机'], ['fins', '侧芯'],
    ['mounts', '连接座'], ['coupling', '二级喷口'],
  ]
  if (id === 'falcon-x') return [
    ['full', '全貌'], ['upper', '整流罩'], ['engines', '发动机'], ['mounts', '尾罩'],
    ['ring', '鹰徽'], ['coupling', '二级喷口'],
  ]
  if (id === 'falcon-xx') return [
    ['full', '全貌'], ['upper', '整流罩'], ['engines', '发动机'], ['mounts', '尾罩'],
    ['ring', '鹰徽'], ['coupling', '二级喷口'],
  ]
  if (isHeavyFalconStudy(id)) return [
    ['full', '全貌'], ['upper', '整流罩'], ['engines', '发动机'], ['fins', '侧芯'],
    ['mounts', '连接座'], ['coupling', '二级喷口'],
  ]
  if (isSingleFalconStudy(id)) return [
    ['full', '全貌'], ['upper', '整流罩'], ['engines', '发动机'], ['mounts', '尾裙'],
    ['ring', '鹰徽'], ['coupling', '二级喷口'],
  ]
  if (id === 'starlink-simulator') return [
    ['full', '全貌'], ['upper', '长槽'], ['mounts', '中央接缝'], ['legs', '端框'],
    ['tiles', '背面'], ['engines', '侧视'],
  ]
  if (id === 'falcon-reusable-2011') return [
    ['full', '全貌'], ['upper', '龙飞船'], ['engines', '一级喷口'], ['legs', '一级支腿'],
    ['ring', '二级'], ['tiles', '隔热罩'], ['coupling', '二级支腿'], ['mounts', '返回舱'],
  ]
  if (id === 'dragon-inflight-abort') return [
    ['full', '全貌'], ['upper', '龙飞船'], ['legs', '逃逸喷口'], ['fins', '尾舱'],
    ['coupling', '分离接口'], ['tiles', '支腿痕迹'], ['ring', '级间段'], ['engines', '发动机'],
  ]
  if (id === 'starship-flight-10') return [
    ['full', '全貌'], ['upper', '货舱门'], ['coupling', '释放瞬间'], ['mounts', '舱内俯视'], ['legs', '舱内侧视'],
    ['tiles', '隔热瓦'], ['fins', '前襟翼'], ['engines', '发动机'], ['ring', '背风面'],
  ]
  if (id === 'super-heavy-b3') return [
    ['full', '全貌'], ['upper', '顶部开口'], ['ring', '加强带'], ['mounts', '气瓶架'],
    ['legs', '裙段'], ['engines', '发动机'],
  ]
  if (id === 'starship-sn4') return [
    ['full', '全貌'], ['upper', '穹顶'], ['mounts', '气瓶组'], ['ring', '背面'],
    ['engines', '舱底'], ['legs', '短支腿'], ['tiles', '隔热瓦'], ['fins', '舱内'],
  ]
  if (id === 'starship-sn3') return [
    ['full', '全貌'], ['mounts', '三联气瓶'], ['upper', '顶盖'], ['ring', '侧面'],
    ['tiles', '方位标记'], ['engines', '舱底'], ['legs', '短支腿'],
  ]
  if (id === 'starship-sn1') return [
    ['full', '全貌'], ['mounts', '气瓶组'], ['ring', '侧面'], ['upper', '穹顶'],
    ['tiles', '裙段开口'], ['fins', '线束'], ['engines', '舱底'],
  ]
  if (id === 'starship-sn2') return [
    ['full', '全貌'], ['mounts', '顶阀'], ['ring', '侧面'], ['upper', '穹顶'],
    ['tiles', '裙段焊点'], ['fins', '检修盖'], ['engines', '推力座'],
  ]
  if (id === 'starship-sn7') return [
    ['full', '全貌'], ['mounts', '顶口'], ['ring', '侧面'], ['upper', '穹顶'],
    ['tiles', '加强筋'], ['fins', '罐壁'], ['engines', '下封头'],
  ]
  if (id === 'starship-sn7-1') return [
    ['full', '全貌'], ['mounts', '双阀'], ['ring', '侧面'], ['upper', '穹顶'],
    ['tiles', '接口'], ['fins', '斜支片'], ['legs', '下支座'], ['engines', '罐底'],
  ]
  if (id === 'starship-sn7-2') return [
    ['full', '全貌'], ['tiles', '检修口'], ['ring', '侧面'], ['upper', '穹顶'],
    ['fins', '竖筋'], ['legs', '支架'], ['engines', '下封头'], ['coupling', '合缝'],
  ]
  if (id === 'starship-test-tank-1') return [
    ['full', '全貌'], ['upper', '封头'], ['ring', '侧面'], ['tiles', '吊耳'],
    ['fins', '圆管'], ['legs', '链条'], ['engines', '罐底'], ['coupling', '合缝'],
  ]
  if (id === 'starship-test-tank-2') return [
    ['full', '全貌'], ['upper', '上封头'], ['ring', '侧面'], ['mounts', '蓝阀'],
    ['tiles', '霜线'], ['legs', '拉带'], ['engines', '下封头'],
  ]
  if (id === 'starship-mk2') return [
    ['full', '全貌'], ['ring', '主筒'], ['mounts', '双孔盖板'], ['tiles', '舱口'],
    ['fins', '过渡段'], ['upper', '鼻锥'], ['engines', '仰视'],
  ]
  if (id === 'super-heavy-bn1') return [
    ['full', '全貌'], ['upper', '顶部'], ['coupling', '合缝'], ['ring', '连接带'],
    ['tiles', '圆口'], ['legs', '裙段'], ['engines', '底部'],
  ]
  if (id === 'super-heavy-bn2-1') return [
    ['full', '全貌'], ['upper', '顶缘'], ['tiles', '侧舱口'], ['ring', '竖筋'],
    ['legs', '台架'], ['fins', '液压缸'], ['coupling', '底板'],
  ]
  if (id === 'super-heavy-b2-1') return [
    ['full', '全貌'], ['upper', '吊点'], ['tiles', '点焊'], ['fins', '环形平台'],
    ['legs', '油缸'], ['engines', '锥底'], ['coupling', '斜支座'],
  ]
  if (id === 'super-heavy-b7-1') return [
    ['full', '全貌'], ['upper', '上盖'], ['legs', '束带'], ['fins', '吊耳'],
    ['tiles', '筒壁'], ['ring', '罐顶'], ['engines', '底部'], ['coupling', '底板'],
  ]
  if (id === 'starship-edome') return [
    ['full', '全貌'], ['upper', '上封头'], ['engines', '下封头'], ['coupling', '短管'],
    ['fins', '斜撑'], ['legs', '支架'], ['ring', '圆盖'], ['tiles', '竖筋'],
  ]
  if (id === 'starship-edome-2') return [
    ['full', '全貌'], ['upper', '上封头'], ['ring', '三角孔'], ['legs', '侧接管'],
    ['fins', '椭圆口'], ['tiles', '纵筋'], ['engines', '下封头'], ['coupling', '内壁'],
  ]
  if (id === 'super-heavy-b6-1') return [
    ['full', '全貌'], ['upper', '前封头'], ['ring', '上段圆孔'], ['legs', '侧口'],
    ['fins', '竖筋'], ['tiles', '标签'], ['engines', '底部'], ['coupling', '合拢处'],
  ]
  if (id === 'starship-s24-1') return [
    ['full', '全貌'], ['fins', '铰座'], ['legs', '束带'], ['upper', '压环'],
    ['tiles', '焊点'], ['ring', '快断接口'], ['engines', '内壁'], ['coupling', '尾裙'],
  ]
  if (id === 'starship-s26-1') return [
    ['full', '全貌'], ['upper', '上封头'], ['fins', '竖筋'], ['ring', '圆盖'],
    ['mounts', '快断接口'], ['tiles', '侧孔'], ['engines', '罐底'], ['coupling', '尾裙'],
  ]
  if (id === 'starship-s24-2') return [
    ['full', '全貌'], ['tiles', '载荷出口'], ['legs', '加强板'], ['coupling', '输送架'],
    ['upper', '上封头'], ['fins', '法兰口'], ['mounts', '检修口'], ['engines', '舱底'],
  ]
  if (id === 'starship-hot-stage-test') return [
    ['full', '全貌'], ['tiles', '通风孔'], ['legs', '宽支柱'], ['fins', '栅翼接口'],
    ['upper', '尾裙'], ['ring', '对位座'], ['coupling', '前封头'], ['engines', '底环'],
  ]
  if (id === 'super-heavy-b14-1') return [
    ['full', '全貌'], ['mounts', '承力销'], ['fins', '栅翼接口'], ['upper', '前封头'],
    ['coupling', '内筋'], ['legs', '加强带'], ['tiles', '检修盖'], ['ring', '接口环'], ['engines', '筒底'],
  ]
  if (id === 'starship-tt16') return [
    ['full', '全貌'], ['fins', '吊具'], ['mounts', '侧孔'], ['tiles', '阀座'],
    ['legs', '加强带'], ['ring', '吊耳'], ['upper', '上封头'], ['engines', '尾段'],
  ]
  if (id === 'super-heavy-b18-1') return [
    ['full', '全貌'], ['fins', '支臂'], ['mounts', '检修孔'], ['tiles', '上层圆孔'],
    ['legs', '底边接口'], ['ring', '安装座'], ['upper', '顶缘'], ['engines', '尾部'],
  ]
  if (id === 'super-heavy-b18-3') return [
    ['full', '全貌'], ['upper', '顶环'], ['fins', '斜撑'], ['mounts', '栅格翼座'],
    ['tiles', '双脚支座'], ['legs', '加强带'], ['engines', '筒底'], ['coupling', '分段接口'],
  ]
  if (id === 'starship-s39-1') return [
    ['full', '全貌'], ['upper', '加载架'], ['legs', '拉杆'], ['fins', '霜线'],
    ['mounts', '侧孔'], ['tiles', '加强带'], ['ring', '吊点'], ['engines', '裙底'],
  ]
  if (id === 'starship-s43-1') return [
    ['full', '全貌'], ['upper', '锥顶吊耳'], ['mounts', '鼻锥侧孔'], ['tiles', '捕获销'],
    ['fins', '载荷出口'], ['legs', '舱壁圆孔'], ['ring', '加强带'], ['engines', '舱底'], ['coupling', '分配器'],
  ]
  if (id === 'starship-nc12') return [
    ['full', '全貌'], ['upper', '顶梁'], ['legs', '加载支座'], ['fins', '交叉拉索'],
    ['ring', '底座'], ['tiles', '锥面'], ['mounts', '侧孔'], ['engines', '钝头'],
  ]
  if (id === 'starship-nc31') return [
    ['full', '全貌'], ['upper', '顶框'], ['legs', '加载臂'], ['fins', '拉索'],
    ['ring', '底座'], ['tiles', '吊耳'], ['mounts', '长圆孔'], ['engines', '试验帽'],
  ]
  if (id === 'super-heavy-landing-tank') return [
    ['full', '全貌'], ['upper', '平台'], ['legs', '加载臂'], ['fins', '内框'],
    ['ring', '格栅'], ['tiles', '包覆层'], ['mounts', '罐底夹具'], ['engines', '阀组'],
  ]
  if (id === 'starship-s26') return [
    ['full', '全貌'], ['upper', '鼻锥'], ['tiles', '六角孔'], ['mounts', '侧舱口'],
    ['fins', '三联管路'], ['ring', '霜带'], ['legs', '接口板'], ['engines', '发动机'],
  ]
  if (id === 'starship-hls') return [
    ['full', '全貌'], ['upper', '舷窗'], ['mounts', '舱门'], ['tiles', '平台'],
    ['ring', '侧喷口'], ['legs', '支腿'], ['engines', '船底'],
  ]
  if (id === 'super-heavy') return [
    ['full', '全貌'], ['upper', '上沿'], ['mounts', '支点'], ['fins', '栅翼'],
    ['tiles', '外罩'], ['ring', '尾裙'], ['legs', '喷口'], ['engines', '箭底'],
  ]
  if (id === 'starship-v3') return [
    ['full', '全貌'], ['upper', '船身'], ['mounts', '舱口'], ['ring', '桁架'],
    ['fins', '栅翼'], ['legs', '尾段'], ['coupling', '船底'], ['engines', '箭底'],
  ]
  if (id === 'starship-v1') return [
    ['full', '全貌'], ['upper', '船身'], ['tiles', '编号'], ['mounts', '翼根'], ['ring', '热分级'],
    ['fins', '支点'], ['coupling', '船底'], ['engines', '箭底'],
  ]
  if (id === 'starship-420' || id === 'starship-flight-1' || id === 'starship-flight-2') {
    return [
      ['full', '全貌'], ['upper', '船身'], id === 'starship-420' ? ['tiles', '瓦阵'] : ['mounts', '背标'],
      ['ring', id === 'starship-flight-2' ? '热分级' : '接口'], ['fins', '栅翼'], ['coupling', '船底'], ['engines', '箭底'],
    ]
  }
  if (id === 'starship') return [...standard, ['tiles', '隔热瓦'], ['ring', '热分级']]
  if (id === 'falcon-1' || id === 'falcon-1e' || id === 'falcon-5' || id === 'falcon-9-2005' || id === 'falcon-9-2005-wide') return [...standard, ['coupling', '二级喷口']]
  return standard
}

// Express close-ups in the same metre-based, Z-up coordinates used in Blender.
// Frame the subject by distance, with an independent minimum for narrow screens.
function camera(heightMetres: number, aspect: number, displayHeight = 5.8) {
  const unit = displayHeight / heightMetres
  const yaw = -.45
  return ([x, y, z]: Shot['target'], azimuth: number, elevation: number, distance: number, across = distance): Shot => {
    const a = azimuth * Math.PI / 180 + yaw, e = elevation * Math.PI / 180
    const radius = unit * Math.max(distance, across / aspect)
    return {
      target: [(x * Math.cos(yaw) - y * Math.sin(yaw)) * unit, (z - heightMetres / 2) * unit,
        (-x * Math.sin(yaw) - y * Math.cos(yaw)) * unit],
      offset: [radius * Math.sin(a) * Math.cos(e), radius * Math.sin(e), radius * Math.cos(a) * Math.cos(e)],
    }
  }
}

// Leave the photo area between the inspection buttons and the orbit toolbar.
// A 35-degree field of view needs 1.586 heights of distance at zero elevation.
// Include a little extra for perspective on splayed legs and tilted surfaces.
function fullDistance(metres: number, canvasHeight: number, depthAllowance = 1.705) {
  return metres * depthAllowance * canvasHeight / Math.max(180, canvasHeight - 220)
}

// All stacks are displayed 5.8 units tall, rotated -0.45 radians in the gallery.
export function spacecraftShot(id: SpacecraftId, view: SpacecraftView, separated: boolean,
  width: number, height: number): Shot {
  const study = flight16Study(id)
  if (study) {
    const frame = camera(spacecraftFrameHeight(spacecraftSpec(id)), width / height)
    const [, , target, azimuth, elevation, span, across] =
      separated && view === 'full' && study.expandedOverview
        ? study.expandedOverview
        : study.cameras.find(([name]) => name === view) ?? study.cameras[0]
    return frame(target, azimuth, elevation, fullDistance(span, height), across)
  }
  const fit = Math.max(1, .52 * height / width)
  const narrow = width < 590
  if (id === 'its-2016') {
    const frame = camera(122, width / height)
    const base = 72.5 + (separated ? 33 : 0)
    if (view === 'upper') return frame([0, 0, base + 24.95], 28, 4, fullDistance(49.5, height, 1.79), 38.716)
    if (view === 'mounts') return frame([0, -1.47, base + 45.46], 15, 31, 14.04, 12.975)
    if (view === 'tiles') return frame([0, -4.783, base + 37.833], 26, 12, 28.813, 25.188)
    if (view === 'ring') return frame([3.591, 0, base + 13.44], 71, 6, 37.36, 34.29)
    if (view === 'fins' && separated) return frame([0, -9.625, 66.715], 31, 48, 17.934, 15.549)
    if (view === 'fins') return frame([0, -6.364, 63.539], 20, 4, 17.95, 13.61)
    if (view === 'coupling') return frame([0, 0, base + 1.67], 23, -68, fullDistance(14.04, height), 23.046)
    if (view === 'engines') return frame([0, 0, 1.03], 4, -83, fullDistance(14.78, height), 28.81)
    return frame([0, 0, (base + 49.5) / 2], 19, -3, fullDistance(base + 49.5, height, 1.68), 49.52)
  }
  if (id === 'its-spaceship') {
    const frame = camera(37.62, width / height)
    if (view === 'upper') return frame([0, -19.13, 7.23], 38, 43, 55.52, 48.54)
    if (view === 'mounts') return frame([0, -26.72, 7.47], 21, 51, 15.86, 13.29)
    if (view === 'fins') return frame([0, 10.2, 19.27], 4, 4, fullDistance(40.71, height, 1.855), 147.2)
    if (view === 'tiles') return frame([31.34, 12.28, 23.411], 22, 14, 16.127, 19.75)
    if (view === 'ring') return frame([6.74, 12.96, 10.289], 43, 18, 10.33, 11.64)
    if (view === 'legs') return frame([0, -4.238, 5.511], 65, -51, fullDistance(37.17, height, 1.83), 95.79)
    if (view === 'engines') return frame([0, 17.087, 6.153], 165, 6, fullDistance(13.81, height), 27.01)
    return frame([3.92, 1.123, 15.61], 22, 23, fullDistance(54.75, height, 1.78), 150.19)
  }
  if (id === 'bfr-2017') {
    const frame = camera(106, width / height)
    const base = 58 + (separated ? BFR_GAP[id] : 0)
    if (view === 'upper') return frame([0, 0, base + 24.12], 39, -4, fullDistance(48, height, 1.756), 34.12)
    if (view === 'mounts') return frame([0, -3.842, base + 40.51], 21, 15, 15.57, 16.84)
    if (view === 'tiles') return frame([0, -4.085, base + 33.47], 35, 6, 16.792, 18.03)
    if (view === 'fins') return frame([1.971, 3.414, base + 7.15], 136, -17, fullDistance(18.6, height, 1.838), 29.58)
    if (view === 'ring') return frame([0, 0, 58.29], 39, separated ? 31 : 3, 25.93, 23.541)
    if (view === 'legs') return frame([2.973, -2.192, 5.742], 78, -10, fullDistance(13.44, height, 1.822), 21.52)
    if (view === 'coupling') return frame([0, 0, base + 1.364], 2, -82, fullDistance(11.06, height), 26.72)
    if (view === 'engines') return frame([0, 0, 1.156], 10, -82, fullDistance(11.944, height), 21.37)
    return frame([0, 0, (base + 48) / 2], 33, -4, fullDistance(base + 48, height, 1.69), 43.63)
  }
  if (id === 'bfr-2018') {
    const frame = camera(118, width / height)
    const base = 63 + (separated ? BFR_GAP[id] : 0)
    if (view === 'upper') return frame([0, 0, base + 27.6], 54, -5, fullDistance(55, height, 1.814), 43.39)
    if (view === 'mounts') return frame([0, -2.146, base + 51.22], 24, 23, 15.8, 17.68)
    if (view === 'tiles') return frame([0, -4.192, base + 42.62], 32, 10, fullDistance(11.5, height, 1.803), 18.56)
    if (view === 'fins') return frame([2.958, .944, base + 49.47], 134, -12, fullDistance(11.64, height, 1.768), 20.63)
    if (view === 'legs') return frame([5.52, 1.86, base + 8.84], 165, -9, fullDistance(20, height, 1.883), 33.21)
    if (view === 'ring') return frame([8.944, 5.172, base + 1.02], 147, -35, 13.46, 13.52)
    if (view === 'coupling') return frame([0, -2.183, base + 2.344], 0, -82, fullDistance(18.91, height, 1.71), 34.356)
    if (view === 'engines') return frame([0, 0, 1.156], 10, -82, fullDistance(11.944, height), 21.37)
    return frame([0, 0, (base + 55) / 2], 38, -5, fullDistance(base + 55, height, 1.71), 46.58)
  }
  if (id === 'dragon-1') {
    const frame = camera(6, width / height)
    const tilt = separated ? 54 : 0
    if (view === 'upper') return frame([0, 0, 5.777], 18, 63, fullDistance(2.59, height, 1.802), 4.56)
    if (view === 'mounts') return frame([0, -1.751, 3.774], 12, 19, fullDistance(1.35, height, 1.822), 2.76)
    if (view === 'legs') return frame([1.193, -1.22, 3.853], 54, 18, fullDistance(1.513, height, 1.749), 2.845)
    if (view === 'fins') return frame([5.126, 0, 1.462], 10, tilt + 6, fullDistance(3.489, height, 1.812), 11.615)
    if (view === 'tiles') return frame([5.086, 0, 1.462], 17, tilt + 3, 1.858, 1.922)
    if (view === 'ring') return frame([1.986, 0, 1.462], 49, tilt * .61 + 12, 2.61, 2.635)
    if (view === 'engines') return frame([0, 0, .98], 6, -77, fullDistance(4.768, height, 1.797), 8.946)
    return frame([0, 0, 2.616], 6, 16, fullDistance(7.417, height, 1.793), 28.712)
  }
  if (id === 'crew-dragon' || id === 'cargo-dragon') {
    const cargo = id === 'cargo-dragon'
    const frame = camera(8.1, width / height)
    if (view === 'coupling' && separated) return frame([0, .08, 7.114], 7, 68, fullDistance(2.742, height, 1.801), 4.992)
    if (view === 'upper' && separated) return frame([0, 1.672, 8.051], 14, 28, fullDistance(2.747, height, 1.781), 4.726)
    if (view === 'upper' || view === 'coupling') return frame([0, 0, 7.17], 37, 14, fullDistance(2.23, height, 1.85), 5.068)
    if (view === 'mounts') return cargo
      ? frame([.864, -1.603, 4.955], 39, 14, fullDistance(1.538, height, 1.75), 2.931)
      : frame([.14, -1.395, 5.694], 12, 22, fullDistance(2.213, height, 1.74), 5.073)
    if (view === 'legs') return cargo
      ? frame([-1.493, 0, 5.437], -84, -4, fullDistance(3.691, height, 1.771), 6.864)
      : frame([1.456, -.87, 4.691], 47, -9, fullDistance(2.074, height, 1.76), 3.848)
    if (view === 'fins') return frame([.12, 0, 1.724], 125, -6, fullDistance(4.458, height, 1.87), 9.24)
    if (view === 'tiles') return frame([-.526, 1.732, 2.109], 204, 11, 2.087, 2.229)
    if (view === 'ring') return frame([-.443, -.272, .653], -24, -68, fullDistance(1.47, height, 1.819), 3.113)
    if (view === 'engines') return cargo
      ? frame([0, 0, .788], -11, -81, fullDistance(3.972, height, 1.84), 7.43)
      : frame([0, 0, .83], 23, -77, fullDistance(5.211, height, 1.826), 9.438)
    return frame([0, 0, separated ? 4.349 : 4.01], cargo ? -49 : 34, 8, fullDistance(separated ? 9.597 : 8.781, height, 1.777), 10.22)
  }
  if (id === 'red-dragon') {
    const frame = camera(4.62, width / height)
    if (view === 'upper') return frame([0, -1.419, 2.333], 6, 21, fullDistance(1.763, height, 1.72), 4.126)
    if (view === 'mounts') return frame([1.341, 0, 2.371], 104, 18, fullDistance(2.729, height, 1.73), 4.818)
    if (view === 'tiles') return frame([0, -1.766, 1.461], 12, 10, 2.183, 2.128)
    if (view === 'fins') return frame([1.338, -.982, 1.229], 41, -5, fullDistance(2.007, height, 1.788), 3.686)
    if (view === 'legs') return frame([.798, -1.212, .378], 34, -18, fullDistance(1.027, height, 1.813), 2.172)
    if (view === 'ring') return frame([0, 0, .398], 27, -73, fullDistance(4.137, height, 1.758), 7.376)
    if (view === 'engines') return frame([1.328, -.971, 1.679], 56, -56, 2.188, 2.478)
    return frame([0, 0, separated ? 2.41 : 2.306], 30, -3, fullDistance(4.972, height, 1.781), 7.313)
  }
  if (id === 'dragon-xl') {
    const frame = camera(8.4, width / height)
    const tilt = separated ? 54 : 0
    if (view === 'upper') return frame([0, 0, 7.992], 17, 63, fullDistance(3.32, height, 1.842), 5.91)
    if (view === 'mounts') return frame([0, -1.914, 7.272], 15, 16, fullDistance(1.11, height, 1.8), 2.16)
    if (view === 'legs') return frame([1.582, -1.065, 7.187], 62, 18, fullDistance(1.417, height, 1.79), 2.771)
    if (view === 'fins') return frame([5.228, 0, 2.218], 4, tilt + 4, fullDistance(3.775, height, 1.824), 11.282)
    if (view === 'tiles') return frame([3.665, 0, 2.218], 13, tilt + 4, 1.696, 1.814)
    if (view === 'ring') return frame([2.097, 0, 2.218], 36, tilt * .62 - 34, 2.814, 3.012)
    if (view === 'engines') return frame([0, 0, 1.338], 23, -63, fullDistance(4.851, height, 1.81), 9.834)
    return frame([0, 0, 3.654], 7, 17, fullDistance(10.465, height, 1.823), 29.601)
  }
  if (id === 'dragon-v2') {
    const frame = camera(4.54, width / height)
    if (view === 'upper') return frame([0, -1.437, separated ? 2.831 : 2.412], -7, 15, fullDistance(separated ? 2.32 : 1.779, height, 1.76), 3.636)
    if (view === 'coupling' && separated) {
      // Keep the eye just inside the open hatch. Widen the lens on narrow screens.
      const shot = frame([0, .391, 1.778], 0, 6.3, 1.631, 0)
      const usableHeight = Math.max(180, height - 220)
      const tangent = Math.max(.762 * height / usableHeight, .898 * height / width)
      return { ...shot, fov: Math.min(128, 2 * Math.atan(tangent) * 180 / Math.PI) }
    }
    if (view === 'mounts') return frame([-1.425, 0, 2.458], -83, 23, fullDistance(1.693, height, 1.73), 3.091)
    if (view === 'tiles') return frame([0, -1.828, 1.356], 4, 7, 1.957, 2.159)
    if (view === 'engines') return frame([-1.442, -1.08, 1.593], -54, -37, fullDistance(1.738, height, 1.791), 3.49)
    if (view === 'legs') return frame([-.978, -1.115, .402], -34, -11, fullDistance(1.079, height, 1.82), 2.001)
    if (view === 'ring') return frame([0, 0, .502], 25, -73, fullDistance(4.215, height, 1.801), 7.501)
    return frame([0, 0, 2.257], -25, -8, fullDistance(4.885, height, 1.844), 7.836)
  }
  if (id === 'dragonfly') {
    const frame = camera(4.34, width / height)
    if (view === 'upper') return frame([0, 0, 4.15], 37, 28, fullDistance(1.393, height, 1.914), 2.667)
    if (view === 'mounts') return frame([0, -1.296, 2.18], -5, 13, fullDistance(1.811, height, 1.871), 4.192)
    if (view === 'tiles') return frame([0, -1.801, .926], 15, 9, 2.198, 2.084)
    if (view === 'fins') return frame([1.321, -.868, 1.043], 42, -8, fullDistance(1.781, height, 1.831), 3.41)
    if (view === 'legs') return frame([.804, -1.571, .943], 25, 5, 1.556, 1.473)
    if (view === 'engines') return frame([1.312, -.883, 1.242], 55, -53, 1.832, 2.164)
    if (view === 'ring') return frame([0, 0, .218], 14, -75, fullDistance(4.134, height, 1.751), 7.388)
    return frame([0, 0, 2.107], 52, -12, fullDistance(4.976, height, 1.825), 7.608)
  }
  if (id === 'dragon-pad-abort') {
    const frame = camera(7.4, width / height)
    const lift = separated ? 6.35 : 0
    if (view === 'upper') return frame([0, 0, 5.468 + lift], 28, -9, fullDistance(4.64, height, 1.776), 7.475)
    if (view === 'mounts') return frame([0, -1.432, 5.421 + lift], 7, 9, fullDistance(1.934, height, 1.726), 4.293)
    if (view === 'fins') return frame([0, -2.071, 1.578], 61, 2, fullDistance(3.525, height, 1.816), 5.539)
    if (view === 'tiles') return frame([.586, -1.724, 3.767 + lift], 42, -13, fullDistance(1.911, height, 1.893), 3.565)
    if (view === 'engines') return frame([1.307, -.871, 4.537 + lift], 58, separated ? -44 : -27, 1.822, 1.964)
    if (view === 'ring') return frame([0, 0, 1.382], 215, -31, fullDistance(5.683, height, 1.805), 8.929)
    if (view === 'coupling') {
      // Keep the camera between the two sections while the lens accommodates narrow phones.
      const shot = frame([0, 0, 3.523 + lift], 27, -69, 5.172, 0)
      const halfHeight = Math.max(2.346 * height / width, 2.208 * height / Math.max(180, height - 220))
      return { ...shot, fov: 360 / Math.PI * Math.atan(halfHeight / 5.172) }
    }
    return frame([0, 0, 3.667 + lift / 2], 28, -10, fullDistance(8.258 + lift, height, 1.786), 8.97)
  }
  if (id === 'dragon-cupola') {
    const frame = camera(8.1, width / height)
    if (view === 'coupling' && separated) return frame([0, 0, 7.168], 15, 19, fullDistance(1.336, height, 1.879), 2.826)
    if (view === 'upper' && separated) return frame([0, 1.672, 8.051], 14, 28, fullDistance(2.747, height, 1.781), 4.726)
    if (view === 'upper' || view === 'coupling') return frame([0, 0, 7.17], 37, 14, fullDistance(2.23, height, 1.85), 5.068)
    if (view === 'mounts') return frame([-1.584, .147, 5.762], -86, 8, fullDistance(2.246, height, 1.888), 4.381)
    if (view === 'tiles') return frame([.14, -1.395, 5.694], 12, 22, fullDistance(2.213, height, 1.74), 5.073)
    if (view === 'legs') return frame([1.456, -.87, 4.691], 47, -9, fullDistance(2.074, height, 1.76), 3.848)
    if (view === 'fins') return frame([.12, 0, 1.724], 125, -6, fullDistance(4.458, height, 1.87), 9.24)
    if (view === 'engines') return frame([0, 0, .83], 23, -77, fullDistance(5.211, height, 1.826), 9.438)
    return frame([0, 0, separated ? 4.349 : 4.01], -49, 10, fullDistance(separated ? 9.597 : 8.781, height, 1.777), 10.22)
  }
  if (id === 'dragon-polaris') {
    const frame = camera(8.1, width / height)
    if (view === 'coupling' && separated) return frame([0, 0, 7.042], 48, 39, fullDistance(1.811, height, 1.925), 3.736)
    if (view === 'ring' && separated) {
      const shot = frame([.317, .012, 6.55], 2, -54, 1.172, 0)
      const halfHeight = Math.max(1.018 * height / width, .711 * height / Math.max(180, height - 222))
      return { ...shot, fov: 360 / Math.PI * Math.atan(halfHeight / 1.172) }
    }
    if (view === 'upper' && separated) return frame([0, 1.672, 8.051], 14, 28, fullDistance(2.747, height, 1.781), 4.726)
    if (view === 'upper' || view === 'coupling' || view === 'ring') return frame([0, 0, 7.17], 37, 14, fullDistance(2.23, height, 1.85), 5.068)
    if (view === 'mounts') return frame([.14, -1.395, 5.694], 12, 22, fullDistance(2.213, height, 1.74), 5.073)
    if (view === 'legs') return frame([1.456, -.87, 4.691], 47, -9, fullDistance(2.074, height, 1.76), 3.848)
    if (view === 'fins') return frame([.12, 0, 1.724], 125, -6, fullDistance(4.458, height, 1.87), 9.24)
    if (view === 'tiles') return frame([.505, -1.16, .823], -156, -56, fullDistance(.875, height, 1.91), 1.589)
    if (view === 'engines') return frame([0, 0, 1.28], -6, -77, fullDistance(4.774, height, 1.81), 8.57)
    return frame([0, 0, separated ? 4.349 : 4.01], 34, 8, fullDistance(separated ? 9.597 : 8.781, height, 1.777), 10.22)
  }
  if (id === 'dragon-usdv') {
    const frame = camera(11.1, width / height)
    const tilt = separated ? 54 : 0
    if (view === 'upper') return frame([0, 0, 10.829], 22, 51, fullDistance(2.487, height, 1.842), 5.187)
    if (view === 'mounts') return frame([1.074, -.594, 9.032], 62, 13, fullDistance(3.923, height, 1.793), 8.77)
    if (view === 'tiles') return frame([5.758, 0, 4.69], 169, -tilt - 7, 1.957, 1.991)
    if (view === 'fins') return frame([6.436, 0, 4.69], 9, tilt + 6, fullDistance(4.565, height, 1.896), 17.191)
    if (view === 'ring') return frame([2.116, -.04, 4.69], 36, tilt * .57 - 22, fullDistance(1.428, height, 1.86), 2.877)
    if (view === 'legs') return frame([.093, -1.28, .176], 15, -61, fullDistance(1.123, height, 1.79), 2.851)
    if (view === 'engines') return frame([0, 0, .22], 21, -80, fullDistance(4.345, height, 1.82), 7.341)
    return frame([0, 0, 5.192], 8, 14, fullDistance(13.31, height, 1.773), 43.238)
  }
  if (id === 'starlink-tintin') {
    const frame = camera(2.08, width / height)
    if (view === 'upper') return frame([-.61, 0, 1.04], -81, 9, fullDistance(2.078, height, 1.79), 3.795)
    if (view === 'ring') return frame([-.612, -.462, 1.503], 31, 12, fullDistance(1.137, height, 1.802), 1.83)
    if (view === 'mounts') return frame([-.415, -.327, .371], -53, -18, fullDistance(.497, height, 1.963), 1.03)
    if (view === 'legs') return frame([0, -.123, .311], 27, -55, fullDistance(1.45, height, 1.73), 2.82)
    if (view === 'fins') return frame([.052, separated ? -8.604 : -.799, 1.04], 25, 9, fullDistance(2.261, height, 1.735), 1.74)
    if (view === 'tiles' && separated) return frame([0, -7.528, 1.26], -74, 11, 1.127, 1.222)
    if (view === 'tiles') return frame([-.114, -.693, 1.266], -44, 32, .636, .685)
    if (separated) return frame([0, 0, 1.04], -87, 13, fullDistance(5.621, height, 1.92), 32.885)
    return frame([-.109, 0, 1.04], -34, 13, fullDistance(2.654, height, 1.834), 4.128)
  }
  if (id === 'starlink-v0-9') {
    const frame = camera(8.48, width / height)
    if (view === 'upper') return frame([0, -.097, .189], 17, 32, fullDistance(1.845, height, 1.944), 5.49)
    if (view === 'ring') return frame([0, 0, .083], 13, -71, fullDistance(2.04, height, 1.785), 5.362)
    if (view === 'engines') return frame([-.545, -.603, .118], -23, 12, .769, .87)
    if (view === 'mounts') return frame([.511, -.47, .174], 16, 19, 1.107, 1.332)
    if (view === 'fins') return frame([.116, .517, .316], -16, 9, 1.036, 1.201)
    if (view === 'tiles' && separated) return frame([-.641, .27, 4.26], 14, 55, 1.282, 1.524)
    if (view === 'tiles') return frame([-.641, .56, 4.385], 23, 14, 1.248, 1.521)
    if (separated) return frame([0, .19, 2.252], 41, 11, fullDistance(4.97, height, 1.813), 6.004)
    return frame([0, .217, 4.419], 34, 19, fullDistance(8.816, height, 1.756), 6.583)
  }
  if (id === 'starlink-v1') {
    const frame = camera(8.38, width / height)
    if (view === 'ring') return frame([.092, -.019, .076], 11, -67, fullDistance(2.132, height, 1.93), 5.807)
    if (view === 'upper') return frame([.03, -.044, .158], 16, 39, fullDistance(1.988, height, 1.934), 5.963)
    if (view === 'engines') return frame([-.476, -.621, .121], 13, 17, .742, .86)
    if (view === 'mounts') return frame([-1.43, .014, .138], -101, 28, .929, 1.102)
    if (view === 'legs') return frame([1.416, -.212, .128], 67, 13, .781, .989)
    if (view === 'fins') return frame([.251, .522, .217], 31, 7, 1.373, 1.534)
    if (view === 'tiles' && separated) return frame([.637, 4.662, .254], -12, 66, 1.467, 1.51)
    if (view === 'tiles') return frame([.637, .586, 4.337], 24, 16, 1.437, 1.511)
    if (separated) return frame([0, 3.864, .168], 25, 58, fullDistance(9.537, height, 1.91), 11.865)
    return frame([0, .287, 4.368], -33, 16, fullDistance(8.85, height, 1.771), 6.895)
  }
  if (id === 'starlink-darksat') {
    const frame = camera(8.38, width / height)
    if (view === 'ring' || view === 'coupling') return frame([.092, -.019, .076], 11, -67, fullDistance(2.132, height, 1.93), 5.807)
    if (view === 'mounts') return frame([-1.48, -.001, .142], -99, 23, .87, .917)
    if (view === 'upper') return frame([.04, -.022, .154], 17, 41, fullDistance(2.057, height, 1.914), 5.956)
    if (view === 'fins') return frame([-.625, .283, .021], -25, -47, 1.46, 1.55)
    if (view === 'engines') return frame([-.476, -.621, .121], 13, 17, .742, .86)
    if (view === 'tiles') return frame([.637, .586, 4.337], 24, 16, 1.437, 1.511)
    return frame([0, .267, 4.246], 33, -20, fullDistance(8.79, height, 1.874), 6.928)
  }
  if (id === 'starlink-visorsat') {
    const frame = camera(8.78, width / height)
    if (view === 'ring' || view === 'coupling') return frame([-.093, -.341, separated ? .463 : .326], -8, separated ? -63 : -21, fullDistance(1.573, height, 1.917), 5.856)
    if (view === 'upper') return frame([.149, .044, .55], 171, -68, fullDistance(2.106, height, 1.783), 6.924)
    if (view === 'fins') return frame([.304, -.584, .458], -16, -21, 1.001, 1.184)
    if (view === 'mounts') return frame([1.629, .016, .601], 109, 17, fullDistance(1.128, height), 2.053)
    if (view === 'legs') return frame([1.407, .53, .631], 141, 21, .94, 1.26)
    if (view === 'tiles') return frame([.637, .591, 4.69], 17, 13, 1.337, 1.462)
    return frame([.095, .25, 4.401], 41, -13, fullDistance(9.273, height, 1.824), 7.494)
  }
  if (id === 'starlink-v1-5') {
    const frame = camera(8.37, width / height)
    if (view === 'ring' || view === 'coupling') {
      const shot = frame([.851, -.642, .151], separated ? 22 : -31, 17, .843, .302)
      return { ...shot, fov: 360 / Math.PI * Math.atan(Math.max(.183, .174 * height / width) / .843) }
    }
    if (view === 'upper') return frame([.106, .026, .109], 177, -68, fullDistance(2.254, height, 1.888), 8.458)
    if (view === 'mounts') return frame([1.915, -.344, .147], 59, -38, fullDistance(.886, height), 2.069)
    if (view === 'tiles') return frame([-.842, .075, .048], 16, -58, fullDistance(1.458, height), 2.745)
    if (view === 'legs') return frame([.005, .637, 1.635], 147, -14, fullDistance(1.558, height), 1.605)
    if (view === 'fins') return frame([-.568, .599, 4.306], 14, 18, 1.367, 1.47)
    return frame([.082, .223, 4.188], 36, -16, fullDistance(8.837, height, 1.827), 8.724)
  }
  if (id === 'starlink-v2-mini') {
    const frame = camera(5.23, width / height)
    if (view === 'upper') return frame([-.108, -.074, 2.59], 3, 31, fullDistance(6.092, height, 1.86), 11.792)
    if (view === 'mounts') return frame([-2.337, -.066, 4.168], -18, 29, fullDistance(1.514, height), 2.734)
    if (view === 'ring') return frame([.915, -.032, 4.701], 13, 56, .927, 1.282)
    if (view === 'engines') return frame([.019, -.03, 5.014], 16, 58, fullDistance(1.192, height, 1.77), 2.363)
    if (view === 'tiles') return frame([-.094, .078, 2.607], 156, 18, fullDistance(6.035, height, 1.845), 11.877)
    if (view === 'legs') return frame([2.131, .242, 2.526], 157, 17, fullDistance(1.679, height), 3.625)
    if (view === 'fins') return frame([.061, -.05, .228], 12, -47, fullDistance(1.097, height, 1.73), 2.616)
    if (width / height < .71) return frame([3.68, .304, 2.63], 114, 27, fullDistance(16.38, height, 1.8), 29.7)
    return frame([4.21, .304, 2.63], 130, 25, fullDistance(15.6, height, 1.8), 39.46)
  }
  if (id === 'starlink-direct') {
    const frame = camera(7.83, width / height)
    const lift = separated ? 1.72 : 0
    if (view === 'stowed') return frame([0, -.054, 5.58], 29, 45, fullDistance(5.106, height, 1.87), 8.397)
    if (view === 'upper') return frame([0, -.241 - lift, 1.151], -16, 26, fullDistance(2.96, height, 1.79), 5.7)
    if (view === 'ring') return frame([.846, -.248 - lift, .767], 21, 38, .651, .71)
    if (view === 'mounts') return frame([.49, -.225 - lift, 2.518], 25, 29, fullDistance(.938, height), 1.694)
    if (view === 'engines') return frame([.019, -.047, 7.614], 16, 58, fullDistance(1.192, height, 1.77), 2.363)
    if (view === 'legs') return frame([.915, -.032, 7.301], 13, 56, .927, 1.282)
    if (view === 'tiles') return frame([-.094, .078, 3.979], 156, 18, fullDistance(8.638, height, 1.82), 12.177)
    if (view === 'fins' && separated) return frame([.345, -.169 - lift, 1.3725], 198, 16, 1.04, 0)
    if (view === 'coupling') return frame([0, -.233 - lift / 2, 1.805], 122, 21, fullDistance(4.711, height, 1.82), 7.241)
    if (width / height < .71) return frame([3.68, .304, 4.975], 66, 27, fullDistance(16.38, height, 1.8), 29.7)
    return frame([4.21, .304, 5.025], 50, 25, fullDistance(15.6, height, 1.8), 39.46)
  }
  if (id === 'starlink-v3') {
    const frame = camera(6.32, width / height)
    if (view === 'upper') return frame([0, .062, 3.061], 6, -29, fullDistance(6.69, height, 1.84), 10.657)
    if (view === 'ring') return frame([.037, .086, 6.026], 16, 69, fullDistance(1.186, height), 2.625)
    if (view === 'mounts' || view === 'coupling') {
      return frame([2.007, .208, 5.144], separated ? 127 : 37, separated ? 28 : 13, fullDistance(1.342, height), 2.56)
    }
    if (view === 'engines') return frame([-.117, .064, .403], -23, -56, fullDistance(2.08, height), 5.676)
    if (view === 'tiles') return frame([.03, .237, 3.127], 160, 27, fullDistance(6.89, height, 1.842), 11.431)
    if (view === 'legs') return frame([-2.638, .141, 3.006], -17, -18, fullDistance(2.436, height), 5.613)
    if (view === 'fins') return frame([5.04, .237, 3.147], 28, -26, fullDistance(2.61, height), 5.6)
    if (width / height < .71) return frame([5.526, .12, 3.172], 65, 26, fullDistance(21.585, height, 1.83), 41.3)
    return frame([5.773, .12, 3.172], 51, 24, fullDistance(20.176, height, 1.792), 54.165)
  }
  if (id === 'starlink-mobile-2') {
    const frame = camera(8.78, width / height)
    if (view === 'upper') return frame([0, .091, 1.353], 163, 28, fullDistance(3.352, height, 1.88), 6.376)
    if (view === 'ring') return frame([.673, .109, 1.108], 165, 27, .703, .75)
    if (view === 'mounts') return frame([.039, -.032, 3.224], 34, 32, fullDistance(2.45, height), 4.3)
    if (view === 'tiles') return frame([-.23, .016, 6.084], -23, 29, fullDistance(5.5, height, 1.91), 8.64)
    if (view === 'fins') return frame([-2.284, -.051, 3.96], -25, 31, fullDistance(1.096, height), 1.818)
    if (view === 'engines') return frame([0, .009, 8.418], 23, 64, fullDistance(1.581, height), 4.565)
    if (view === 'legs') return frame([2.493, -.03, 6.087], 19, -26, fullDistance(2.161, height), 4.824)
    if (view === 'coupling') return frame([3.89, -.02, 6.068], 24, -18, fullDistance(4.573, height), 8.34)
    if (separated && width / height < .71) return frame([-3.579, -.024, 5.791], -65, -27, fullDistance(16.73, height, 1.8), 28.06)
    if (separated) return frame([-3.78, -.024, 5.687], -51, -24, fullDistance(15.94, height, 1.83), 37.69)
    if (width / height < .71) return frame([3.579, -.024, 5.982], 65, 27, fullDistance(16.27, height, 1.8), 27.82)
    return frame([3.78, -.024, 5.841], 51, 25, fullDistance(15.43, height, 1.832), 37.19)
  }
  if (id === 'starlink-v2') {
    const frame = camera(7.12, width / height)
    if (view === 'upper') return frame([0, -.084, 3.081], -51, -44, fullDistance(2.981, height), 5.8)
    if (view === 'engines') return frame([.031, -.017, 6.861], 7, 69, fullDistance(1.349, height), 5.031)
    if (view === 'ring') return frame([.063, -.038, 6.944], 34, 47, .964, 1.287)
    if (view === 'mounts') return frame([.588, -.042, 6.91], 18, 55, .962, 1.386)
    if (view === 'tiles') return frame([.03, .128, 3.524], 197, 24, fullDistance(7.269, height, 1.826), 9.85)
    if (view === 'legs') {
      return separated ? frame([2.046, .012, 3.551], 11, -33, fullDistance(1.561, height), 4.003)
        : frame([1.189, .027, 3.697], 66, 9, fullDistance(1.159, height), 1.845)
    }
    if (view === 'fins' && separated) return frame([3.966, .006, 4.166], 27, -25, 1.682, 2.143)
    if (separated) {
      if (width / height < .71) return frame([5.49, 0, 3.491], 66, 27, fullDistance(24.467, height, 1.85), 42.9)
      return frame([5.92, .08, 3.524], 51, 25, fullDistance(24.618, height, 1.86), 58.77)
    }
    return frame([.078, -.04, 3.581], 28, 21, fullDistance(7.36, height, 1.856), 8.838)
  }
  if (id === 'falcon-x' || id === 'falcon-x-heavy') {
    const frame = camera(93.8, width / height)
    const gap = separated ? 32 : 0
    const lift = separated ? 38 : 0
    if (id === 'falcon-x-heavy') {
      const shift = separated ? 8.4 : 0
      if (view === 'engines') return frame([0, 0, 1.68], 0, -86, fullDistance(11.71, height, 1.89), separated ? 69.6 : 39.64)
      if (view === 'fins') return frame([6.564 + shift, 0, 43.73], 20, 8, fullDistance(13.1, height, 1.797), 17.58)
      if (view === 'mounts') return frame([3.282, -.15, 38.18], separated ? 41 : 0, 6, separated ? 9.1 : 8.31, separated ? 8.46 : 6.13)
    }
    if (view === 'engines') return frame([0, 0, 1.68], 1, -83, fullDistance(10.5, height, 1.91), 20.86)
    if (view === 'mounts') return frame([2.75, -2.75, 6.418], 56, 3, fullDistance(7.33, height, 1.805), 10.34)
    if (view === 'upper') return frame([0, 0, 79.88 + lift], 20, 5, fullDistance(28.604, height, 1.718), separated ? 44.36 : 23.72)
    if (view === 'ring') return frame([separated ? 6.38 : 0, -5, 77.62 + lift], 5, 1, fullDistance(5.48, height, 1.767), 11.97)
    if (view === 'coupling') return frame([0, 0, 44.46 + gap], 23, -42, fullDistance(9.18, height, 1.862), 12.12)
    return frame([0, 0, (93.8 + lift) / 2], 14, -2, fullDistance(93.8 + lift, height, 1.685), 47.96)
  }
  if (id === 'falcon-xx') {
    const frame = camera(105.5, width / height)
    const gap = separated ? 32 : 0
    const lift = separated ? 38 : 0
    if (view === 'engines') return frame([0, 0, 1.75], 0, -87, fullDistance(14.72, height, 1.857), 25.961)
    if (view === 'mounts') return frame([2.39, -5.58, 6.619], 34, -6, fullDistance(8.231, height, 1.813), 12.48)
    if (view === 'upper') return frame([0, 0, 92.32 + lift], 16, 4, fullDistance(28.762, height, 1.732), separated ? 44.36 : 23.72)
    if (view === 'ring') return frame([separated ? 6.38 : 0, -5, 85.48 + lift], 7, 2, fullDistance(5.47, height, 1.758), 11.19)
    if (view === 'coupling') return frame([0, 0, 63.34 + gap], 24, -35, fullDistance(12.52, height, 1.916), 19.72)
    return frame([0, 0, (105.5 + lift) / 2], 12, -1, fullDistance(105.5 + lift, height, 1.696), 47.96)
  }
  if (isSingleFalconStudy(id) || isHeavyFalconStudy(id)) {
    const frame = camera(55.6, width / height)
    const gap = separated ? 18 : 0
    if (isHeavyFalconStudy(id)) {
      const shift = separated ? 4.9 : 0
      if (id === 'falcon-9-heavy-2010-study' && view === 'engines') {
        return frame([0, 0, .78], 0, -83, fullDistance(6.45, height, 1.74), separated ? 37.94 : 21.472)
      }
      if (view === 'engines') return frame([0, 0, 1.58], 0, -75, fullDistance(7.66, height, 1.87), separated ? 39.4 : 22.71)
      if (view === 'fins') return frame([4.013 + shift, 0, 33.41], 14, 4, fullDistance(8.495, height, 1.827), 12.16)
      if (view === 'mounts') return frame([2.0065, -.157, 29.88], separated ? 48 : 0, 4, 5.97, 5.19)
    }
    if (id === 'falcon-9-2010-study' && view === 'engines') {
      return frame([0, 0, .78], 1, -81, fullDistance(5.412, height, 1.82), 8.813)
    }
    if (view === 'engines') return frame([0, 0, 1.775], 2, -59, fullDistance(6.024, height, 1.896), 8.712)
    if (view === 'mounts') return frame([0, -.598, 3.334], 26, -14, fullDistance(7.15, height, 1.77), 8.49)
    if (view === 'upper') return frame([0, 0, 48.65 + (separated ? 21.7 : 0)], 27, 3, fullDistance(14.618, height, 1.784), separated ? 22.34 : 11.6)
    if (view === 'ring') return frame([0, -1.8, 39.647 + gap], -7, 2, fullDistance(2.517, height, 1.827), 5.464)
    if (view === 'coupling') return frame([0, 0, 34.72 + gap], 27, -37, fullDistance(6.263, height, 1.912), 7.54)
    return frame([0, 0, 27.8 + (separated ? 10.85 : 0)], 15, -2, fullDistance(separated ? 77.3 : 55.6, height), 24.12)
  }
  if (id === 'starlink-simulator') {
    const frame = camera(3.22, width / height)
    const mid = separated ? .7945 : 0
    if (view === 'upper') return frame([1.425, -.035, 1.238], 27, -24, 1.717, 2.011)
    if (view === 'mounts') return frame([0, -.048, 1.80], 34, 18, 1.427, 1.414)
    if (view === 'legs') return frame([2.465, -.022, .487], 64, -39, 1.559, 1.722)
    if (view === 'tiles') return frame([0, mid * 2, 1.61], 164, 12, fullDistance(4.619, height, 1.889), 10.31)
    if (view === 'engines') return frame([0, mid, 1.61], 88, 4, fullDistance(4.996, height, 1.956), 6.719)
    return frame([0, mid, 1.61], separated ? 46 : 26, separated ? 29 : 20,
      fullDistance(separated ? 6.74 : 5.619, height, 1.882), separated ? 11.552 : 10.543)
  }
  if (id === 'falcon-reusable-2011') {
    const frame = camera(48.1, width / height)
    const base = separated ? -10.32 : 0
    const src = separated ? 2.7 : 0
    const pod = separated ? 11.4 : 0
    if (view === 'upper') return separated
      ? frame([pod, 0, 1.88], 22, 12, fullDistance(4.58, height, 1.93), 8.548)
      : frame([0, 0, 44.49], 21, 9, fullDistance(8.216, height, 1.88), 9.68)
    if (view === 'engines') return frame([base, 0, separated ? 1.3 : .96], 1, -81,
      fullDistance(5.612, height, 1.9), 9.735)
    if (view === 'legs') return frame([base, 0, 2.632], 31, 1,
      fullDistance(6.96, height, 1.89), separated ? 14.18 : 10.36)
    if (view === 'ring') return frame([src, 0, separated ? 5.613 : 37.4], 23, 1,
      fullDistance(separated ? 11.769 : 8.83, height, 1.807), 10.424)
    if (view === 'tiles') return frame([src, 0, separated ? 9.17 : 38.835], separated ? 23 : 57, separated ? 18 : 0,
      fullDistance(4.751, height, 1.916), 8.641)
    if (view === 'coupling') return frame([2.7, 0, 1.83], 26, 1,
      fullDistance(4.569, height, 1.913), 10.82)
    if (view === 'mounts') return frame([pod, -1.4, separated ? 1.831 : 44.946],
      24, separated ? -12 : 5, 4.729, 5.377)
    return separated
      ? frame([-.38, 0, 17.21], 4, 1, fullDistance(36.51, height, 1.73), 49.23)
      : frame([0, 0, 24.05], 16, -2, fullDistance(48.1, height, 1.73), 17.62)
  }
  if (id === 'dragon-inflight-abort') {
    const frame = camera(65.5, width / height)
    const top = separated ? 68.4 : 57.4
    const x = separated ? 1.85 : 0
    const slope = separated ? .105 : 0
    if (view === 'upper') return frame([x + 4 * slope, 0, top + 4.01], 63, 2,
      fullDistance(8.52, height, 1.856), 10.27)
    if (view === 'legs') return frame([x + 1.46 + 4.91 * slope, -.87, top + 4.95 - slope * 1.46],
      54, -17, 5.27, 4.993)
    if (view === 'fins') return frame([x + 1.95 * slope, 0, top + 1.81], -25, -4,
      fullDistance(4.849, height, 1.886), 10.597)
    if (view === 'coupling') return frame([0, 0, 57.121], 133, 41, 8.64, 7.891)
    if (view === 'tiles') return frame([0, 0, 10.772], 9, 0,
      fullDistance(17.879, height, 1.721), 9.173)
    if (view === 'ring') return frame([0, 0, 44.379], 14, -3,
      fullDistance(8.76, height, 1.806), 9.371)
    if (view === 'engines') return frame([0, 0, .968], 4, -81,
      fullDistance(4.831, height, 1.906), 8.379)
    return frame([separated ? 1.26 : 0, 0, separated ? 38.24 : 32.75], 19, -1,
      fullDistance(separated ? 77.24 : 65.5, height, 1.716), 19.52)
  }
  if (id === 'starship-flight-10') {
    const frame = camera(52.1, width / height)
    if (view === 'upper') return frame([0, 4.09, 34.511], separated ? 148 : 172, separated ? 17 : -5,
      fullDistance(separated ? 5.354 : 4.19, height, 1.884), 14.89)
    if (view === 'coupling') return frame([.169, 5.235, 34.647], 135, 29,
      fullDistance(4.62, height, 1.89), 11.549)
    if (view === 'legs') {
      const shot = frame([.04, .066, 35.259], -24, -11.5, 4.291, 0)
      return { ...shot, fov: Math.max(61, Math.min(99, 69 * height / width)) }
    }
    if (view === 'mounts') {
      const shot = frame([0, .181, 35.858], 177, 83, 6.963, 0)
      return { ...shot, fov: Math.min(99, Math.max(62, 2 * Math.atan(.593 * height / width) * 180 / Math.PI)) }
    }
    if (view === 'tiles') return frame([-.989, -3.923, 41.437], -23, -5,
      fullDistance(7.433, height, 1.816), 14.832)
    if (view === 'fins') return frame([3.881, .267, 44.556], 29, 9,
      fullDistance(9.489, height, 1.823), 17.189)
    if (view === 'engines') return frame([0, 0, .465], 8, -78,
      fullDistance(10.63, height, 1.875), 18.028)
    if (view === 'ring') return frame([0, 0, 26.034], 182, 2,
      fullDistance(52.1, height, 1.721), 32.765)
    return frame([0, 0, 26.046], -26, -4, fullDistance(52.1, height, 1.719), 34.348)
  }
  if (id === 'super-heavy-b3') {
    const frame = camera(68.6, width / height)
    if (view === 'upper') return frame([0, 0, 67.49], 13, 35, fullDistance(8.41, height, 1.853), 17.88)
    if (view === 'ring') return frame([-.82, -4.126, 42.031], -22, 9, fullDistance(5.39, height, 1.762), 12.322)
    if (view === 'mounts') return frame([-4.288, -1.716, 6.048], -97, -11, fullDistance(6.769, height, 1.814), 13.34)
    if (view === 'legs') return frame([0, 0, 4.74], -9, -8, fullDistance(8.425, height, 1.894), 19.511)
    if (view === 'engines') return frame([0, 0, 2.509], -34, -78, fullDistance(10.05, height, 1.868), 19.74)
    return frame([0, 0, 34.297], -38, -4, fullDistance(68.6, height, 1.722), 36.032)
  }
  if (id === 'starship-sn4') {
    const frame = camera(28.55, width / height)
    if (view === 'fins') {
      const shot = frame([-.339, .405, 1.667], 19, -61, 5.411, 2.72)
      return { ...shot, fov: Math.min(107, Math.max(86, 2 * Math.atan(.809 * height / width) * 180 / Math.PI)) }
    }
    if (view === 'upper') return frame([0, 0, 26.744], 195, 32, fullDistance(8.111, height, 1.844), 16.757)
    if (view === 'mounts') return frame([4.179, -1.322, 9.028], 56, 8, fullDistance(11.662, height, 1.764), 17.851)
    if (view === 'engines') return frame([0, 0, 1.352], 0, -81, fullDistance(9.21, height, 1.867), 16.862)
    if (view === 'legs') return frame([.21, 3.237, 1.039], 1, -61, fullDistance(4.167, height, 1.894), 9.086)
    if (view === 'tiles') return frame([-3.223, -3.129, 20.911], -34, -7, fullDistance(3.36, height, 1.712), 8.528)
    const rear = view === 'ring'
    return frame([0, 0, 14.218], rear ? 179 : -8, rear ? 8 : -5, fullDistance(28.55, height, 1.768), 20.953)
  }
  if (id === 'starship-sn3') {
    const frame = camera(28.55, width / height)
    if (view === 'upper') return frame([0, 0, 27.349], -12, 42, fullDistance(8.1, height, 1.914), 17.489)
    if (view === 'engines') return frame([0, 0, 1.557], 13, -79, fullDistance(9.291, height, 1.817), 16.983)
    if (view === 'mounts') return frame([.096, -4.391, 7.14], 9, 4, fullDistance(14.624, height), 11.873)
    if (view === 'legs') return frame([.288, 3.262, .871], 2, -53, fullDistance(4.148, height, 1.88), 8.729)
    if (view === 'tiles') return frame([.307, -4.597, .801], 14, -4, fullDistance(2.141, height, 1.742), 5.859)
    const side = view === 'ring'
    return frame([0, 0, 14.218], side ? 97 : -15, side ? -4 : -7, fullDistance(28.55, height, 1.828), 21.726)
  }
  if (id === 'starship-sn1') {
    const frame = camera(27.73, width / height)
    if (view === 'upper') return frame([0, 0, 25.57], -31, 19, fullDistance(7.127, height, 1.974), 16.498)
    if (view === 'engines') return frame([0, 0, 1.493], 24, -78, fullDistance(9.392, height, 1.807), 16.813)
    if (view === 'mounts') return frame([.438, -4.254, 5.79], 9, 3, fullDistance(7.924, height), 10.741)
    if (view === 'tiles') return frame([.61, -4.42, 4.439], 14, -3, fullDistance(2.805, height), 6.174)
    if (view === 'fins') return frame([-3.346, -3.174, 7.798], -41, 7, fullDistance(4.205, height), 8.176)
    const side = view === 'ring'
    return frame([0, 0, 13.865], side ? 105 : -17, side ? -5 : -8, fullDistance(27.73, height, 1.837), 21.872)
  }
  if (id === 'starship-sn2') {
    const frame = camera(14.94, width / height)
    if (view === 'upper') return frame([0, 0, 12.42], 22, 31, fullDistance(7.742, height, 1.876), 16.872)
    if (view === 'mounts') return frame([-.391, 0, 14.39], -27, 15, fullDistance(1.854, height), 3.842)
    if (view === 'tiles') return frame([.514, -4.485, 6.11], 29, -4, fullDistance(3.992, height), 7.3)
    if (view === 'fins') return frame([-3.256, -3.102, 8.617], -46, 6, fullDistance(2.41, height), 4.623)
    if (view === 'engines' && separated) return frame([0, 0, 3.655], 138, -57, fullDistance(4.397, height, 1.852), 7.941)
    if (view === 'engines') return frame([0, 0, 3.674], -19, -72, fullDistance(8.159, height, 1.817), 14.8)
    const side = view === 'ring'
    return frame([0, 0, separated ? 9.212 : 7.231], side ? 95 : -24, side ? -4 : 6,
      fullDistance(separated ? 11.657 : 15.44, height, 1.896), 19.09)
  }
  if (id === 'starship-sn7') {
    const frame = camera(13.56, width / height)
    if (view === 'upper') return frame([0, 0, 10.617], -14, 19, fullDistance(7.604, height, 1.919), 16.433)
    if (view === 'mounts') return frame([-.292, 0, separated ? 12.15 : 12.59], 14, 13, fullDistance(2.657, height), 4.875)
    if (view === 'tiles') return frame([.212, -4.49, 4.846], 35, 4, fullDistance(2.467, height), 4.584)
    if (view === 'fins') return frame([.896, -4.508, separated ? 7.85 : 6.633], 23, -2, fullDistance(2.973, height), 5.391)
    if (view === 'engines') return frame([0, 0, 3.706], -24, -61, fullDistance(9.786, height, 1.901), 17.298)
    const side = view === 'ring'
    return frame([0, 0, separated ? 7.034 : 6.638], side ? 92 : -9, side ? -5 : -3,
      fullDistance(separated ? 10.461 : 13.71, height, 1.873), 18.168)
  }
  if (id === 'starship-sn7-1') {
    const frame = camera(19.84, width / height)
    if (view === 'upper') return frame([0, 0, 17.213], 15, 23, fullDistance(7.902, height, 1.924), 17.084)
    if (view === 'mounts') return frame([0, 0, 19.112], -41, 6, fullDistance(2.413, height), 4.23)
    if (view === 'tiles') return frame([.956, -4.287, 14.379], 16, -6, fullDistance(2.946, height), 6.059)
    if (view === 'fins') return frame([-.537, -2.801, 17.091], -24, 16, fullDistance(3.221, height), 6.556)
    if (view === 'legs') return frame([-1.846, -4.164, 5.144], -38, 1, fullDistance(2.827, height), 5.699)
    if (view === 'engines') return frame([0, 0, 5.289], 16, -76, fullDistance(9.574, height, 1.904), 17.632)
    const side = view === 'ring'
    return frame([0, 0, separated ? 12.1 : 9.732], side ? 77 : -8, side ? -4 : -6,
      fullDistance(separated ? 15.417 : 20.1, height, 1.86), 19.735)
  }
  if (id === 'starship-sn7-2') {
    const spec = spacecraftSpec(id)
    const size = spec.height
    const frame = camera(size, width / height)
    const lift = separated && 'lidRise' in spec ? spec.lidRise : 0
    if (view === 'upper') return frame([0, 0, 10.891 + lift], 26, 27, fullDistance(8.15, height, 1.942), 17.246)
    if (view === 'tiles') return frame([-2.648, -3.65, 6.896], 1, -4, fullDistance(2.536, height), 4.387)
    if (view === 'fins') return frame([.584, -4.435, 4.92], -27, 8, fullDistance(2.581, height), 5.061)
    if (view === 'legs') return frame([0, 0, 2.316], 5, -2, fullDistance(5.662, height, 2.08), 17.985)
    if (view === 'engines') return frame([0, 0, 4.074], 26, -52, fullDistance(9.579, height, 1.91), 18.108)
    if (view === 'coupling') return frame([0, -2.289, 7.86 + lift / 2], 3, 10, fullDistance(5.915, height, 1.82), 16.816)
    const side = view === 'ring'
    return frame([0, 0, 6.119 + lift / 2], side ? -90 : -6, side ? -4 : -5,
      fullDistance(size + lift + .395, height, 1.934), 19.706)
  }
  if (id === 'starship-test-tank-1') {
    const spec = spacecraftSpec(id)
    const frame = camera(spec.height, width / height)
    const lift = separated && 'lidRise' in spec ? spec.lidRise : 0
    if (view === 'upper') return frame([0, 0, 9.222 + lift], -11, 17, fullDistance(7.198, height, 1.94), 17.343)
    if (view === 'tiles') return frame([-2.257, -2.872, 9.107 + lift], -17, 17, fullDistance(1.721, height), 3.306)
    if (view === 'fins') return frame([.288, -4.481, 5.197], 17, -2, fullDistance(1.732, height), 3.396)
    if (view === 'legs') return frame([.062, -4.368, 2.12], 3, 1, fullDistance(4.803, height, 1.91), 9.488)
    if (view === 'engines') return frame([0, 0, 3.782], -5, -59, fullDistance(9.655, height, 1.966), 18.512)
    if (view === 'coupling') return frame([0, -1.916, 6.104 + lift / 2], 16, -6, fullDistance(6.094, height, 1.827), 17.416)
    const side = view === 'ring'
    return frame([0, 0, 5.314 + lift / 2], side ? 90 : -2, side ? 2 : -5,
      fullDistance(spec.height + lift + .33, height, 1.986), 19.806)
  }
  if (id === 'starship-test-tank-2') {
    const frame = camera(11.5, width / height)
    if (view === 'upper') return frame([0, 0, 9.063], 16, 22, fullDistance(7.442, height, 1.972), 17.146)
    if (view === 'mounts') return frame([-.216, -.078, separated ? 10.197 : 10.832], 14, 4, fullDistance(2.614, height), 4.455)
    if (view === 'tiles') return frame([.622, -4.418, 5.739], 27, 4, fullDistance(3.346, height), 6.407)
    if (view === 'legs') return separated
      ? frame([-1.32, -4.177, 7.675], 6, 8, fullDistance(2.722, height), 4.989)
      : frame([-2.79, -5.643, 4.277], -8, 1, fullDistance(3.308, height), 6.456)
    if (view === 'engines') return frame([0, 0, 3.543], 27, -55, fullDistance(9.916, height, 1.98), 18.429)
    const side = view === 'ring'
    return frame([0, 0, separated ? 6.018 : 5.441], side ? 93 : 36, side ? -3 : -4,
      fullDistance(separated ? 9.689 : 13.456, height, 2.056), separated ? 18.105 : side ? 27.46 : 37.825)
  }
  if (id === 'starship-mk2') {
    const frame = camera(31.655, width / height)
    const base = separated ? 0 : 4.22
    const mid = separated ? 29.435 : 3.34
    const tip = separated ? 46.68 : 3.24
    if (view === 'ring') return frame([0, 0, base + 13.7], -9, 4, fullDistance(28.11, height, 1.82), 19.112)
    if (view === 'mounts') return frame([-.779, -4.432, base + 22.8625], 3, -6, fullDistance(1.82, height), 3.449)
    if (view === 'tiles') return frame([1.031, -4.384, base + 10.0595], 4, 1, fullDistance(1.918, height), 3.11)
    if (view === 'fins') return frame([separated ? 0 : -11.22, 0, mid + 7.721], -13, 9, fullDistance(16.57, height, 1.93), 18.736)
    if (view === 'upper') return frame([separated ? 0 : 11.22, 0, tip + 3.542], 21, 15, fullDistance(9.347, height, 2.03), 16.94)
    if (view === 'engines') return frame([0, 0, base + .79], 9, -58, fullDistance(10.234, height, 2.056), 19.351)
    if (separated) return frame([0, 0, 27.2], -9, 1, fullDistance(54.773, height, 1.73), 20.45)
    return frame([0, 0, 15.28], -11, 7, fullDistance(32.29, height, 1.826), 58.05)
  }
  if (id === 'super-heavy-bn1') {
    const spec = spacecraftSpec(id)
    const frame = camera(spec.height, width / height)
    const lift = separated && 'lidRise' in spec ? spec.lidRise : 0
    if (view === 'upper') return frame([0, 0, 64.535 + lift], 21, 34, fullDistance(9.01, height, 2.02), 18.426)
    if (view === 'coupling') return frame([0, 0, 32.922 + lift / 2], -12, -14, fullDistance(10.293, height, 2.007), 19.93)
    if (view === 'ring') return frame([.791, -4.438, 33.407 + lift], 24, 3, fullDistance(2.817, height), 6.349)
    if (view === 'tiles') return frame([.278, -4.485, 6.4015], 16, 3, fullDistance(2.822, height), 6.086)
    if (view === 'legs') return frame([0, 0, 3.692], -21, -4, fullDistance(8.624, height, 1.974), 18.807)
    if (view === 'engines') return frame([0, 0, .532], 18, -73, fullDistance(10.446, height, 1.895), 18.61)
    return frame([0, 0, 32.963 + lift / 2], -9, -4, fullDistance(spec.height + lift + .62, height, 1.728), 20.84)
  }
  if (id === 'super-heavy-bn2-1') {
    const frame = camera(19.45, width / height)
    if (view === 'upper') return frame([0, 0, 18.21], -14, 26, fullDistance(8.629, height, 1.978), 18.92)
    if (view === 'tiles') return frame([-3.849, -2.401, 12.466], -52, -2, fullDistance(2.684, height), 5.047)
    if (view === 'ring') return frame([-1.856, -4.112, 9.396], -9, 5, fullDistance(3.628, height, 1.78), 7.016)
    if (view === 'legs') return frame([0, 0, 4.29], -11, -1, fullDistance(9.163, height, 2.063), 24.726)
    if (view === 'fins') return frame([0, -1.831, 5.869], -26, 1, fullDistance(4.449, height, 1.984), 9.84)
    if (view === 'coupling') return frame([0, 0, 8.056], 34, -76, fullDistance(4.715, height, 1.881), 8.932)
    return frame([0, 0, separated ? 13.414 : 9.453], -24, 4,
      fullDistance(separated ? 12.565 : 20.173, height, 1.953), separated ? 19.374 : 25.933)
  }
  if (id === 'super-heavy-b2-1') {
    const frame = camera(17.12, width / height)
    if (view === 'upper') return frame([2.24, -3.902, 15.51], 44, 10, fullDistance(2.424, height), 4.954)
    if (view === 'tiles') return frame([.52, -4.419, 10.711], -20, -2, fullDistance(2.813, height), 4.91)
    if (view === 'fins') return frame([-.98, -5.473, 4.096], -23, -1, fullDistance(3.058, height), 7.51)
    if (view === 'legs') return frame([2.946, -3.821, 1.835], 54, 6, fullDistance(4.142, height, 1.99), 8.86)
    if (view === 'engines') return frame([0, 0, 4.563], -33, -42, fullDistance(8.53, height, 1.96), 18.73)
    if (view === 'coupling') return frame([0, -2.981, 4.963], -19, -35, fullDistance(2.996, height), 5.91)
    return frame([0, 0, separated ? 10.015 : 8.315], -10, -1,
      fullDistance(separated ? 14.831 : 18.423, height, 1.94), separated ? 18.9 : 26.04)
  }
  if (id === 'super-heavy-b7-1') {
    const frame = camera(19.82, width / height)
    if (view === 'upper') return frame([0, 0, 17.339], 38, 12, fullDistance(8.073, height, 2.21), 24.119)
    if (view === 'legs') return frame([0, -4.645, 11.547], -19, -10, fullDistance(10.534, height, 2.124), 9.771)
    if (view === 'fins') return frame([0, -5.235, 6.531], 28, 4, fullDistance(2.872, height), 5.41)
    if (view === 'tiles') return frame([1.341, -4.298, 13.657], -5, 9, fullDistance(3.288, height), 6.139)
    if (view === 'ring') return frame([0, 0, 15.426], -38, 29, fullDistance(8.825, height, 1.89), 19.201)
    if (view === 'engines') return frame([0, 0, 5.537], 28, -41, fullDistance(8.927, height, 2.04), 18.91)
    if (view === 'coupling') return frame([0, 0, 5.464], 29, -78, fullDistance(5.38, height, 1.936), 10.33)
    return frame([0, 0, separated ? 10.57 : 9.82], 14, 7,
      fullDistance(separated ? 12.768 : 20.984, height, 1.946), separated ? 19.302 : 26.857)
  }
  if (id === 'starship-edome') {
    const frame = camera(14.38, width / height)
    if (view === 'upper') return frame([0, 0, 13.102], 22, 55, fullDistance(8.104, height, 1.974), 17.453)
    if (view === 'engines') return frame([0, 0, 6.239], -23, -58, fullDistance(8.495, height, 2.03), 17.991)
    if (view === 'coupling') return frame([0, 0, 5.528], 33, -37, fullDistance(2.644, height), 4.936)
    if (view === 'fins') return frame([5.052, .411, 3.63], 128, 1, fullDistance(5.618, height), 9.423)
    if (view === 'legs') return frame([0, -2.341, 2.887], 25, -6, fullDistance(6.333, height), 16.973)
    if (view === 'ring') return frame([-3.877, 2.322, 9.886], 226, 5, fullDistance(2.43, height), 5.091)
    if (view === 'tiles') return frame([0, -4.539, 6.541], -27, -14, fullDistance(3.766, height), 6.842)
    return frame([separated ? 0 : .433, 0, separated ? 9.719 : 7.173], 17, 7,
      fullDistance(separated ? 10.008 : 15.011, height, 1.952), separated ? 18.26 : 21.377)
  }
  if (id === 'starship-edome-2') {
    const spec = spacecraftSpec(id)
    const frame = camera(spec.height, width / height)
    const lift = separated && 'lidRise' in spec ? spec.lidRise : 0
    if (view === 'upper') return frame([0, 0, 9.244 + lift], 22, 26, fullDistance(6.521, height, 2.15), 18.152)
    if (view === 'ring') return frame([3.144, -3.198, 8.591 + lift], 23, -3, fullDistance(1.56, height), 3.291)
    if (view === 'legs') return frame([-3.858, -1.793, 6.409 + lift], -65, 4, fullDistance(2.856, height), 7.964)
    if (view === 'fins') return frame([0, -4.41, 4.554], 17, -1, fullDistance(2.417, height), 4.05)
    if (view === 'tiles') return frame([-1.636, 4.165, 2.902], 179, -12, fullDistance(4.175, height), 7.368)
    if (view === 'engines') return frame([0, 0, 1.108], -22, -49, fullDistance(8.814, height, 1.986), 18.501)
    if (view === 'coupling') return frame([0, -.99, 5.43 + lift / 2], 6, 6, fullDistance(6.48, height, 1.888), 17.833)
    return frame([0, 0, 5.241 + lift / 2], -9, 15,
      fullDistance(spec.height + lift + 1.38, height, 2.004), 18.764)
  }
  if (id === 'super-heavy-b6-1') {
    const spec = spacecraftSpec(id)
    const frame = camera(spec.height, width / height)
    const lift = separated && 'lidRise' in spec ? spec.lidRise : 0
    if (view === 'upper') return frame([0, 0, 11.805 + lift], 21, 47, fullDistance(8.284, height, 2.061), 18.007)
    if (view === 'ring') return frame([0, -4.44, 11.727 + lift], 18, -7, fullDistance(3.14, height), 5.957)
    if (view === 'legs') return frame([1.031, -4.289, 6.39], -2, 6, fullDistance(2.913, height), 5.487)
    if (view === 'fins') return frame([-.85, -4.29, 2.581], -41, -10, fullDistance(5.826, height), 9.915)
    if (view === 'tiles') return frame([3.865, -2.31, 6.632], 46, -3, fullDistance(2.021, height), 4.436)
    if (view === 'engines') return frame([0, 0, 1.198], 27, -65, fullDistance(9.196, height, 1.899), 18.226)
    if (view === 'coupling') return frame([0, -2.47, 7.316 + lift / 2], 7, 9, fullDistance(6.28, height, 1.92), 16.425)
    return frame([0, 0, 6.395 + lift / 2], -22, -6,
      fullDistance(spec.height + lift + .91, height, 1.948), 18.846)
  }
  if (id === 'starship-s24-1') {
    const spec = spacecraftSpec(id)
    const frame = camera(spec.height, width / height)
    if (view === 'fins') return frame([-3.854, -3.803, 9.01], 6, 6, fullDistance(6.108, height, 1.93), 8.22)
    if (view === 'legs') return frame([0, -5.215, 9.434], 14, -6, fullDistance(7.322, height, 2.094), 8.824)
    if (view === 'upper') return frame([0, 0, 13.033], 12, 22, fullDistance(8.49, height, 2.304), 23.76)
    if (view === 'tiles') return frame([1.371, -4.29, 9.777], -4, 0, fullDistance(2.721, height), 4.853)
    if (view === 'ring') return frame([3.271, -3.335, 10.177], 59, -5, fullDistance(2.578, height), 4.602)
    if (view === 'engines') return frame([0, 0, 7.904], -34, -53, fullDistance(10.352, height, 2.033), 19.56)
    if (view === 'coupling') return frame([0, 0, 9.346], 9, 25, fullDistance(11.386, height, 2.137), 19.874)
    return frame([0, 0, separated ? 9.397 : 6.986], -10, 7,
      fullDistance(separated ? 8.976 : 15.983, height, 2.104), separated ? 19.39 : 27.21)
  }
  if (id === 'starship-s26-1') {
    const spec = spacecraftSpec(id)
    const frame = camera(spec.height, width / height)
    const lift = separated && 'lidRise' in spec ? spec.lidRise : 0
    if (view === 'upper') return frame([0, 0, 13.075 + lift], -9, 58, fullDistance(9.757, height, 1.921), 18.739)
    if (view === 'fins') return frame([.02, -4.522, 12.658 + lift], -31, -4, fullDistance(5.408, height), 10.596)
    if (view === 'ring') return frame([3.126, -3.32, 8.241 + lift], 57, -7, fullDistance(3.128, height), 5.423)
    if (view === 'mounts') return frame([0, -4.712, 4.407 + lift], 22, -14, fullDistance(2.615, height), 5.214)
    if (view === 'tiles') return frame([-1.362, -4.269, 5.084 + lift], -28, -1, fullDistance(1.739, height), 2.918)
    if (view === 'engines') return frame([0, 0, 1.637], -22, -64, fullDistance(10.588, height, 2.188), 19.915)
    if (view === 'coupling') return frame([0, 0, 4.198], 22, 17, fullDistance(9.805, height, 2.171), 19.526)
    return frame([0, 0, 7.312 + lift / 2], 17, -6, fullDistance(spec.height + lift + 1.045, height, 1.92), 19.62)
  }
  if (id === 'starship-s24-2') {
    const spec = spacecraftSpec(id)
    const frame = camera(spec.height, width / height)
    const rise = separated && 'lidRise' in spec ? spec.lidRise : 0
    if (view === 'tiles') return frame([0, -3.903, 4.726 + rise / 2], -6, 3, fullDistance(3.961, height), 14.202)
    if (view === 'legs') return frame([-3.383, -2.972, 4.724 + rise / 2], -67, -9, fullDistance(2.466, height), 5.206)
    if (view === 'coupling') {
      // Inside the separated barrel, looking down between the two guide rails.
      return { ...frame([0, -.128, 4.522 + rise / 2], 1, 84, 7.268, 0), fov: Math.max(54, 2 * Math.atan(.538 * height / width) * 180 / Math.PI) }
    }
    if (view === 'upper') return frame([0, 0, 12.804 + rise], 21, 53, fullDistance(10.125, height, 1.966), 18.954)
    if (view === 'fins') return frame([.734, -4.448, 12.036 + rise], 28, -7, fullDistance(2.923, height), 5.639)
    if (view === 'mounts') return frame([4.01, 2.043, .918], 101, -6, fullDistance(2.547, height), 4.514)
    if (view === 'engines') return frame([0, 0, 1.445], 3, -77, fullDistance(10.252, height, 2.067), 19.361)
    return frame([0, 0, 7.178 + rise / 2], -27, 8, fullDistance(spec.height + rise + .924, height, 1.926), 20.391)
  }
  if (id === 'starship-hot-stage-test') {
    const spec = spacecraftSpec(id)
    const frame = camera(spec.height, width / height)
    const rise = separated && 'lidRise' in spec ? spec.lidRise : 0
    if (view === 'tiles') return frame([-2.261, -3.878, 6.429 + rise / 2], -35, -6, fullDistance(3.26, height), 8.16)
    if (view === 'legs') return frame([0, -4.522, 6.429 + rise / 2], 29, 5, fullDistance(2.868, height), 5.136)
    if (view === 'fins') return frame([2.205, -3.843, 4.38], 9, 11, fullDistance(2.753, height), 5.179)
    if (view === 'upper') return frame([0, 0, 8.103 + rise], 24, 32, fullDistance(7.795, height, 1.929), 18.936)
    if (view === 'ring') return frame([3.968, -2.277, 3.534], 74, -17, fullDistance(2.643, height), 4.482)
    if (view === 'coupling') return { ...frame([0, 0, 4.12], -16, 81, 7.964, 0), fov: Math.max(77, 2 * Math.atan(.748 * height / width) * 180 / Math.PI) }
    if (view === 'engines') return frame([0, 0, 1.405], -19, -69, fullDistance(10.818, height, 2.116), 20.324)
    return frame([0, 0, 4.506 + rise / 2], -13, 9, fullDistance(spec.height + rise + 1.744, height, 1.982), 21.223)
  }
  if (id === 'super-heavy-b14-1') {
    const spec = spacecraftSpec(id)
    const frame = camera(spec.height, width / height)
    const lift = separated && 'lidRise' in spec ? spec.lidRise : 0
    if (view === 'coupling') return { ...frame([0, 3.708, 10.764 + lift / 2], 7, 19, 6.924, 0), fov: 54 }
    if (view === 'mounts') return frame([0, -4.831, 18.107 + lift], 33, -13, fullDistance(2.847, height), 4.794)
    if (view === 'fins') return frame([-2.253, -3.925, 19.057 + lift], -48, -11, fullDistance(2.767, height), 5.414)
    if (view === 'upper') return frame([0, 0, 19.193 + lift], 27, 69, fullDistance(10.364, height, 1.925), 19.927)
    if (view === 'legs') return frame([-1.991, -3.995, 4.087], -4, -6, fullDistance(3.948, height), 8.147)
    if (view === 'tiles') return frame([-4.218, 1.619, 6.454], -126, 7, fullDistance(3.379, height), 5.525)
    if (view === 'ring') return frame([0, -4.473, .571], -19, -28, fullDistance(3.125, height), 6.819)
    if (view === 'engines') return frame([0, 0, 1.057], 14, -66, fullDistance(10.379, height, 2.203), 19.803)
    return frame([0, 0, 10.227 + lift / 2], -43, -4, fullDistance(spec.height + lift + .714, height, 1.864), 20.55)
  }
  if (id === 'starship-tt16') {
    const spec = spacecraftSpec(id)
    const frame = camera(spec.height, width / height)
    if (view === 'fins') return frame([0, 0, 17.817], 48, 27, fullDistance(7.837, height, 1.896), 17.951)
    if (view === 'mounts') return frame([-.232, -4.478, 8.282], -15, 3, fullDistance(2.516, height), 5.355)
    if (view === 'tiles') return frame([-3.168, -3.277, 7.834], -29, -3, fullDistance(2.492, height), 4.557)
    if (view === 'legs') return frame([3.689, -2.34, 6.55], 71, 8, fullDistance(3.368, height), 6.482)
    if (view === 'ring') return frame([-2.515, -3.607, 16.359], -6, 19, fullDistance(1.894, height), 3.78)
    if (view === 'upper') return frame([0, 0, 15.387], 19, 67, fullDistance(10.323, height, 1.903), 19.482)
    if (view === 'engines') return frame([0, 0, 1.465], -29, -67, fullDistance(10.327, height, 2.222), 19.613)
    const h = separated ? 16.752 : spec.height
    return frame([0, 0, h / 2], 25, 8, fullDistance(h + 1.109, height, 1.868), 19.863)
  }
  if (id === 'super-heavy-b18-1') {
    const frame = camera(spacecraftSpec(id).height, width / height)
    if (view === 'fins') return frame([0, -4.95, 10.662], 44, 6, fullDistance(3.55, height), 5.883)
    if (view === 'mounts') return frame([.026, -4.507, 5.263], 13, 3, fullDistance(2.68, height), 5.14)
    if (view === 'tiles') return frame([-2.638, -3.622, 8.944], -58, 2, fullDistance(2.675, height), 5.143)
    if (view === 'legs') return frame([-1.994, -4.046, 1.523], -45, 3, fullDistance(3.25, height), 6.672)
    if (view === 'ring') return frame([0, -4.645, 10.771], -20, 8, fullDistance(3.109, height), 5.625)
    if (view === 'upper') return frame([0, 0, 19.134], -28, 49, fullDistance(10.695, height, 1.88), 19.576)
    if (view === 'engines') return frame([0, 0, 0.986], -26, -64, fullDistance(10.316, height, 2.136), 19.484)
    return frame([0, 0, 10.31], -24, -7, fullDistance(22.216, height, 1.859), 20.627)
  }
  if (id === 'super-heavy-b18-3') {
    const spec = spacecraftSpec(id)
    const frame = camera(spec.height, width / height)
    const lift = separated && 'lidRise' in spec ? spec.lidRise : 0
    if (view === 'upper') return frame([0, 0, 19.779 + lift], -28, 42, fullDistance(10.756, height, 1.879), 19.783)
    if (view === 'fins') return frame([0, -4.342, 19.591 + lift], -18, -6, fullDistance(5.093, height), 9.218)
    if (view === 'mounts') return frame([0, -4.481, 14.778 + lift], 14, 1, fullDistance(3.132, height), 5.916)
    if (view === 'tiles') return frame([0, -4.512, 18.12 + lift], 37, 12, fullDistance(2.789, height), 5.578)
    if (view === 'legs') return frame([-4.475, -.277, 7.323], -54, 4, fullDistance(3.036, height), 5.465)
    if (view === 'engines') return frame([0, 0, 1.445], 18, -63, fullDistance(10.432, height, 2.188), 19.544)
    if (view === 'coupling') return frame([0, 0, 8.083], 21, 38, fullDistance(10.014, height, 2.116), 19.865)
    return frame([0, 0, 10.745 + lift / 2], -27, -7, fullDistance(spec.height + lift + 1.258, height, 1.918), 20.115)
  }
  if (id === 'starship-s39-1') {
    const frame = camera(spacecraftSpec(id).height, width / height)
    if (view === 'upper') return frame([0, 0, 19.083], -58, 21, fullDistance(9.392, height, 1.964), 23.975)
    if (view === 'legs') return frame([-.778, -4.922, 16.973], 11, 6, fullDistance(4.611, height), 8.384)
    if (view === 'fins') return frame([-4.465, .025, 14.441], -77, -4, fullDistance(3.615, height), 6.606)
    if (view === 'mounts') return frame([3.617, -2.684, 8.484], 69, 4, fullDistance(2.592, height), 4.814)
    if (view === 'tiles') return frame([1.264, -4.287, 4.968], -8, 3, fullDistance(4.794, height), 8.546)
    if (view === 'ring') return frame([-.761, -4.385, 18.542], 18, 19, fullDistance(2.466, height), 4.81)
    if (view === 'engines') return frame([0, 0, 1.189], -36, -57, fullDistance(10.378, height, 2.147), 19.876)
    return frame([0, 0, separated ? 9.832 : 10.536], separated ? 26 : -67, separated ? 4 : 5,
      fullDistance(separated ? 20.592 : 22.514, height, 1.946), 22.736)
  }
  if (id === 'starship-s43-1') {
    const spec = spacecraftSpec(id)
    const frame = camera(spec.height, width / height)
    const rise = separated && 'lidRise' in spec ? spec.lidRise : 0
    if (view === 'upper') return frame([-.14, -1.03, 22.548 + rise], 31, 9, fullDistance(3.979, height), 6.051)
    if (view === 'mounts') return frame([0, -3.423, 17.602 + rise], -22, 12, fullDistance(3.188, height), 5.422)
    if (view === 'tiles') return frame([4.611, 0, 11.224 + rise], 66, 11, fullDistance(1.719, height), 3.117)
    if (view === 'fins') return frame([0, -3.417, 9.4 + rise], 14, 5, fullDistance(6.576, height), 13.538)
    if (view === 'legs') return frame([0, -4.358, 8.265 + rise], 26, 7, fullDistance(2.425, height), 4.822)
    if (view === 'ring') return frame([-1.363, -4.375, 4.197], -39, 4, fullDistance(2.881, height), 5.398)
    if (view === 'engines') return frame([0, 0, 1.508], -26, -55, fullDistance(11.815, height), 20.671)
    if (view === 'coupling') return frame([0, 0, 9.441], -24, 17, fullDistance(10.923, height, 1.916), 18.57)
    return frame([0, 0, 11.854 + rise / 2], separated ? -33 : 24, 5,
      fullDistance(spec.height + rise + 1.487, height, 1.939), 22.16)
  }
  if (id === 'starship-nc12') {
    const frame = camera(spacecraftSpec(id).height, width / height)
    if (view === 'upper') return frame([0, 0, 31.298], 19, 54, fullDistance(13.774, height, 1.891), 23.895)
    if (view === 'legs') return frame([0, -5.426, 20.956], -33, -3, fullDistance(10.139, height, 1.851), 15.248)
    if (view === 'fins') return frame([4.451, -2.461, 27.315], 78, -8, fullDistance(10.932, height), 15.364)
    if (view === 'ring') return frame([0, -4.018, 2.597], 19, -6, fullDistance(7.985, height), 14.697)
    if (view === 'tiles') return frame([0, -1.78, 29.444], -14, 4, fullDistance(6.214, height), 10.226)
    if (view === 'mounts') return frame([-2.334, -3.804, 10.911], -49, 4, fullDistance(2.917, height), 4.986)
    if (view === 'engines') return frame([0, 0, 32.317], 22, 43, fullDistance(4.735, height), 8.97)
    return frame([0, 0, separated ? 18.986 : 16.514], separated ? -36 : 17, separated ? 6 : -5,
      fullDistance(separated ? 30.416 : 35.176, height, 1.945), 28.63)
  }
  if (id === 'starship-nc31') {
    const frame = camera(spacecraftSpec(id).height, width / height)
    if (view === 'upper') return frame([0, 0, 18.414], 132, 48, fullDistance(14.094, height, 1.904), 24.176)
    if (view === 'legs') return frame([0, -5.152, 9.927], 42, -6, fullDistance(12.163, height), 18.573)
    if (view === 'fins') return frame([5.182, 1.322, 15.321], 87, -7, fullDistance(10.746, height), 17.762)
    if (view === 'ring') return frame([0, -4.183, 2.577], 18, -1, fullDistance(7.82, height), 15.298)
    if (view === 'tiles') return frame([1.914, 1.121, 17.29], 148, -7, fullDistance(2.821, height), 4.485)
    if (view === 'mounts') return frame([4.446, 0, 5.877], 73, -5, fullDistance(2.065, height), 3.811)
    if (view === 'engines') return frame([.449, 0, 19.335], 128, -6, fullDistance(4.202, height), 6.529)
    return frame([0, 0, separated ? 12.546 : 10.941], separated ? 132 : 106, separated ? 4 : -4,
      fullDistance(separated ? 17.233 : 24.318, height, 1.964), separated ? 19.88 : 29.109)
  }
  if (id === 'super-heavy-landing-tank') {
    const frame = camera(spacecraftSpec(id).height, width / height)
    if (view === 'upper') return frame([0, 0, 12.065], 26, 54, fullDistance(13.328, height, 1.842), 23.957)
    if (view === 'legs') return frame([-4.579, -7.931, 9.777], -12, -13, fullDistance(4.262, height), 7.528)
    if (view === 'fins') return frame([2.515, -4.356, 5.888], 8, 3, fullDistance(6.513, height), 10.778)
    if (view === 'ring') return frame([2.366, -4.116, 12.112], 77, 33, fullDistance(6.176, height), 10.963)
    if (view === 'tiles') return frame([.239, -.672, 9.336], 11, 7, fullDistance(6.42, height), 10.566)
    if (view === 'mounts') return frame([0, 0, 5.966], -12, -32, fullDistance(3.95, height, 1.881), 7.761)
    if (view === 'engines') return frame([0, 0, 14.472], -21, 5, fullDistance(3.518, height), 6.91)
    // The front feet project below the centre of the rig. Aim lower with
    // the cage in place and fit just the suspended tank when it is hidden.
    if (separated) return frame([0, 0, 10.536], 21, 8, fullDistance(11.02, height), 9.6)
    return frame([0, 0, 6.7], -11, 11, fullDistance(16.8, height, 1.915), 33.2)
  }
  if (id === 'starship-s26') {
    const frame = camera(spacecraftSpec(id).height, width / height)
    if (view === 'upper') return frame([0, 0, 42.45], 11, -4, fullDistance(14.95, height), 20.4)
    if (view === 'tiles') return frame([1.247, -4.216, 38.65], 19, 8, fullDistance(1.68, height), 4.38)
    if (view === 'mounts') return frame([-.79, -4.341, 20.17], -13, 4, fullDistance(4.62, height), 9.12)
    if (view === 'fins') return frame([1.24, -4.38, 25.44], 27, 4, fullDistance(2.46, height), 5.05)
    if (view === 'ring') return frame([1.98, -2.94, 8.32], 38, 3, fullDistance(6.42, height), 11.28)
    if (view === 'legs') return frame([1.26, -4.38, 4.85], 7, -5, fullDistance(2.82, height), 5.22)
    if (view === 'engines') return frame([0, 0, .84], 26, -78, fullDistance(10.36, height), 19.02)
    return frame([0, 0, 25], -9, -4, fullDistance(50, height, 1.68), 25)
  }
  if (id === 'starship-hls') {
    const frame = camera(52, width / height)
    if (view === 'upper') return frame([0, -4.28, 41.155], 12, 6, 10.19, 12.42)
    if (view === 'mounts') return frame([0, -4.48, 36.51], separated ? 46 : 18, 4, 9.85, 10.3)
    if (view === 'tiles') return frame([0, -5.89, (separated ? 35.1 : .18) + 1.19], 28, 10, 8.13, 7.87)
    if (view === 'ring') return frame([2.14, -3.86, 32.485], 33, 3, 6.56, 7.48)
    if (view === 'legs') return frame([0, 0, 5.54], 19, 3, 29.7, 34.5)
    if (view === 'engines') return frame([0, 0, 2.33], 18, -77, fullDistance(10.57, height), 20.21)
    return frame([0, 0, 26], 18, 1, fullDistance(52, height, 1.78), 39.14)
  }
  if (id === 'super-heavy') {
    const frame = camera(69.2, width / height)
    if (view === 'upper') return frame([0, 0, 66.637], 35, 46, 25.107, 27.61)
    if (view === 'mounts') return frame([0, -4.787, 64.64], 26, -6, 6.155, 6.02)
    if (view === 'fins') return frame([4.712, -4.717, 67.897], 88, 26, 12.58, 11.73)
    if (view === 'tiles') return frame([3.439, 3.513, 6.876], 143, 6, 14.05, 12.34)
    if (view === 'ring') return frame([0, 0, 3.101], 187, -7, 20.837, 22.124)
    if (view === 'legs') return frame([-1.316, 3.537, .723], 204, -25, 6.3, 6.455)
    if (view === 'engines') return frame([0, 0, .692], 18, -81, fullDistance(9.378, height), 18.94)
    return frame([0, 0, 34.613], 159, -5, fullDistance(69.2, height, 1.765), 39.85)
  }
  if (id === 'starship-v3') {
    const frame = camera(124.4, width / height)
    const base = 72.3 + (separated ? 24 : 0)
    if (view === 'upper') return frame([0, 0, base + 26.05], 184, -5, fullDistance(52.1, height), 45.66)
    if (view === 'mounts') return frame([0, 3.712, base + 33.83], 184, 7, 14.48, 16.571)
    if (view === 'ring') return frame([0, 0, 70.662], 41, separated ? 32 : 5, 19.7, 19.13)
    if (view === 'fins') return frame([6.56, 0, 65.21], 132, -22, 11.49, 11.371)
    if (view === 'legs') return frame([.629, -4.147, 2.22], 16, -4, Math.max(11.72, fullDistance(4.74, height)), 9.14)
    const axial = fullDistance(9.6, height, 1.694)
    if (view === 'coupling') return frame([0, 0, base + .66], 24, -72, axial, 18.63)
    if (view === 'engines') return frame([0, 0, 1.374], 15, -76, fullDistance(10.41, height, 1.76), 19.86)
    return frame([0, 0, (base + 52.1) / 2], 148, 2, fullDistance(base + 52.1, height, 1.666), 48.91)
  }
  if (id === 'starship-420' || id === 'starship-flight-1' || id === 'starship-flight-2' || id === 'starship-v1') {
    const seam = spacecraftSpec(id).height - 50
    const frame = camera(seam + 50, width / height)
    const base = seam + (separated ? 24 : 0)
    if (id === 'starship-v1') {
      if (view === 'tiles') return frame([-3.53, 2.261, base + 38.72], 227, 6, 9.56, 7.11)
      if (view === 'mounts') return frame([4.273, -.33, base + 39.5], 56, 12, 9.91, 7.7)
      if (view === 'fins') return frame([0, -4.84, 64.72], 31, 8, 9.82, 7.2)
      if (view === 'upper') return frame([0, 0, base + 25], 197, 5, fullDistance(50, height), 43.64)
    }
    if (view === 'upper') return frame([0, 0, base + 25], 37, -4, fullDistance(50, height), 43.64)
    if (view === 'mounts') return frame([0, 4.376, base + 39.08], 175, 16, 9.56, 6.42)
    if (view === 'tiles') return frame([0, -4.47, base + 30.03], 31, -2, 10.18, 8.82)
    if (id === 'starship-flight-2' || id === 'starship-v1') {
      if (view === 'ring') return frame([0, 0, separated ? 76.1 : 70.1], 32, separated ? 31 : 6, 19.7, 18.32)
      if (view === 'fins') return frame([4.39, -4.39, 68], 97, 38, 12.19, 12.59)
    }
    if (view === 'ring') return frame([0, 0, seam - .15], 44, separated ? 23 : 5, 29.64, 32.11)
    if (view === 'fins') return frame([4.39, -4.39, seam - 1.14], 97, 38, 12.19, 12.59)
    // Reserve the inspection strip and orbit controls around both engine arrays.
    const axial = fullDistance(9.42, height, 1.69)
    if (view === 'coupling') return frame([0, 0, base + .44], 14, -72, axial, 18.42)
    if (view === 'engines') return frame([0, 0, .62], 25, -73, axial, 18.92)
    return frame([0, 0, (base + 50) / 2], id === 'starship-420' || id === 'starship-v1' ? 31 : 155, 2, fullDistance(base + 50, height, 1.665), 46.17)
  }
  if ('foldingFlaps' in spacecraftSpec(id)) {
    const frame = camera(50, width / height)
    if (id === 'starship-sn11') {
      if (view === 'tiles') return frame([0, -4.21, 18.89], 14, 4, fullDistance(6.92, height, 1.81), 9.88)
      if (view === 'mounts') return frame([0, -4.47, 34.37], 19, -9, 4.98, 4.57)
      if (view === 'upper') return frame([.21, -1.04, 46.093], 17, 4, fullDistance(8.8, height), 15.34)
    }
    if (id === 'starship-sn9') {
      if (view === 'full' && separated) return frame([0, 0, 25.345], 182, -3, fullDistance(50, height, 1.724), 45.18)
      if (separated && view === 'fins') return frame([4.82, 1.58, 41.39], 68, -9, 16.48)
      if (separated && view === 'legs') return frame([5.21, 1.81, 7.83], 74, 8, fullDistance(15.5, height), 18.79)
      if (view === 'tiles') return frame([0, -4.36, 17.49], 16, 3, 6.86, 6.15)
      if (view === 'mounts') return frame([0, -4.49, 22.93], 55, -9, 4.02, 3.1)
    }
    if (id === 'starship-sn15') {
      if (view === 'tiles') return frame([0, -2.95, 20.1], 5, 1, 16.38, 19.85)
      if (view === 'mounts') return frame([2.83, 3.58, 27.86], 153, 6, 4.65, 4.03)
      if (view === 'fins') return frame([6.14, 0, 40.45], 169, 4, 11.64, 10.81)
      if (view === 'legs') return frame([6.51, 0, 5.17], 172, 6, 16.82, 14.59)
    }
    if (view === 'tiles' && id === 'starship-sn8') return frame([0, -4.51, 5.677], 19, 8, 4.52, 3.93)
    if (view === 'tiles') return frame([0, -4.32, 19.34], 21, 6, 12.82, 10.43)
    if (view === 'upper') return frame([0, 0, 43.26], 17, -7, 30.94, 34.98)
    if (view === 'fins') return frame([5.12, 0, 41.33], -9, -12, 17.74)
    if (view === 'legs') return frame([6.04, 0, 7.92], -8, 16, fullDistance(15.4, height), 20.035)
    if (view === 'engines') return frame([0, 0, 1.48], -5, -69, 16.4, 18.74)
    return frame([0, 0, 25.345], 11, 3, fullDistance(50, height, 1.724), 45.18)
  }
  if (id === 'starship-sn5' || id === 'starship-sn6') {
    const frame = camera(30, width / height)
    if (id === 'starship-sn6') {
      if (view === 'full') return frame([0, 0, 15.23], 17, 7, fullDistance(30, height, 1.76), 21.73)
      if (view === 'fins') return frame([.765, -4.419, 23.75], 25, 4, 4.84, 4.94)
      if (view === 'ring') return frame([.845, -4.431, 9.147], 32, 9, 4.91, 4.13)
      if (view === 'mounts') return frame([4.146, -1.885, 3.945], 48, 5, fullDistance(6.15,height,1.8), 7.82)
    }
    if (view === 'upper') return frame([0, 0, 28.1], 21, 32, 13.65, 18.21)
    if (view === 'mounts') return frame([4.726, -.87, 3.83], 52, 5, 11.32, 8.82)
    if (view === 'legs') return frame([0, -3.72, separated ? 2.04 : .638], 176, separated ? -42 : -9, 6.46, 6.61)
    if (view === 'engines') return frame([0, 0, 1.61], 13, -70, 16.85, 18.8)
    return frame([0, 0, 15.23], -13, 6, fullDistance(30, height, 1.76), 21.73)
  }
  if (id === 'starship-mk1') {
    const frame = camera(50, width / height)
    if (view === 'upper') return frame([0, 0, 43.75], 6, -7, 30.54, 34.85)
    if (view === 'mounts') return frame([1.25, -4.33, 32.32], 32, 8, 6.57)
    if (view === 'legs') return frame([4.87, -.19, 13.68], 39, -12, 9.38)
    if (view === 'fins') return frame([4.36, -.21, 38.77], 33, -6, 9.45)
    if (view === 'ring') return frame([0, 4.16, 2.23], 0, -41, 6.25)
    if (view === 'engines') return frame([0, 0, 1.4], 8, -81, 11.66)
    return frame([0, 0, 25.44], 7, 2, fullDistance(50, height), 44.52)
  }
  if (id === 'starhopper-nose') {
    const frame = camera(39, width / height)
    if (view === 'upper') return frame([0, 0, 32.38], 9, 5, 28.81, 21.5)
    if (view === 'mounts') return frame([-.25, -4.45, 21.93], -14, 7, 8.17, 8.56)
    if (view === 'legs') return frame([0, 0, 6.58], 0, 3, 33.43, 41.15)
    if (view === 'engines') return frame([0, 0, 4.221], 7, -55, 15.31, 16.25)
    return frame([0, 0, 19.76], 2, 2, fullDistance(39, height, 1.766), 45.67)
  }
  if (id === 'starhopper') {
    const frame = camera(18.3, width / height)
    if (view === 'upper') return frame([0, 0, 16.5], -19, 39, 16.68, 18.68)
    if (view === 'mounts') return frame([1.49, -4.07, 11.13], 19, 7, 10.44)
    if (view === 'legs') return frame([5.64, -3.21, 4.32], 9, 8, 19.74, 17.85)
    if (view === 'engines') return frame([0, 0, 3.26], -16, -66, 13.28)
    return frame([0, 0, 8.715], -8, 5, fullDistance(18.3, height, 1.931), 40.9)
  }
  if (id === 'f9r-dev1') {
    const u = 5.8/48.8
    if (view === 'fins') {
      const a = Math.PI/4-.45, r = (separated ? 3.08 : 2.11)*u
      const d = Math.max(narrow ? .814 : .653, .644*height/width)
      return { target: [Math.sin(a)*r, ((separated ? 42.574 : 41.64)-24.4)*u, Math.cos(a)*r],
        offset: separated ? [.474*d, .854*d, .268*d] : [.598*d, .147*d, .782*d] }
    }
    if (view === 'legs') {
      const d = Math.max(3.76, 3.28 * height / width) * (narrow ? 1.12 : 1)
      return { target: [0, (5.38-24.4)*u, 0], offset: [-.473*d, .243*d, .846*d] }
    }
    if (view === 'engines') {
      const d = Math.max(1.14, 1.08*height/width)
      return { target: [0, (2.449-24.4)*u, 0], offset: [-.217*d, -.918*d, .333*d] }
    }
    if (view === 'upper') {
      const d = 2.27 * Math.max(1, .96*height/width)
      return { target: [0, 20.516*u, 0], offset: [-.27*d, .153*d, .951*d] }
    }
    const d = Math.max(fullDistance(5.8, height, 1.768), 4.85*height/width)
    return { target: [0, .035, 0], offset: [-.376*d, .077*d, .924*d] }
  }
  if (id === 'grasshopper') {
    const u = 5.8/33.5
    if (view === 'mounts') {
      const r = 2.28*u, d = Math.max(1.23, 1.28 * height / width)
      return { target: [Math.sin(-.45)*r, (5.18-16.75)*u, Math.cos(-.45)*r],
        offset: [-.662*d, .088*d, .74*d] }
    }
    if (view === 'legs') {
      const d = Math.max(4.44, 4.21 * height / width) * (narrow ? 1.09 : 1)
      return { target: [0, (3.54-16.75)*u, 0], offset: [-.451*d, .109*d, .887*d] }
    }
    if (view === 'engines') {
      const d = Math.max(1.62, 1.32 * height / width)
      return { target: [0, (2.284-16.75)*u, 0], offset: [-.346*d, -.718*d, .604*d] }
    }
    if (view === 'upper') {
      const d = Math.max(1.83, 1.54 * height / width)
      return { target: [0, (31.747-16.75)*u, 0], offset: [.206*d, .32*d, .921*d] }
    }
    const d = Math.max(fullDistance(5.8, height, 1.821), 5.19 * height / width)
    return { target: [0, .025, 0], offset: [-.321*d, .048*d, .945*d] }
  }
  const air = id === 'falcon-9-air' || id === 'falcon-9-air-dragon'
  if (air) {
    const u = 5.8 / 36.6
    if (view === 'engines') {
      const d = Math.max(narrow ? 1.99 : 1.46, 1.39 * height / width)
      return { target: [0, -2.738, 0], offset: [-.246*d, -.958*d, .313*d] }
    }
    if (view === 'coupling') {
      const d = narrow ? 1.89 : 1.51
      return { target: [0, (separated ? 4.77 : 1.41)*u, 0], offset: [.141*d, -.179*d, .975*d] }
    }
    if (view === 'mounts') {
      const d = Math.max(4.34, 4.19*height/width)
      return { target: [0, -8.03*u, 0], offset: [.687*d, -.201*d, -.699*d] }
    }
    if (view === 'upper') {
      if (id === 'falcon-9-air-dragon') {
        const d = (separated ? 4.96 : 3.51) * fit * (narrow ? 1.25 : 1)
        return { target: [0, (14.16 + (separated ? 8.43 : 0))*u, 0], offset: [.826*d, .162*d, .538*d] }
      }
      const d = (separated ? 5.67 : 4.27)*fit*(narrow ? 1.22 : 1)
      if (separated) return { target: [0, 20.45*u, 0], offset: [-.224*d, .128*d, .966*d] }
      return { target: [0, 12.3*u, 0], offset: [.802*d, .141*d, .58*d] }
    }
  }
  const proposal = id === 'falcon-9-s5' || id === 'falcon-9-s9'
  if (proposal && view === 'engines') {
    const d = (separated ? 3.78 : 2.08) * Math.max(.82, 1.14 * height / width)
    return { target: [0, -2.813, 0], offset: [-.116*d, -.962*d, .241*d] }
  }
  if (proposal && view === 'mounts') {
    const u = 5.8 / 53, x = (2.08 + (separated ? 6 : 0)) * u
    const d = (separated ? .738 : .503) * (narrow ? 1.28 : 1)
    const az = separated ? -1.45 : -.376
    return { target: [Math.cos(.45)*x, .602*u, Math.sin(.45)*x],
      offset: [Math.sin(az)*d, .123*d, Math.cos(az)*d] }
  }
  if (id === 'falcon-9-v1-0') {
    const u = 5.8 / 48.1
    if (view === 'engines') {
      const d = Math.max(narrow ? 1.56 : 1.15, 1.11 * height / width)
      return { target: [0, -2.814, 0], offset: [-.409*d, -.949*d, .134*d] }
    }
    if (view === 'coupling') {
      const d = narrow ? 1.68 : 1.29
      return { target: [0, (9.61 + (separated ? 5.3 : 0))*u, 0], offset: [.316*d,-.17*d,.927*d] }
    }
    if (view === 'upper') {
      const d = (separated ? 2.98 : 2.43)*fit*(narrow ? 1.33 : 1)
      return { target: [0, (20.45 + (separated ? 8.13 : 0))*u, 0], offset: [.095*d,.166*d,.982*d] }
    }
  }
  if (view === 'engines') {
    if (id === 'falcon-1' || id === 'falcon-1e') {
      const ratio = id === 'falcon-1' ? 1 : 21.3/27.4
      const d = ratio * Math.max(narrow ? 1.44 : 1, .97 * height / width)
      return { target: [0, -2.9 + ratio*(narrow ? .30 : .27), 0], offset: [.46*d, -.54*d, 1.57*d] }
    }
    if (id === 'falcon-5' || id === 'falcon-9-2005' || id === 'falcon-9-2005-wide') {
      const d = Math.max(narrow ? 1.31 : 1, height / width)
      return { target: [0, -2.78, 0], offset: [.08*d, -.949*d, .61*d] }
    }
    if (id === 'falcon-9' || id === 'falcon-9-ft' || id === 'falcon-9-v1-1') {
      const d = Math.max(narrow ? 1.28 : 1, .95 * height / width)
      return { target: [0, -2.848, 0], offset: [.19*d, -.81*d, .3*d] }
    }
    if (id === 'falcon-heavy') {
      const d = (separated ? 3.56 : 1.92) * Math.max(.8, 1.06 * height / width)
      return { target: [0, -2.84, 0], offset: [-.122*d, -.963*d, .25*d] }
    }
    const d = Math.max(narrow ? 1.38 : 1, .97 * height / width)
    return { target: [0, -2.84, 0], offset: [.126*d, -.949*d, .33*d] }
  }
  if (view === 'coupling') {
    if (id === 'falcon-9-v1-1') {
      const d = narrow ? 1.14 : .918
      return { target: [0, separated ? 1.30 : .837, 0], offset: [.34*d, -.175*d, .934*d] }
    }
    if (id === 'falcon-9-2005-wide' || proposal) {
      const d = narrow ? 1.40 : 1.08
      return { target: [0, separated ? 1.085 : .608, 0], offset: [.46*d, -.19*d, .867*d] }
    }
    if (id === 'falcon-5' || id === 'falcon-9-2005') {
      const d = narrow ? 1.51 : 1.22
      return { target: [0, separated ? 1.49 : .89, 0], offset: [.46*d, -.19*d, .867*d] }
    }
    if (id === 'falcon-1e') {
      const d = narrow ? 1.34 : .998
      return { target: [0, separated ? 1.74 : 1.39, 0], offset: [.19*d, -.17*d, .966*d] }
    }
    const d = narrow ? 1.62 : 1.25
    return { target: [0, separated ? 1.48 : 1.09, 0], offset: [.19*d, -.17*d, .966*d] }
  }
  if (view === 'tiles') {
    const a = .43, r = 4.54 * 5.8 / 124
    const d = narrow ? .65 : .48
    return { target: [Math.sin(a)*r, (47 + (separated ? 13 : 0))*5.8/124, Math.cos(a)*r],
      offset: [Math.sin(a+.47)*d, .16*d, Math.cos(a+.47)*d] }
  }
  if (view === 'ring') {
    const d = Math.max(1, 1.1 * height / width)
    return { target: [0, (separated ? 13 : 7.5)*5.8/124, 0], offset: [.27*d, .31*d, 1.06*d] }
  }
  if (view === 'mounts') {
    const x = (2.125 + (separated ? 6 : 0)) * 5.8 / 70
    const d = narrow ? .94 : .69
    return { target: [Math.cos(.45)*x, .645, Math.sin(.45)*x],
      offset: [Math.sin(separated ? -1.49 : -.48)*d, .115*d, Math.cos(separated ? -1.49 : -.48)*d] }
  }
  if (view === 'legs' || (view === 'fins' && id === 'falcon-9-ft')) {
    const leg = view === 'legs', az = Math.PI / 4 - .45
    const scale = 5.8 / 69.8, r = 2.045 * scale
    const d = (leg ? 2.50 : .626) * (narrow ? 1.38 : 1) * fit
    return { target: [Math.sin(az)*r, ((leg ? 6.47 : 40.614)-34.9)*scale, Math.cos(az)*r],
      offset: [d*Math.sin(az + .49), (leg ? -.127 : .155)*d, d*Math.cos(az + .49)] }
  }
  if (view === 'fins') {
    const az = Math.PI / 4 - .45, radius = 1.992 * 5.8 / 70
    const d = narrow ? .68 : .51
    return {
      target: [Math.sin(az)*radius, (41.98 / 70 - .5)*5.8, Math.cos(az)*radius],
      offset: [d*Math.sin(az + .43), .11*d, d*Math.cos(az + .43)],
    }
  }
  const ship = id === 'starship'
  if (view === 'upper') {
    if (id === 'falcon-9-ft' && !separated) {
      const d = (narrow ? 5.18 : 3.85)*fit
      return { target: [0, 2.15, 0], offset: [.837*d, .033*d, .547*d] }
    }
    if (ship) {
      const d = narrow ? 6.81 * fit : 5.19
      return { target: [0, (separated ? 2.29 : 1.68) - (narrow ? -.075 : .126), 0],
        offset: [.915*d, .108*d, -.392*d] }
    }
    const y = separated ? 2.35 : 1.75
    const factor = fit * (separated ? narrow ? 1.48 : 1.16 : 1)
    return { target: [0, y, 0], offset: [2.2*factor, 2.7*factor-y, 4.5*factor] }
  }
  const centered = width < 650
  const d = (separated ? air ? 12.53 : id === 'falcon-9-v1-0' ? 12.02 : 11.45 : 9.95) * (centered ? Math.max(1.24, height / Math.max(150, height-220)) : 1.21)
  return {
    target: [0, (separated ? ship ? .304 : air ? .696 : id === 'falcon-9-v1-0' ? .55 : .414 : 0) - (centered ? -.125 : .41), 0],
    offset: ship ? [.927*d, .059*d, -.37*d] : air
      ? [-.343*d, -.122*d, -.931*d] : id === 'falcon-heavy' || proposal
      ? [-.307*d, .068*d, .949*d] : [.22*d, .063*d, .976*d],
  }
}

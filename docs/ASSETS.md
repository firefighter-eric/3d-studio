# 模型资产与制作规范

[文档总览](README.md) · [架构说明](ARCHITECTURE.md) · [实时模型动画](ANIMATIONS.md) · [测试指南](TESTING.md)

## 当前收录

按 [共享目录](../src/data/catalog.ts) 和 [模型库分类](../src/data/model-library.ts) 核对，现收录 **268 个模型、19 个品牌与专题、25 种类型**。以下数量按模型卡片计算，构型不重复计数。

| 品牌 | 数量 | 收录范围 | 来源 |
| --- | ---: | --- | --- |
| SpaceX | 127 | [运载火箭、试验箭、飞船、星链卫星与历史方案](modeling/SPACEX.md) | 外观重建 |
| Apple | 10 | iPhone 17 Pro、MacBook Pro / Air、iPad Pro、Vision Pro、iMac、Mac mini、Watch Series 11、AirPods Pro 3、AirPods Max 2 | 9 款官网展示，AirPods Max 2 为外观重建 |
| DJI | 24 | Osmo、无人机、稳定器、Ronin、Mic、飞行眼镜和扫地机器人，共 35 个构型 | 3 款官网展示、21 款外观重建 |
| NVIDIA | 11 | GB200 / GB300 NVL72、DGX B300、B300 SXM 示意、DGX Spark / Station；GTX 1080 Ti、RTX 2080 Ti、3090、4090、5090 | 外观重建 |
| Tesla | 6 | Model 3、Model Y、Model S、Model X、Cybertruck、Optimus | 外观重建 |
| Microsoft | 2 | Xbox Series X 光驱版、Series S 数字版 | 外观重建 |
| Sony | 5 | PS5 轻薄光驱版、PS5 Pro 数字版、α1 II、FE 50mm F1.4 GM、FE 24–70mm F2.8 GM II | 外观重建 |
| Porsche | 1 | 911 Carrera | 外观重建 |
| BMW | 1 | M4 Competition M xDrive | 外观重建 |
| Mercedes-Benz | 1 | AMG G 63 | 外观重建 |
| Canon | 3 | EOS R5 Mark II、RF 50mm F1.2 L USM、RF 24–70mm F2.8 L IS USM | 外观重建 |
| Hasselblad | 3 | X2D II 100C、XCD 2,5/55V、XCD 2,8-4/35-100E | 外观重建 |
| Nintendo | 1 | Nintendo Switch 2 | 外观重建 |
| Valve | 1 | Steam Deck OLED | 外观重建 |
| Meta | 2 | Quest 3、Ray-Ban Meta Wayfarer Gen 2 | 外观重建 |
| Unitree | 2 | G1、Go2 | 官方网格改编 |
| 航空 | 20 | [米制飞机与逐机校核记录](modeling/AIRCRAFT.md) | 外观重建 |
| 建筑地标 | 40 | [米制建筑与逐件校核记录](modeling/BUILDINGS.md) | 外观重建 |
| 原创 | 8 | 探索者 01、玄武岩、发射平台、信号天线、赤焰 R1、潮汐 R2、流星 R3、[圣诞树 · 5 米](modeling/CHRISTMAS_TREE.md) | 原创设计 |

合计 12 个「官网展示」、2 个「官方网格改编」、246 个「外观重建」、8 个「原创设计」。264 个模型有下载入口。前四种基础原创资产为实时组件，未单独交付 GLB。DJI 的额外构型另有文件，因此 GLB 文件数不等于卡片数。型号清单表示项目收录的版本，不表示市场上的所有产品或持续更新的“最新款”。

`NV72` 是 NVL72 的搜索别名；本项目将 `NV Studio` 作为 DGX Station 的检索别名，没有另一个同名硬件模型。RTX 系列采用明确记录的 Founders Edition 外观，不能泛化为所有非公版显卡。

### 独立产品模型

[逐款规格、参考图来源与复核方法](COLLECTION.md) · [交付清单](../src/collection/manifest.json) · [解码与构图检查](../src/collection/collection.test.ts)

## 模型、构型和实例

**模型**有稳定 `AssetId`，代表目录中的一件作品。**构型**是同一模型的折叠、展开或配件组合，例如 DJI 的 `default` 与额外变体。**实例**是在场景中引用某个 `AssetId` 并附带位置、旋转与比例；同一模型可以出现多个实例。

当前场景实例没有 `variant` 字段，加入 DJI 时使用默认构型；详情的「下载当前构型」则指向正在查看的文件。静态航天分级是查看状态，不改变完整 GLB 的下载内容。修改这些规则时需同时更新实例契约、存储校验和使用说明。

### 坐标与比例

| 环节 / 家族 | 规则 |
| --- | --- |
| 下载 GLB | 米制、Y 轴向上；包围盒包括附件、支架、底座或伸出的结构 |
| Apple / DJI / NVIDIA / 主机 | X/Z 居中，最低点在 Y=0；具体来源模型的尺度精度见对应清单 |
| SpaceX | 整箭以喷口或固定支脚最低点接地。卫星以交付姿态的最低点接地。级段、关节、侧助推器保留自己的相对变换 |
| 航空 | 停放构型，+Z 为机头，Y=0 为地面。包围盒包含探管、翼尖、尾翼及其他外露附件 |
| Tesla | 米制、Y 向上，+Z 为车头，车轮最低点在 Y=0。整车宽度含后视镜 |
| 原创赛车 | 米制、Y 向上、+Z 前进，保留可转向 / 自转的车轮节点 |
| 模型查看器 | 根据家族、包围盒和观察位置适配取景，不代表统一实物比例 |
| 共享场景 | 使用目录中的 `sceneScale`；产品按展品比例展示，SpaceX 运载火箭共同采用 `0.08`。带宽大太阳翼的 ITS 飞船按展位宽度缩小到 `0.034`，网页下载仍保留米制尺寸 |
| 动画 | 说明参考构型及额外调整；例如星舰回收的级段比例与静态库规格不同 |

米制只描述坐标，不证明近似重建达到了实测精度。参考箭体直径、厂商标称长宽与完整模型包围盒也不是同一个量，不能拿包含底座、鼻锥附件、固定耳或襟翼的包围盒当装配尺寸。

### 层级、材质与资源

静态结构按材质合并，重复部件尽量共享几何；需要分离、旋转、伸缩的部件保持具名节点和关节原点。Falcon 系列保留级段、整流罩、栅格翼、着陆腿与支柱；Falcon Heavy 额外保留左右侧芯。Starship 保留 `booster`、`hotstage`、`ship` 等装配关系。赛车保留四个轮组。

下载使用通用 PBR 材质。纹理与缓冲区内嵌，品牌 Draco 压缩模型使用仓库中的 [本地解码器](../public/vendor/draco)。SpaceX 导出采用焊接、去重和清理，保留层级，不依赖 Draco；不要为了统一格式破坏动画节点。网页中的金属细节、灯光、尾焰与烟尘属于显示效果，并非都嵌入下载文件。

预览应由实际交付 GLB 渲染。不得用产品照片或概念图替代模型后声称已经建模；图片可作为有来源的建模参考。三维几何也不能仅靠面数判断质量，必须检查比例、轮廓、材质、结构和相机取景。

## 无损归档与网站压缩

标准导出命令负责打包、更新交付信息和归档本次使用的本地中间文件。日常建模无需单独执行压缩命令。归档与网站打包各有用途。

- **本地制作。** [归档工具](../scripts/assets/archive.mjs) 只处理 `output/` 下的中间 GLB 和第 16 飞指定的旧网格、像素与音频缓冲。它在原文件旁写入带校验和的 Zstandard 归档，完整解压并核对长度和 SHA-256，确认原文件未变化且压缩后更小，才移除未压缩的中间文件。可编辑的 `.blend`、`.blend1`、源图片和脚本原样保留。已存在的不同版本按内容指纹留存。归档与源文件在同一磁盘，重要工程仍需独立备份。
- **继续建模。** 航天、建筑、独立产品和 DJI 重建脚本优先读取刚导出的 GLB，缺少时直接读取同名 `.glb.zst`。飞机先归档原始 GLB，再无损打包。用网站文件解包复核后，`publish` 再次归档临时副本。建筑在 `publish` 后归档，比例参照人物在 `prepare` 后归档。NVIDIA、主机与 Tesla 在制作时重新输出中间文件，完成后归档。赛车直接在内存导出。Apple 转换目录和官方源缓存留在各自的制作目录。
- **网站模型。** [打包工具](../scripts/assets/meshopt.mjs) 对新增型号默认使用 `EXT_meshopt_compression`，只压缩有收益的顶点和索引缓冲。保留浮点数据、索引顺序、节点、关节、纹理和材质。每次打包都要完整还原并逐字节比较，体积没有减小则保留原文件。网站加载器自带 Meshopt 解码。新增导出器也应在写文件和生成清单前调用 `packGlb`，完成后只对本次的中间文件调用 `archiveIntermediate`。
- **原有交付。** [历史 Draco 型号](../scripts/assets/legacy-draco.json) 沿用各自原有的几何和纹理处理设置，已有压缩文件不做二次转码。无损保证对应新增的打包步骤，基准是进入这一步的完整 GLB。新型号不加入旧清单。若超出体积预算，检查重复资源和实例复用，保留精度。

批量整理和手动恢复时，在仓库根目录使用 Node 24 运行下列命令。

| 命令 | 作用 |
| --- | --- |
| `npm run models:archive` | 只列出可归档的文件和字节数 |
| `npm run models:archive -- --apply` | 归档已完成制作的中间文件。先结束正在写入这些文件的导出任务 |
| `npm run models:archive -- --verify` | 逐项解压校验，输出字节数和 SHA-256 |
| `npm run models:archive -- --restore output/spacecraft/falcon-9/falcon-9.glb` | 在原位置恢复制作中间文件，保留归档。也可传入完整的 `.glb.zst` 或 `.glb.zst.<SHA-256>.zst` 历史文件名 |
| `npm run models:unpack -- architecture/apple-park` | 为不支持 Meshopt 的查看器还原网站打包前的 GLB，写入 `output/unpacked/architecture/apple-park.glb` |

两种还原命令都拒绝覆盖已有文件。需要长期编辑时优先打开可编辑工程。

## 来源与交付清单

| 领域 | 型号 / 来源依据 | 交付记录 |
| --- | --- | --- |
| Apple | [products.json](../src/apple/products.json)、[specs.ts](../src/apple/specs.ts) | [manifest.json](../src/apple/manifest.json)：源指纹、转换日期、尺寸、输出指纹等 |
| DJI | [products.json](../src/dji/products.json)、[专项说明](DJI_MODELS.md) | [manifest.json](../src/dji/manifest.json)：来源类别、各构型文件及统计 |
| NVIDIA | [products.ts](../src/nvidia/products.ts)、[模块说明](../src/nvidia/README.md) | [manifest.json](../src/nvidia/manifest.json) |
| Xbox / PS5 | [products.ts](../src/consoles/products.ts)、[模块说明](../src/consoles/README.md) | [manifest.json](../src/consoles/manifest.json) |
| SpaceX | [specs.ts](../src/spacecraft/specs.ts)、[建模脚本](../scripts/spacecraft/) | [manifest.json](../src/spacecraft/manifest.json)：字节数、几何统计、尺寸、瓦片数和单位 |
| 航空 | [各机型参数与参考](../scripts/aviation/) | [源文件及网页指纹](../src/aviation/published.json) 与 [网格测试](../scripts/aviation/verify.test.mjs) |
| Tesla | [车型与尺寸出处](../src/tesla/products.ts) | [清单](../src/tesla/manifest.json) 与 [解码测试](../src/tesla/tesla.test.ts) |
| 原创赛车 | [cars.ts](../src/racing/cars.ts)、[赛车设计](design/racing.md) | [实际 GLB 测试](../src/racing/race.test.ts)，当前没有独立 manifest |

这些 manifest 当前不是一个统一 schema。SpaceX 的 Blender 交付记录含 SHA-256，模型测试解码核对结构和尺寸。Falcon Heavy 动画与查看器共用同一份 GLB。不要声称所有家族都有相同的溯源字段或检查能力。

宇树展品基于官方 ROS 可见网格改编，保留 [BSD-3-Clause 声明](../public/models/collection/unitree-LICENSE.txt)。[固定版本及改编内容](COLLECTION.md#宇树官方网格) 随产品记录。

Apple 与部分 DJI 模型来自品牌公开展示资源，版权及商标归各自权利人，来源公开不等于开放再分发许可。外观重建的几何由本项目制作，产品造型与品牌标识仍需与“原创产品设计”区分。仓库未提供统一 LICENSE，也未把全部模型声明为开放许可。参考链接、来源日期和已有精度说明必须保留；添加素材时记录其实际授权信息，不自行补写“官方授权”。

## 制作流程

### Tesla Model 3、Y、S、X 外观重建

以 [Tesla 车主手册的车型参数](../src/tesla/products.ts) 和多角度外观参考为依据。曲面、灯具、轮毂、接缝和底部为外观近似，Model 3 按车窗可见范围制作了简化座舱，另外三款使用深色不透明玻璃。四款均无可动机构。Model 3 的网页 GLB 目标约 100 万三角面，文件小于 2 MiB。中国版规格、机位参考与检查见[重建记录](modeling/MODEL_3_REBUILD.md)。

1. 在 Node 24 下运行 `npm run models:tesla:guides`。将 `output/tesla/<id>-guides.py` 的内容交给 Blender MCP 运行。使用干净的 Blender 工程，因为保存副本会包含打开的场景。
2. 检查 `<id>-guides.blend` 里的 Frame 截面与轮轴位置。Frame 的四个控制点依次定义冠顶、顶边、窗下沿和肩线。其余曲线辅助观察。修改设计后同步维护 `scripts/tesla/` 的对应参数。
3. `npm run models:tesla -- tesla-model-3` 生成独立的可编辑工程、Draco GLB、清单和实际 GLB 的 Cycles 预览。源工程只在本地 `output/tesla/`，参数和制作脚本随 Git 保存。省略 ID 会处理所有已收录的 Tesla 车型，需要提前准备全部控制线。
4. Model 3 可另运行 `npm run models:tesla -- --master tesla-model-3` 生成高密度的 `tesla-model-3-master.blend`。该命令只写本地母版，保留网页模型和清单。
5. 对照正侧、首尾、灰模和漆面反射。运行 `npm run check`、`npm test` 和 `npm run build`，用已登录的 Chrome 查看详情、缩放和下载入口。

### SpaceX

SpaceX 模型通过 [Blender MCP](../scripts/spacecraft/) 制作。独立级段、活动部件支点与共享发动机网格随 GLB 导出。制作步骤、构型和局部近似范围见 [SpaceX 建模记录](modeling/SPACEX.md)。

下表为本次清单快照，精确数值以后续生成结果为准：

| 模型 | 参考组合 | 三角面 | 文件大小约值 |
| --- | --- | ---: | ---: |
| Falcon 9 Block 5 | 70 m；9 台 Merlin 1D + 1 台 MVac | 421,460 | 3.01 MiB |
| Starship / Super Heavy | 52 m + 72 m，33 台助推器发动机与 6 台上面级发动机 | 1,737,172 | 5.77 MiB |
| Falcon Heavy | 70 m 三芯组合；27 台 Merlin 1D + 1 台 MVac | 1,057,984 | 3.94 MiB |
| Falcon 1 | 21.3 m，单台 Merlin 1C 与 Kestrel | 168,830 | 2.25 MiB |
| Falcon 5 · 2005 | 47 m，五机一级与单机二级 | 353,924 | 2.59 MiB |
| Falcon 1e | 27.4 m，1.7 m 弧面整流罩，历史方案 | 229,056 | 3.01 MiB |
| Falcon 9 v1.0 | 48.1 m，COTS 2，3 × 3 梅林与一代龙飞船 | 670,246 | 6.03 MiB |
| Falcon 9 v1.1 | 68.4 m，CASSIOPE 首飞与 Octaweb 九机布局 | 450,948 | 4.03 MiB |
| Falcon 9 Full Thrust | 69.8 m，B1019、早期栅格翼与白色着陆腿 | 494,612 | 4.36 MiB |
| Falcon 9 · 2005 窄罩 | 47 m，3.6 m 整流罩与九台 Merlin 1B | 515,060 | 2.64 MiB |
| Falcon 9 · 2005 宽罩 | 53 m，黑色过渡环与 5.2 m 整流罩 | 532,388 | 2.89 MiB |
| Falcon 9 S5 | 53 m，2005 年三芯方案，5 + 9 + 5 | 1,028,844 | 3.43 MiB |
| Falcon 9 S9 | 53 m，2005 年三芯方案，9 + 9 + 9 | 1,347,996 | 3.31 MiB |
| Falcon 9 Air | 约 36.6 m，2012 年四机空射方案 | 334,902 | 3.33 MiB |
| Falcon 9 Air / Dragon | 约 36.6 m，2011 年五机演示构型 | 416,333 | 5.72 MiB |
| Grasshopper | 33.5 m，麦格雷戈固定腿试验箭 | 258,952 | 3.15 MiB |
| F9R Dev1 | 约 48.8 m，2014 年栅格翼试验箭 | 212,692 | 1.87 MiB |
| Starhopper | 约 18.3 m，圆顶三腿试验箭 | 293,798 | 4.93 MiB |
| Starhopper 尖顶版 | 约 39 m，2019 年 1 月组装 | 401,838 | 6.67 MiB |
| Starship Mk1 | 50 m，全尺寸原型 | 509,460 | 4.09 MiB |
| Starship SN5 | 约 30 m，配重和六条短腿 | 415,428 | 2.99 MiB |
| Starship SN8 | 50 m，四片可偏转襟翼和小簇试验瓦 | 555,444 | 4.09 MiB |
| Starship SN10 | 50 m，四处隔热瓦试验区 | 571,086 | 4.51 MiB |
| Starship SN15 | 50 m，接地支腿与翼面样片 | 605,582 | 5.43 MiB |
| Starship SN9 | 50 m，七排试验瓦与地面姿态 | 629,890 | 5.58 MiB |
| Starship SN11 | 50 m，五处隔热瓦试验区 | 612,418 | 5.14 MiB |
| Starship SN6 | 约 30 m，外露支架和顶部配重 | 414,240 | 3.15 MiB |
| Starship S20 / B4 | 119 m，2021 年合体试装 | 1,625,316 | 7.99 MiB |
| 星舰首飞 S24 / B7 | 约 120 m，33 + 6 台发动机，封闭载荷口与宽窄整流罩 | 1,857,021 | 6.17 MiB |
| 星舰次飞 S25 / B9 | 约 121 m，双层开口热分级环与锥形挡板 | 1,912,497 | 6.58 MiB |
| 星舰五飞 S30 / B12 | 121 m，支点与可抛式热分级环 | 1,940,307 | 8.24 MiB |
| 星舰 V3 · S39 / B19 | 124.4 m，三片栅格翼与一体式桁架 | 2,126,408 | 6.42 MiB |
| 超级重型 B12 · 回收后 | 约 69.2 m，裸露穹顶和尾段缺损 | 1,379,340 | 6.41 MiB |
| 星舰 HLS 登月器 | 52 m，2024 年月面方案，含可升降平台 | 439,932 | 2.78 MiB |
| ITS 行星际运输系统 | 122 m，2016 年 42 发助推器与载人飞船 | 1,831,228 | 3.22 MiB |
| ITS 行星际飞船 | 49.5 m 船体，双扇形太阳翼展开 | 470,538 | 2.56 MiB |
| BFR 2017 | 106 m，三角翼与 31 台一级发动机 | 1,647,304 | 4.14 MiB |
| BFR 2018 | 118 m，三处着陆脚与七喷口绕月飞船 | 1,806,600 | 3.95 MiB |
| Dragon 1 | 双翼八板展开，翼展 16.5 m | 401,800 | 4.09 MiB |
| 载人龙飞船 · Demo-2 | 8.1 m，四尾翼，可开合鼻罩 | 405,119 | 4.91 MiB |
| 货运龙飞船二代 · CRS-22 | 8.1 m，双尾翼，携两副折叠太阳翼 | 681,551 | 6.14 MiB |
| Red Dragon 红龙 | 2015 年火星概念图，估计高 4.62 m，收放支腿与四组双喷口 | 412,449 | 6.44 MiB |
| Dragon XL | 估计长 8.4 m，翼展 16.8 m，三座后部货架、可转动双翼 | 430,468 | 4.50 MiB |
| Dragon V2 七座展示舱 | 2014 年展示型，估计高 4.54 m，侧门可抬升，含座舱 | 380,892 | 5.76 MiB |
| DragonFly 悬停试验舱 | 估计高 4.34 m，四组双喷口与顶部吊点 | 323,595 | 3.18 MiB |
| 龙飞船发射台逃逸试验器 | 估计高 7.4 m，四片稳定翼，可分离尾舱 | 349,009 | 3.35 MiB |
| Inspiration4 观景龙飞船 | 8.1 m，透明穹顶直径 1.17 m，可开启鼻罩 | 452,527 | 5.28 MiB |
| 北极星黎明出舱龙飞船 | 8.1 m，独立鼻罩与内翻舱盖，Skywalker 扶手 | 459,511 | 5.55 MiB |
| 美国离轨飞行器 USDV | 约 11.1 m／22.4 m 翼展，30 个尾部喷口，双侧太阳翼 | 657,395 | 4.46 MiB |
| 星链试验星 Tintin A / B | 主箱体 1.1 × 0.7 × 0.7 m，展开双翼各 2 × 8 m | 240,116 | 2.39 MiB |
| 星链 v0.9 原型星 | 单翼约 8.1 × 2.8 m，12 段，四块对地天线与两副碟面 | 255,384 | 1.18 MiB |
| 星链 v1.0 量产星 | 单翼约 8.1 × 2.8 m，白色相控阵，可切换平展姿态 | 287,536 | 1.50 MiB |
| 星链 DarkSat | v1.0 减光试验，八组独立表层，深浅同机位对照 | 317,824 | 1.71 MiB |
| 星链 VisorSat | 单翼，双片异形遮阳板，可绕长边收起 | 286,648 | 1.71 MiB |
| 星链 v1.5 | 单太阳翼、两面碟形天线、三组可偏转激光终端 | 447,548 | 2.20 MiB |
| 星链 V2 Mini | 双翼各 12.8 × 4.1 m、三面碟形天线、翼根可转动 | 1,068,860 | 2.72 MiB |
| Starlink Direct to Cell · Mobile V1 | 2.7 × 2.3 m 直连面板，在轨、收纳与拆解 | 2,644,884 | 4.21 MiB |
| Starlink V3 | 19 m 长电池毯每翼四条，六组激光终端，四面可偏转天线 | 1,528,600 | 2.41 MiB |
| Starlink Mobile V2 | 2025 年报方案，估计翼展 29.2 m | 2,611,188 | 2.88 MiB |
| Starlink V2 Full Size | 6.4 × 2.7 m 星体，双翼各 20.2 × 6.36 m | 2,547,672 | 2.15 MiB |
| 猎鹰 X | 约 93.8 m，6 m 芯级，3 台 Merlin 2，2010 年方案 | 431,590 | 4.03 MiB |
| 猎鹰 X 重型 | 约 93.8 m，3 枚 6 m 芯级，共 9 台 Merlin 2，2010 年方案 | 972,122 | 4.56 MiB |
| 猎鹰 XX | 约 105.5 m，10 m 芯级，6 台 Merlin 2，2010 年方案 | 716,360 | 4.88 MiB |
| 猎鹰 9 号单机 | 约 55.6 m，3.6 m 芯级，1 台 Merlin 2，2010 年方案 | 307,728 | 4.53 MiB |
| 猎鹰 9 号重型三机 | 约 55.6 m，3 枚 3.6 m 芯级，3 台 Merlin 2，2010 年方案 | 555,640 | 4.87 MiB |
| 猎鹰 9 号黑裙九机 | 约 55.6 m，芯级直径 3.6 m，9 台 Merlin 1D，2010 年方案 | 476,444 | 4.27 MiB |
| 猎鹰 9 号重型黑裙 27 机 | 约 55.6 m，3 枚 3.6 m 芯级，27 台 Merlin 1D，2010 年方案 | 1,061,788 | 4.62 MiB |
| 星链模拟载荷 | 约 5.2 × 3.2 m，2025 年星舰第十次飞行，单件 | 129,976 | 0.52 MiB |
| 猎鹰 9 号全回收 | 约 48.1 m，两级火箭与龙飞船，2011 年演示方案 | 550,478 | 6.00 MiB |
| 龙飞船 · 空中逃逸试验 | 65.5 m，C205 与 B1046.4 组合体 | 717,936 | 6.62 MiB |
| 星舰十飞 · S37 | 52.1 m，长圆滑动门与八件星链模拟载荷 | 1,698,216 | 6.05 MiB |
| 超级重型 B3 | 约 68.6 m，地面试验助推器、三台猛禽、裸露机位与气瓶架 | 706,692 | 4.98 MiB |
| 星舰 SN4 | 约 28.55 m，单台偏心猛禽、分瓣穹顶、三组试验瓦 | 647,008 | 5.04 MiB |
| 星舰 SN3 | 约 28.55 m，三联气瓶、未装发动机的试验舱和六条短支腿 | 559,232 | 3.95 MiB |
| 星舰 SN1 | 约 27.73 m，2020 年 2 月转运状态，未装发动机 | 399,570 | 2.66 MiB |
| 星舰 SN2 | 约 14.94 m，含可隐藏的试验支架和顶阀 | 318,562 | 2.07 MiB |
| 星舰 SN7 | 约 13.56 m，试验结霜与裸罐对照 | 272,246 | 3.01 MiB |
| 星舰 SN7.1 | 约 19.84 m，含可隐藏支架和双阀 | 565,144 | 2.76 MiB |
| 星舰 SN7.2 | 约 12.6 m，含支架和顶端短管 | 695,688 | 2.47 MiB |
| 星舰 1 月首个试验罐 | 约 11 m，含转运架和交叉链条 | 443,684 | 1.94 MiB |
| 星舰 1 月第二个试验罐 | 约 11.5 m，含支架、斜拉带和蓝阀 | 394,372 | 3.58 MiB |
| 星舰 Mk2 | 三段分放，主筒含架约 31.7 m | 451,892 | 5.86 MiB |
| 超级重型 BN1 | 两段合拢约 65.9 m | 1,026,896 | 5.73 MiB |
| 超级重型 BN2.1 | 含两层台架约 19.5 m | 486,908 | 4.05 MiB |
| 星舰 B2.1 混合试验罐 | 含台架约 17.1 m | 940,604 | 3.57 MiB |
| 超级重型 B7.1 | 含工装约 19.8 m | 1,774,378 | 5.05 MiB |
| 星舰 EDOME | 9 m 直径，含转运支架约 14.38 m，2022 年 | 574,570 | 2.22 MiB |
| 星舰 EDOME 2 · TT14 | 含短管约 10.5 m，9 m 直径，2023 年装配状态 | 702,528 | 3.54 MiB |
| 超级重型 B6.1 | 约 12.8 m，前封头段可吊起，上段四孔与共底段侧口贯通 | 1,045,188 | 3.77 MiB |
| 星舰 S24.1 | 尾裙约 7.3 m，含工装约 14.3 m，双铰座与垂落束带 | 1,878,412 | 3.76 MiB |
| 星舰 S26.1 / TT13 | 约 14.6 m，切下的尾裙约 2.9 m，快断接口和贯穿侧孔 | 1,776,664 | 4.41 MiB |
| Starship S24.2 | 七圈载荷舱试验件，约 14.05 m | 1,286,364 | 2.88 MiB |
| Hot Stage Load Head | 三段热分离环载荷试验件，约 8.91 m | 992,624 | 2.70 MiB |
| Super Heavy B14.1 | 塔臂捕获试验件，约 20.21 m | 1,591,312 | 3.58 MiB |
| 星舰 TT16 | 2024 年 7 月，约 19.5 m 含可拆吊具，二代尾段试验罐 | 1,414,848 | 5.17 MiB |
| 超级重型 B18.1 / TT17 | 三代助推器尾段，约 20.8 m，支臂可拆 | 1,404,208 | 5.01 MiB |
| 超级重型 B18.3 | 含桁架约 21.55 m，2025 年 9 月试验罐 | 1,481,228 | 4.28 MiB |
| 星舰 S39.1 | 含加载架约 21 m，三代尾段低温试验 | 1,689,660 | 5.86 MiB |
| 星舰 S43.1 | 约 23.8 m，鼻锥侧孔、载荷出口和分配器 | 1,172,696 | 4.01 MiB |
| 星舰 NC12 | 含六柱试验笼及底座约 33.1 m | 1,024,692 | 5.14 MiB |
| 星舰 NC31 | 含两层试验笼和窄桁架约 21.9 m | 809,324 | 3.68 MiB |
| 超级重型 TT20 | 罐身估径约 2.3 m，含试验架约 15.9 m | 508,903 | 4.22 MiB |
| 星舰 S26 | 约 50 m，无翼试车舰、六台猛禽和可隐藏霜层 | 1,411,636 | 5.91 MiB |
| 超级重型 B23 · 第 16 飞 | 三片栅格翼、双承力翼根、双快断面板、一体式热分级桁架、33 台猛禽 3 | 1,916,588 | 4.27 MiB |
| 星舰 S43 · 第 16 飞 | 四片襟翼、两处捕获接头、实体载荷舱口、六台猛禽 3 | 890,170 | 6.77 MiB |
| 星基地 2 号发射回收塔 | 18 层钢架、16 组顶滑轮、可隐藏护板 | 1,189,644 | 2.40 MiB |
| 星基地 2 号塔捕获臂 | 双臂、托轨、导轮、升降滑架 | 735,824 | 1.98 MiB |
| 星基地飞船快断臂 | 回转支座、折弯桁架、滑座和八个接头 | 240,992 | 3.52 MiB |
| 星基地海岸取景地 | 海岸木桩、三股围绳、草坡与砾石路肩 | 1,999,686 | 7.26 MiB |
| 星基地 2 号发射台 | 20 组支臂、双快断和穿孔水冷板 | 1,346,960 | 2.06 MiB |
| 星基地 2 号台导流槽 | 双向分流脊、钢衬板、喷水口与可隐藏掩体 | 1,080,444 | 4.30 MiB |
| 星基地发射场罐区 | 卧罐与托座、立罐、管廊、换热器和可隐藏屏障 | 1,689,516 | 2.00 MiB |
| 星基地二号台喷淋供水区 | 喷淋区短罐、回弯管、立罐、双层阀架与遮挡墙 | 1,198,628 | 1.93 MiB |
| 星基地一号塔改造现场 | 原一号塔、双侧截臂、脚手架、开放塔冠和塔内梯 | 853,980 | 2.93 MiB |
| 星基地一号台履带吊 | 搁置主臂、后桅杆、双履带底盘、驾驶室及配重托盘 | 515,360 | 2.05 MiB |
| 星基地一号台导流槽 | 改造期坡道、分流脊、支腿与 A 形架 | 706,676 | 2.48 MiB |
| 星链 V3 · 31-3 组 | 24 颗折叠载荷、滚轮滑靴和可推出的首对 | 3,069,120 | 2.10 MiB |
| 星舰星链投放器 | 双链驱动、四根索引导柱、卷扬机和升降压梁 | 666,904 | 2.51 MiB |
| 星基地海岸与湿地 | 潮沟、浪带、双向公路、光伏阵列与两处下沉槽口 | 3,175,758 | 7.96 MiB |
| 星基地总装区 | Gigabay、两座 Mega Bay、Starfactory、五层办公楼、停车楼与联动折叠门 | 1,158,682 | 2.77 MiB |
| B23 助推器转运架 | B23 承载环、直梯、配重、双列自行式模块运输车 | 1,373,120 | 2.28 MiB |
| S43 飞船转运架 | 六处尾裙承托面、斜撑、支脚与双列长底盘 | 1,793,528 | 2.11 MiB |
| 龙飞船 C101 返回舱 | 霍桑大厅悬挂展出的首飞返回舱，含热盾、姿控喷口和残留织带 | 259,539 | 5.89 MiB |
| 霍桑任务控制室 | 霍桑控制室和外廊，含四排三联屏、投影墙、玻璃与悬挂展品 | 830,123 | 4.49 MiB |
| 第 16 飞轨道地球 | 百万分之一的轨道地球，含日夜、云层和示意航迹 | 290,275 | 5.87 MiB |
| 第 16 飞玻璃演播室 | 单人播报桌、电脑和玻璃隔间，可隐藏办公区 | 333,906 | 3.13 MiB |
| 星基地猛禽展厅 | 三代猛禽展台、双人播报桌和玻璃幕墙，可切换并排视图 | 340,472 | 6.56 MiB |

猎鹰重型在侧芯上配备了白色鼻锥和分离耳座，在中芯上保留两组连接支架，共 12 片栅格翼和 12 条可展开着陆腿。星舰包含逐片隔热瓦、焊缝、襟翼和捕获支点。发动机泵体、管路、螺栓等是公开参考基础上的视觉近似，非特定飞行器的工程 CAD。

参考记录：[Falcon 9](https://www.spacex.com/vehicles/falcon-9/)、[Falcon Heavy](https://www.spacex.com/vehicles/falcon-heavy/)、[Falcon 用户指南](https://www.spacex.com/assets/media/falcon-users-guide-2025-05-09.pdf)、[Starship](https://www.spacex.com/vehicles/starship/)。模型范围和采用构型由本项目规格固定，不随网页更新自动变化。修改 `falcon-heavy.glb` 后按 [动画指南](ANIMATIONS.md) 验证双芯的运动和接地。

### Apple

九款来源为 Apple 产品官网的公开 AR USDZ。保留展示组合，例如 iPhone 正背双机、iPad 的键盘与 Pencil、iMac 键鼠、AirPods 耳机与充电盒、Vision Pro 头带。查看器按展品归一化，下载保留转换后的米制坐标。

```sh
python3 scripts/import-apple-models.py --download
blender --background --factory-startup --python scripts/import-apple-models.py
npm run models:apple
node_modules/.bin/tsx --test src/apple/apple.test.ts
```

下载阶段使用标准 Python；转换阶段由 Blender 5.x 的 Python 运行。macOS 的 Blender 可用 `/Applications/Blender.app/Contents/MacOS/Blender`。脚本目前固定使用 `/private/tmp/3d-studio-apple-source` 和 `/private/tmp/3d-studio-apple-raw` 缓存，不是可配置的跨平台目录；移植时需同时核对导入脚本和优化脚本。

转换会修复 USD 覆盖透明度到 glTF Alpha 的映射，保留玻璃、屏幕与织物。静态几何按材质合并，Draco 压缩，彩色贴图使用高质量 WebP、数据贴图无损 WebP，上限 2K。源文件已有指纹时先核对，变化后应检查内容，不能静默接受。

Apple PNG 预览在 `public/models/apple/` 与 GLB 同名。当前没有专用 Apple 预览 npm 命令：修改模型后在详情页等待 `data-rendered="true"`，关闭自动旋转、恢复统一视角，从实际 WebGL 画布保存 PNG，再检查卡片。不能把 `models:apple` 写成同时完成了预览再生。

### DJI

完整 24 款、35 个构型、3 款官网展示模型与 21 款重建说明见 [DJI 专项指南](DJI_MODELS.md)。不以颜色和套装扩充重复卡片；产品线与收录日期以 `products.json` 为准。

```sh
npm run models:dji
# 另一个终端已经运行 npm run dev；Playwright 安装方法见开发指南
node scripts/render-dji-previews.mjs
npm run test:dji
```

导入校验原始指纹并缓存源 GLB，[21 款外观重建](../src/dji/reconstructions.json) 均由 [Blender MCP 脚本](../scripts/dji) 建模。导出采用 Draco 和内嵌 WebP。统计从实际解码的交付文件计算。预览为 `public/models/dji/thumbnails/` 中的 600 × 450 WebP。官网模型沿用其记录的展示比例，重建模型的局部结构与比例有估计成分。

### NVIDIA、Xbox 与 PS5

两个模块均有规格、加载器、详情、manifest 与测试。NVIDIA 建模源位于 `scripts/build-gpu.py` 和 `scripts/build-systems.py`。制作顺序为修改规格 / 建模源、导出、从导出的模型渲染缩略图、检查实际文件和界面。预览统一位于对应 `public/models/<family>/`，900 × 600 WebP。

| 家族 | 导出 | 预览 | 验证 |
| --- | --- | --- | --- |
| NVIDIA | `npm run models:nvidia` | `npm run models:nvidia:previews` | `npm run test:nvidia` |
| Xbox / PS5 | `npm run models:consoles` | `npm run models:consoles:previews` | `npm run test:consoles` |

NVIDIA 的导出与预览可加 `-- nvidia-rtx-5090` 等单款 ID；主机导出与预览也支持单款 ID，如 `-- sony-ps5-pro`。重建全部 11 款 NVIDIA 硬件、四款主机以及渲染 NVIDIA 和主机预览均需要本地 Blender，见 [NVIDIA 制作说明](../src/nvidia/README.md) 与[主机制作说明](../src/consoles/README.md)。来源、近似范围、变体与特征在各 [模块说明](README.md) 中详列。Xbox / PS5 模型不包含主机模拟器。

### 原创资产与赛车

探索者、玄武岩、发射平台和天线是 [Models.tsx](../src/components/Models.tsx) 中的实时网格；它们直接在模型、场景和适用玩法中复用。射击中的探索者加装战斗组件，背景为本地原创 [nebula.png](../public/game/nebula.png)，不是用背景图替代舰体或弹幕。

三款赛车由 [cars.ts](../src/racing/cars.ts) 生成：车身放样、前后翼、侧箱、悬挂、Halo、驾驶员与轮胎。没有真实车队涂装；模型查看器和竞速游戏共用 `formula-r1.glb` 至 `formula-r3.glb`。

```sh
npm run models:export
node_modules/.bin/tsx --test src/racing/race.test.ts
npm run test:race
```

## 文件预算与验收

预算是当前测试的防增长上限，不是每款模型的推荐目标或实测帧率。单件绘制数量指解码文件的网格 primitive 计数，不能等同整个场景的所有渲染 pass。

| 家族 | 当前自动检查中的主要上限 |
| --- | --- |
| SpaceX / Apple | 单 GLB 小于 12 MiB，另验尺寸、结构和资源 |
| NVIDIA | 单 GLB 小于 2 MiB；最多 40 个绘制 primitive；小于 30 万三角面 |
| Xbox / PS5 | 单 GLB 小于 2 MiB；最多 40 个绘制 primitive；小于 15 万三角面 |
| [独立产品模型](COLLECTION.md)（含掌机） | 单 GLB 小于 10 MiB，最多 96 个绘制 primitive，另验实物外廓与材质 |
| DJI / 原创赛车 | 以各自实际文件测试和浏览器检查为准，不套用其他家族的统一预算 |

新增模型需依次确认：ID 与来源不重复；分类和中文 / 英文别名正确；GLB 可真正解码且无外部缓冲；单位、原点和可动节点符合约定；文件统计与清单一致；卡片预览、详情近看、下载、加入场景和刷新正常。模型影响动画或游戏时还要验证它们。详见 [测试指南](TESTING.md)。

提交应包含源代码、必要的型号 / 来源数据、交付文件、预览和清单。本地归档、临时文件与 `dist/` 留在本机。动画交付轨迹、交互逻辑、所需的网格、贴图和静态预览。

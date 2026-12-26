# 星舰第 16 飞的镜头与模型

任务以 [SpaceX 第 16 飞记录](https://www.spacex.com/launches/starship-flight-16/) 和 [SpaceX 完整直播回放](https://x.com/i/broadcasts/2YRrVkRznZoApm) 为准。2026 年 12 月 21 日至 22 日，B23 和 S43 先后由星基地 2 号塔回收。一级返回后，二级继续入轨并释放 24 颗星链 V3。两个回收动作相隔约 22 小时。

[Andrew McCarthy 的固定机位合成](https://x.com/AJamesMcCarthy/status/2136474020480794878) 和 [用户指定的转发片段](https://x.com/elonmusk/status/2136486906045030598) 是竖屏短片的构图参考。多重曝光把不同时间的三个动作放在同一画面。取景时保留中央的发射、左边的飞船返回和右边的助推器返回。原片、直播帧和参考照片仅供本地比对，不随项目分发。

[播放 30 秒竖屏短片](https://3d-studio-hazel.vercel.app/#animations/starship-flight-16) · [导出与画幅说明](../ANIMATIONS.md)。海岸镜头复用 B23、S43、2 号塔、捕获臂、飞船快断臂与近景围栏。远处的发射台底部被地平线和烟尘遮挡，完整直播中的航拍、在轨与过场按下表另行核对。

## 逐镜核对范围

下表时间对应回放进度，包含倒计时暂停。地面设备按实际装配单元拆分，移动部件保留独立节点。待核对项不能算作已交付。

| 镜头 | 可见对象与检查要点 |
| --- | --- |
| 00:29:59 捕获示意 | 两个前襟翼下方的飞船捕获接点、托轨与塔臂 |
| 00:42:44 航拍 | 两座塔、岸线、湿地、公路、场坪、两排卧式贮罐、远处厂房 |
| 00:46:42 临射 | 叠装箭、起飞霜线、2 号塔、塔臂和滑架、飞船快断臂、发射台、助推器快断、导流槽和水幕 |
| 00:47:11 离台 | 助推器尾段和 33 台发动机、飞船迎风面、升空白雾 |
| 00:48:28 箭上视角 | 飞船侧壁、标记、襟翼根部和邻近结构 |
| 00:53:05 至 00:53:52 | 助推器返场、发动机组、翼根接触、塔顶俯视桁架与上封头 |
| 在轨段 | 飞船货舱开口、发射器和折叠的 24 颗星链 V3、释放后的单星、地球背景 |
| 13:09:56 至 13:12:46 夜间转运 | 左窗内的二号塔、B23 与运输车灯光，右窗为地球和飞船轨迹 |
| 23:15:46 至 23:16:46 第二次捕获 | 翻正后的有动力下降、单束尾焰、23:16:01 前后关机、双侧托轨和捕获后的环绕航拍 |
| 过场和远景 | 核对转运支架、地面管线、控制台和机位前景是否入镜，避免把示意片中的设备计为当日实物 |

## 坐标与交付

- Blender 用米、Z 轴向上，朝向以箭体局部坐标为准。GLB 用米、Y 轴向上。网页详情页按单件高度显示，装配场景必须保持统一比例。
- 在模型库检索 [IFT-16](https://3d-studio-hazel.vercel.app/#models?q=IFT-16) 可以查看这个任务的独立零件。每件附来源、近景相机和实际导出面数。
- 从仓库根目录运行 `node scripts/spacecraft/prepare.mjs <id> archive` 可重建可编辑的 `output/spacecraft/<id>/<id>.blend`。高精度网格来自 Blender MCP，使用外观影像估算，均无内部工程数据。
- 每件用同一份 GLB 检查灰模和金属反射，验证两种姿态、手机与桌面取景、重复件实例化和下载文件。成品只提交模型、缩略图、脚本和说明。

## 已建模

### 一级助推器 B23

[单件查看](https://3d-studio-hazel.vercel.app/#models/super-heavy-b23) · [实拍视角](https://starlust.org/best-photos-from-spacex-starship-flight-16-including-historic-v3-super-heavy-booster-catch/) · [第三代改动](https://www.spacex.com/updates/starship-testing-may-2026) · [任务构型](https://starshipdesk.com/flights/F16/)

采用 72.3 m 高、9 m 筒径。助推器原点在发动机出口底面，级间桁架上缘在 72.3 m。三片栅格翼绕各自轴旋转，两个承力翼根位于 X 轴两侧，高 65.25 m。返场切换隐藏两块主霜层、保留尾部余霜、收回六个级间导向件。外圈 20 台发动机固定，内侧 13 台保留独立摆动节点。

对齐 800 × 533 px 的塔臂正视与下降仰视两张照片。投影纵向范围分别约为 142–330 px 和 8–285 px。按金属高光检查连续的纵向管罩和四片边条翼，按灰模检查桁架开口、翼根与喷管轮廓。相机位置、细小焊点、格栅深度、导向及承力机构背面、结霜边界均为近似。

两块快断面板位于尾部束带上方、两条短整流罩之间，朝向背塔侧。参照 [SpaceX 的双快断改造记录](https://www.spacex.com/updates/starship-testing-may-2026) 和 [同代尾部照片判读](https://github.com/spacecraft-models/starship/blob/main/dimensions.md)，结合[发射台描述](https://starpath.global/news/spacexs-new-starship-pad-readies-for-first-launch/)和[同代试车照片](https://theweeklyspaceman.wordpress.com/2026/10/01/whats-new-on-starship-v3/)，沿负 Y 方向向两边各偏约 0.316 弧度。以发动机出口为零，主接口中心高 5.034 m，外圈接触面沿法线距轴线 4.749 m。它们是场景的对齐基准，角度、孔位和尺寸按外形推估。回归测试从台侧分别向两块面板的外圈上、下缘投射光线，确保能直接触及。

### 飞船 S43

[单件查看](https://3d-studio-hazel.vercel.app/#models/starship-s43) · [叠装照片](https://www.space.com/space-exploration/launches-spacecraft/spacex-stacks-starship-megarocket-ahead-of-flight-16-double-catch-mission-photos) · [离台与返场照片](https://www.space.com/space-exploration/launches-spacecraft/spacex-starship-flight-16-ship-landing-holy-grail-of-rocketry-success)

采用 52.1 m 高、9 m 筒径。船底位于局部零点，叠装在 B23 的 72.3 m 高度。迎风面朝 −Y，载荷舱口朝 +Y，中心在 34.16 m。左右捕获接头下沿约 38.7 m。与 S43.1 单独试验件分别建模与检索。

在 1200 × 675 px 的三张照片中复核叠装、离台和落塔投影，分别约为纵向 55–283、135–282、80–469 px。返场后鼻锥有一片较浅的斑驳区域。照片不能确定成因和逐瓦分布，使用独立材质估计色差。17,257 是这份模型的筒身和鼻锥瓦片计数，襟翼另计。

GLB 默认保留起飞霜层。载荷机位使用 `stowedOffset` 表示舱门收入壁后，返场使用四处 `inspectionTurn` 和材质上的 `returnTone`，两种状态互斥。通过射线检查舱口中央和两侧确实畅通。舱内导轨、48 个滚轮、捕获接点背面、襟翼偏角及发动机上方的连接结构均为视觉推定。

### 星基地 2 号发射回收塔

[单件查看](https://3d-studio-hazel.vercel.app/#models/starbase-tower-2) · [塔高参考](https://orbinauts.com/launch-sites/starbase/) · [叠装照片](https://www.space.com/space-exploration/launches-spacecraft/spacex-stacks-starship-megarocket-ahead-of-flight-16-double-catch-mission-photos) · [场地改动](https://www.spacex.com/updates/starship-testing-may-2026)

塔高取约 145 m。以箭体为中心时，塔基中心位于 (0, 34.5, 0) m。[第 16 飞装配坐标](../../src/spacecraft/flight16-layout.json)保存各模型原点与托轨高度，固定塔的 `vehicleAxisY` 对应此处的负向间距。前导轨在塔心两侧约 5.55 m，面向 −Y。16 组顶滑轮的竖索悬挂在上端。装配时对 `t2-hoist-fall` 改变本地竖向比例，并移动独立的 `t2-hoist-end`，保持吊点与移动架上端相接。移动架、捕获臂与飞船快拆臂独立装配。

分别对照叠装远景、仰视框架和回收侧影。叠装投影在 1200 × 675 px 画面约为纵向 51–417 px。切换护板可以检查交错楼梯、升降井、检修层与立管。塔身宽度、层距、索系走向、卷扬机构、背面管线和基础尺寸据照片近似，遮挡处只复原可见外观。

### 星基地 2 号塔捕获臂

[单件查看](https://3d-studio-hazel.vercel.app/#models/starbase-chopsticks) · [安装时的短臂](https://spaceexplored.com/2025/01/24/spacex-begins-catch-arm-installation-on-second-starship-launch-pad/) · [现场照片](https://starlust.org/best-photos-from-spacex-starship-flight-16-including-historic-v3-super-heavy-booster-catch/) · [塔顶和返场机位](https://x.com/i/broadcasts/2YRrVkRznZoApm)

以托轨面为高程基准。轨面高度为 H 时，模型原点放在 (0, 12.05, H − 18.6) m，两轨中心位于 X = ±5.254 m。两侧枢轴在 `cs-starboard` 与 `cs-port`，滑架升降时塔上的悬挂端随动，竖索自由长度为 137.879 − (H + 1.282) m。B23 翼根托靴与 S43 接头底面的局部高度分别为 64.639 m 和 38.677 m。叠装时取 H = 125.577 m。

复核时按 9 m 筒径和 124.4 m 叠装高度分别估量两张照片。塔心至箭心的投影距离均约 33 m。结合侧视角后统一采用 34.5 m 作为场景估计。单臂枢轴至端部约 27 m，托轨原点位于接触区。塔侧保留更长的托面，沿臂身重新布置横梁、格栅和每侧 17 组弹性支座。

对齐叠装侧面、一级返场、二级捕获三张照片，结合回放 00:53:52 分开表现暗色接触面、金属格栅和黄褐色窄带。检查两种姿态的投影，用射线检查接触宽度和张开后净空。臂长、滑架高度、约 32° 的单侧张角、导轮、走道、照明和缓冲座均按可见外观估计。底部细斜撑及托轨后方遮挡较多。

### 星基地飞船快断臂

[单件查看](https://3d-studio-hazel.vercel.app/#models/starbase-ship-qd) · [官方改造说明](https://www.spacex.com/updates/starship-testing-may-2026) · [场地资料](https://starpath.global/news/spacexs-new-starship-pad-readies-for-first-launch/) · [叠装侧面](https://www.space.com/space-exploration/launches-spacecraft/spacex-stacks-starship-megarocket-ahead-of-flight-16-double-catch-mission-photos)

以火箭为中心，快断臂原点在 (−5.356, 18.615, 80.146) m，`sqd-disconnect` 轴位于 S43 局部 1.329 m 的接口高度。先令端头沿本地 +Y 后撤 1.536 m，再将 `sqd-swing` 绕铰座旋转约 −74°。这两个参数仅用于画面。按模型接触面校验八个连接头，并在本地抽检回摆全程 90 个位置与船身的间隙。

照片对照包含叠装、助推器回收和飞船回收。以前两组作为近似臂长和回摆的主要依据。飞船回收画面只见局部，收拢投影与实拍仍有偏差。弯折形状、遮板后的器件、接头形式、管径、线束数量及运动量均为外观推定。

### 海岸固定机位的前景

[星基地海岸取景地](https://3d-studio-hazel.vercel.app/#models/starbase-viewpoint)依据 [Andrew McCarthy 的竖屏摄影](https://x.com/AJamesMcCarthy/status/2136474020480794878)下缘轮廓制作。它在拍摄端的局部坐标中使用，不与发射塔共用原点。逐件还原七根木桩、六跨三股绳、缠绕段、挂环、路肩、双辙、碎石及草丛。最右一根木桩在画外，为右侧围绳提供支点。黄昏或正午的光色可以在渲染端单独调整。

- 局部坐标用米。相机位于 (0, −16, 0.59)，朝 +Y，横滚 −2.119°。1080 × 1920 的下部 160 像素以 930 像素焦距近似。六个可辨桩顶的水平投影与测点误差小于 6 像素。
- 相机方向、土质、木纹、绳索编法和地形深度均按透视推断。画面外的细节用于补全模型，24 × 14 米的裁切范围不对应实地测绘或观众通行区域。
- 草丛用链接网格，石块落点取对应路面三角形的插值高度。路肩颜色保存在顶点，无摄影纹理。原视频和参考帧只用于本地比较。

### 2 号发射台钢结构

[单件查看](https://3d-studio-hazel.vercel.app/#models/starbase-mount-2) · [SpaceX 改造记录](https://www.spacex.com/updates/starship-testing-may-2026) · [第 16 飞叠装侧照](https://www.space.com/space-exploration/launches-spacecraft/spacex-stacks-starship-megarocket-ahead-of-flight-16-double-catch-mission-photos) · [V3 试车正面照](https://theweeklyspaceman.wordpress.com/2026/10/01/whats-new-on-starship-v3/) · [台体和支臂说明](https://starpath.global/news/starbase-pad-2-design-advancements-from-pad-1/)

三层钢制方台、贯通喷管通道、20 组支臂和双快断作为一个装配件交付。钢结构与下方混凝土分开，四个支座下表面是局部零面。顶板由 288 个链接单元拼成，模型中有 10,368 个带倒角及内壁的可见孔。孔距、孔数、楼梯、护罩遮蔽处和底面按外形近似。

- 发射台放在 (0, 0, 8.70) m，水冷板上表面高约 17.12 m。背塔侧两罩的轴线与 B23 两块快断面板对齐。主接口中心在世界高度 19.634 m，托块顶部高 17.438 m。
- 先收回端头再合上挡板，支臂沿各自滑槽退出。保留端头、挡板、支臂和小盖板的独立节点。对接时预留约 1 mm 的建模间隙，避免重叠面闪烁。行程、开合方式和间隙只服务于动画。
- 用两件实际 GLB 对 20 个托块和两个接口外圈做射线检查。另用三角网格逐件抽检 81 个退出位置和 131 个一级抬升位置。侧照对齐台面、外缘和护罩顶部。仰视图参考较早的同代设备，护罩宽度、透视和裁切仍有差异。

### 2 号台基座、掩体和导流槽

[单件查看](https://3d-studio-hazel.vercel.app/#models/starbase-pad-2) · [SpaceX 双向导流改造说明](https://www.spacex.com/updates/starship-testing-may-2026) · [第 16 飞侧照](https://www.space.com/space-exploration/launches-spacecraft/spacex-stacks-starship-megarocket-ahead-of-flight-16-double-catch-mission-photos) · [V3 试车前及点火参照](https://theweeklyspaceman.wordpress.com/2026/10/01/whats-new-on-starship-v3/)

导流槽沿 X 轴向两边展开。模型局部 4 m 是地坪，装配时放在 (0, 0, −4) m。台底四个支座与基座逐个配对。剖开近侧墙可以看到拱起的分流脊、过渡弧面、两侧喷口、钢衬板和排水沟。网页将「喷水口」「分流脊」「钢衬板」和「双向出口」切到剖面，其余需要墙体的视角会恢复外墙。

正视图按防护门间距、挡雨罩和墙角对齐，侧视图检查斜墙、通道和钢台座面。两扇门与下排通风罩的间距按试车画面二次修订。浇筑面和水渍用顶点色，未烘入摄影图。剖面外形、埋深、分流脊曲率、钢带和喷水口数量均为估算。被掩体遮挡的内部设备没有实测依据。实景中地坪遮住地下部分，单件视图保留整个基座。

### [发射场中央罐区](https://3d-studio-hazel.vercel.app/#models/starbase-tank-farm)

回放 00:42:49、00:43:04 的航拍里，长罐沿主路成排布置。用 [2026 年 1 月 NOAA 航拍图](https://orbinauts.com/launch-sites/starbase/) 对照长罐端部、空隙、立罐组与屏障的位置，再用发射当天的侧视图检查远景遮挡。[场地改建记录](https://starpath.global/news/starbases-launch-site-lays-groundwork-to-double-in-size/) 说明了这一带的变化。近 2 号台的小型阵列独立建模。

在场景坐标 (310, 131.6, 0) 放置这一块场坪。卧罐分 12、8、2 三组，另设 8 个立罐，沿后侧设多层管廊。模型把风扇、弧形托座、拼板缝和带螺栓的检修盖做成实体。屏障可单独隐藏，供查看临路一侧。近一年间场内改动和直播水汽遮挡使精确清点无法完成，罐数、端部附件、管路以及局部设备用途为画面估计。

### [二号台喷淋供水区](https://3d-studio-hazel.vercel.app/#models/starbase-deluge-yard)

对照回放 00:42:52、00:43:04、[二号台喷淋系统照片说明](https://starpath.global/news/starbase-pad-2-design-advancements-from-pad-1/) 和 [NOAA 年初航拍](https://orbinauts.com/launch-sites/starbase/)。发射塔背后两排白色卧罐较短。用远处拍摄的[第 16 飞叠装照](https://www.space.com/space-exploration/launches-spacecraft/spacex-stacks-starship-megarocket-ahead-of-flight-16-double-catch-mission-photos) 检查两对立罐、管桥与塔脚的高度关系。

场坪放在 (53, 108, 0)。模型分为五件和六件两组卧罐、两对高低不同的立罐、五具小立罐和三列钢架。朝向发射台的屏障可暂时移开查看罐端，重复阀件使用链接网格。屏障切换仅用于检视。照片不足以确定所有设备的数量、介质和连接方式，支架、阀组、阶梯、管桥及设备间采用近似外观。

### [一号塔改造现场](https://3d-studio-hazel.vercel.app/#models/starbase-pad-1)

发射和捕获都在二号塔完成。回放 00:43:04 的另一座塔在[叠装广角与长焦图](https://www.space.com/space-exploration/launches-spacecraft/spacex-stacks-starship-megarocket-ahead-of-flight-16-double-catch-mission-photos) 中有清晰轮廓。参照[拆除旧快断臂的记录](https://starpath.global/news/starbase-pad-1-retrofits-progress-as-block-3-flights-start/) 与[12 月初的提升机构状态](https://bigrocketnews.com/en/news/2026-12-04-infrastructure/)，保留截短的两段臂架和工作脚手架，不绘制旧快断臂或推定穿绳路线。

模型中心放在 (374.51, 21.826, 0)，斜向塔基的转角已烘入模型。参考资料中的[约 146 m 塔高](https://orbinauts.com/launch-sites/starbase/) 包含原避雷针。此处以改造期可见轮廓为准，最高点约 135.9 m。对照两幅 1200 × 675 的照片，塔身投影宽约 20 px 和 39 px，截短臂架最左端约在 586 px 和 639 px。敞顶转轮、脚手架、楼梯与塔基开口按可见程度估算。检视时隐藏前侧斜撑、脚手架和部分基座盖板。

### [一号台履带吊](https://3d-studio-hazel.vercel.app/#models/starbase-crawler-crane)

[广角和长焦叠装照](https://www.space.com/space-exploration/launches-spacecraft/spacex-stacks-starship-megarocket-ahead-of-flight-16-double-catch-mission-photos) 里一号塔旁的黄色桁架向右上方倾斜，拉索跨过塔基视线，背后有竖直吊带。场景按主臂放低、后桅杆竖起的姿态重建。底盘中心位于 (365.33, −12.361, 0)，朝向已计入模型。长焦照以 1200 × 675 px 校对，后桅杆顶端在 (823, 561) px 附近。

底盘、配重和驾驶室参考[利勃海尔 LR 11000 照片](https://www.liebherr.com/en-ca/mobile-and-crawler-cranes/crawler-cranes/lr-crawler-cranes/lr_11000-4678921) 与[厂家公开尺寸图第 10 页](https://assets-cdn.liebherr.com/versions/ff8f1c43-c372-424f-844b-02fe07f84992/original/#page=10)。采用约 12.44 m 的履带长度和 11.20 m 的底盘总宽。外露轮组沿切线布置履带板。可以移开两条履带查看支重轮和驱动轮。没有辨认出铭牌，车辆型号未确认。主臂按约 96 m、后桅杆按约 42 m 绘制，低位主臂被塔基遮挡，钢索、支架数量、涂装和配重布置为估计。

### [一号台导流槽](https://3d-studio-hazel.vercel.app/#models/starbase-trench-1)

[10 月下旬的斜视](https://x.com/RGVaerialphotos/status/2113718018236645565) 和 [11 月初的俯拍](https://x.com/RGVaerialphotos/status/2117210125211472088) 用来校对槽口、斜壁和两端坡道的比例。发射日航拍 00:42:41 到 00:43:19 只能看到远处施工区域。施工历史显示[四条支腿已安装](https://starshipdesk.com/s/pad1/)，[中央段就位、两块斜面已送达](https://starshipdesk.com/hardware/pad1-flame-deflector/)，[塔侧水管正在安装](https://bigrocketnews.com/en/news/2026-12-03-infrastructure-2/)。不包含仍在场外组装的上部发射台。

按早期照片的两种视角复核轮廓，槽口约 66.6 × 18.6 m，场景基点取 (352.149, 29.786, −4)。四周地面比基点高 4 m。斜面按就位状态示意，最终安装进度、衬板、孔位、阀件、预埋结构与围网是估计。移开斜面和近侧钢壁可以看到中央支架，检视状态不代表实拍施工顺序。

### 星链 V3 组

- [31-3 组](https://3d-studio-hazel.vercel.app/#models/starlink-group-31-3) 保留 12 个双星层和 24 个独立的星体原点。每颗有三组天线面板、四面收拢的回传碟、六组光学终端、七个端盖和两包各四条的太阳翼。升空用收拢组，入轨展开后的单星用[星链 V3](https://3d-studio-hazel.vercel.app/#models/starlink-v3)。
- [任务页](https://www.spacex.com/launches/starship-flight-16/)确认 24 颗。回放约 01:41:37、01:57:33、01:59:42、02:02:07 的计数依次为 6、20、22、24。[任务目录](https://orbitalradar.com/launch/starship-starlink-31-3-starship-flight-16)用于组号，[Starlink 技术演示](https://starlink.com/updates/starlink-version-3-satellites)用于展开后的外形。参考[早期投放器照片](https://ringwatchers.com/article/s33-pez)推定双列。直播无法证实折叠后的构造、次序、间距和运动行程。
- 载荷原点在 S43 原点上方 33.81 m。滑靴对准左右各 2.512 m 的滚轮线，层距 0.434 m。查看首对时其余 11 层抬高 35 mm，底层沿 Blender +Y 移动 8.08 m。用导出的开舱 S43 和首层对 162 个等距位置检查网格相交，含两端均未检出穿插。初末位置也能闭舱。该校验只适用于这里的外观模型。

### 星链投放器

- [PEZ 投放器](https://3d-studio-hazel.vercel.app/#models/starship-pez-dispenser)包括两副开孔端架、两根横管、两条各 184 节的链路、四套升降爪、四根斜顶开槽导柱、16 个侧接点、两台绞盘、缆绳和两根压梁。[早期照片与分析](https://ringwatchers.com/article/s33-pez)用于识别组成件与同机位对照，照片中央的白色交叉架和梯子属于地面工装。第 16 飞的内构没有完整公开，斜顶高度、链节、索路、驱动形式和行程按模型装配估算。
- 原点在 S43 原点上方 31.95 m。两列滑靴的接触面再高 1.86 m，正对飞船模型内的滚轮。舱门和滚轮只保留在[飞船](https://3d-studio-hazel.vercel.app/#models/starship-s43)上。满载时压梁位于导柱中段偏上。底层移出后，两根梁和四个升降爪可同步下移一层，行程 434 mm。
- 对三份交付 GLB 检查开闭舱、首对出舱的 97 个位置、余下 22 颗下降后的相对位置。移动路径据此修正了丝杠、支架、压轮与回缆的干涉。另将压梁、夹爪和第 2、3、12 层的行程分成 49 个位置，抽查与固定件的间隙。检查对象限于可见网格，安装配合面和传动副留作示意。

### [星基地海岸与湿地](https://3d-studio-hazel.vercel.app/#models/starbase-coast)

用 [FAA 场址图 2-7](https://www.faa.gov/sites/faa.gov/files/space/stakeholder_engagement/spacex_starship/Appendix_D_Biological_Resources.pdf#page=25) 确定 4 号公路走向，用 [NOAA 俯拍图](https://orbinauts.com/launch-sites/starbase/) 对照两处场坪和公路最后一段，再看回放 00:43:04 及[11 月的斜视航拍](https://starshipdesk.com/s/pad1/)中的潮沟、海岸与厂区。高程、植被、侵蚀和水位由脚本估计，地表及水面贴图均为程序生成。地面标线、出入口和灯杆按场景比例布置。

全幅 5,440 × 2,688 m，板底中心放在 (−862.516, −716.985, −12)，旋转已烘入。场坪留 4 cm 给建筑基础。对准两个导流槽中心，沿各自长轴前后 31 m 检查槽口，射线均可穿过地表到达底板。已对照两座塔、贮罐区、履带吊和两台基础检查围栏与灯杆，地基和道路边缘压入场坪。公路、围栏、太阳能板和近岸浪线均为独立网格。网页加载完整几何，重复件合并绘制。

### [星基地总装区](https://3d-studio-hazel.vercel.app/#models/starbase-build-site)

回放 00:43:04 能看到远处三座高楼。对照 RGV 的[全区](https://x.com/RGVaerialphotos/status/2111326727133917568)、[门厅上方](https://x.com/RGVaerialphotos/status/2117513709434372107)、[侧上方](https://x.com/RGVaerialphotos/status/2114933356509151392)和[工厂连接处](https://x.com/RGVaerialphotos/status/2118599270748110906)的照片，保留两座方向不同的 Mega Bay、Gigabay、分段工厂、车库和厂区转运通道。按[旧建筑拆除记录](https://spaceexplored.com/2025/04/16/starbase-gigabay-preparations-underway/)与[得州总装楼进度](https://starshipdesk.com/s/gigabay-tx/)，省去早期图里的 High Bay 和施工塔吊。

用[公开规划高度](https://exchange.construction/projects/industrial/gigabay-spacex-starship-integration-facility-starbase/)约 116 m 作为比例基准，三视角投影估得 Gigabay 外缘约 112 × 134 m。整个区块放在 (−2427.534, −1804.912, 0)，内部厂道坐标绕 Z 轴转 1.126 弧度，与海岸模型的建造区相接。保留四扇可折叠门、桥式吊车、走道、机组、外墙桁架和地面工装。

Starfactory 的临街端部依据 [Lerch Bates 项目说明及正面照片](https://www.lerchbates.com/projects/spacex-starbase-office/)和 [S43 夜间转运照片](https://ringwatchers.com/article/s43-b23-history)重建。五层楼板、透光幕墙、发光标志、入口雨棚和棕榈树可从「工厂正门」检查。约 84.6 × 24.1 m 的立面、工位摆放及灯列均为照片估算。

开门时同时揭开 Gigabay 屋面。两扇大门各 40 片，另两座总装楼的门各 34 片。对各门 3 个横向位置、4 个高度检查开闭和铰链连续性。厂房门的折叠方式为检视设计。内部平台、屋面设备、工装数量、车库、外墙施工状态和相对坐标为近似，不用于工程复核。

### [B23 助推器转运架](https://3d-studio-hazel.vercel.app/#models/starbase-booster-transport)

官方回放 13:09:56、13:12:46 左窗的夜间航拍可见 B23 直立离塔。按[转运时间线](https://starshipdesk.com/v/B23/)、[12 月 9 日公路侧照](https://ringwatchers.com/article/s43-b23-history)和 [12 月 22 日 Jordan Guidry 为 WAI Media 拍摄的返厂正面](https://x.com/FelixSchlang/status/2135340632717586893)核对环形护栏、开孔立柱、压载块、悬空的发动机和底盘。两张照片摄于同一枚箭的不同搬运阶段。

转运姿态独立于发射台。以转运架为原点，B23 底面在 (0, 0, 3.316)，绕 Z 轴转 −54°。装配信息在 `btr-stand` 节点，检查脚本的 `loaded` 选项可加载已发布的箭体。20 个托点按现有模型的承力位置设置，半径 4.2 m，托面高 6.154 m。通过两份 GLB 的实际表面射线检查，每处留出约 1 mm 以避免重面。整车含灯杆约 20.45 × 14.56 × 7.46 m。

底盘采用 [TII 的 2.43 m 模块宽度](https://www.tii-group.com/tii-scheuerle/our-solutions/spmt/scheuerle-spmt)和[六轴模块图](https://nxgen.group/wp-content/uploads/2022/08/NXGEN-SPMT-Spec-Sheet.pdf#page=9)作比例参考。每列假设两节六轴车，合计 48 组双胎轮架，检视时各组轮轴延长线共用地面上的一个转向中心。夜间强光挡住了车轮与部分动力舱。品牌、轴数、支腿、压载布置、锁座内部、箭体朝向与 17.85 m 转弯半径均为复刻镜头采用的估计。

### [S43 飞船转运架](https://3d-studio-hazel.vercel.app/#models/starbase-ship-transport)

[12 月 19 日飞船进场航拍](https://ringwatchers.com/article/s43-b23-history)、[12 月 23 日 4 号公路正侧面](https://x.com/Blobifie/status/2135607296436903980)与 [S43 的位置记录](https://starshipdesk.com/v/S43/)显示这辆转运车用于发射前送舰和捕获后的返厂。返厂发生在官方回放结束以后，属于前后衔接镜头。

对航拍可辨认的轮心、后襟翼和箭体轮廓进行透视拟合，近侧按 16 轴重建。沿用 1.4 m 轴距，远侧按对称排列，共 64 组双胎。车辆约 26.05 × 13.72 × 3.93 m。支脚、设备箱、动力舱、车轴配置、轮罩与部分遮挡的连接构件均按照片推断。

以转运架为原点，S43 位于 (0, 0, 3.926)，绕 Z 轴旋转 180°。运输状态相对开翼姿态将两片后襟翼分别向背风面转约 62.5°，前襟翼约 58.8°。角度由照片估算，保存在 `str-stand` 节点的 `aftFold` 与 `forwardFold` 属性中，单位为弧度。用 `loaded` 机位装入原 S43 即可检查。6 处承托面实测间隙约 1 mm。检视联动转向时，轮轴延长线指向同一转动中心。

### [龙飞船 C101 返回舱](https://3d-studio-hazel.vercel.app/#models/dragon-c101)

回放播放器 23:16:36 从控制室内看向玻璃墙外，右上方露出倾斜的深色舱底。按 [NASA 的展品照片](https://tfaws.nasa.gov/wp-content/uploads/A-Pathway-to-Innovation.pdf#page=7)、[总部大厅全景](https://commons.wikimedia.org/wiki/File:CRS-1_SpaceX_Employees_at_HQ.jpg) 和 [C101 照片目录](https://commons.wikimedia.org/wiki/Category:Dragon_C101_at_SpaceX_%28Hawthorne%2C_California%29) 识别。它是 COTS 第一次演示飞行返回后悬挂的展品。第 16 飞的在轨载荷仍为 24 颗星链。

按一代龙飞船约 3.66 m 的直径拟合裸舱，底部最低点为局部原点，大舷窗朝 −Y。实测模型高 3.157 m，9 个可编辑网格。依据[仰视照](https://commons.wikimedia.org/wiki/File:SpaceX_Dragon_overhead.jpg)的窗口、环缝、热盾边缘和[走廊斜侧照](https://commons.wikimedia.org/wiki/File:Falcon_9_landing_leg_in_SpaceX_headquarters%2C_Hawthorne_California_%2811360768016%29.jpg)的织带、槽盖与吊点分别校准透视，在相同机位叠轮廓、对照灰模和材质，再用[相对方向的照片](https://commons.wikimedia.org/wiki/File:Dragon_%26_Mvac_Hawthorne.jpg)核对喷口高差和边缘烧蚀。机位约为方位 18.3°、仰角 −11.6° 及方位 77.6°、仰角 −14.0°，以镜头相对模型的方位表示。

独立层级保留 4 组 18 个姿控喷口、舷窗、橙色织带、3 个吊耳和分块防热盾。外壳 3072 × 1024、防热盾 1536 × 1536，两张程序化贴图随 GLB 和 Blender 工程内嵌。顶部接口、暗面孔位、舱内遮板、分块及烧蚀纹理是外观估计。公开照片只用于对照。

### [霍桑任务控制室](https://3d-studio-hazel.vercel.app/#models/hawthorne-mission-control)

第 16 飞回放 23:16:36 切到玻璃幕墙内侧，可以看到三联屏的银色背板和吊舱下缘。用 [外廊全景](https://commons.wikimedia.org/wiki/File:CRS-1_SpaceX_Employees_at_HQ.jpg) 的窗框、前排工位和悬挂返回舱估计外部机位，用 [控制室内景](https://commons.wikimedia.org/wiki/File:SpaceX_Mission_Control_in_Hawthorne%2C_CA.jpg) 的投影墙四角和侧墙校准内部反向机位，再用[另一侧的照片](https://commons.wikimedia.org/wiki/File:People_outside_of_the_SpaceX_Mission_Control.jpg)交叉核对。旧照与本次回放设备有差异，照片用于估算空间关系。

模型范围约 19.34 × 26.94 × 9.65 m，+Y 朝投影墙，地面标高 0.15 m。前景保留悬挂舱、吊索、夹层边缘和柜台，室内用 4 排 24 张弧线排布的桌椅、72 台显示器、键盘、电话与投影墙表示。展品由同一个 C101 脚本按较低采样重建。将完整 C101 原点放在 Blender 坐标 (2.3033, −12.1695, 5.2859) m，依次绕固定 Z、X、Y 轴转 −0.055、0.696、−0.013 弧度即可替换。点「查看室内」移去外廊展品、屋架和玻璃等遮挡。点「幕墙」从室内看向大厅。

90 件网格对象共用 26 份网格数据。3 张贴图内嵌。屏幕为标有 SIMULATION 的自绘示意，工位数量、管线、前厅尺度和被观众挡住的部分为估算。只重建场地和设备。

### [第 16 飞轨道地球](https://3d-studio-hazel.vercel.app/#models/flight16-earth)

默认外观用于轨道背景。按 [NGA WGS 84](https://earth-info.nga.mil/?action=wgs84&dir=wgs84) 椭球等比缩小一百万倍，赤道半径 6.378137 m，扁率为 1/298.257223563。原点在最外层大气南端，地心高度 6.456752 m。北极朝 +Z，零度经线朝 −Y，向东为正。地表按经纬度展开，近似浮雕法向高度最多 8.75 mm。云层和三层大气分别位于参考面上方 11、34、62 和 100 mm。晨昏线按东经 122°、南纬约 23.44° 的固定光照烘焙，夜间城市使用独立自发光贴图。云层、光照和地形均为示意，无法用于还原当天的实况。

回放 13:11:21 右窗中的澳大利亚、巴布亚新几内亚和飞船图标用于确定「航迹」视角。图形层置于实体球内侧，网页切换时隐藏外壳。标记放大，中心约东经 166°、南纬 13°，向东南的 51 段白线只拟合这一帧中的可见弧线，不能据此推算轨道。制作合成镜头时应将地球放在独立背景层，切勿把缩比地球和米制飞船按同一比例装配。

纹理改编自 NASA Earth Observatory，按 [NASA 图像使用指南](https://www.nasa.gov/nasa-brand-center/images-and-media/) 署名。NASA 未参与本项目。将下列原始 JPG 置于 `output/spacecraft/flight16/refs/` 或 `EARTH_PLATES` 指定的目录。`scripts/spacecraft/earth.mjs` 校验 SHA-256，离线生成日照、夜灯、云层、地形采样和航迹底图。发布的 GLB 自带所需纹理。

- [`world.topo.bathy.200412.3x5400x2700.jpg`](https://assets.science.nasa.gov/content/dam/science/esd/eo/images/bmng/bmng-topography-bathymetry/december/world.topo.bathy.200412.3x5400x2700.jpg) 来自 [Blue Marble Next Generation，2004 年 12 月](https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/base-topography-bathymetry/)，NASA Earth Observatory，Reto Stöckli、Robert Simmon。
- [`BlackMarble_2016_01deg.jpg`](https://assets.science.nasa.gov/content/dam/science/esd/eo/images/imagerecords/144000/144898/BlackMarble_2016_01deg.jpg) 来自 [Black Marble，2016 年](https://science.nasa.gov/earth/earth-observatory/earth-at-night/maps/)，NASA Earth Observatory。
- [`gebco_08_rev_elev_5400x2700.jpg`](https://assets.science.nasa.gov/content/dam/science/esd/eo/images/bmng/topography/gebco_08_rev_elev_5400x2700.jpg) 来自 [GEBCO 地形与水深图](https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/topography-bathymetry-maps/)，NASA Earth Observatory。
- [`cloud_combined_2048.jpg`](https://assets.science.nasa.gov/content/dam/science/esd/eo/content-feature/bluemarble/images/cloud_combined_2048.jpg) 来自 [The Blue Marble](https://science.nasa.gov/earth/earth-observatory/the-blue-marble-true-color-global-imagery-at-1km-resolution/)，NASA Earth Observatory，Reto Stöckli、Robert Simmon。

### [第 16 飞玻璃演播室](https://3d-studio-hazel.vercel.app/#models/flight16-webcast-studio)

回放 00:23:14、00:23:30、00:24:01 左窗。画面里能辨认出面向镜头的笔记本后盖标志、深色弧形台面、通高玻璃、左排显示器和右侧玻璃转角。单独重建这个布景，地点没有根据镜头强行指定。这里不包含 00:26:50 的双人展厅。

模型约 11.77 × 16.09 × 3.23 m，地面高 0.12 m，摄影机朝 +Y。「单看演播台」保留台面、灯架和摄影机。匹配原分屏时用 509 × 286 构图，方位 0°、仰角 3.34°、中心 (0.001, −0.084, 1.688) m、距离 3.78 m，焦平面宽 1.204 m。以 354 mm 电脑宽度为标尺，参考图左边起约 172、425 像素是玻璃拼缝，约 214 至 365 像素是电脑后盖上沿。将交付 GLB 重新导入，灰模与带材质的画面分别核对。网页用更宽的机位显示整个台面。

台面下方、机身结构、灯光器材、工作区的进深与工位数为推定。6 个工位和 14 张转椅复用控制室的家具，78 个带键帽图例的按键和显示图自绘，屏幕内容为模拟数据。仅重建布景与器材。

### [星基地猛禽展厅](https://3d-studio-hazel.vercel.app/#models/starbase-raptor-gallery)

回放 00:25:26 和 00:26:50 的双人连线在斜向陈列的三台发动机前。结合[星基地参观记录](https://navigatethestrait.substack.com/p/my-amazing-and-exhausting-week-touring)、[SpaceX 三代合影和第三代侧照](https://x.com/SpaceX/status/1819772716339339664)及[早期两代照片](https://x.com/SpaceX/status/1819795288116330594)，重建喷管、泵壳、管路、台座、桌面和幕墙。播报桌以两台笔记本电脑定标。双人机位中心约 (0.014, −0.085, 1.714) m，距离 2.715 m，仰角 3.453°，画宽 1.691 m。展台中心约 (−0.404, 3.095, 1.027) m，绕 Z 转 −0.7424 rad，间距 2.55 m。喷管在画面中从左到右逐渐变大。

切换「三代并排」后隐藏场景，三台发动机落在同一平面，中心 X 分别为 −1.66、0、1.66 m。仅此视图复现合影中可见的 569 和 1。按合影同机位检查三代总轮廓以及各自泵壳、主弯管和喷口的材质与灰模。三台发动机为展品外观，不能推断飞行器上的发动机批次或内部结构。口径约 1.19 m，展厅纵深、玻璃反光、遮挡管路、后场斜撑和桌面摆设均为推定。屏幕和表面纹理为自制，未打包原图或直播画面。

# SpaceX 外观重建记录

[资产清单](../ASSETS.md) · [网页交付统计](../../src/spacecraft/manifest.json) · [模型详情和来源](../../src/spacecraft/specs.ts)

公开照片和尺寸用于校准外形。没有将厂商的整张产品图贴到模型上。内侧构件、背面连接、线缆和发动机管路依可见形态近似。可动结构用于展示，不能用于工程量测或飞行计算。

## 制作与复核

1. 使用 Node 24 执行 `node scripts/spacecraft/prepare.mjs falcon-9`。请将示例中的型号替换成要制作的模型 ID。
2. 在 Blender MCP 中运行生成的 `output/spacecraft/falcon-9/falcon-9.py`。脚本在独立场景建模，导出该场景的 GLB。它保留米制尺寸、独立支点与链接网格。
3. 用 `node scripts/spacecraft/prepare.mjs falcon-9 archive` 在干净的后台 Blender 中从同一脚本保存可编辑工程。文件位于同一输出目录。可通过 `BLENDER_PATH` 指定 Blender。
4. 执行 `npm run models:spacecraft -- falcon-9` 打包，检查尺寸并记录 SHA-256。导出器自动进行可逆 Meshopt 压缩，将本地中间 GLB 归档为 `.glb.zst`，下次打包可直接读取。没有本地中间文件时，可使用 `npm run models:spacecraft -- --rebuild falcon-9` 从随版本保存的脚本重放制作。
5. 由实际交付的 GLB 渲染预览和同机位灰模。下例视角依次为名称、方位角、仰角、取景参数、灰模开关、画面转角、宽和高。取景参数为 Blender 坐标系中的中心点与正交视野跨度，单位为米。卡片也可通过名为 `card` 的机位单独指定。
6. 执行 `npm run check`、`npm test`、`npm run build`，在已登录的 Chrome 检查缩放、特写、展开状态与场景放置。涉及动画时另查关节与回收姿态。猎鹰重型直接在网页核对双芯回收。涉及第 16 飞时按[实时模型动画指南](../ANIMATIONS.md)核对远景和封面。

```sh
blender -b --factory-startup --python-exit-code 1 -P scripts/spacecraft/review.py -- falcon-9 \
  '[["card",16,-9,null,false,54,1200,900],["front",0,0,null,false,0,340,1400],["clay",0,0,null,true,0,340,1400],["base",20,-67,[0,0,0.86,6.5]],["hinge",18,7,[0.97,-1.38,41.65,4.2]]]'
node scripts/spacecraft/thumbnail.mjs falcon-9
```

## 猎鹰 9 号 Block 5

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-9) · [SpaceX 分段图与尺寸](https://www.spacex.com/vehicles/falcon-9/) · [Falcon 用户指南](https://www.spacex.com/assets/media/falcon-users-guide-2025-05-09.pdf)

选取白色、未明显熏黑的标准整流罩构型。整箭高 70 米，箭体直径 3.7 米，双瓣整流罩长 13.1 米、直径 5.2 米。按官方一级、级间段、二级与整流罩视图对照黑色涂层边界、收拢腿轮廓、整流罩肩线和侧向走线。涂装按圆柱面构造。一级喷口按中心一台、周边八台排列，可独立摆动。整流罩加强筋、铰链、阀门和支撑件按照片估计。

## 猎鹰重型 Block 5

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-heavy) · [SpaceX 一级、级间和整流罩参考](https://www.spacex.com/vehicles/falcon-heavy/) · [Falcon 用户指南](https://www.spacex.com/assets/media/falcon-users-guide-2025-05-09.pdf) · [双芯回收动画](../ANIMATIONS.md)

采用 70 米标准整流罩构型。三根直径 3.7 米的芯级相距 4.25 米，对应 12.2 米的公称箭体总宽。含收拢机构的模型包围盒约 12.67 米。侧芯的白色鼻锥与中芯黑色级间段分开制作。按一级正面、级间近景与底视对照 27 台发动机、栅格翼和连接处。两个上连接点靠近鼻锥底座，底部双耳座位于发动机承力结构上。侧芯顶点高度沿用回收场景的 47.8 米，鼻锥曲率、卡销尺寸、连杆和标识取自可见轮廓估算。

同机位灰模检查收拢间隙，另用交付模型逐个转动 12 条着陆腿，核对脚垫展开后与动画停机坪对齐。外观按回收演示配置，实际飞行的着陆装备及涂装有所不同。

## 星舰与超级重型 · 124 米组合

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship) · [SpaceX 分段规格](https://www.spacex.com/vehicles/starship/) · [第七次试飞的上面级改动](https://www.spacex.com/launches/starship-flight-7/) · [Ship 33 实物多角度照片](https://ringwatchers.com/article/s33-nose)

保留 52 米飞船、72 米助推器的展示组合，包含独立通风环、四片栅格翼和两个捕获支点。前襟翼较小，向背风面偏移约 20°。参考背风面、迎风面、正侧面与喷口方向的对照，制作鼻锥曲面、襟翼前缘和环焊钢板。飞船下方有三台海平面型和三台真空型发动机。助推器按外圈 20 台、中圈 10 台、内圈 3 台排列。

15,049 片六边形瓦覆盖机身及鼻锥，计数不含襟翼面板。直筒段复用整组瓦片网格，收尖部分按纬度调整每圈瓦片数。测试由三角面反算瓦片数，另检验喷口顺序、通风孔和动画支点。瓦片的精确分块、格栅铸件、发动机护套与捕获点外形按可见结构估算。网页回收演示沿用[动画指南](../ANIMATIONS.md)约定的分段缩放和时间线，模型未绑定某次试飞的全部硬件细节。

## 猎鹰 1 号 · 2008 年第四次飞行

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-1) · [NASA 尺寸记录](https://www.nasa.gov/wp-content/uploads/2025/04/expansion-wff-launch-range-final-ea-fonsi.pdf#page=71) · [小型整流罩对照](https://selenianboondocks.com/wp-content/uploads/2008/11/s12-11.pdf#page=3) · [第四次飞行照片](https://commons.wikimedia.org/wiki/File:Falcon_1_Flight_4_liftoff.jpg) · [早期箭体和裸露安装架](https://commons.wikimedia.org/wiki/File:SpaceX_falcon_in_warehouse.jpg)

按 21.3 米整箭、直径 1.68 米的版本制作。以入轨飞行正侧影像为主，对照仓库中的早期实物确定银色筒段、喷口与开放式支架的大致比例。早期照片的发动机与第四次飞行配置有别，未将旧照片当作后期的具体装配图。

一级为一台 Merlin 1C，二级为一台 Kestrel。展开后保留两级分界、二级底部支撑、独立整流罩内筋和载荷适配器。小型铝制整流罩取约 1.52 米直径和 3.5 米长度。弧形标记、结霜范围、管线、舱盖、双锥过渡与黑色裙段分界均为外观近似。

## 猎鹰 5 号 · 2005 年 9 月未飞方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-5) · [SpaceX 项目通告及系列图](https://spacex.explorist.io/documents/2005-09-30-june-september-2005-update) · [NASA 存档的型号演化表](https://sma.nasa.gov/LaunchVehicle/assets/spacex-falcon-9-data-sheet.pdf#page=9) · [NASA 技术文献库图 2.4](https://ntrs.nasa.gov/api/citations/20110004181/downloads/20110004181.pdf#page=16)

采用 2005 年秋与同期猎鹰 9 号共用贮箱结构的提案。整箭 47 米、整流罩直径 3.6 米，按项目插图对齐黑色裙部、蓝色筒身、级间段及整流罩的肩线。图面颜色作为方案标识保留。一级五台 Merlin 1B，二级单台真空型。未使用现役猎鹰的回收腿和栅格翼。

该方案没有飞行实物可供比对。箭体直径取约 3.66 米，发动机按中央一台与四角四台布置。连接座、支撑、管路、面板与标称外形未给出的细部依同年代资料推定。

## Falcon 1e · 增强型方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-1e) · [SpaceX 在 2008 年亚洲航天会议发布的图 1、4、5](https://selenianboondocks.com/wp-content/uploads/2008/11/s12-11.pdf#page=3) · [NASA Wallops 环评附录](https://www.nasa.gov/wp-content/uploads/2025/04/expansion-wff-launch-range-final-ea-fonsi.pdf#page=237)

采用公开的 90 英尺（约 27.4 米）总长，箭体沿用 1.68 米直径。整流罩按图 5 的 1.7 米外径、4.4 米高度和 R4.1 弧线重画，端部用相切的圆头收尾。对照图 1 的侧影保留银灰色壳体，省去第四次飞行的任务涂装。一级延长段、梅林斜撑和底座环可单独查看。

这是未飞行的外观方案。公开示意图没有提供完整装配图，发动机安装架、分段位置、鼻尖钝度、壳体反射和内部加强筋为近似。

## Falcon 9 v1.0 · COTS 2

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-9-v1-0) · [SpaceX 任务手册第 29 至 31 页](https://www.nasa.gov/wp-content/uploads/2015/06/649910main_cots2_presskit_051412.pdf#page=29) · [2012 年 5 月整箭与舱体多角度照片](https://commons.wikimedia.org/wiki/Category:Falcon_9_Flight_3) · [NASA 摄影师 Jack Pfaller 的九机尾视图](https://commons.wikimedia.org/wiki/File:Nine_Merlin_1C_engines_of_a_Falcon_9.jpg)

采用 48.1 米的带船状态。返回舱含鼻锥按 4.4 米、非加压货舱按 2.8 米、直径按 3.66 米布置。参照整箭竖立照片定位白色级间段、猎鹰图案、国旗与纵排字标，按水平转运照检查四角凸起和两侧太阳翼保护罩。底视图检查九台 Merlin 1C 的方阵和细排气管的相对间隙。网页可依次分开一级、二级、货舱、返回舱和鼻锥。

仅还原发射时的外观。箭体各段分界、锥面弧线、罩内连接环、喷口朝向、标识细节和被遮挡的支撑结构按照片近似。太阳翼位于保护罩内，此构型不显示展开的翼板。

## Falcon 9 v1.1 · CASSIOPE

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-9-v1-1) · [SpaceX 2013 年首飞资料第 8 至 11 页](https://spacex.com.pl/files/2017-10/cassiope.pdf#page=8) · [飞行与发动机多角度近景](https://commons.wikimedia.org/wiki/Category:Falcon_9_Flight_6) · [发射时整流罩和任务标志](https://commons.wikimedia.org/wiki/File:Liftoff_of_the_upgraded_Falcon_9_%283%29.jpg)

按首飞带罩全长 68.4 米、箭体 12 英尺和整流罩直径 17 英尺重建，米制圆整值为 3.66 和 5.2 米。对照 2013 年 9 月 29 日首飞时的低位字标、白色尾裙、白色级间段和 CASSIOPE 侧面标志。发动机机架为八台环绕一台，未装着陆腿和栅格翼。沿罩体纵向接缝排布 14 处锁扣，字标、锁扣和侧检修口随对应半罩分离。

外部接缝和附件会使包围盒略宽于罩体。程序单独校验罩体外径、含扣件的跨度和两片罩的高度。锁扣间距、内侧结构和纵缝方位依据照片近似。任务标志下的细小图文只表现可辨认的色块和占位范围。

## Falcon 9 FT · ORBCOMM-2 与 B1019

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-9-ft) · [SpaceX 回收任务年表](https://www.spacex.com/mission/) · [2015 年 12 月 21 日飞行记录与高度](https://spaceflightnow.com/2015/12/21/falcon-9-launch-timeline-with-orbcomm-satellites/) · [发射前、发射场与回收后摄影](https://commons.wikimedia.org/wiki/Category:Falcon_9_Flight_20) · [B1019 着陆腿与支柱特写](https://commons.wikimedia.org/wiki/File:SpaceX_Landing_Leg_%2829255027104%29.jpg)

按首飞任务报道的 229 英尺高整箭、156 英尺一级配置，整体约 69.8 米。以发射前状态呈现，保留早期白色级间段、抛光夹环、浅色削角铝栅格翼和箭体下方的蓝色纵排字标。根据机库近景重建栅格翼下折方向和耳轴位置，整流罩的任务标志沿弧线收口。

回收后展示的支柱用于估计关节轮廓。收拢腿壳背面、紧固件与被遮挡的伸缩杆、铝栅格翼格数、细小图案与级间接头做了近似处理。本模型不含飞行后熏黑的涂层。

## Falcon 9 · 2005 年 3.6 米罩方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-9-2005) · [SpaceX 2005 年 9 月方案图](https://spacex.explorist.io/documents/2005-09-30-june-september-2005-update) · [NASA 存档报告图 2-4](https://ntrs.nasa.gov/api/citations/20110004181/downloads/20110004181.pdf#page=16)

采用家族图第三列的 47 米立面，沿用该图中与猎鹰 5 号相近的蓝色外壳、银色窄罩和黑色级间段。以图中的三列铜色喷口和当年文字记录的九台 Merlin 1B 重建方阵。底部单独布置横梁、缩窄的支架与销轴，通过同机位底视和斜侧观察校对是否穿出尾裙。

这是未飞行的方案。图中未展示后方各列细节，发动机安装间距、管线、箭体直径、二级支架和配色反射按同年代图示近似，与 2010 年首飞实箭的构型分别收录。

## Falcon 9 · 2005 年 5.2 米罩方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-9-2005-wide) · [SpaceX 2005 年 9 月方案图](https://spacex.explorist.io/documents/2005-09-30-june-september-2005-update) · [NASA 存档报告图 2-4](https://ntrs.nasa.gov/api/citations/20110004181/downloads/20110004181.pdf#page=16)

参考家族图的第四列，在九机一级和蓝色二级上安装黑色过渡环，上方银色整流罩从接近箭体直径扩至 5.2 米。总高 53 米。使用与窄罩相同的一级、机架和观察方向比对肩线。分离时过渡环留在二级，罩体侧面的舱盖、周向接缝与半罩一起移动。

这是未飞行的宽罩概念。肩线高度、曲率、接缝和环带结构依图估算。早期发动机及附件的近似范围与 3.6 米罩版本相同。

## 猎鹰 9 号 S5 · 2005 年三芯历史方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-9-s5) · [SpaceX 2005 年 9 月方案图](https://spacex.explorist.io/documents/2005-09-30-june-september-2005-update) · [NASA 存档报告图 2-4](https://ntrs.nasa.gov/api/citations/20110004181/downloads/20110004181.pdf#page=16)

按家族图右起第二列对齐 53 米高度、33 米侧芯顶点与 5.2 米宽罩。两枚侧芯各装五台发动机，中央为九台。三组独立底座可在箭底同时查看，分级后两端各自保留一半连接座。侧芯使用相同的箭体网格，五机支架和银色鼻锥单独建模。

这是未飞行方案的外观重建。图中没有横截面或接口工程图，芯间距、五机与九机的平面排列、二级设备、关节、管路与反射特性均作近似处理。正投影比对鼻锥与整流罩肩部，再以灰模和斜视特写检查分缝、上下两组连接与喷口支杆。

## 猎鹰 9 号 S9 · 2005 年九机侧芯方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-9-s9) · [SpaceX 2005 年 9 月方案图](https://spacex.explorist.io/documents/2005-09-30-june-september-2005-update) · [NASA 存档报告图 2-4](https://ntrs.nasa.gov/api/citations/20110004181/downloads/20110004181.pdf#page=16)

按 2005 年图最右列建模，和 S5 共用 53 米主芯、33 米侧芯鼻锥高度及 5.2 米罩径。两枚侧芯都带独立的方形承力架与四个角部托座。比较同角度的正投影、金属反射与底部近景，侧芯的四个空位在 S9 上各增加喷口，三组共 27 台。分级后可以从两端检查接合面。

原图记录的是未飞行方案。喷管外观、方阵间距、铰接细部、侧向连接件、内部加强件和色泽均为推测。它与后来的可回收猎鹰重型是两个单独的模型。

## 猎鹰 9 号空射型 · 2012 年四机方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-9-air) · [Stratolaunch 2011 年发布说明第 3–4 页](https://nss.org/wp-content/uploads/Stratolaunch-PressKit-FAQ.pdf#page=3) · [2012 年 1 月访谈及 7 日更正](https://web.archive.org/web/20120111122910/http://michaelbelfiore.com/2012/01/stratolaunch-worlds-biggest-airplane-to-launch-spaceships.html#comment-3370) · [Spaceflight Now · 挂载与释放示意图](https://www.spaceflightnow.com/news/n1112/13stratolaunch/)

Stratolaunch 发布资料第 3 页给出全长约 120 英尺，按 36.6 米展示。第 4 页的载机腹部视图用于核对扩径整流罩、深色环带、纵向盖板与白色后掠翼。字标用曲面矢量重新绘制，随各自罩瓣分离。2012 年 1 月 5 日访谈中称 Falcon 4。作者在 1 月 7 日经 Gary Wentz 确认后，将文中的发动机型号更正为 Merlin 1D，本模型采用该版四机配置。

这是未投入飞行的外观重建，只展示火箭。箭体直径 3.66 米沿用同代猎鹰的公称外径。翼型、翼展、挂点、二级与喷口排布无法从原图精确测量。横置侧视和斜下视比对发布图，再以灰模、挂点和喷口特写检查曲面及分离间隙。

## 空射龙飞船 · 2011 年演示构型

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-9-air-dragon) · [Stratolaunch 发布图第 8–9 页](https://nss.org/wp-content/uploads/Stratolaunch-PressKit-FAQ.pdf#page=8) · [Spaceflight Now · 挂载与释放示意图](https://www.spaceflightnow.com/news/n1112/13stratolaunch/) · [2012 年 1 月访谈及 7 日更正](https://web.archive.org/web/20120111122910/http://michaelbelfiore.com/2012/01/stratolaunch-worlds-biggest-airplane-to-launch-spaceships.html#comment-3370)

第 8 页有机腹下的龙飞船，第 9 页展示入轨时的分离。按当时演示影片的五机外形重建箭底，保留白色尾舱和舱侧标识、深色椭圆开口、顶部鼻罩及其下方的舱口。对照侧面、斜下方和箭底图，再在分离视角检查舱段及一级、二级相互留空。

此方案未飞行。火箭总长采用发布资料的约 120 英尺，尾舱长度与二级分界按比例估计。五机外观借用梅林家族零件，飞船的舱口与面板参照同代 Dragon，发布图未明确给出设备版本或舱内细节。2012 年公布的四机方案单独展示。

## Grasshopper · 蚱蜢垂直起降试验箭

[查看模型](https://3d-studio-hazel.vercel.app/#models/grasshopper) · [SpaceX 试飞说明](https://www.youtube.com/watch?v=orUjSkc2pG0) · [同期飞行报道](https://spaceflightnow.com/news/n1303/11grasshopper/) · [麦格雷戈正面](https://commons.wikimedia.org/wiki/File:Grasshopper_test_vehicle_in_McGregor,_TX.jpg) · [蓝色下框架](https://commons.wikimedia.org/wiki/File:SpaceX_Grasshopper_(7971310054).jpg) · [固定腿与管线](https://commons.wikimedia.org/wiki/File:Spx_Grasshopper_02.jpg)

2013 年 3 月 SpaceX 发布的多机位视频说明写明总高 33.5 米（110 英尺）。同期报道也有 106 英尺的描述，模型采用前者。主筒直径按同代猎鹰一级约 3.66 米。对照麦格雷戈正面照及仰视图，按蓝色桁架、白色筒身、纵向低位字标、短锥顶与四条外张固定腿分件重建。只保留随箭装置，省去地面检修梯、支撑和用于比照尺度的人偶。

近看部分有横置气瓶、镂空底板、斜撑、活动销外形、单台发动机和沿箭体背面的管夹。气瓶与线束布置、关节、色泽和脚垫尺寸为照片估计。四个脚垫共面接地，喷口留空，单级试验箭没有整流罩分离操作。

## F9R Dev1 · 2014 年千米试飞

[查看模型](https://3d-studio-hazel.vercel.app/#models/f9r-dev1) · [SpaceX 千米试飞视频](https://www.youtube.com/watch?v=DgLBIdVg3EM) · [首飞俯视照片](https://www.space.com/25596-spacex-falcon-9-reusable-rocket-test-photos.html) · [试验型号与外形尺寸汇编](https://en.wikipedia.org/wiki/Falcon_9_prototypes)

以 6 月发布的试飞影像为准。1 分 09 秒和 1 分 34 秒的机载视角可见翼根与网格，2 分 40 秒可对照侧向轮廓，4 分 20 至 25 秒能看到栅格翼在接地前收回。4 月首飞照片只用于比对尖顶、主筒和黑白相间的着陆腿。模型中的四个转轴独立于着陆腿，切换翼面时四脚仍着地。

主筒直径取约 3.66 米，含尖顶和展开的腿架按公开汇编的约 160 英尺（48.8 米）估算。下方三台 Merlin 的排列、管线、网格密度、外罩连接件和翼面展开角度为外观近似，发动机数量不代表试飞时的点火状态。

## Starhopper · 150 米试飞

[查看模型](https://3d-studio-hazel.vercel.app/#models/starhopper) · [SpaceX · 150 米试飞](https://www.youtube.com/watch?v=bYb3bfA6_sQ) · [同期着陆照片](https://www.space.com/spacex-starhopper-final-landing-photo.html) · [60 英尺高的试验箭](https://time.com/5663339/starhopper-spacex-flight/) · [主筒与支架细节](https://commons.wikimedia.org/wiki/File:SpaceX_Starhopper.jpg) · [9 米筒径](https://nss.org/wp-content/uploads/2019/07/New-Rides-to-the-Moon-July-2019.pdf#page=24)

选取从博卡奇卡起飞并横移着陆的 2019 年 8 月 27 日构型。主筒直径 9 米，总高按同期《时代》报道的约 60 英尺折合 18.3 米。用着陆前的近照和 SpaceX 试飞视频中三腿落地、单台喷管和俯视圆顶的角度核对轮廓。以早期工地照片补足腿侧蒙皮和钢筒拼接的反光细节。圆顶气瓶按飞行照片保留浅色外罩。

按独立面板做轻微形变，并建出拼接线、圆形检查盖、侧置管夹、支腿横筋和底部斜撑。三条斜管的最下缘切在同一平面。钢板形变、顶端气瓶数量及走线、发动机外观和筒内可见支架为近似。省略地面工装与退役后加装的传感器。

## Starhopper · 2019 年 1 月尖顶组装版

[查看模型](https://3d-studio-hazel.vercel.app/#models/starhopper-nose) · [1 月实物与效果图对照](https://www.geekwire.com/2019/Elon-musk-says-spacex-assembled-starship-test-rocket-shiny-retro-look/) · [原高度与鼻锥改动](https://www.space.com/spacex-starhopper-prototype-first-hop.html) · [同期工地照片](https://www.teslarati.com/spacex-starship-prototype-assembly-continues-despite-nosecone-setback/)

GeekWire 将组装实拍和早期效果图并列。取左侧实物的轮廓、国旗高度、支腿包板和三个外露喷口，用后续照片核对不锈钢的局部起伏。总高沿用 Space 报道的 128 英尺（约 39 米）。1 月的报道亦有粗估为 120 英尺的描述。与试飞构型共用下筒蒙皮和裙部的生成方法，重新制作尖顶、纵缝、全长腿侧蒙皮和三处发动机支架。

这组历史外形没有以照片中的装配状态飞行。照片可见三个喷口，并不能证明当时装有三台工作状态的发动机。背面、喷管深度、管路、支点及整流外壳的内部为近似。

## Starship Mk1 · 2019 年发布会

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-mk1) · [SpaceX 汇报视频](https://www.youtube.com/watch?v=sOpMrVnjYeY) · [2019 年 9 月全尺寸展示](https://spaceflightnow.com/2019/09/30/photos-spacexs-first-full-size-starship-prototype/) · [三台发动机仰拍](https://www.inverse.com/article/59637-spacex-starship-elon-musk-shares-dramatic-raptor-engine-photos) · [发布会报道](https://www.space.com/elon-musk-unveils-spacex-starship-2019-update.html)

按 SpaceX 2019 年 9 月发布会的实物外观重建。Spaceflight Now 相册给出 50 米高、9 米直径，可见多层焊缝、顶部鸭翼、尾翼根部的长整流罩和前方一对深色圆孔。第一代全尺寸原型保留浅色裸钢蒙皮。发动机仰视图按 9 月 26 日公开影像还原三角排布，裙舱内壁做出有真实开孔的肋板和环形桁架。分别对照正面、侧面、仰视、翼根及前部开孔。

喷管外形沿用早期猛禽的近似。各段板材曲率、铰链五金、外罩背后、管线与内壁孔数为公开照片估计。未加入展示地台、吊车、地面接管。网页为七个观察位置保留独立按钮，并以导出模型的顶点投影核对试验箭的全貌能避开上下工具条。

## Starship SN5 · 低空跳跃

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-sn5) · [SpaceX · 150 米试飞](https://www.youtube.com/watch?v=s1HA9LlFNM0) · [试飞报道与高度](https://www.smithsonianmag.com/air-space-magazine/prototype-starship-hops-little-closer-moon-180975501/) · [发动机和试飞记录](https://nextspaceflight.com/starship/hardware/1/) · [上端配重外形](https://starship.substack.com/p/starship-sn5-mass-simulator-in-place) · [SpaceX 试飞记录](https://new.spacex.com/content/starship-flight-tests/sn5)

SpaceX 的 2020 年 8 月试飞影像中，约 17 秒有侧面亮色环段与顶部配重，42 和 54 秒可见单台偏心发动机和着陆腿。对照装配照片还原方形配重、圆形支座、下端深色瓶组和外露管线。按史密森尼杂志的报道将总高设为约 30 米，直径沿用星舰原型的 9 米。与无鼻锥飞行状态相符。

默认六脚接地。在网页里切换到收起位置后，六个脚垫收回到尾舱内侧，偏心发动机保持原位。收放只展示两种观察状态。实际连杆、伸缩行程、配重基座、气瓶走线及箭底设备均为近似。

## Starship SN8 · 高空飞行试验

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-sn8) · [SpaceX 高空试飞回顾](https://www.youtube.com/watch?v=_qwLHlVjRyw) · [SpaceX 起飞照片](https://www.flickr.com/photos/spacex/50703878421) · [发射前的多机位照片](https://spaceflightnow.com/2020/12/08/photos-spacexs-stainless-steel-starship-sn8-test-vehicle/) · [飞行结果](https://www.space.com/spacex-starship-sn8-test-launch-landing-explosion)

以 2020 年 12 月 9 日飞行中的 SN8 为参照，采用约 50 米高、9 米筒径。地面相册用于校对鼻锥、翼根和钢板拼接。SpaceX 视频第 28 秒能看清尾舱和三台发动机，约 70、98 及 103 秒有不同飞行姿态的轮廓。六条腿保持收入裙舱的状态，省略地面设备和羽流。

前翼沿鼻锥侧面的斜轴折转，尾翼绕筒侧的竖轴折转。网页上的两个姿态用于展示铰链方向及翼展变化，未复现控制时序。精确偏角、鼻锥背部接缝、局部开孔、舱内支架、飞行时的表面结霜和色差为近似。SN8 在着陆尝试时损毁。

[五艘试验船的照片对照](https://www.reddit.com/r/SpaceXLounge/comments/mnbayt/tps_tiles_quick_comparison/)中可见 SN8 下部的一簇深色试样。按照片标注的估计制作了 11 片独立六边形试验瓦。具体排列、角位置、厚度与单片边缘以视觉近似表达。

## Starship SN10 · 2021 年 3 月试飞

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-sn10) · [SpaceX · 试飞回顾](https://www.youtube.com/watch?v=gA6ppby3JC8) · [SpaceX · 航摄](https://www.flickr.com/photos/spacex/51007202541) · [试飞直播](https://www.youtube.com/watch?v=ODY6JWzS8WU) · [试飞结果](https://spaceflightnow.com/2021/03/03/starship-sn10-test-flight/)

按试飞回顾起始画面和 SpaceX 斜下方照片对照四块深色区域。采用同代星舰约 50 米高、9 米筒径、三台发动机的外形。保留飞行中收在裙舱的六条腿和可观察偏转的前后翼。另做了浅色环线、棱边、检修面板和侧面开孔。与 SN8 共享钢板筒段、襟翼轴与尾舱的生成方法。

大块试铺区跨过一处圆周焊缝，两端随筒身弯曲，三处较小区域位于其下。为展示拼接方式，用 238 片独立六边形单元模拟四处试验区。该数值只描述本模型的几何，公开照片无法确认每片瓦的数量、材质组合与边缘裁切。厚度、周边附件和背侧走线同样为估计。SN10 在此次飞行着陆后不久损毁。

## Starship SN15 · 高空试飞着陆

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-sn15) · [SpaceX · 试飞回顾](https://www.youtube.com/watch?v=7CZTLogln34) · [SpaceX · 试飞照片](https://www.flickr.com/photos/spacex/51169562702) · [试飞和着陆记录](https://spaceflightnow.com/2021/05/05/starship-sn15-test-flight/) · [圆形天线](https://www.teslarati.com/spacex-starship-sn15-starlink-dish-installed/) · [试铺面积对照](https://www.teslaoracle.com/2021/04/14/starship-sn15-goes-through-the-cryogenic-proof-test/) · [观察者估算](https://www.reddit.com/r/SpaceXLounge/comments/mnbayt/tps_tiles_quick_comparison/)

按约 50 米总高和 9 米钢筒制作 SN15 接地外观。试飞回顾开头可见同一侧的前、后襟翼试样，约 13 秒可见尾舱，约 52 秒可见伸出舱口的支腿。以 4 月的现场照片校对机身上的阶梯形主区、三个小簇、一片独立试样和另一侧椭圆整流罩内的圆形天线。机身铺瓦沿弧面排布，翼上两组样片随铰链偏转，六个脚垫落在同一平面。

采用观察者对照片的估计，模型共做 853 片，其中筒身 829 片、前后翼各 12 片。这个数字仅作为外观重建依据。单元排布、边缘裁切、天线固定件、翼面姿态与支腿伸出量均为近似。按试飞时的洁净表面表现，不复现落地后的烟火和灼痕。

## Starship SN9 · 发射台与试飞外形

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-sn9) · [SpaceX · 试飞直播](https://www.youtube.com/watch?v=_zZ7fIkpBgs) · [背侧翼面](https://commons.wikimedia.org/wiki/File:Starship_SN9_Open_Rear_Flap.jpg) · [正面试铺区](https://commons.wikimedia.org/wiki/File:Starship_SN9_Launch_Pad_2.jpg) · [侧视图](https://commons.wikimedia.org/wiki/File:Starship_SN9_Evening_Rays.jpg) · [罐段固定点](https://commons.wikimedia.org/wiki/File:Starship_Heat_Tile_Attach_Points_(50712412137).jpg) · [发射前侧后视角](https://commons.wikimedia.org/wiki/File:Starship_SN9_Launch_Pad.jpg) · [表面开孔](https://commons.wikimedia.org/wiki/File:Starship_Reflections_(50712326371).jpg) · [公开照片对比](https://www.reddit.com/r/SpaceXLounge/comments/mnbayt/tps_tiles_quick_comparison/) · [观察者对行数的估计](https://www.reddit.com/r/spacex/comments/lis4us/)

采用星舰高空试验船约 50 米高、9 米筒径和三台猛禽的基本轮廓。以发射台照片校对细长侧影、深色腰部样片、纵向管路和背部圆形舱口。参考背侧照片，在网页内选择「地面姿态」可转到背后，查看单侧尾翼展开时的轮廓。正常显示保留四翼展开和尾舱收腿，用于和其他原型对照。SN9 于 2021 年 2 月 2 日试飞，着陆时损毁。

根据照片和同期观察者的估计，模型用七排共 73 片六边形单元表示深色样片。上方另外制作了可放大观察的成对金属卡扣。卡扣数量和密度、试验瓦裁边、检修口细节和地面翼面角度按图估计，没有采用精密测绘数据。

## Starship SN11 · 高空试飞与纵向试铺区

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-sn11) · [SpaceX · 试飞回放](https://www.youtube.com/watch?v=gjCSJIAKEPM) · [发射前多视角外形](https://www.teslarati.com/spacex-starship-sn11-static-fire-launch-plans/) · [试飞记录](https://everydayastronaut.com/starship-sn11-10km-test-flight/) · [试铺面积估计](https://www.reddit.com/r/SpaceXLounge/comments/mnbayt/tps_tiles_quick_comparison/)

按 2021 年 3 月 8 日转运图、车间内的鼻锥特写和各船试验区的横向对照建立约 50 米高、9 米筒径的外形。保留三台猛禽、尾舱收起的六条腿和可偏转的前后襟翼。SN11 于 3 月 30 日在浓雾中起飞，返回过程中损毁。发射前的公开照片用于补足当天难以辨识的表面细节。

深色隔热试验区包括鼻锥下方、纵向主区、其下的小簇和裙舱上的两组试样。依照照片观察者的估计，用 384 片六边形瓦来表达。各区域之间的数量分配、边缘裁切和厚度为近似。鼻尖附近可见的深色突出物、背部管线等按照片近似表现，不推断其内部构造。

## Starship SN6 · 第二次低空跳跃

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-sn6) · [SpaceX · 150 米试飞](https://www.youtube.com/watch?v=MdAKrzOLQTg) · [试飞报道](https://www.space.com/spacex-starship-sn6-first-test-flight.html) · [配重外形](https://www.youtube.com/watch?v=wjyj74ArGus) · [发动机型号与试飞记录](https://www.nextspaceflight.com/starship/hardware/2/)

选取 2020 年 9 月 3 日试飞的 SN6。与 SN5 同属无鼻锥的 150 米试飞原型，沿用同代约 30 米总高、9 米筒径及偏心单台发动机。网页在六脚接地和收入尾舱之间切换。与 SN5 共享弧顶、短支腿和尾舱的建模方法。

SpaceX 短片 11 秒左右可见配重和侧面，约 17 秒有沿筒身拍摄的蓝色标记和裸露设备，约 22 秒可见发动机。地面影像 4 分 31 秒可见深色瓶组与方形检修盖，约 6 分钟能看清浅色配重、接缝和支座。另做了分段立架、金属束带、固定件和侧面管线。部分被遮挡的瓶架、压条、背侧走线、配重尺寸和蓝标位置均为估计。

## 星舰 S20 / B4 · 首次全箭试装

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-420) · [SpaceX · 级间试装](https://www.flickr.com/photos/spacex/51370391011/) · [背侧及船底](https://www.flickr.com/photos/spacex/51371124479/) · [正面全貌](https://www.flickr.com/photos/spacex/51371398440/) · [船身与瓦缝](https://www.flickr.com/photos/spacex/51370391101/) · [栅格翼与接口](https://www.flickr.com/photos/spacex/51369631902/) · [助推器与喷口排布](https://www.teslaoracle.com/2021/08/03/starship-orbital-flight-super-heavy-booster-4-has-29-engines-spacex-moves-it-to-the-launch-pad/) · [组合高度](https://www.teslarati.com/spacex-destacks-starship-super-heavy-next-steps/) · [首次合体](https://spaceexplored.com/2021/08/06/spacex-stacks-first-full-starship-launch-vehicle-on-orbital-pad/)

采用 2021 年 8 月 6 日 SpaceX 相册的试装外形。按约 119 米总高分配为 69 米的 4 号助推器和 50 米的 20 号飞船。官方图可以比对正面两道浅色环带、部分裸露的翼根、背面钢板、船底三大三小喷口和助推器顶部的竖筋。助推器用四片带弧形下缘的早期栅格翼，尾端按照片分为外圈 20 台、内圈 8 台和中心 1 台。无独立热分级环和后期捕获销。

此组合用于地面试装，没有执行飞行任务。网页上点「船底」会分开两级，留出观察上面级的空间，点「箭底」能看助推器喷口。两级间距仅供观察。相册中的起重机、吊索和人员不在模型范围内。隔热瓦缺口与覆盖范围、连接座和翼面角度、加强筋数量、管线和发动机细节为近似。

## 星舰首飞 S24 / B7

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-flight-1) · [SpaceX · 合体正面](https://www.flickr.com/photos/spacex/52822624215/) · [背面 X 标与船首](https://www.flickr.com/photos/spacex/52807865630/) · [发射台侧面](https://www.flickr.com/photos/spacex/52822396149/) · [助推器下段](https://www.flickr.com/photos/spacex/52822653368/) · [S24、B7 与次飞硬件对照](https://ringwatchers.com/article/s25-b9-updates) · [尺寸与两级发动机](https://www.space.com/spacex-starship-first-orbital-launch-explainer) · [发射实况](https://spaceflightnow.com/2023/04/20/spacex-launches-largest-rocket-ever-built-but-test-flight-ends-in-explosion/)

本款选用 2023 年 4 月 20 日首次一体化飞行的 S24 和 B7，按同期报道的约 120 米总高和 9 米筒径制作。两级分配约 70 和 50 米，合拢时没有镂空热分级环。助推器有 33 台发动机、两宽两窄的长整流罩、带加强筋的上部筒段和四片带弧形缺口的栅格翼。飞船船底另有六个喷口。

参考发射前几日的照片，保留两片前翼之间的黑色 X、下方六处深蓝色六边形饰面、两侧 S24 编号、翼根附近的黑色涂装、封闭载荷口及两侧竖筋。网页的「背标」对准 X 和六边形饰面，「船底」可展开两级。飞船本体有 14,652 片独立几何瓦，数量是模型统计。两级分界高度、翼面折角、瓦片细缝、颈部加强筋、点焊轨迹、舱盖和管线分布均为外观估计。未还原发射台、结霜或飞行损伤。

## 星舰次飞 S25 / B9

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-flight-2) · [SpaceX · 次飞影像](https://www.youtube.com/watch?v=C3iHAgwIYtI) · [首飞与次飞的实物对照及组合高度](https://ringwatchers.com/article/s25-b9-updates) · [SpaceX · 环体俯视与吊装照片](https://www.teslarati.com/spacex-reveals-starship-hot-stage-ring/) · [热分级环高度](https://starpath.global/news/spacex-stacks-ship-25-and-booster-9-prepares-for-flight/) · [升空侧面](https://commons.wikimedia.org/wiki/File:Starship-IFT2-ascent.jpg)

选用 2023 年 11 月 18 日的第二次综合试飞。按同代硬件对照资料采用约 121 米的组合高度，分配为约 69.2 米的 B9、1.8 米的热分级环和 50 米的 S25。助推器使用四条宽整流罩，船身保留两侧 S25 编号、封闭载荷口及尾裙上的 15 个小开口。小开口用深色嵌件表示，沿圆周的遮蔽部分按能看到的分布估计。两级发动机分别为 33 和 6 台。

按 SpaceX 发布的吊装、安装照片绘制上下两排独立的圆角通孔和内部锥形挡板。模型每排有 65 个开口，开孔总数、间距、挡板背部的筋条、翼面角度及焊缝均为图像估计。网页「热分级」可近看开口，展开后能看到中间环的顶部和内侧。分开展示的间距仅供检查，各组件的位移不代表真实飞行过程。

## 星舰五飞 S30 / B12

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-v1) · [SpaceX · 第五次飞行与塔架回收](https://www.spacex.com/launches/starship-flight-5) · [S30 隔热瓦和前翼变化](https://ringwatchers.com/article/s30-tps) · [组合高度与直径](https://arstechnica.com/space/2024/10/starship-is-about-to-launch-on-its-fifth-flight-and-this-time-theres-a-catch/) · [上升侧视](https://commons.wikimedia.org/wiki/File:Liftoff_of_SpaceX_IFT-5_(54064037095).jpg) · [返场](https://commons.wikimedia.org/wiki/File:Starship_Booster_Return_on_Final_Approach_(54063904149).jpg) · [捕获支点与热分级环抛离](https://www.adastraspace.com/p/spacex-super-heavy-catch) · [SpaceX · S30 铭号与标记实拍](https://shop.spacex.com/products/spacex-mechazilla-wall-decal)

对应 2024 年 10 月 13 日塔架首次成功接回助推器的发射构型。按当时公开的约 121 米总高度，取助推器主体 69.2 米、可抛式热分级环 1.8 米、飞船 50 米。保留两级的 33 台与 6 台发动机。网页的「支点」对准 B12 栅格翼下方的小型捕获支座。点「船底」自动展开级段，同时保留环体供观察。模型未包含发射塔和返场时的烧蚀痕迹。

依据 SpaceX 商店中实拍的 S30 船首侧面修正了编号的阅读方向、前翼背面分片、标记和楔形瓦区，标记采用简化矢量轮廓。依据隔热层特写为四条转轴补做隔热罩、浅色填缝和边瓦。船体有 15,460 片几何瓦，四个铰链罩另有 1,000 片小瓦，均为模型统计。支座的高度与突出距离、外围紧固件、遮挡侧细节、隔热瓦尺寸、翼面折角及小标记位置为图片推估。

## 星舰 V3 · S39 / B19

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-v3) · [SpaceX · V3 首飞](https://www.spacex.com/launches/starship-flight-12/) · [NASA · 组合高度和正面图](https://www.nas.nasa.gov/assets/nas/pdf/ams/2026/AMS_20261203_Vicker.pdf#page=3) · [S39 与 B19](https://www.space.com/space-exploration/launches-spacecraft/spacex-starship-v3-megarocket-first-test-flight) · [飞船正侧面和桁架近照](https://www.nasaspaceflight.com/2026/05/fligth12-debut-spacex-ship-evolution/) · [栅格翼、外露发动机与尾段](https://www.nasaspaceflight.com/2026/05/super-heavy-block-3-booster-future/) · [二级高度、助推器高度与照片比例估计](https://github.com/spacecraft-models/starship/blob/main/dimensions.md) · [SpaceX · V3 与猛禽外观](https://www.spacex.com/vehicles/starship/)

选定 2026 年 5 月 22 日的第十二次试飞，按 NASA 资料所列总高 124.4 米、筒径 9 米制作。组合取 B19 约 72.3 米，S39 约 52.1 米。通过 SpaceX 的旋转展示和当次发射前的实拍核对剪影、鼻锥、翼面和助推器下缘，另参考公开的照片量测记录。模型各部件在 Blender 中重新绘制。

B19 的三片栅格翼按俯视 T 形布局，两侧有外露的捕获接点。环形桁架留在助推器上，透过 20 组开口可见穹顶。尾段下方露出深色发动机和连接环。外圈 20 台、内侧 13 台，S39 另有三大三小六个喷口。对照船首背面低角度照片，下调了前翼外缘，补做了两条长管罩、载荷舱口、四个锥形接口及四块深色瓦区。船身迎风面和锥顶共 16,120 片几何瓦，未计翼面和背面瓦片。

桁架分段、罩体截面、支座比例、喷口外形、侧面开口、焊点、瓦片数量与翼根位置为照片估计。模型表现试飞前外观，分级展开的间距仅供查看。

## 超级重型 B12 · 回收后

[查看模型](https://3d-studio-hazel.vercel.app/#models/super-heavy) · [SpaceX · 五飞](https://www.spacex.com/launches/starship-flight-5) · [接回时的状态](https://commons.wikimedia.org/wiki/File:SpaceX_Starship_Booster_Back_at_its_Perch_IFT-5.jpg) · [回收后近景](https://www.youtube.com/watch?v=Sfz6CNA5-7g) · [现场检查情况](https://aviationweek.com/sites/default/files/2024-10/AWST_2024_10-28.pdf#page=29) · [助推器上部与捕获支点](https://www.adastraspace.com/p/spacex-super-heavy-catch) · [SpaceX 直播回收全景](https://nasawatch.com/2024/10/spacex-catches-a-starship/)

与五飞完整发射构型分开收录，按约 69.2 米的独立助推器制作。热分级环已抛离，俯视可以看到肋板、连接座和穹顶，靠近上沿的两侧保留捕获接点。四片栅格翼沿各自径向轴偏转，角度只用于展示。塔架和地面工装未纳入模型。

以视频约 1 分 20 秒和 3 分 06 秒为主要局部参考。塔架下的近景可见外圈发动机上方的成排凸罩和整流罩缺口内的横肋。筒身采用金属材质和可编辑的顶点颜色表现纵向变化，尾段深浅、破损位置、外露构件与两处喷口数字均为画面估计。同期资料只提到少数外圈喷口有形变，模型用三处椭圆口示意，具体受损编号与变形程度无法从参考资料确认。

## 星舰 HLS 登月器 · 2024 年 11 月方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-hls) · [NASA · 2024 年 11 月方案](https://www.nasa.gov/humans-in-space/nasa-spacex-illustrate-key-moments-of-artemis-lunar-lander-mission/) · [NASA · 登月器高度与升降设备](https://www.nasa.gov/reference/human-landing-systems-2/) · [NASA · 试验平台与护栏](https://www.nasa.gov/image-article/nasa-astronauts-test-spacex-elevator-concept-for-artemis-lunar-lander/) · [NASA · 月面正面图](https://www.nasa.gov/wp-content/uploads/2024/11/11-03-24-artemis-3-on-surface.jpg) · [在轨舷窗](https://www.nasa.gov/wp-content/uploads/2024/11/11-03-24-orion-transfer.jpg) · [下降与底部喷口](https://www.nasa.gov/wp-content/uploads/2024/11/11-04-24-hls-2-raptors.jpg) · [NASA 监察长办公室 · 出舱口高度](https://oig.nasa.gov/wp-content/uploads/2026/03/final-report-ig-26-004-nasas-management-of-the-human-landing-system-contracts.pdf#page=31)

选取 NASA 2024 年 11 月的月面方案，以 52 米高度和 9 米筒径重建白色船体。用月面图中段的投影宽度作标尺，从顶端向下每隔约 0.5 米取一次宽度，用 25 处采样拟合鼻锥的连续曲面，检查了灰模、金属反射、窗框与圆角过渡。背面、舷窗深度和标记均依照多张图近似，舷窗为封闭发光面，没有还原舱内。

以约 115 英尺为参考，将平台上位设在约 35.1 米。升降平台按试验样机的护栏、斜撑和透空格栅重建，提供落地和对接两种展示位置。四根悬索跟随平台收放。月面图未显示放下的吊篮，组合展示借用了地面测试形态。四条支腿、足垫、六组三联侧喷口、船底六个喷口及卷扬支架的数目、尺寸和连接处均为图像估算。概念方案仍会变动。

## ITS 行星际运输系统 · 2016 年 IAC 方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/its-2016) · [图 9 · 整箭](https://nalfl.com/wp-content/uploads/2017/06/Musk-space.2017.29009.emu_.pdf#page=7) · [图 11 和 12 · 助推器](https://nalfl.com/wp-content/uploads/2017/06/Musk-space.2017.29009.emu_.pdf#page=8) · [图 13 · 飞船](https://nalfl.com/wp-content/uploads/2017/06/Musk-space.2017.29009.emu_.pdf#page=9) · [SpaceX · 分级和发射前外形](https://www.youtube.com/watch?v=0qo78R_yYFA) · [助推器全貌](https://www.flickr.com/photos/spacex/29937260386/) · [翼身过渡与喷口](https://www.flickr.com/photos/spacex/29343909374/) · [舷窗和观景窗](https://www.flickr.com/photos/spacex/29343908684/)

按 SpaceX 在 2016 年 IAC 发表的运输系统方案重建。图 9 标明组合高度 122 米和筒径 12 米，图 11 中助推器高 77.5 米，图 13 中飞船长 49.5 米、最大宽度 17 米。模型让飞船下部伸入助推器约 5 米，以同时满足三个高度。这个重叠量是从图上标出的尺寸推算的。选择「船底」会分离两级并展开栅格翼，级间显示距离是为观察设计的。

对照演示片中的仰视、侧面和在轨画面，重建可见的白色复合材料外壳、后侧深色防热层、两侧隆起、四排舷窗和贴合鼻锥的三角形框架。按图 12 重建 21、14、7 的喷口排列和三个尖角凸罩，并从下方逐一检查 42 个喷口的遮挡。飞船另有六个大喷口与三个小喷口。助推器内部、喷管上方、栅格翼连杆、舷窗数量和舱口位置为外观估算。该设计未建造，本条展示发射构型。

## ITS 行星际飞船 · 2016 年巡航方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/its-spaceship) · [SpaceX · 木星视角](https://www.flickr.com/photos/spacex/29343909374/) · [SpaceX · 土星视角](https://www.flickr.com/photos/spacex/29343908684/) · [SpaceX · 展开片段](https://www.youtube.com/watch?v=0qo78R_yYFA&t=168s) · [图 13 · 飞船尺寸](https://nalfl.com/wp-content/uploads/2017/06/Musk-space.2017.29009.emu_.pdf#page=9)

巡航飞船单独保留 49.5 米船长、17 米最大船宽和六大三小的船底喷口。参考木星与土星概念图，在两组视角下分别比较船首、翼根、翼尖和船尾位置，调整太阳翼展开面，并按演示片中迎面驶来的视角复查两翼轮廓。图中背景未纳入模型。

两翼各七道褶，使用 14 块交错折面，正面按渐宽的径向区带布置电池片与汇流带，背面为深色衬底。翼展约 84.6 米、合计 6,608 个电池片面是本次图像重建的模型数值。翼尖弧度、展开角、连接件与尾部防热罩为估算。模型按巡航姿态横放，导出高度约 37.6 米，详情页显示船体长度和宽度。月面展位按比例缩小，保留与下载文件相同的长宽比。

## BFR · 2017 年阿德莱德方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/bfr-2017) · [SpaceX · IAC 2017 整箭](https://www.youtube.com/watch?v=tdUX3ypDVwI&t=998s) · [飞船侧视图](https://www.youtube.com/watch?v=tdUX3ypDVwI&t=1043s) · [点对点运输演示](https://www.youtube.com/watch?v=tdUX3ypDVwI&t=2478s) · [讲稿第 3 页 · 组合高度](https://newspaceeconomy.ca/wp-content/uploads/2023/03/making_life_multiplanetary_transcript_2017.pdf#page=3) · [第 4 页 · 船长与筒径](https://newspaceeconomy.ca/wp-content/uploads/2023/03/making_life_multiplanetary_transcript_2017.pdf#page=4) · [第 5 页 · 船尾和喷口](https://newspaceeconomy.ca/wp-content/uploads/2023/03/making_life_multiplanetary_transcript_2017.pdf#page=5)

以 2017 年 9 月阿德莱德 IAC 发布会为时点。整箭 106 m，筒径 9 m，客运飞船长 48 m。一级和级间段共用约 58 m 的高度。船体从圆筒连续过渡到小三角翼，腹面两段后缘舵片各有独立边线与铰链。按整箭和客舱侧视图对照鼻锥偏移、五道舷窗的间距和翼根曲率，按第 5 页后视图定位四个大喷口和竖排的两个小喷口。「船底」会临时展开两级。

这是未建成的历史方案。一级发动机数量取自演讲，具体装配图未公布，展示用的 31 个喷口按去掉外圈六个顶点的六角阵列排布。翼展约 13.8 m、侧门、153 块分格玻璃、灰色级间段与尾罩的紧固件、管线及反光按公开渲染图估算。仅重建可见外观，未模拟飞行或内部系统。

## BFR · 2018 年绕月方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/bfr-2018) · [发布会节选 · 整箭与飞船侧视](https://www.youtube.com/watch?v=y6vYaBZB1u0&t=40s) · [发布会节选 · 船尾与活动翼](https://www.youtube.com/watch?v=y6vYaBZB1u0&t=65s) · [Spaceflight Now · SpaceX 绕月、分级与船底图](https://spaceflightnow.com/2018/09/18/japanese-billionaire-reserves-moon-flight-with-spacex/) · [TechCrunch · 尺寸与支腿](https://techcrunch.com/2018/09/19/18-new-details-about-elon-musks-redesigned-moon-bound-big-fing-rocket/) · [Space.com · 2017 与 2018 两版](https://www.space.com/41901-spacex-bfr-mars-spaceship-rocket-design-changes.html) · [Live Science · 当年各机位](https://www.livescience.com/63605-spacex-mars-colonization-architecture-bfr-images.html)

取 2018 年 9 月发布的绕月载人构型。整箭高 118 m，筒径 9 m，按飞船长 55 m 从着陆脚最低点量至鼻尖。与上年阿德莱德版分开建模。对照整箭侧视和绕月俯视图检查前翼、六排窄窗、带三角分格的观景窗和深灰腹面。背部固定支腿、两片活动尾翼均有圆形脚垫，尾舱图上七个等径喷口按一中六外布置。点「船底」分开查看，下载文件保留整箭姿态。

此为未建成的历史方案。依据示意图将着陆脚和级间段的轴向重叠估作 4.6 m，一级含级间段约 67.6 m，脚垫中心距轴线约 10.2 m。图上可见的扇形盖板分作十二块，窗格、铰链和舱盖锁扣按图近似。一级沿用 31 台发动机的展示排布，前后翼按发布会姿态固定，不模拟飞行。

## 第一代货运龙飞船 · COTS 2+ 在轨构型

[查看模型](https://3d-studio-hazel.vercel.app/#models/dragon-1) · [SpaceX · NASA 收录的 COTS 2 手册，第 29–30 页](https://www.nasa.gov/wp-content/uploads/2015/06/649910main_cots2_presskit_051412.pdf#page=29) · [在轨全貌](https://commons.wikimedia.org/wiki/File:COTS2Dragon.6.jpg) · [ISS031-E-071140 · 抓取装置与太阳翼](https://commons.wikimedia.org/wiki/File:SpaceX_Dragon_C2%2B_vehicle_approaches_ISS_%28ISS031-E-071140%29.jpg) · [舱口隔热毯与停靠环](https://commons.wikimedia.org/wiki/File:COTS2Dragon_CBM.jpg) · [ISS 进近](https://commons.wikimedia.org/wiki/File:ISS-31_SpaceX_Dragon_commercial_cargo_craft_approaches_the_ISS.jpg) · [迎光侧面](https://commons.wikimedia.org/wiki/File:COTS2Dragon.2..jpg) · [ISS031-E-071199 · 抓取后](https://commons.wikimedia.org/wiki/File:SpaceX_Dragon_C2%2B_during_ISS_grapple_ops_%28ISS031-E-071199%29.jpg) · [停靠前](https://commons.wikimedia.org/wiki/File:ISS-31_SpaceX_Dragon_spacecraft_is_grappled_by_Canadarm2.jpg) · [maxon · 太阳翼与仪器舱门](https://maxonmotoraust.wordpress.com/2012/07/12/maxon-motors-fly-into-outer-space-on-board-the-dragon-spacecraft/)

以 2012 年 5 月 25 日接近国际空间站时的 COTS 2+ 为准。发射阶段的整流鼻罩和两侧太阳翼护罩已脱落，舱顶外露的是被动式公共停靠机构，正面是给机械臂用的抓取装置。发射状态见[猎鹰 9 号 v1.0](https://3d-studio-hazel.vercel.app/#models/falcon-9-v1-0)。任务手册列出返回舱含鼻罩高 4.4 m，尾舱高 2.8 m，两段直径均为 3.66 m，翼展 16.5 m。去罩后的在轨总长按照片重建为约 6 m。

对照空间站斜视、正面、停靠环和抓取照片检查轮廓、仪器舱开口、三爪式抓取点、四组共 18 个姿控喷口和八块光伏板。电池片、金色连接带、折叠铰链和隔热毯褶皱均为实际网格。查看器可沿翼根转轴将两翼转动 54°，仅供观察。板宽、栅格数量、蒙皮厚度、隔热毯纹路、边框与货舱内衬按照片估算，未建模加压舱内部或任务载荷。

## 载人龙飞船 · Demo-2 奋进号

[查看模型](https://3d-studio-hazel.vercel.app/#models/crew-dragon) · [SpaceX · 龙飞船](https://www.spacex.com/vehicles/dragon/) · [整船轮廓](https://www.spacex.com/assets/images/vehicles/dragon/DragonTrunk_Lines_Desktop.jpg) · [返回舱](https://www.spacex.com/assets/images/vehicles/dragon/Dragon_Render_Desktop.png) · [非加压舱](https://www.spacex.com/assets/images/vehicles/dragon/Trunk_Render_Desktop.png) · [NASA · ISS063-E-021460](https://commons.wikimedia.org/wiki/File:The_SpaceX_Crew_Dragon_approaches_the_International_Space_Station_%28iss063e021460%29.jpg) · [NASA · ISS063-E-021463](https://commons.wikimedia.org/wiki/File:The_SpaceX_Crew_Dragon_approaches_the_International_Space_Station_%28iss063e021463%29.jpg) · [NASA · ISS063-E-021563](https://commons.wikimedia.org/wiki/File:The_SpaceX_Crew_Dragon_as_it_approached_the_International_Space_Station_%28iss063e021563%29.jpg) · [SpaceX · Demo-2 发射台近照](https://www.spacex.com/assets/images/vehicles/dragon/DRAGON_DM2_LC39A_3840x2560.jpg) · [逃逸口轮廓](https://www.spacex.com/assets/images/vehicles/dragon/DragonEscape_Desktop.png) · [Draco 外形](https://www.spacex.com/assets/images/vehicles/dragon/DragonDraco_Desktop.png) · [Demo-2 资料第 21 页](https://spacex.com.pl/files/2020-05/crew-demo-2-press-kit.pdf#page=21) · [NASA · 奋进号后续任务对接近照](https://commons.wikimedia.org/wiki/File:The_SpaceX_Crew_Dragon_Endeavour_approaches_the_International_Space_Station_%28iss065e002661%29.jpg)

以 2020 年 Demo-2 任务的奋进号 C206 为基准。全高 8.1 m，官网标称直径 4 m。由官网正投影视图量取鼻罩至舱底的轮廓截面，按图估测尾舱高约 3.60 m、两侧翼尖间约 4.94 m。舱底分界、鼻罩接缝和尾翼均以闭罩状态为量取基准。按发射台和交会照片补上四条隆起的肩线、带弧形凹口的四组双联逃逸口罩、两侧椭圆舷窗及轴向舱盖圆窗。白色散热面与深蓝色太阳能板各占半圈。太阳能板用 20 组共享网格的弧面条带表示，电池片分格数为视觉近似。

在「对接环」机位会沿后侧铰链打开鼻罩，亦可用「关闭鼻罩」复位。红褐色密封圈内有三片导向板、舱盖及四处凹入的前向喷口。侧壁另有四组三孔，合计 16 处 Draco。用射线检查开口深度及肩线起伏，另外检查开闭时的铰链位置和五组视窗下的取景。可下载的 GLB 和加入场景的实例均保持闭罩。

对照发射台侧照、官网正视图、ISS063-E-021563 近轴向交会照及同一飞船在 Crew-2 期间的对接近照，检查灰模高光和局部遮挡。修正逃逸口折线、曲面分缝中断及闭罩时的支架穿透。开罩角度约 118°，外罩、紧固件、标识、对接机构、翼根与非加压舱内部按照片示意。未包含任务货物、座舱内部或可工作的逃逸系统。由 Blender MCP 重建外观并以脚本复现。

## 货运龙飞船二代 · CRS-22 与首对 iROSA

[查看模型](https://3d-studio-hazel.vercel.app/#models/cargo-dragon) · [NASA · CRS-22 概览及正面图](https://www.nasa.gov/wp-content/uploads/2021/05/spacex_crs-22_mision_overview_high_res.pdf#page=2) · [SpaceX · 龙飞船](https://www.spacex.com/vehicles/dragon/) · [SpaceX · CRS-22](https://www.spacex.com/assets/images/vehicles/dragon/DRAGON_CRS-22_3840x2560_Desktop.jpg) · [NASA · ISS065-E-086819](https://www.nasa.gov/image-article/spacex-cargo-dragon-approaches-space-station-5/) · [发射台侧面](https://commons.wikimedia.org/wiki/File:SpaceX_CRS-22_Prepared_for_Launch_%28KSC-20210602-PH-SPX01_0006%29.jpg) · [NASA · iROSA 装舱照](https://commons.wikimedia.org/wiki/File:ISS_Roll-Out_Solar_Array_kit_1_in_CRS-22_trunk_%28KSC-20210520-PH-SPX01_0001%29.jpg) · [NASA · 取出载荷](https://www.nasa.gov/blogs/spacestation/2021/06/10/robotics-prepping-station-for-upcoming-solar-array-spacewalks/) · [C209 飞行记录](https://space.skyrocket.de/doc_sdat/dragon-v2c.htm) · [与载人版外观差异](https://everydayastronaut.com/crs-21/) · [NASA · 在轨展开示意第 7、8 页](https://ntrs.nasa.gov/api/citations/20190032191/downloads/20190032191.pdf#page=7)

以 2021 年 6 月的 CRS-22 任务为准。NASA 任务概览给出整船高 8.1 m、标称直径 4 m，正视图标出非加压舱所载的空间站太阳翼。按 KSC-20210602-PH-SPX01 0006 的侧视轮廓重做长凹槽和两侧覆盖板，去掉载人版的逃逸口、侧舷窗和前后两片翼。尾舱保留两侧的翼、半周光伏板和白色散热面。两侧翼尖之间按照片估算为 4.94 m。对照 ISS065-E-086819 检查开罩后的尾翼方向、姿控喷口和对接端。

载荷按 KSC-20210520-PH-SPX01 0001 装舱照与 NASA 展示图制作。每副 iROSA 在中间折叠，共四段卷筒，上下叠放在同一托架上。根据照片表现绑带、白色端罩、支点、抓取靶和部分隔热毯。选择「舱内载荷」和「固定带」从尾舱开口观察。「对接环」打开鼻罩，下载与放入发射基地的版本仍为闭罩状态。

用正视、侧视、尾舱、交会机位的材质图、灰模和局部图检查轮廓，修正舱底上方的外鼓。测试在 17 层高度采样外轮廓、检查 16 处喷口凹入、卷筒相对于内衬的位置以及开闭罩时载荷不动。任务搭载的卷筒直径、绑带数量、托架、内衬、开罩角度、接口与涂装均为外观估计。未建加压舱内部、展开机构或完整线束。

## 红龙火星着陆器 · 2015 年火星概念图

[查看模型](https://3d-studio-hazel.vercel.app/#models/red-dragon) · [SpaceX · 下降](https://www.flickr.com/photos/spacex/21424800115/) · [SpaceX · 落地](https://www.flickr.com/photos/spacex/21236949258/) · [SpaceX · 进入火星大气](https://www.flickr.com/photos/spacex/20802083424/) · [SpaceX · 巡航侧视](https://www.flickr.com/photos/spacex/21236738100/) · [FAA 2014 年鉴第 75 页](https://www.faa.gov/about/office_org/headquarters_offices/ast/media/faa_annual_compendium_2014.pdf#page=75) · [2016 年任务方案](https://spaceflightnow.com/2016/04/27/spacex-announces-plan-to-send-mission-to-mars-in-2018/) · [2017 年方案调整](https://spaceflightnow.com/2017/07/19/propulsive-landings-nixed-from-spacexs-dragon-spaceship/)

以 SpaceX 于 2015 年发布的“Dragon to Mars”效果图为准，作为随后红龙火星任务的外观参考。历史方案未飞行。按 FAA 年鉴所载同时期 Dragon 的 3.7 m 直径定标，依据落地视图估计从圆形脚垫到鼻尖为 4.62 m。年鉴中的 6.1 m 长度包含尾舱，未用于着陆构型。以 35° 斜前方对照落地轮廓，从低角度对照下降图，再将收腿状态转到巡航图中的横向姿态。

通过 Blender MCP 重建圆顶、收腰侧壁、四个深色梯形凹舱、八个大喷口、三扇前窗及两侧舷窗。短支腿分组可动，选择「支腿」或「热盾」后切换「收起支腿」可对比脚垫与底部凹座。下载和加入场景的版本为落地状态。灰模和高光特写用于调整窗框、弧形分缝与喷口边沿，测试核对着地点、收腿后的环口高度、独立舱体及不同视窗中的完整外形。

原图未标注尺寸。侧舱深度、舷窗尺寸、小孔分布、熏痕、隔热盾分块及约 0.34 m 的支腿位移均为外观估计。无货舱内部、巡航段服务舱或可工作的着陆系统。

## Dragon XL 近月货船 · Gateway 补给方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/dragon-xl) · [NASA · SpaceX 2020 年分离图](https://www.nasa.gov/news-release/nasa-awards-artemis-contract-for-gateway-logistics-services/) · [NASA · 近月交会和停靠图](https://www.nasa.gov/gateway-deep-space-logistics/about-gateway-deep-space-logistics/) · [NASA · 月球与火星架构定义图 3-6](https://www.nasa.gov/wp-content/uploads/2024/12/esdmd-001-add-rev-b.pdf#page=103) · [NASA · 对接界面图 10.2-2](https://ntrs.nasa.gov/api/citations/20220004016/downloads/Section%2010.2%20Docking%20System%20Standardization%20Final%20June%2027%202022.pdf#page=6)

按 2020 年 SpaceX 的分离插图重建，尾部参照 NASA 的近月交会图。NASA 架构文件图 3-6 也以该分离图展示 Dragon XL。图中没有标注整船尺寸。以 NASA 对接文献图 10.2-2 所示的 1.42 m 环径作为量尺，假定它对应正面暗环外沿，图中该环与筒身的长轴之比约为 0.39。由此估计筒身直径 3.65 m。在停靠侧视图中量取前端、两道银色包覆带、筒身和尾部载荷的位置，总长估计 8.4 m。用前端和翼尖的投影校对透视关系，选取展开翼展 16.8 m。这些值用于统一场景比例，图中可见的环与标准图的对应关系也有不确定性。

在 Blender MCP 中重建三瓣对接端、四个开口、抓取点、四处三联喷口、褶皱状金属隔热毯和三座尾部载荷架。两翼共八块板，按近景表现 3,072 片切角光伏电池。翼间铰链与翼根的固定支架分组。选择「旋转太阳翼」可围绕两个翼轴观察受光面和背板，检查姿态只用于浏览。分离和交会两组灰模与材质图采用各自相同的透视机位，另从侧视、对接端、尾部和翼轴处确认局部遮挡。

调整了第一版过长的两翼、外露的支撑端头和从后方看靠近一侧翼根的分体货箱。测试检查前脸开口的射线深度、两翼转轴与地面间隙、转动前后的舱身位置及不同宽度的取景。端面轮廓、喷口数量与朝向、载荷形状、褶皱和电池片布置按效果图近似，两幅插图的细节并不完全一致。未包含内部载荷、空间站或发射级。

## Dragon V2 七座展示舱 · 2014 年霍桑发布会

[查看模型](https://3d-studio-hazel.vercel.app/#models/dragon-v2) · [NASA Kennedy · 从舱门看舱内](https://www.flickr.com/photos/nasakennedy/14369943206/) · [Spaceflight Now · 2014 年 5 月展示现场](https://www.spaceflightnow.com/news/n1405/30dragonv2photos/) · [FAA 2014 年鉴第 75 页](https://www.faa.gov/about/office_org/headquarters_offices/ast/media/faa_annual_compendium_2014.pdf#page=75) · [Spaceflight Now · 发布报道](https://spaceflightnow.com/news/n1405/29dragonv2/)

以 SpaceX 在霍桑总部于 2014 年 5 月 29 日揭幕的实体展示舱为准。FAA 的年度报告给出 3.7 m 标称直径。通过媒体前侧照中的舷窗、罩口、裙边和地面支点估计整舱高 4.54 m，包含四只外斜支脚。外形沿用早期龙飞船的曲面构造方法，单独拟合洁白壳体、圆角侧舱、金色舷窗、紫色翼龙图案、服务面板及深色圆腹。没有尾舱。

按 NASA 从敞开舱门拍摄的照片和现场内景，布置上层四座、下层三座、肩带、脚托、金属菱格内衬、两侧照明环及悬吊仪表。进入「座舱」时，两侧抬杆带着窗门上移约 0.91 m，镜头进入舱内，按视窗宽高比调节视角。选择「舱门」可从外侧观察，切换「关闭舱门」可还原展示前的外形。下载与放入场景的 GLB 保持闭门状态。

通过 Blender MCP 重建并以脚本复现。按发布会斜前方、NASA 舱口和舱内视角对照灰模、材质及局部图。修复内衬封住门洞、上层脚托遮住下排等问题。测试覆盖开闭门的射线交点、窗门方向、五种窗口尺寸下七张座椅和仪表的投影和舱内发光强度。展示舱后侧、支架、门板行程、线缆、屏幕图形与涂装细节均为照片估计。未建入舱梯、展台、飞行系统或实际可用的仪表。

## DragonFly · 2015 年 11 月悬停试验舱

[查看模型](https://3d-studio-hazel.vercel.app/#models/dragonfly) · [SpaceX · 2015 年 11 月悬停试验](https://www.youtube.com/watch?v=07Pm8ZY0XJI) · [SpaceX · 仰视吊点与舱底](https://www.flickr.com/photos/spacex/24444570671/) · [SpaceX · 悬停侧面](https://www.flickr.com/photos/spacex/24159153709/) · [FAA · DragonFly 环评，附录公开参照尺寸](https://www.faa.gov/about/office_org/headquarters_offices/ast/media/dragonfly_final_ea_sm.pdf#page=97) · [FAA · 试验构型定义](https://www.faa.gov/about/office_org/headquarters_offices/ast/media/dragonfly_final_ea_sm.pdf#page=24)

以 2015 年 11 月麦格雷戈悬停试验为时间点。FAA 环评 2.1.1 节的试验计划包括有无尾舱、不同支腿数等选择。附录表列出标称直径 3.7 m 和含尾舱高 7.2 m。这里只借用直径作为比例参照。用两张照片的舱底两端、舱顶包覆、舷窗中心及喷口舱上沿定比例，估计含吊点高 4.34 m。起重机、吊索、地面设施与尾焰都留在展示范围外。

四组内凹开口各有两个独立的斜向口缘与暗色内壁。壳体另开十二个小凹孔和五个椭圆窗位。前方中央窗面用几何褶皱模拟照片中的不规则金色高光，另四个窗位用琥珀色反射表现点火瞬间。颜色、吊点轮廓、背向接缝与底部接头仅按外观估计，无法据此确定真实材料或内部机构。

在约 119° 侧后方对比同机位灰模与材质，并在 56° 仰视复看双喷口、顶盖和舱底。网页提供八个机位。测试从导出文件向五个窗位和八个喷口投射射线，检查可视面和内凹深度。

## 2015 年龙飞船发射台逃逸试验器

[查看模型](https://3d-studio-hazel.vercel.app/#models/dragon-pad-abort) · [SpaceX · 发射台近照](https://www.flickr.com/photos/spacex/16816836903/) · [SpaceX · 离台仰视](https://www.flickr.com/photos/spacex/16814592054/) · [SpaceX · 尾舱分离后](https://www.flickr.com/photos/spacex/17437107505/) · [NASA · 2015 年 5 月 6 日试验](https://www.nasa.gov/news-release/spacex-demonstrates-astronaut-escape-system-for-crew-dragon-spacecraft-2/) · [AmericaSpace · 飞行侧面](https://www.americaspace.com/2015/05/06/spacex-successfully-completes-rapid-pad-abort-test-from-cape-canaveral/) · [FAA · Dragon 参照直径](https://www.faa.gov/about/office_org/headquarters_offices/ast/media/dragonfly_final_ea_sm.pdf#page=97)

按 2015 年 5 月 6 日 SLC-40 发射台试验外观制作。以 NASA 试验记录核对八个 SuperDraco 喷口、无动力尾舱和分离过程。将标称 3.7 m 直径作为参照，用发射台照片中的窗心、接合环和稳定翼根部定位，估计从尾舱下沿至圆顶高约 7.4 m，翼尖宽约 4.78 m。排除发射平台、地面管线、喷焰和降落伞。

建模保留起飞前的深色窗面、浅色贴片、两个外接插口、圆顶与跨接件，并单独制作了白色四翼尾舱。背面缺少同等清晰度的特写，贴片范围及连接件按可见区域补齐。分离照中尾舱下口处于暗部，内衬、加强圈和接头仅为示意。

用约 28° 方位、仰视约 15° 的机位检查灰模与反射，另按飞行侧照复核稳定翼轮廓。选择「舱底」后，舱体上移 6.35 m 便于检视，尾舱留在原位。检查五种画布尺寸下的展开、合拢及舱底构图，并确认镜头在两段之间。下载文件保持合拢状态。

## Inspiration4 · 观景穹顶版坚韧号

[查看模型](https://3d-studio-hazel.vercel.app/#models/dragon-cupola) · [SpaceX · Inspiration4](https://www.spacex.com/launches/inspiration4/) · [Time · 2021 年 7 月穹顶尺寸](https://time.com/6081857/bezos-branson-inspiration4/) · [Space.com · 穹顶与训练装置](https://www.space.com/spacex-dragon-cupola-inspiration4-private-spaceflight) · [Space.com · SpaceX 轨道镜头](https://www.space.com/spacex-inspiration4-cupola-view-of-earth) · [SpaceX · 龙飞船](https://www.spacex.com/vehicles/dragon/)

以 2021 年 9 月的 Inspiration4 任务为准，沿用载人龙飞船标称高 8.1 m、直径 4 m。根据 SpaceX 登船桥一侧的实拍调整两道长棱、中央凹槽、下方三角形盖板、侧面光学开口和数字 4 标识。外壳背向照片的一面根据可见侧推定。

移除对接用的三片导向结构，按 Time 同期报道将透明穹顶定为直径 1.17 m、弧高 0.46 m 的球冠。用 SpaceX 在轨镜头核对压环外形，用训练图对照深色侧垫。压环、衬垫、下方舱盖与内部材料为外观估计。玻璃使用适于网页的透明材质，未模拟玻璃叠层和实际折射。

用发射台侧视和开罩三分之四视角对比灰模与反射，再从鼻罩附近检查穹顶。网页点「穹顶」会翻开鼻罩，下载时鼻罩合拢。测试读取打包后的网格，检查窗宽、弧高、透明度和开闭遮挡。以球冠所在球面作保守检查，从 0° 到 118° 每隔 2° 测一次鼻罩三角面间隙。开度和间距均为展示设置。

## 北极星黎明 · 坚韧号出舱构型

[查看模型](https://3d-studio-hazel.vercel.app/#models/dragon-polaris) · [SpaceX · 北极星黎明](https://www.spacex.com/launches/polarisdawn) · [SpaceX · 出舱演示](https://www.youtube.com/watch?v=zgN373ZDtJg) · [实拍开舱镜头](https://www.youtube.com/watch?v=-TkUIlYIXyQ) · [Spaceflight Now · 两次出舱](https://spaceflightnow.com/2024/09/12/first-non-government-spacewalk-goes-off-without-a-hitch-for-polaris-dawn-crew/) · [Space.com · 改装说明及插图](https://www.space.com/spacex-crew-dragon-modified-polaris-dawn-spacewalk) · [SpaceX · 龙飞船](https://www.spacex.com/vehicles/dragon/) · [分离后的尾舱](https://www.youtube.com/watch?v=RbRpwhQxAl4#t=31s)

按 2024 年 9 月北极星黎明任务复原坚韧号 C207。以 SpaceX 给出的 8.1 m 高和标称直径 4 m 定比例。保留舱体、四片尾翼和鼻罩，换成开放式舱口。按鼻罩机位的外部实拍核对 Skywalker 两侧扶手、回弯和前方跨桥。依据舱内开门镜头制作环形内衬、双侧踏板、内翻圆盖和后方手柄。只表现入口周围可见部分，舱内深处用暗面收口。

「出舱口」和「舱内」会同时打开两个部件。鼻罩外翻 118°，圆盖绕独立转轴向舱内侧转 107°。下载文件保留关合位置。角度、扶手截面、踏板和舱内衬板尺寸按画面估算。资料确认激光通信设备装在尾舱中，分离视频不能确定其准确位置和外形。「终端」展示的是示意性光学头、壳体和支架。

按公开斜俯视构图复核舱体比例，再以同机位灰模和反射检查舱口边缘，补查鼻罩附近、舱内仰视和舱底。对网页 GLB 从舱内中心及外围十二点投射射线，核对关盖时的遮挡和开盖后的视野。

## 国际空间站离轨龙飞船 · USDV

[查看模型](https://3d-studio-hazel.vercel.app/#models/dragon-usdv) · [NASA · 离轨飞行器概览](https://www.nasa.gov/wp-content/uploads/2025/06/usdv-vignette-op.pdf#page=1) · [Spaceflight Now · SpaceX 方案全图](https://spaceflightnow.com/2024/07/18/nasa-plans-for-space-stations-demise-with-new-spacex-deorbit-vehicle/) · [Space.com · 尾舱比例](https://www.space.com/spacex-dragon-iss-deorbit-vehicle-design-revealed) · [SpacePolicyOnline · 喷口数量](https://spacepolicyonline.com/news/nasa-iss-deorbit-vehicle-will-cost-1-5-billion-but-its-essential/) · [GAO · 项目进度](https://files.gao.gov/reports/GAO-26-108556/index.html)

取 2024 年 7 月公布的对接方案。NASA 文件右侧插图与 Spaceflight Now 刊载的 SpaceX 图像为同一构图。以货运龙飞船的舱底、舷侧小孔、对接环、服务舱边界和翼根为定位点，匹配约 74° 方位、−4° 俯仰、−98° 画面转角的视图。采用发布会提到的约两倍尾舱尺度，把服务舱外壳估为 7.2 m，含喷口和对接环的总长约 11.1 m。只展示对接状态的飞船，省略空间站、鼻罩和尾焰。

舱段保留四个前向和十二个侧向 Draco，在服务舱底部另建三十个喷口。公开图只能看清边缘的一部分，沿圆周重复的具体排布、底板、壳体分缝与支点均为推定。按背面可见的四列色块和交叉折架建两翼。近侧翼尖在画面外，以可见翼面宽度、远端投影和透视估算总翼展 22.4 m。两翼共 128 块分板、5,120 片带切角的电池属于外观细节。GAO 报告提及后续方案仍在评估太阳翼设计，不能把模型尺寸当作定型参数。

对同一机位的灰模、材质和翼面背架做比对，近看接头、对接环与三十个开口。加载导出的 GLB 后，测试逐一比对喷口边缘和内腔的可视深度、两翼绕轴旋转 54° 后的支点和间隙，并检查移动端的翼尖与尾部构图。

## 星链试验星 · Tintin A / B

[查看模型](https://3d-studio-hazel.vercel.app/#models/starlink-tintin) · [SpaceX · 发射前的两颗试验星](https://www.youtube.com/watch?v=-p-PToD2URA&t=790s) · [SpaceX · 入轨后的二级视角](https://www.youtube.com/watch?v=-p-PToD2URA&t=1682s) · [SpaceX · FCC 试验说明](https://apps.fcc.gov/els/GetAtt.html?id=185534&x=.) · [Gunter’s Space Page · MicroSat 2a/2b](https://space.skyrocket.de/doc_sdat/microsat-2.htm) · [Teslarati · 部署结构推测与细节照片](https://www.teslarati.com/spacex-starlink-satellite-prototypes-unique-solar-arrays/)

2018 年 2 月随 PAZ 发射的 MicroSat-2a、2b 采用相同结构，两个名称对应一份单星模型。按 SpaceX 提交给 FCC 的试验说明第 1 页，将主箱体定为 1.1 × 0.7 × 0.7 m，两翼各 2 × 8 m。侧面实拍中的端框、黑色桁架、白色设备舱、光学头和两块错位的多边形通信面板都计入模型，估计收拢后总高 2.08 m。大圆筒、系留线等发射适配器零件不随单星展示。

以 PAZ 发射前合照两侧的星体校对框架上的六格交叉撑、面板背部放射筋、红色包边及相机附近的金色包覆，再用二级机位复核收拢方向。对照侧面灰模和材质，补看光学头、线束、折叠臂与电池片近景。面板背面的遮挡区、线缆去向、各部件用途及色泽均有推定。

「展开」和「电池片」切换到双翼展开示意，下载及场景放置保持收拢。每侧采用 32 折、五组交叉臂，活动方式仅供检视。测试按导出网格核对各段折线连接、杆长、支点和两翼展开后约 17.29 m 的含框跨度。网页按摆好的姿态合并绘制重复零件，同时保留 GLB 中独立的层级和几何。

## 星链 v0.9 原型星 · 2019 年 5 月

[查看模型](https://3d-studio-hazel.vercel.app/#models/starlink-v0-9) · [SpaceX 首发录像 6:51 与 7:36](https://www.youtube.com/watch?v=riBaVeDTEWI&t=411s) · [SpaceX 任务手册存档](https://spacex.com.pl/files/2019-05/starlink-1-press-kit.pdf) · [首发装配](https://spaceflightnow.com/2019/05/15/spacex-releases-new-details-on-starlink-satellite-design/) · [单翼展开图](https://spaceflightnow.com/2019/05/24/spacexs-first-60-starlink-broadband-satellites-deployed-in-orbit/) · [早期星体对地面参考](https://www.teslarati.com/spacex-starlink-satellite-upgrade-more-bandwidth-more-beams/) · [NASA SCAF 第 27 页](https://ntrs.nasa.gov/api/citations/20260002029/downloads/SCAF_2026.pdf#page=27)

以 2019 年 5 月首批 60 颗中的一颗为对象。SpaceX 首发资料给出的质量约 227 kg，采用单翼和氪霍尔推进器。NASA 的轨道环境研究合并估计了 v0.9 与 v1.0 的尺寸，本版取 2.8 × 1.3 × 0.22 m 的星体参考包络及 8.1 × 2.8 m 翼面。全伸时连支架总高约 8.49 m，星敏感器遮光筒突出机身后总宽约 2.90 m，反射面也会高出星体。

根据首发在轨示意图的翼尖、翼根和星体角点配准透视相机，比较同机位灰模、金属反光与主轮廓。再参考发射堆叠与分离画面，检查台阶状甲板、三处外露接口、侧边碟面及环形推进器口。首发对地面缺少正视特写，四块天线的轮廓和位置借鉴了同期公开图。设备外罩、反射面底座、线束、铰链和电池片分布均按视觉需要推定。

默认下载和场景放置采用全展姿态。「半展」模拟直播中相邻翼板交替折叠的瞬间，12 段分别转动，投影高度约 4.05 m。测试核对各段实际长度、每一折的连接位置、推进器环槽深度和星体间隙。该姿态仅供观察。

## 星链 v1.0 量产星 · 2019 年 11 月

[查看模型](https://3d-studio-hazel.vercel.app/#models/starlink-v1) · [SpaceX 量产首发 1:16:20](https://www.youtube.com/watch?v=pIDuv0Ta0XQ&t=4580s) · [2019 年 11 月手册存档](https://spacex.com.pl/files/2019-11/starlink-2-press-kit.pdf) · [早期对地面与堆叠](https://www.teslarati.com/spacex-starlink-satellite-upgrade-more-bandwidth-more-beams/) · [SpaceX 对照图及研究图 6](https://iopscience.iop.org/article/10.1088/1538-3873/acf40c/pdf#page=10) · [升轨形态](https://spaceflightnow.com/2020/04/28/spacex-to-debut-satellite-dimming-sunshade-on-starlink-launch-next-month/) · [SpaceX 减光说明第 3–4 页](https://www.starlink.com/public-files/BrightnessMitigationBestPracticesSatelliteOperators.pdf#page=3) · [NASA SCAF 第 27 页](https://ntrs.nasa.gov/api/citations/20260002029/downloads/SCAF_2026.pdf#page=27)

本款是 2019 年 11 月的首批量产构型。与 5 月的 v0.9 相比，任务说明中增列了 Ka 频段。外形参照 SpaceX 的星体图、发射堆叠和分离实拍。NASA 合并估算的星体约 2.8 × 1.3 × 0.22 m，翼宽约 2.8 m，翼长约 8.1 m。模型连同两端伸出的碟面及馈源约宽 3.18 m，在轨状态估计高 8.39 m。

以四块白色天线的边界、星体缺口和外露接口为依据，对齐 SpaceX 示意图检查灰模、铝合金反光和设备盖板。三块相控阵偏向一端，余下一块靠近双光学头。分离实拍中可见的端部碟面也保留在模型上。碟面指向、光学器件的用途、设备面布线和铰链按照片与同代产品推定，电池间的浅色衬底参考 SpaceX 的减光说明。

默认竖翼对应工作姿态，切换「平展」可观察升轨时的轮廓，90° 仅为示意角度。测试测量两种姿态下的翼面和转轴，从下方投射检测线核对四块白色天线，并检查支撑杆未穿出碟面。

## 星链 DarkSat 减光试验星 · STARLINK-1130

[查看模型](https://3d-studio-hazel.vercel.app/#models/starlink-darksat) · [SpaceX 图 6 转载](https://iopscience.iop.org/article/10.1088/1538-3873/acf40c/pdf#page=10) · [与白色版本同机位的图示](https://skyandtelescope.org/astronomy-news/details-spacex-starlink-visorsat/) · [DARKSAT 观测论文](https://www.aanda.org/articles/aa/pdf/2021/03/aa39364-20.pdf) · [2020 年 1 月任务](https://spaceflightnow.com/2020/01/07/spacex-launches-more-starlink-satellites-tests-design-change-for-astronomers/) · [母型尺寸估计](https://ntrs.nasa.gov/api/citations/20260002029/downloads/SCAF_2026.pdf#page=27)

2020 年 1 月飞行的 STARLINK-1130 是 v1.0 的减光试件。沿用母型 2.8 × 1.3 × 0.22 m 的估计包络和 8.1 × 2.8 m 的太阳翼。本版在相同星体上增加八组可独立编辑的表层，四块对地面相控阵和两端的抛物面采用偏光滑的深色材料，部分设备罩和支架附近使用较哑的贴层，银色金属、太阳翼和铜色接口仍可见。

按 SpaceX 对照图配准同机位灰模与两种表面状态，另看碟面曲率、边框和紧固件的局部反射。贴层范围、边缘封装、颜色及粗糙度为外观推定，显示厚度为避免表面重叠而略加大。该对照不能还原轨道日照或预测观测星等。

「深色原版」与「白色对照」保持同一取景。切换时隐藏额外表层，查看下方的天线，下载和场景放置始终保留深色版本。测试在每块对地天线选三处采样，另查两副碟面，验证最先可见的材质随状态切换。

## 星链 VisorSat · 2020 年遮阳板方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/starlink-visorsat) · [SpaceX 减光说明第 3 页](https://www.starlink.com/public-files/BrightnessMitigationBestPracticesSatelliteOperators.pdf#page=3) · [SpaceX 图片与设计说明](https://skyandtelescope.org/astronomy-news/details-spacex-starlink-visorsat/) · [VisorSat 图 7](https://iopscience.iop.org/article/10.1088/1538-3873/acf40c/pdf#page=10) · [观测记录](https://iopscience.iop.org/article/10.3847/1538-3881/ac5599) · [NASA SCAF 第 27 页](https://ntrs.nasa.gov/api/citations/20260002029/downloads/SCAF_2026.pdf#page=27)

依据 SpaceX 减光说明第 3 页与《Sky & Telescope》转载原图，展示 v1.0 遮阳板方案。该类卫星中包括 2020 年的试验星 STARLINK-1436，本模型呈现公开方案的外形。中心星体和翼面沿用 NASA 估计值。用接口、长边和铰链匹配斜下方机位，估算两片遮阳板自转轴伸出约 0.46 m。两端设备托架连碟面约宽 3.57 m，全展高度约 8.78 m。

分别制作带台阶缺口和向外伸长的板面，保留四处铰接座、端部短挡板、碟面、光学头及金属包边。对照图核对背光轮廓、灰模、反光、收起后的侧视间隙与托架细节。天线表面、板材厚度、短挡板、设备背面和翼片底色有推定。没有复原射频透射或定量光学特性。

「收起」让两片遮阳板绕各自长边旋转 90°，便于观察铰链。动作仅为示意。测试检查缺口处视线、两种姿态的支点位置和收起后的净空，同时验证端架顶点都在碟形反射面的后方。

## 星链 v1.5 · 2021 年激光通信卫星

[查看模型](https://3d-studio-hazel.vercel.app/#models/starlink-v1-5) · [SpaceX 2021 年 10 月插图](https://www.teslarati.com/spacex-back-to-back-starlink-astronaut-launches-crew-3/) · [星间链路特写](https://www.teslarati.com/wp-content/uploads/2021/11/Starlink-V1.5-renders-Oct-2021-SpaceX-lasers-1-c.jpg) · [SpaceX 减光说明第 3–4 页](https://www.starlink.com/public-files/BrightnessMitigationBestPracticesSatelliteOperators.pdf#page=3) · [NASA 星体与翼面估算第 27 页](https://ntrs.nasa.gov/api/citations/20260002029/downloads/SCAF_2026.pdf#page=27) · [Starlink 2024 年报告第 32 页](https://starlink.com/public-files/starlinkProgressReport_2024.pdf#page=32)

以 2021 年 SpaceX 发布的 v1.5 插图为主，单片太阳翼约 8.1 × 2.8 m，核心星体采用 NASA 估计的 2.8 × 1.3 × 0.26 m。两端的碟面、托架、相机与光学头均伸出星体轮廓。按三处堆叠接口、四块天线边角和翼端拟合公开图机位。逐一核对外形、灰模与反光，补出长短不同的转台、带四对铰接点的背面交叉支撑和镜面膜上的阶梯缺口。

三个星间光学终端依据当年的位置和特写布置。2024 年报告只用于交叉核对数量。两道斜盖、转动支座与蓝色出光口分开制作。「偏转」旋转每组终端的两处关节，用来查看外壳与镜片。沿 19 个姿态各取三组、每组九道视线检查镜片遮挡，另检查三个堆叠接口的孔心与内缘。未模拟激光、镜面膜的光学性质或在轨跟踪。背面设备、支撑机构、终端行程与尺寸均为外观估算。

## 星链 V2 Mini · 双翼宽带卫星

[查看模型](https://3d-studio-hazel.vercel.app/#models/starlink-v2-mini) · [Starlink 卫星技术](https://starlink.com/technology) · [SpaceX 申报附件 B 第 9 页](https://planet4589.org/astro/starsim/papers/StarGen2.pdf#page=9) · [NASA SCAF 第 27 页](https://ntrs.nasa.gov/api/citations/20260002029/downloads/SCAF_2026.pdf#page=27) · [2023 年首批实物](https://spaceflightnow.com/2023/02/26/spacex-unveils-first-batch-of-larger-upgraded-starlink-satellites/) · [正面](https://starlink.com/assets-new/images/marketing/technology/technology_v2mini_primary_carousel_d.webp) · [斜下方](https://starlink.com/assets-new/images/marketing/technology/technology_v2mini_antennas_carousel_d.webp) · [全展图](https://starlink.com/assets-new/images/marketing/technology/technology_v2mini_backup_carousel_d.webp) · [光学终端](https://starlink.com/assets-new/images/marketing/technology/technology_v2mini_spacelaser_carousel_d.webp) · [星敏感器](https://starlink.com/assets-new/images/marketing/technology/technology_v2mini_startracker_carousel_d.webp) · [氩离子推进器](https://starlink.com/assets-new/images/marketing/technology/technology_v2mini_thruster_carousel_d.webp) · [反作用轮](https://starlink.com/assets-new/images/marketing/technology/technology_v2mini_reactionwheels_carousel_d.webp)

以 Starlink 技术页的 V2 Mini 宽带版示意图为外观依据。SpaceX 申报附件 B 第 9 页列出的 F9-2 中央星体为 4.1 × 2.7 m，每侧太阳翼为 12.8 × 4.1 m。核心厚度参考 NASA 估计值 0.32 m。首批发射报道给出的总跨度约 30 m。官网展开图中两片翼的内缘相距更远，图上比例与文字无法完全配平。本模型为两侧碟架和侧向设备留出净空，把翼根定在离中心约 3.19 m 处，含支架的全跨度约 32 m。此数值为建模估算。

通过两张官网图片中的四角、面板分缝和碟面中心匹配正面及斜下方视角。分别制作三面双频天线、错位检修盖、三组光学终端、反作用轮和氩离子推进器。对照灰模、反光、长圆孔与镜头特写核对轮廓。背面设备、翼根间距、桁架、4,160 片电池片及线缆分布均有推定。

「转动双翼」让两副桁架和翼面一起转过约 53°，用于查看轴套和翼面背侧。对交付网格取 101 个角度检查，转动件与固定件之间未检出相交。另检查三组镜片视线、镜面与碟架间隙、两个姿态的手机取景。未模拟工作状态、在轨姿态控制或推进性能。

## 星链手机直连卫星 · Starlink Mobile V1

[查看模型](https://3d-studio-hazel.vercel.app/#models/starlink-direct) · [SpaceX 首次短信报告第 1 页实物](https://www.starlink.com/public-files/DIRECT_TO_CELL_FIRST_TEXT_UPDATE.pdf#page=1) · [报告第 2 页相控阵尺寸](https://www.starlink.com/public-files/DIRECT_TO_CELL_FIRST_TEXT_UPDATE.pdf#page=2) · [Starlink Mobile V1 与 V2 在轨对照](https://starlink.com/assets-new/images/landing/misc/mobile_satellite_beams.webp) · [Starlink 连接示意图](https://starlink.com/assets-new/images/landing/misc/mobile_connection_diagram.webp) · [Starlink Mobile 官网](https://starlink.com/business/mobile) · [2024 年进展报告第 27 页](https://starlink.com/public-files/starlinkProgressReport_2024.pdf#page=27) · [Starlink 卫星技术](https://starlink.com/technology) · [SpaceX 申报附件 B 第 9 页](https://planet4589.org/astro/starsim/papers/StarGen2.pdf#page=9) · [NASA SCAF 第 27 页](https://ntrs.nasa.gov/api/citations/20260002029/downloads/SCAF_2026.pdf#page=27)

2024 年 1 月首批六颗直连卫星的外观重建。沿用 V2 Mini 星体与双翼。按首份短信测试报告第 2 页的 **2.7 × 2.3 米** 建立独立面板。NASA 统计表按 2.7 米见方估算额外天线面积，此处以 SpaceX 描述这批硬件的尺寸为准。通过第 1 页叠放照拟合透视，核对面板外缘、阵元错列、两处银色支座与前部轮组的相对位置。以材质反射周围的颜色，未把现场反光做成涂装。

依据照片中的周期性明暗估算出 20 对错列圆片，每对 42 加 41 片，共 1,660 片。圆片边缘、中心凹口、夹具、横轴、支座、连接线和背后模块是独立几何。阵元外形和计数仅描述模型。阵列真实电气设计、背面走线、背板厚度和具体连接方式未公开。默认显示官网 V1 在轨图中的外伸天线，选「收纳位置」可对照首批照片。两种状态仅改变直连天线及其支臂，太阳翼、侧向碟形天线和光学头都保持展开。端部方位参照连接示意图中分块较多的一端，双支臂结构及间距为外观估算。两幅图没有给出连续运动路径。面板移开 1.72 米仅用于拆解观察，与真实飞行姿态独立。

用同一台透视相机检查彩色、灰模和原图，另按官网在轨对照图检查轮廓和双支臂，查看掠射角、圆片、挂点与面板背面。对最终 GLB 进行 101 个位置的面板拆分检查，未发现与星体相交。网页按几何和材质合批，保留可独立修改的面板、装配支座和二十对阵列行。

## 星链 V3 · 第三代宽带卫星

[查看模型](https://3d-studio-hazel.vercel.app/#models/starlink-v3) · [Starlink V3 技术说明](https://starlink.com/updates/starlink-version-3-satellites) · [官网旋转演示](https://starlink.com/assets-new/images/marketing/starlink-version-3-satellites/scroll-story-scrub.webp) · [官网宽幅图](https://starlink.com/assets-new/images/marketing/starlink-version-3-satellites/Starlink_V3_Banner_03.webp) · [2025 年进展报告第 72 页](https://starlink.com/public-files/starlinkProgressReport_2025.pdf#page=72) · [星舰第十四次飞行任务](https://www.spacex.com/launches/starship-flight-14/)

依据 Starlink 技术页重建星舰发射的 V3 宽带卫星。三组相控阵沿中梁布置，星体两端各有三个激光终端。四面四频段回传天线分别装在弧形支臂上。每侧太阳翼由四条 19 米长的电池毯拼接，按官网图中可见的格缝细分为 32 段。八条电池毯共绘制 4,096 片电池和各自的导电线。网页合批相同网格，独立保留四个天线转轴。

取官网旋转图的第 1、781 和 1,802 帧，用每条 19 米长的电池毯作尺度参照，对齐双翼端点与星体角点。三个机位估算得到星体约 5 × 2.6 米、太阳翼各约 2.5 米宽、总展幅约 45.56 米。这些是图示比例，具体飞行批次可能不同。用年度报告斜视图复查臂根、纵梁和侧板。背面屏蔽件、支架截面、镜头、接插件及电池分格按外观近似。偏转约 29° 仅用于观察背肋和轴套。

同一机位分别检查成品 GLB 的灰模和金属反射，另看六个光学口、翼根、端部和背面。逐个从正前方投射视线，六条射线首先命中各自的镜片。以 101 个角度取样检查回传天线偏转，未发现与固定件相交。

## 星链手机直连卫星 V2 · 2025 年报方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/starlink-mobile-2) · [Starlink 2025 年进展报告第 73 页](https://starlink.com/public-files/starlinkProgressReport_2025.pdf#page=73) · [Starlink Mobile 名称与代际](https://starlink.com/business/mobile) · [官网 V1 与 V2 对比示意图](https://starlink.com/assets-new/images/landing/misc/mobile_satellite_beams.webp) · [SpaceX 申报附件 B 第 9 页的 F9-2 级别尺寸](https://planet4589.org/astro/starsim/papers/StarGen2.pdf#page=9)

重建 Starlink 2025 年报的下一代手机直连卫星，沿用官网 Starlink Mobile V2 名称。年报太阳翼朝向镜头，可辨认出一侧的浅碟、纵梁、太阳翼菱形支臂和双桁架支撑的外伸阵列。官网 V1 与 V2 的波束示意图中还能看到不同的碟面与阵列布局。本条目专指年报图里的方案，无法据此确定最终量产硬件。

年报没有提供尺寸标尺。借用 SpaceX 申报附件中 F9-2 的 **2.7 × 4.1 米** 作为星体外形的估算基准，用两种放大倍率核对同一幅效果图中的星体四角、桁架、外伸阵列边界、翼根和翼尖。模型中外伸阵列主体约 2.81 × 2.70 米，太阳翼每侧约 10.9 × 3.25 米，翼展约 29.2 米。上述数值均为模型比例假设，不能由图像推定真实的绝对尺度。

按明暗分段做出每翼十五排、四列的电池板，保留转轴、菱形支臂、分区边缘和导带。面板背后的五列分区与两条外伸桁架可单独检查。碟形天线由曲面、压边、盖板和安装座组成。端部设备的用途、遮挡的背面、紧固件、走线、1,600 个圆片及 3,600 片光伏单元的细节为外观近似。网页可对照双翼扭转约 46° 后的翼根，转角仅用于展示。对导出的 GLB 核查了原机位、灰模、反射、整星及端部特写，抽查 101 个角度，未发现双翼与固定部件穿插。

## 星链 V2 全尺寸方案 · 2022 年星舰载荷

[查看模型](https://3d-studio-hazel.vercel.app/#models/starlink-v2) · [SpaceX 申报附件 B 第 9 页（存档）](https://planet4589.org/astro/starsim/papers/StarGen2.pdf#page=9) · [Starlink 2023 年报第 46 页](https://starlink.com/public-files/starlinkProgressReport_2023.pdf#page=46) · [SpaceX 第二代卫星说明](https://www.starlink.com/public-files/Gen2StarlinkSatellites.pdf) · [Starbase 车间及端部实拍汇编](https://ringwatchers.com/article/ship-pez-dispenser) · [NASASpaceflight 2022 年 11 月叠放实拍](https://www.youtube.com/watch?v=lZ02CSXVNFg&t=211s) · [2022 年星舰释放演示片段（转载）](https://www.youtube.com/watch?v=h6oZT-giy0A)

以 SpaceX 2022 年提交的第二代星链附件 B 第 9 页中 **Starship** 一栏定标。星体 6.4 × 2.7 米，两翼各 20.2 × 6.36 米。2023 年进展报告明确区分全尺寸方案和猎鹰 9 发射的 V2 Mini。此处还原当年的星舰载荷方案，实际发射的 V3 另有条目。含两端支座的总长约 7.12 米，含伸出支臂的翼展约 46.4 米，均为模型估算。

默认展示收纳外形。按 2022 年 Starbase 车间照片拟合透视，核对黑色纵梁、圆柱支点、端部滚轮、银色扇区圆盘与外侧保护盖，再与叠放实拍和当年释放演示中的轮廓比对。车间照片被遮挡的区域、圆盘用途、保护盖是否随星飞行以及背部设备均无法由公开照片确认。堆叠件的具体批次也不明，图解中推测的设备仅作为外观参照。

网页展示两个静态位置。每翼共用四十片折页，合计 12,800 片光伏单元。展开后复用原网格，支臂沿各自转轴改变角度，纵梁与外罩保持不动。折页数量、内层走向、支臂和伸展长度的细节为示意，未模拟真实释放过程。用最终 GLB 核对同机位材质、灰模、侧视、折页边缘、支座和翼根。两种姿态下的双翼均未与固定星体穿插，另检查了四处端盖净空和相邻折页间隙。

## 猎鹰 X · 2010 年三机单芯方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-x) · [2010 年原图 · The Register 转载 SpaceX 图表](https://www.theregister.com/2010/08/06/new_spacex_rocket_designs/) · [会议背景 · NASA Watch](https://nasawatch.com/2010/08/06/spacex-gives-a-preview-of-falcon-x-and-xx/) · [家族图及发动机外形示意转引](https://space.stackexchange.com/questions/35474/what-is-known-about-these-early-falcon-xx-concepts/35478)

取 Tom Markusic 在 2010 年推进会议展示的《Future Vehicles》对比图（印刷页码 12）。表中 X 的芯级直径为 6 米，一级为三台 Merlin 2。原幻灯片的旧托管地址目前已跳转，外形比对采用同期报道转载、带 0 至 400 英尺刻度的 SpaceX 正视图。按这张图的 427 像素标尺，箭高估算为 93.8 米。尾罩到约 9.6 米，深色级间段约在 39.4 至 48.1 米，扩径段始于约 66 米。上方保留约 10 米宽的罩身、两段不同斜率的罩顶和早期红色鹰徽。

这是未飞行的历史外观方案。尾罩周向数量、检修盖、背面、喷管轮廓、二级喷口与连接件均为示意。回读 GLB 后对齐图中地线、中心线和标尺，检查灰模轮廓、高光和贴字。分级只作近看，间隔经过放大。用射线检查三个喷口的开口，并投影验证总装、分级、箭底和二级近景。

## 猎鹰 X 重型 · 2010 年三芯方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-x-heavy) · [2010 年原图 · The Register 转载 SpaceX 图表](https://www.theregister.com/2010/08/06/new_spacex_rocket_designs/) · [会议背景 · NASA Watch](https://nasawatch.com/2010/08/06/spacex-gives-a-preview-of-falcon-x-and-xx/) · [家族图及发动机外形示意转引](https://space.stackexchange.com/questions/35474/what-is-known-about-these-early-falcon-xx-concepts/35478)

主芯、级间段和扩径罩沿用同图中的猎鹰 X。三枚芯级直径各 6 米，各有三台 Merlin 2。按同期对比图估算，整箭高约 93.8 米，侧芯约高 48.7 米，中心线相距约 6.56 米。侧芯的黑色环带和主芯级间段下沿对齐，白色弧形鼻锥略高于级间段上沿。侧芯表面留白，主芯上的字标保持连续。

原图没有底视图。三个三角阵列的方位、尾部凸罩周向分布、连接座、背面与上面级内部均为推测。分级后侧芯连同各自的半座移开。导出后检查正视图、灰模、反射、连接座和九个喷口，复核六个组件在总装和分级两种状态下的三角网格干涉。

## 猎鹰 XX · 2010 年 10 米芯级方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-xx) · [2010 年原图 · The Register 转载 SpaceX 图表](https://www.theregister.com/2010/08/06/new_spacex_rocket_designs/) · [会议背景 · NASA Watch](https://nasawatch.com/2010/08/06/spacex-gives-a-preview-of-falcon-x-and-xx/) · [家族图及发动机外形示意转引](https://space.stackexchange.com/questions/35474/what-is-known-about-these-early-falcon-xx-concepts/35478)

取 2010 年家族图最右列。对比表给出单根 10 米芯级和六台 Merlin 2。地线至罩顶约占 400 英尺标尺的 87%，对应约 105.5 米。沿刻度重定位深色级间段（约 58.5 至 67.5 米）、旗标、双字母鹰徽与约 94 米处的罩肩。整流罩与箭体等径，顶部采用一条连续弧线。

只还原未飞行方案的可见外形。六个喷口采用六边形排布，周向补成八个尾罩，底部中心盖、二级喷口和罩内框架用示意几何。按原图正视角核对材质和灰模，再检查侧面高光、箭底、标牌及分级间隙。

## 猎鹰 9 号 · 2010 年单机方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-9-merlin-2) · [2010 年原图 · The Register 转载 SpaceX 图表](https://www.theregister.com/2010/08/06/new_spacex_rocket_designs/) · [会议背景 · NASA Watch](https://nasawatch.com/2010/08/06/spacex-gives-a-preview-of-falcon-x-and-xx/) · [家族图及发动机外形示意转引](https://space.stackexchange.com/questions/35474/what-is-known-about-these-early-falcon-xx-concepts/35478) · [SpaceX 2009 年用户手册 · 同时代整流罩图 5-1](https://spaceflightnow.com/falcon9/001/f9guide.pdf#page=30)

参照 2010 年《Future Vehicles》中第二列。表中芯级直径 3.6 米，一级发动机为一台 Merlin 2。按标尺估算整箭高约 55.6 米。黑色级间段从约 30.9 米延伸到 37 米，下方是旗标和蓝色纵排字标。按两版转引图的旗标颜色中心校准高度。上面级保留早期红色鹰徽，整流罩借用 2009 年用户手册图 5-1 的 5.2 米直径与 13.9 米长度辅助定形。

图中方案未飞行。手册所列 Block 2 与本图一级构型不同，不能将二者等同。银色短裙的开口、喷口一侧的阶梯形附件、背面布置、二级与罩内结构均为推测。回读 GLB 验证正视图、喷口通视、外侧附件、两片罩壳与分级间隙。

## 猎鹰 9 号重型 · 2010 年三芯三机方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-9-heavy-merlin-2) · [2010 年原图 · The Register 转载 SpaceX 图表](https://www.theregister.com/2010/08/06/new_spacex_rocket_designs/) · [会议背景 · NASA Watch](https://nasawatch.com/2010/08/06/spacex-gives-a-preview-of-falcon-x-and-xx/) · [家族图及发动机外形示意转引](https://space.stackexchange.com/questions/35474/what-is-known-about-these-early-falcon-xx-concepts/35478) · [SpaceX 2009 年用户手册 · 同时代整流罩图 5-1](https://spaceflightnow.com/falcon9/001/f9guide.pdf#page=30)

取《Future Vehicles》对比图中第二枚标注 Falcon 9 Heavy 的方案。三个芯级直径均为 3.6 米，各有一台 Merlin 2。对齐主芯地线和径向中心后，按图中约 14 像素的芯级间距估成 4.01 米。两侧白色鼻锥从主芯黑色级间段的下缘开始，总高约 36.5 米。主芯保留单机版的银色整流罩和短尾裙。

没有建造飞行实物。喷口旁的附件、背面线槽、鼻锥接缝和上下连接座按外观估计，分离距离为检查而放大。分别核对侧芯鼻锥、连接座、三个独立喷口及总装和分级时的外形。

## 猎鹰 9 号 · 2010 年黑裙九机方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-9-2010-study) · [2010 年原图 · The Register 转载 SpaceX 图表](https://www.theregister.com/2010/08/06/new_spacex_rocket_designs/) · [会议背景 · NASA Watch](https://nasawatch.com/2010/08/06/spacex-gives-a-preview-of-falcon-x-and-xx/) · [家族图及发动机外形示意转引](https://space.stackexchange.com/questions/35474/what-is-known-about-these-early-falcon-xx-concepts/35478) · [SpaceX 2009 年用户手册 · 同时代整流罩图 5-1](https://spaceflightnow.com/falcon9/001/f9guide.pdf#page=30) · [SpaceX 2009 年用户手册 · 当时的九机方阵](https://spaceflightnow.com/falcon9/001/f9guide.pdf#page=11)

《Future Vehicles》对比图里最左端的 Falcon 9 是短箭体、深色下裙的九机方案，与旁边露出一只大喷口的 Merlin 2 方案不同。按图中地线、400 英尺刻度与整流罩尖端估出约 55.6 米。由下往上能看到九机方阵、四角外张的黑色裙罩、白色主段、黑色级间段和银色整流罩。

2009 年手册展示的方阵使用 Merlin 1C。这一版借用它的位置关系，发动机按 2010 年提案表示为 Merlin 1D。裙口深浅、背板和发动机细节都属于推测。对照正投影外轮廓、俯视与仰视的裙角及各喷口开口，并在网页里检查一级、上面级和两瓣整流罩的分离。

## 猎鹰 9 号重型 · 2010 年黑裙 27 机方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-9-heavy-2010-study) · [2010 年原图 · The Register 转载 SpaceX 图表](https://www.theregister.com/2010/08/06/new_spacex_rocket_designs/) · [会议背景 · NASA Watch](https://nasawatch.com/2010/08/06/spacex-gives-a-preview-of-falcon-x-and-xx/) · [家族图及发动机外形示意转引](https://space.stackexchange.com/questions/35474/what-is-known-about-these-early-falcon-xx-concepts/35478) · [SpaceX 2009 年用户手册 · 同时代整流罩图 5-1](https://spaceflightnow.com/falcon9/001/f9guide.pdf#page=30) · [SpaceX 2009 年用户手册 · 当时的九机方阵](https://spaceflightnow.com/falcon9/001/f9guide.pdf#page=11)

《Future Vehicles》图中左起第三枚绘有三只深色尾裙，对应每个芯级九台 Merlin 1D 的重型方案。按图中标尺估算高约 55.6 米。三枚直径 3.6 米的短芯沿横向排列，白色侧芯顶部约为 36.5 米。主芯有纵向字标和黑色级间段，左右各做上下两处接头。

喷口借用同期 Merlin 1C 手册图中的方阵形式。尾裙开口、背面、接头及内部零件是便于观察的外观重建。检查三组喷口的开口、展开后侧芯连接件的归属和正视轮廓，另以正下方视角比较三套尾段。

## 星链模拟载荷 · 星舰第十次飞行

[查看模型](https://3d-studio-hazel.vercel.app/#models/starlink-simulator) · [SpaceX · 星舰第十次飞行和部署时间线](https://www.spacex.com/launches/starship-flight-10) · [部署过程录像 · 19 分 21 秒侧面及 19 分 33 秒俯视](https://www.youtube.com/watch?v=drAPbG9aVS0&t=16s) · [Via Satellite · 舱内照片](https://www.satellitetoday.com/launch/2025/08/27/starships-payload-milestone-in-test-flight-gives-a-preview-of-v3-starlink-launches/) · [Starlink · 后来的第三代通信卫星](https://starlink.com/updates/starlink-version-3-satellites)

星舰第十次飞行共释放八件星链模拟载荷。这里单独重建一件，沿用金属板的分缝、贯通长槽、卷边和横肋。将舱内俯视录像 T+19:33 的外角、中缝和横梁对齐到同角度的灰模与金属材质渲染，再看 T+19:21 和 T+19:55 物体移出舱门时的侧缘和背面。两条留在舱内的平行导轨属于部署装置。

以同级星体的尺度为参考，把外廓估成约 5.2 × 3.2 米。广角畸变和遮挡会影响估算，槽孔按每半片 16 列、每列 5 处近似，接头、折边厚度、紧固件和背面结构为示意。下载文件保留单件。网页「八件堆叠」共用这一件的网格，间距为便于观察而设。

## 猎鹰 9 号 · 2011 年全回收方案

[查看模型](https://3d-studio-hazel.vercel.app/#models/falcon-reusable-2011) · [Spaceflight Now · 当年发布会](https://spaceflightnow.com/news/n1109/30spacexflyback/) · [SpaceX 演示片转载 · 一级与二级](https://www.youtube.com/watch?v=sSF81yjVbJE&t=58s) · [演示片 · 龙飞船着陆](https://www.youtube.com/watch?v=sSF81yjVbJE&t=204s) · [2012 年 COTS 2 任务手册 · 同期飞行构型尺寸](https://www.nasa.gov/wp-content/uploads/2015/06/649910main_cots2_presskit_051412.pdf)

参考 2011 年 9 月的演示动画，还原两级火箭与龙飞船先后动力返回的设想。发射时能看到黑色级间段和龙飞船两侧的护罩。展示着陆时隐藏已抛弃的鼻罩和货舱，一级、二级和返回舱共用一条地线。一级展开四组叉形支腿，二级的金褐色隔热罩在一侧延伸到箭身中段，返回舱由四只短脚支撑。

用同期 COTS 2 火箭的 48.1 米总高和 3.66 米直径确定量级。对照演示片里的发射、一级着陆、二级侧视和返回舱落地画面，检查脚垫触地和伸缩杆的端点。各级长度、支腿折叠方式、隔热罩边界、返回舱开口和背面配色按画面推测。并排陈列仅用于比较外形，这套全回收构型没有按片中方式飞行。

## 龙飞船 · 空中逃逸试验

[查看模型](https://3d-studio-hazel.vercel.app/#models/dragon-inflight-abort) · [NASA · 发射照片](https://www.nasa.gov/image-article/liftoff-of-spacexs-flight-abort-test/) · [NASA · 任务回顾第 8 页](https://www.nasa.gov/wp-content/uploads/2016/05/ccp_status_to_nac_-_may_2020_1.pdf#page=8) · [NASA · 升空原图](https://commons.wikimedia.org/wiki/File:KSC-20200119-PH-GEB01_0011.jpg) · [Spaceflight Now · 整箭高度及分离连续照片](https://spaceflightnow.com/2020/01/19/photos-spacex-purposely-fails-rocket-to-test-crew-capsule-safety-system/) · [Gunter’s Space Page · 试验火箭构型](https://space.skyrocket.de/doc_lau_det/falcon-9_v1-2_b5_ifa.htm) · [Space UpClose · 一级与尾舱](https://www.spaceupclose.com/2020/01/spacex-nasa-give-go-for-in-flight-abort-demonstration-test/) · [Space.com · 近看返回舱和尾舱](https://www.space.com/spacex-crew-dragon-in-flight-abort-test-photos.html)

按 2020 年 1 月 19 日的无人试验重建约 65.5 米高的组合体。B1046 第四次飞行没有着陆腿与栅格舵。用肯尼迪航天中心原图对照箭底、级间段和飞船的灰模与反光渲染，将一级侧的浅色支腿印、下段积炭和上段霜线保留为可编辑顶点色。二级使用配重替代真空发动机，模型只呈现外部。飞船用同期载人龙飞船的曲面、四组逃逸喷口和四翼尾舱，按发射现场照片调整舷窗、舱体标记和太阳能板的方向。

点「模拟逃逸」或「分离接口」查看返回舱带尾舱整体离箭。打开「逃逸喷口」特写，还可查看分离后八个盖板下的喷口。实际飞行中尾舱稍后才与返回舱分离。网页中的间距、倾角和分离环细节为观察示意。积炭纹理、背面接口、翼根与喷口内部依据可见部分估算。

## 星舰十飞 · S37 上面级

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-flight-10) · [SpaceX · 星舰第十次飞行和部署时间线](https://www.spacex.com/launches/starship-flight-10) · [Ringwatchers · 二代尺寸表、三环舱段与滑动门照片](https://ringwatchers.com/article/s33-pez) · [Ringwatchers · S37 实拍与隔热瓦试验分组](https://ringwatchers.com/article/s37-tps) · [部署过程录像 · 19 分 21 秒侧面及 19 分 33 秒俯视](https://www.youtube.com/watch?v=drAPbG9aVS0&t=16s) · [同次任务的独立载荷模型](https://3d-studio-hazel.vercel.app/#models/starlink-simulator)

单独重建 2025 年 8 月第十次试飞的 S37 上面级。采用 SpaceX 二代星舰公布的 52.1 米高度和 9 米筒径。用 Starship Gazer 的迎风面整船照片对齐同机位灰模与金属渲染，修正前翼下缘斜度和后翼前缘。参照试验记录，在机身留出 26、26、17 片三组空位，另将翼面与整流罩的 20 片空位近似分布在四翼上。分组有资料依据，单片位置、露底颜色和背面舱口按图估算。

背风面为贯通长圆孔，门板是独立曲面。沿用十飞模拟载荷的单件源网格，八件水平叠放，每件有 160 个通孔。结合二代星舰的装配照片和 T+19:21、T+19:33 的舱内视频，近似还原四角立柱、交叉撑、双轨和滚轮。点「释放载荷」可查看门板内收上移后，最下方一件滑出舱口的状态。机位还可切换至舱内俯视和侧视。未公开的门板行程、导轨间距和内部遮挡区域属于展示性重建。下载文件保留关门状态和全部载荷。

## 超级重型 B3 · 2021 年首次静态点火

[查看模型](https://3d-studio-hazel.vercel.app/#models/super-heavy-b3) · [试验时间与装机数](https://spaceexplored.com/2021/07/19/spacex-starship-super-heavy-booster-3-breathes-to-life-for-the-first-time-with-static-fire/) · [点火录像 · 尾部 2:13、外形 3:19、顶部 7:46](https://www.youtube.com/watch?v=ENEPIkcexVg) · [钢环总装](https://www.teslarati.com/spacex-super-heavy-booster-b3-full-height/) · [吊装全貌](https://www.teslarati.com/spacex-worlds-largest-rocket-booster-pad-arrival/) · [箭底与气瓶托架](https://www.teslarati.com/spacex-super-heavy-booster-raptor-engine-installed/) · [早期机位布局](https://ringwatchers.com/article/prop-dist-29v33)

采用 2021 年 7 月 19 日的地面试验状态。按总装照片与报道将筒体分为 36 道直径 9 米的钢环。筒身估计约 65.7 米，加上底部外露部分约 68.6 米。在同机位对照上量取顶部窗口、两道带有竖筋的环带和侧挂的黑色气瓶。吊装照片可看到气瓶下方三组倾斜支架，拍摄时间在发动机安装前。

点火时仅搭载三台猛禽。早期 20 + 8 + 1 布局保留了其余机位，采用中心和一对相对内圈机位示意。三台的实际方位、内侧支撑、穹顶、保温包和软管走向均按可见特征近似。没有加上飞行构型的栅格翼、热分级环或地面设施。网页可以从上方透过四个开口观察钢制内圈，也可以从下方看外装设备和发动机。

## 星舰 SN4 · 2020 年 5 月首次静态点火

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-sn4) · [舱底照片](https://spaceflightnow.com/2020/05/06/spacex-test-fires-raptor-engine-on-starship-test-rocket/) · [机身和各次试验](https://nextspaceflight.com/starship/hardware/4/) · [航拍与侧视](https://www.teslarati.com/spacex-third-starship-rocket-finished-two-months/) · [复用的 SN3 裙段](https://www.teslarati.com/spacex-first-starship-rocket-reuse-sn3-sn4/) · [首次点火录像](https://www.youtube.com/watch?v=Cp2oaguCzN8) · [后期配重](https://www.youtube.com/watch?v=1j73EkUAQxQ)

选定首台猛禽在位的 5 月 5 日。按 9 米筒径与侧面照片估计 15 道钢环，主筒约 27.38 米，计入分瓣穹顶总高约 28.55 米。保留外壁深浅相间的环焊缝和纵焊缝、粉色标记、不对称的黑色瓶组以及三处各 7 片的深色试验瓦。未加 5 月下旬的配重。

以装有发动机的舱底照片检查偏心喷口、邻近两处空座、裙段内圈和管束。网站「舱内」视角偏向一侧观察喷管后方，「舱底」保留较远的全舱视野。下部两环源于 SN3，六条短支腿按收起时的外观展示。图中黑色瓦片的拼法、脚架背面、管束连接和遮蔽侧气瓶的位置是外观估计，未复原试验台与地面线缆。

## 星舰 SN3 · 2020 年 3 月低温试验前

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-sn3) · [正视与时间线](https://nextspaceflight.com/starship/hardware/5/) · [转运、起吊与支座](https://www.youtube.com/watch?v=QQCJPhVLHc0) · [合拢照片](https://www.space.com/spacex-stacks-starship-prototype-sn3.html) · [支腿与后续拆分](https://www.teslarati.com/spacex-first-starship-rocket-reuse-sn3-sn4/)

按 3 月底转运至试验场时的外形重建。直径 9 米，筒身按 15 道钢环约 27.38 米，参照转运影片 1:10 与 2:21 可见的顶盖，计入穹顶总高估计 28.55 米。按正视图布置长、短、长三只黑色气瓶，对照 3:31 的反面、5:17 的裙段加强板和 5:32 的粉色 +Y 标记、黄色缆线与弯头。顶端有纵向色带和吊装位置的倒三角焊线。

下部裙段后来用于 SN4。两款共用收起的早期短支腿和焊接骨架，SN3 保留未装机的三个接口，没有加上 SN4 的白色侧盒或试验瓦。舱内、背侧设备与连接板按照片估算，省略吊索、试验台和液压加载装置。

## 星舰 SN1 · 2020 年 2 月 25 日转运

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-sn1) · [NASASpaceflight · 完整转运](https://www.youtube.com/watch?v=sYYbK__uTiI) · [Space.com · 日期与任务](https://www.space.com/spacex-starship-moves-launch-pad-video.html) · [Next Spaceflight · 侧视图](https://nextspaceflight.com/starship/hardware/7/) · [Teslarati · 试验台与残骸](https://www.teslarati.com/spacex-starship-prototype-liftoff-explosion/)

按转运录像 03:05 到 04:38 的筒段接缝与两侧轮廓还原。以 9 米直径为标尺，14 圈钢筒约 25.55 米，另计露出的分瓣封头及顶端盖板约 2.18 米。约 27.73 米为外观估算。没有鼻锥、翼、着陆腿或发动机。

12:21 一侧的设备特写用于校对长瓶黑色套、白色胶带、独立短瓶、两组悬臂接头、四处真正开孔的裙段及边缘补强。按全景及局部机位分别对照灰模与金属反射，另看穹顶、舱底和背面的走线。接口用途、短管走向、背侧点焊、端盖分缝和被转运架遮挡的内侧支撑为示意。吊车、试验台与地面管线不随模型导出。

## 星舰 SN2 · 2020 年 3 月试验罐

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-sn2) · [NASASpaceflight · 整体转运](https://www.youtube.com/watch?v=R13HYZTqiTc) · [Teslarati · 白天准备与夜间试验](https://www.teslarati.com/spacex-starship-latest-test-uneventful-flight-debut/) · [NASASpaceflight · 低温试验](https://www.youtube.com/watch?v=QlDBjHa0NkU) · [Next Spaceflight · 早期局部照片](https://nextspaceflight.com/starship/hardware/6/)

以 3 月初装好上下封头、装在黑色支架上的整罐为准。以直径 9 米为标尺，按白天试验准备照片和转运录像 05:34、07:48、08:54 的侧视比例，筒段下缘至钢穹顶约 9.75 米，下缘离地约 4.38 米，顶阀另约 0.81 米。带架高度约 14.94 米为照片估算。检修盖、焊点阵列、封头接缝、粉色标线、橙色记号与蓝色顶阀按近景分别建模。

叠图检查罐体和支架轮廓，对比同机位灰模、金属反射与阀组特写。支架可在模型页隐藏，便于检查推力座。下载与场景保留完整转运支架，不含卡车、临时拉带、起重机及周围设备。推力座、斜撑背面、焊点数量、管线与标记间距为近似。

## 星舰 SN7 · 2020 年 6 月结霜与裸罐

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-sn7) · [Next Spaceflight · 结霜正面](https://nextspaceflight.com/starship/hardware/3/) · [NASASpaceflight · 6 月 12 日转运](https://www.youtube.com/watch?v=QZ5JBNnKSLA) · [NASASpaceflight · 试验](https://www.youtube.com/watch?v=2fCc3ZBwZUs) · [Teslarati · 横置支架和拉带](https://www.teslarati.com/spacex-starship-tank-blown-up-new-alloy/)

以罐径 9 米拟合试验正面照和转运录像 02:50 的轮廓。钢筒高约 5.38 米，上封头露出约 2.73 米，下封头向下凸出约 2.36 米。两端封头之间约 10.47 米，含支架和仪表总高约 13.56 米。下方加强筋、竖直蓝色拉带、局部收紧器及一深一浅的两道结霜边界均随模型导出。没有固化周围水汽。

同机位对照两组灰模及金属反射，单独检查顶部两端仪表、拉带、下封头和加强筋。网页“查看裸罐”移除支架、临时设备和霜层，便于检查接缝。支架背面、仪表与缆线、加强筋和拉带数量按照片估计，局部霜厚为增强可读性的近似。

## 星舰 SN7.1 · 2020 年 9 月加长试验罐

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-sn7-1) · [NASASpaceflight · 转运与近景](https://www.youtube.com/watch?v=FEfsdwt9p90) · [Teslarati · 试验准备](https://www.teslarati.com/spacex-starship-test-tank-destruction-second-try/) · [Next Spaceflight · 机库照片](https://nextspaceflight.com/starship/hardware/10/)

采用转运状态，以 9 米直径拟合录像 04:07 的侧面轮廓。筒段约 11 米，上封头向上伸出约 2.57 米，筒段下缘到上封头约 13.57 米。黑色支架和双阀在内总高约 19.84 米。模型页可隐藏支架检查底部，不含运输车。

用同机位灰模和金属反射对照整罐及 04:44 接口板，另核对 04:37 穹顶与 05:40 另一侧。保留双阀缆绳、线束两边各六片斜支片、筒壁点焊列、粉色标记和六组下支座。罐底、背侧走线、固定件数量与焊点密度为外观估算。小标签仅做牌面和明暗分区，未填入无法辨读的序号。

## 星舰 SN7.2 · 2021 年 1 月薄壁试验罐

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-sn7-2) · [Next Spaceflight · 转运](https://nextspaceflight.com/starship/hardware/13/) · [Teslarati · 总装照片](https://www.teslarati.com/spacex-starship-program-new-test-tank-assembly/) · [NASASpaceflight · 地面试验](https://www.youtube.com/watch?v=rTFrpUhtQH8)

以 9 米直径对照转运照片。含支架到短管顶约 12.6 米，筒段约 5.64 米，上封头露出约 2.56 米。对照正面和吊装照片的灰模、反射与剪影。按正面裙边的明暗周期和透视估算约 240 条竖筋，使用关联网格保留折边和点焊。下封头以 24 条放射状加强条近似。

检修口有完整的内外壁、圆孔、两列焊片和梯子。用射线检查孔中心贯通及边缘遮挡。总装照片的吊装间隙估计约 0.92 米，网页放大为 1.92 米以便观察。保留转运支架，未加入施工平台、吊车、保护布或人员。内壁厚度、梯子、底部、吊耳和紧固件按照片近似，不反映实际承压结构。

## 星舰 2020 年 1 月首个试验罐 · 转运状态

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-test-tank-1) · [Teslarati · 转运照](https://www.teslarati.com/spacex-new-starship-tank-explosive-test/) · [NASASpaceflight · 1 月 7 日总装](https://www.youtube.com/watch?v=DjsJQ6d8wEw) · [Teslarati · 两只罐对照](https://www.teslarati.com/spacex-starship-test-tank-destruction-second-try/)

按 9 米罐径拟合转运照和 05:52 吊装录像。支架约 4.25 米，钢筒约 3.51 米，圆肩、锥面和弧形帽顶再升高约 3.18 米，含顶部小接头约 11 米。上部 30 片圆肩、两侧窄板、环焊缝、小圆管与吊耳按近景复核。钢筒合缝接近离地 6.1 米。对照吊装镜头时按画面将上部抬高约 1.21 米，网页查看时增至 1.62 米。

转运架保留交叉链条与收紧器。交替使用两组关联椭圆链节，复核链节间、链节与支柱间、圆管与竖板间的三角网格。对照同视角灰模和材质图，另看罐底和吊耳。背面、内壁、封头底部、热变色、链条固定点及紧固件数量均为推估。总装视图仍保留转运附件，未加入车辆、吊车和施工平台。

## 星舰 2020 年 1 月第二个试验罐 · 低温试验

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-test-tank-2) · [NASASpaceflight · 试验录像](https://www.youtube.com/watch?v=2TDaMCMEc8Q) · [Teslarati · 双角度照片](https://www.teslarati.com/spacex-starship-new-explosive-test-results-elon-musk/) · [Teslarati · 与首罐对照](https://www.teslarati.com/spacex-starship-test-tank-destruction-second-try/)

按直径 9 米拟合两个视角的照片，并核对录像 00:34、01:09、01:44 的霜线、上部带扣和蓝色阀件位置。支架约 4.25 米，筒段约 3.54 米，锥面比首罐更直，上方露出约 2.47 米，加上蓝阀和软管后约 11.5 米。用同机位灰模和金属反射核对锥面、顶口、霜层、斜拉带与竖板。试验中霜线持续变化，采用后段的覆盖范围。

选择“查看裸罐”可移除支架、阀组、斜拉带和霜层，检查上下封头与焊缝。画面外的拉带锚点按投影方向延伸，模型中的四个固定点、管路走向、背侧、接缝与霜层厚度均为外观估算。没有模拟试验过程、周围水汽或平台。

## 星舰 Mk2 · 佛罗里达州可可市，2019 年 10 月

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-mk2) · [8 月 18 日侧照](https://commons.wikimedia.org/wiki/File:Starship_20190818_Cocoa.jpg) · [9 月近景 6′44″](https://www.youtube.com/watch?v=8uYvk0C4OFQ) · [主筒与过渡段，Greg Scott](https://www.teslarati.com/wp-content/uploads/2019/09/Starship-Mk2-Cocoa-FL-090419-Greg-Scott-mosaic-1-c.jpg) · [10 月工地与后续拆解](https://www.teslarati.com/spacex-starship-mk2-prototype-florida-scrapped/) · [环绕航拍 2′04″ 至 4′09″](https://www.youtube.com/watch?v=y159D8vFktc)

依据工地实拍做外观重建。主筒、过渡段与鼻锥各自立在支架上，间距缩短以便并排比较。以 9 米筒径估算，主筒 15 圈高约 27.4 米，含架约 31.7 米。过渡段在五圈直筒上逐渐收窄，鼻锥保留敞口。对齐视图隐藏支架，段间留约两米示意装配关系。Mk2 未完成整船总装，未加装飞行用的发动机、翼面或着陆腿。

用九月视频匹配盖板所在的第三圈，再用地面长焦图对照过渡段轮廓、两道收口焊缝和支架。灰模和反射图都用交付的 GLB 渲染。两个矩形孔、椭圆舱口和两圈小孔各有实际孔壁。孔数和孔径按照片估算。板材起伏与热变色为视觉近似，背面、内封头、固定架与起吊件没有精确图纸。

## 超级重型 BN1 · 2021 年 3 月 18 日高厂房合拢

[查看模型](https://3d-studio-hazel.vercel.app/#models/super-heavy-bn1) · [封头套接](https://www.teslarati.com/spacex-first-super-heavy-booster-hop-elon-musk/) · [3 月 12 日下段录像](https://www.youtube.com/watch?v=3eo-ihnPo1o) · [合拢与四圈裙段](https://www.teslarati.com/spacex-starship-first-super-heavy-booster-stacked/) · [仰拍](https://www.space.com/spacex-first-super-heavy-booster-photo) · [另一侧全景](https://www.utrgvrider.com/super-heavy-bn1-makes-its-debut/) · [早期底部结构](https://www.teslarati.com/spacex-super-heavy-booster-test-tank/)

外观重建，选择上段刚落到下段的时刻。只计 36 圈钢板和边缘，直径 9 米，估算总高 65.9 米。报道中的约 67 米含当初计划安装的发动机。保留空置的早期环形底座，没有加入后续 B3 的气瓶架、发动机和顶部大开口。按照片中间的明亮连接带将两段各估为 18 圈，吊装视图人为扩大间距以查看封头和接缝。

按吊装照片核对四圈裙段的轮廓、底缘和中间亮带。另把下段上沿、深色方框及其附近焊缝与录像 0′35″ 对照，整筒再和 3 月 18 日厂房仰拍对照。圆形检修口贯通，点状焊痕和内壁竖筋为可编辑的重复分区。点焊间距、背部与封头起伏、底座和环形座位均为可见外观的近似，不含吊车和地面支架。

## 超级重型 BN2.1 · 2021 年 6 月 3 日转运

[查看模型](https://3d-studio-hazel.vercel.app/#models/super-heavy-bn2-1) · [5 月 31 日吊装与底板](https://www.teslarati.com/spacex-super-heavy-booster-test-tank/) · [6 月 3 日转运和台架](https://www.teslarati.com/spacex-starship-booster-test-tank-rollout/)

按两组现场照片重建。以 9 米筒径校准长焦画面，罐体六圈筒壁约 11.1 米，台架约 8 米，计入顶部阀件后约 19.5 米。下沿约 100 根竖筋使用独立的关联零件。台架有两层钢梁、六组三角支撑、八外一中的液压缸、束带、管线和梯子。按局部照片还原前侧的手写编号和侧面盖板周围的金属短条。隐藏台架和盖板可同时看到侧舱口与底部。

从 GLB 渲染同机位灰模与反射图，分别核对转运正面、吊装时的开口一侧和斜吊的底板。外圈八孔、内侧九孔有实际孔壁，按斜视照片调整板厚和孔位。内侧偏心小孔、加工痕迹、支架背面、竖筋总数及受遮挡的管线走向为照片估算。没有加入吊车、吊链或运输车。

## 星舰 B2.1 · 2021 年 12 月初转运

[查看模型](https://3d-studio-hazel.vercel.app/#models/super-heavy-b2-1) · [混合罐结构与试验日期](https://api.nextspaceflight.com/starship/hardware/22) · [11 月吊装 12′47″ 起](https://www.youtube.com/watch?v=Lqh0mryhOuo&t=767s) · [12 月初转运 7′37″ 与 11′56″ 起](https://www.youtube.com/watch?v=TdoHQc2mWk0&t=457s) · [试验场远景](https://www.teslarati.com/spacex-starship-test-tank-simultaneous-testing/)

按 12 月初的退场录像重建 B2.1。它结合星舰锥形底部和超级重型裙段，与 6 月的 BN2.1 分开收录。用 9 米直径估算六圈筒壁约 10.96 米，底缘离地约 5.2 米，含平台和顶部阀件高约 17.1 米。不含运输车及后来安装的外部加载装置。可隐藏台架、围栏和从吊点引出的牵索，查看裙下锥体。

以 14′09″ 长焦正面拟合筒体、两道竖筋和平台宽度，按 7′54″ 近景核对液压缸与支脚。参照 11 月吊装约 13′45″ 的斜下方视图调整锥面高度和三只斜置支座。每个支座开十二个渐宽孔，逐孔检查贯通性。台架的二十组油缸、十组设备和上下各约九十六根竖筋根据画面间距估算。背面、内壁、孔形、局部点焊和软管为外观近似。

## 超级重型 B7.1 · 2022 年 7 月结构试验

[查看模型](https://3d-studio-hazel.vercel.app/#models/super-heavy-b7-1) · [6 月吊装与上下段](https://www.teslarati.com/spacex-starship-booster-tank-can-crusher-test/) · [6 月 28 日试验录像](https://www.youtube.com/watch?v=Ia5QHrZzvPY&t=570s) · [7 月 22 日上盖与 27 日裸罐](https://www.teslarati.com/spacex-super-heavy-tank-survives-crush-testing/) · [同代底板实物照片](https://ringwatchers.com/article/booster-prop-distribution)

按 7 月装好工装与拆盖后的两张长焦照片匹配机位，分别从网页 GLB 检查轮廓、钢材反射和灰模。用 9 米直径复原约 11 米高的短罐。下段四圈较窄的钢板接上段三圈。轨道发射架和运输车不在模型里。整套含工装约 19.8 米，外侧有二十组成对的深色束带与橙色吊耳。每组束带下端接到环形平台的油缸上。按上盖轮廓做出部分包住上段竖筋的外圈、栏杆、走梯、白色横罐和两道弧形托座。

选择罐顶、筒壁或底部视图可移除整套工装，选择吊耳、束带或上盖会装回。上、下两道竖筋约为 96 和 100 根。按同代助推器的裸板照片近似表现底板内三外十的安装位和封盖，没有加入发动机。底板孔径和封盖、上盖内侧、管线、竖筋数与钢板接缝高度均为外观估算，未复原试验载荷。

## 星舰 EDOME · 2022 年 6 月转运状态

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-edome) · [Teslarati · 筒体尺寸及两端封头](https://www.teslarati.com/spacex-starship-upgraded-dome-test-tank-2022/) · [NASASpaceflight · 侧面与仰拍](https://www.youtube.com/watch?v=sK5tLx2SmNw&t=354) · [Ringwatchers · 七月背面照片](https://ringwatchers.com/article/2022-in-review#test-tanks-amp-articles)

初代 EDOME 是九米直径的椭圆封头试验罐。以六月的转运照片为主，按筒壁下三圈和上两圈的焊缝估算钢筒高约 9.04 米。八根带圆脚的立柱、上下横梁、人字形腹杆与橙色侧撑构成可隐藏的转运支架。含支架约高 14.38 米，未包括平板车、链条和车载配重。

正面靠两道环缝及黑色固定片定位。另按六月视频侧视的两组错位焊点、蓝标签和七月照片的圆盖，检查支架的方位。用转运途中从支架下拍摄的画面核对下封头和短管。两端封头均用浅椭圆曲线拟合，采用十六片分瓣和凹入的管口。可选择「下封头」隐藏支架，「支架」或「斜撑」恢复原状。

下部按可见节距排布约一百根折弯竖筋，筋端保留空腔。筋数、管口、支架背面、固定片、圆盖及上下封头曲率均为外观估算。标签仅保留色块，内部管路没有公开依据，未作复原。

## 星舰 EDOME 2 · TT14 装配状态

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-edome-2) · [Ringwatchers · 上下段与接管近照](https://ringwatchers.com/article/another-edome-tank) · [RGV 与 WAI · 背面与侧口](https://ringwatchers.com/article/v2-ship-apr-2024#edome-2-test-tank)

依据 2023 年转运前的俯视图和反面的低角度照片，分别对照灰模、钢板反射、顶部白色分瓣、环缝与竖筋。TT14 是观察者给第二只椭圆封头试验罐的编号。筒径 9 米，按照片估算筒高 9.14 米，含短管总高约 10.5 米。上封头高出筒沿约一米。下段有三圈钢板，最下面约 2.7 米覆盖开口竖筋。省去转运架，模型以筒底为零点。

上段的四处收窄孔、磨亮区域的小椭圆孔和下段未封闭的大椭圆口均切穿内外两层表面。带双托架的侧接管和橙色遮盖参照装配近照。吊装视图沿上下段接缝升起约 3.07 米，用于观察两段内壁各约二十四列对齐的纵筋。吊高为展示留白。外部竖筋数量、背面小件、孔形和腔内部分按图像推算，未复原管路或试验内部设备。

## 超级重型 B6.1 · 2021 年 12 月合拢

[查看模型](https://3d-studio-hazel.vercel.app/#models/super-heavy-b6-1) · [Ringwatchers · B6 起吊](https://ringwatchers.com/article/incomplete-starship-vehicles) · [NASASpaceflight · 上下段合拢](https://www.youtube.com/watch?v=5yMTfV0cPjE&t=966s) · [同期共底段翻转](https://www.youtube.com/watch?v=DISlNRA4iSY&t=751s) · [后期级间段试验](https://ringwatchers.com/article/hot-stage-load-head)

这件短筒保留了 B6 的前封头段和共底段。选的是 2021 年 12 月在厂房外合拢、准备整件吊走的状态。上段三圈钢板，下段四圈，按 9 m 直径反推总高约 12.8 m。2022 年加装的星舰裙段、压盖和起重机吊具都不计入本件。

用近距离合拢和远距离起吊两个机位叠合灰模轮廓。上方四孔分成相对的两对，侧口留空，孔边的帽形加强筋逐级缩短。选择「合拢处」可观察定位片，吊装视图把间隙放大。上下段 90 和 102 根外筋按照片间距估算。封头的分瓣、内侧加强条、中心封盖和背面焊缝参考同期部件，标签用色块和行纹占位。开孔和定位片只还原可见外观。

## 星舰 S24.1 · 尾裙与加载工装

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-s24-1) · [Ringwatchers · 9 月 29 日现场](https://ringwatchers.com/article/2022-in-review) · [同代后襟翼及快断接口](https://ringwatchers.com/article/s25-b9-updates) · [早期压缩台与加载环](https://ringwatchers.com/article/hot-stage-load-head)

S24.1 沿用观察者的称呼，公开资料没有确认正式编号。选取 2022 年 9 月 29 日的状态，束带仍向下垂成 U 形，后襟翼位置有一具白色加载臂。按 9 m 筒径拟合侧面照片中的滚焊接缝、压环轮廓、束带销和下支承，估计尾裙高约 7.3 m，含试验台约 14.3 m。没有把后期加固形态叠到此件上。

「拆下工装」可同时移开台架、底部连接带、白色加载臂、压环及 20 组束带，保留铰座、圆筒与快断接口。用灰模、反射与局部视图检查两种状态。未拍清的孔位、背侧支座、内侧 96 道筋、焊点和下层设备按同期外观补形。敞口只示意试验件的可见筒段。

## 星舰 S26.1 · TT13 尾段试验罐

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-s26-1) · [Ringwatchers · 12 月 9 日整罐](https://ringwatchers.com/article/2022-in-review) · [Next Spaceflight · TT13 试验记录](https://nextspaceflight.com/starship/hardware/71/) · [切下的原尾裙与改装件](https://ringwatchers.com/article/hot-stage-load-head)

主视图保留 2022 年 12 月试验前的八圈筒体。按直径 9 m 估算全高约 14.6 m。用 RGV Aerial 的整罐照片定位外侧圆盖、成对盲板、快断接口和标签，按上缘亮暗条纹的间距估算共有 96 道加强筋。单独对照后来的尾裙运输画面，估计切下部分约高 2.9 m。这个切口不在原有横向焊缝上。

「拆下尾裙」将间隙放大，方便观察内侧筋条与底部。这里展示的是改装前的尾裙。快断接口下面的弯头有独立内外壁，三个小孔贯穿筒壁，紧邻小孔的内筋局部让开。孔的尺度、被遮挡的焊点、上下封头和底部圆板根据同期试验件近似还原。检查过两个参考机位的灰模、钢材反射和分离状态。

## 星舰 S24.2 · 载荷舱试验件

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-s24-2) · [Ringwatchers · 分段、上环航拍与安装照片](https://ringwatchers.com/article/test-tank-24-2) · [Ringwatchers · 开口轮廓、加固与输送机构](https://ringwatchers.com/article/ship-pez-dispenser) · [Next Spaceflight · 试验件记录与六圈装配照](https://nextspaceflight.com/starship/hardware/78/)

取 2023 年舱门拆下、两根临时撑杆仍在的装配阶段。按 9 m 筒径、每圈约 1.829 m，从下向上拼接底环、五圈载荷舱和一圈带封头的上段，含封头约 14.05 m。以六圈现场照对照时隐藏底环，另用上段俯拍核对十八片封头拼缝、中心圆板和四个不等距吊点。上段有 24 个通孔法兰与 48 根外筋。按圆筒展开面切出约 8.58 m 长的孔，正面弦宽约 7.34 m、高约 0.83 m。开口两端另叠加强板，内侧竖筋随开口截断。

检修盖位置、板厚、焊点与背面分布为估算。输送架按装配照和公开示意表达双列滚轮与桁架，滚轮数量、驱动件、连接位置和高度为近似。三段各隔开约 2.64 m 是查看姿态。未加入外部试验台、载荷或飞行热防护。

## 星舰 · 热分离环载荷试验件

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-hot-stage-test) · [Ringwatchers · 试验件构成与近景](https://ringwatchers.com/article/hot-stage-load-head) · [NASASpaceflight · 运往马西试验场，约 3 分 18 秒](https://www.youtube.com/watch?v=A7YwB04dLGw&t=198)

按 2023 年马西试验场的照片与运输录像重建。下段参考原拟用于 B11 的前封头，上段参考从 S26.1 截下后重新加强的尾裙。以筒径 9 m 估计下段约 5.49 m、中间环约 1.88 m、上段约 1.54 m。检查合装状态时用加载机下方的照片，去掉尾裙后另对照吊装前的正面画面。通风环按六组、每组上下两排各十四孔估算，靠三根宽支柱的端孔带斜角。两排孔与中间横筋共检查 288 条径向视线。

按图像的竖筋间距估计上段约 96 根，下段按 84 个位置布置并在四处栅翼模拟件下方截短。格栅、接口、罐顶弧度、连接件、背面布置和局部颜色为近似。省略运输台、吊索、外部液压加载设备与飞行用挡焰罩。分开展示时相邻段间距为 2.87 m，仅供观察。

## 超级重型 B14.1 · 塔臂捕获试验件

[查看模型](https://3d-studio-hazel.vercel.app/#models/super-heavy-b14-1) · [Ringwatchers · 各筒段与封头](https://ringwatchers.com/article/another-test-tank) · [Ringwatchers · 塔臂试验与地面接口](https://ringwatchers.com/article/test-tank-chopstick-tests) · [Next Spaceflight · 捕获工况与上段](https://nextspaceflight.com/starship/hardware/75/) · [WAI · 六月单臂测试](https://www.youtube.com/watch?v=bkS67b9ycsY)

以 2024 年夏季构型为准。照片中有一部分筒壁被发射台遮挡，按三圈前段、四圈中段、四圈共底段重建。筒径 9 m，每圈取 1.829 m，合计约 20.12 m，含上沿定位件约 20.21 m。用塔旁侧面、起吊和塔臂接触三组画面分别核对罐体边界、加强带和栅翼孔。外部检查两侧承力销、四个开孔和模拟轴座、四处上段封盖、下部短竖筋带、五个封堵口和弯管。底环直接设支承面，未加发动机裙段。

中段按 74 列内筋估算。前封头和共底的内部曲率、接口形状、底部接触块数量、测量线和被塔臂遮挡的设备按照片与同系列结构近似。未建外接试验软管、起重机和发射台。分开展示时相邻段隔开 3.01 m，仅供查看。

## 星舰 TT16 · 二代尾段试验罐，2024 年 7 月

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-tt16) · [Next Spaceflight 吊装与低温试验记录](https://nextspaceflight.com/starship/hardware/73/) · [Ringwatchers 的分段记录](https://x.com/Ringwatchers/status/1812137517258301649) · [VixXi / LabPadre 转运画面](https://x.com/VickiCocks15/status/1814221699463643242) · [Starbase Surfer 正面照片](https://x.com/cnunezimages/status/1814733145553485887)

取吊装入架时的姿态。用 9 m 外径和吊装照片中可见的环缝估测九圈筒高约 16.46 m，三臂梁顶部的吊耳约在 19.55 m。第二组正面照能看到上部窄筋、阀门和侧孔。按两个角度分别校准透视，在灰模和金属反射图上复核罐沿、孔位和加强带。吊耳与梁可分开观察，省略起重机、上方长索、道路运输底座和加载架。

上缘分为 96 根折弯筋，下方约 0.86 m 宽的加强带分成 240 根短筋，遇六处法兰缩短。侧孔约 0.78 × 0.61 m，连接内外蒙皮，48 条射线分别验证孔内与孔边。孔侧保留两处蓝色手轮和红色标记。筋数、焊点、三臂梁各截面、背面附件、两端封头与底部封板均按照片近似，未还原内部管路。

## 超级重型 B18.1 · TT17 三代尾段试验罐，2025 年 5 月

[查看模型](https://3d-studio-hazel.vercel.app/#models/super-heavy-b18-1) · [Next Spaceflight 转运照和试验日期](https://nextspaceflight.com/starship/hardware/76/) · [Starship Desk 的 TT17 履历](https://starshipdesk.com/v/TT17/) · [Jack Beyer / NSF 试验场白天全景](https://starpath.global/news/starship-block-3-and-hls-the-path-to-get-back-to-the-moon/) · [Starbase Surfer 9 月夜景](https://x.com/cnunezimages/status/1971537776127664505)

B18.1 和 TT17 指同一件三代助推器尾段试验罐。以转运状态为主，用 9 m 外径和十一圈可辨的环缝拟合透视，含底部支座估高约 20.77 m。试验架中的背面照用于核对顶部密集短筋、周向安装座和前后反光缝。转运车、试验架立柱及现场管线不在模型内。

下部两处检修口轴向错开约 3.62 m，内外层钢板在孔边连接。五处座圈能与外侧支臂分开，取下后保留销轴和拉杆。底缘有一圈 40 个接口，其中四个下移，下方采用 20 组受力支座。以两组同角度灰模和反射图检视轮廓，用 72 条射线复核两孔净空与边缘。安装座、底部封板与受力点、开口尺度、焊迹、背面重复件和封头曲率均按照片近似，省略内部构件。

## 超级重型 B18.3 · 三代热分离桁架试验罐，2025 年 9 月

[查看模型](https://3d-studio-hazel.vercel.app/#models/super-heavy-b18-3) · [Next Spaceflight 独立上段照片与履历](https://nextspaceflight.com/starship/hardware/77/) · [Jack Beyer / NSF 全罐照片](https://starpath.global/news/starship-block-3-and-hls-the-path-to-get-back-to-the-moon/) · [Starbase Surfer 夜间背面照](https://x.com/cnunezimages/status/1971537776127664505) · [试验场配置说明](https://starpath.global/news/ship-38-on-pad-1-for-static-fire-testing-as-masseys-rebuild-continues/) · [NSF 试验场全景](https://www.youtube.com/watch?v=57Gn1iTnYcI&t=694s)

展示装入加载架前的 B18.3。用 9 m 筒径分别拟合上段单独摆放及全罐并排照，检查金属反射和灰模轮廓。十圈筒身到约 18.44 m，顶环约在 21.43 m，含吊耳高约 21.55 m。上段照片底缘下能看到背景，分开时保留开口。下封头暂放在下段加强带内，分段间距 7.4 m 仅为便于查看。

顶环由 20 对渐缩撑管支承，向下接双脚支座。栅格翼安装腔落在上下两圈交界，开口直径约 1.06 m，筒壁内外层在孔边相接。用 60 条射线检查桁架杆件和中间的间隙，另用 40 条检查凹腔与外缘。保留 96 道外加强筋和下部内筋。环梁、吊点、支脚与管件的具体截面、背面罩板、封头形状和位置、腔内连接及焊点均按照片估算。省略试验台和现场管线。

## 星舰 S39.1 · 三代尾段试验罐，2025 年 12 月

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-s39-1) · [Next Spaceflight 结霜与试验记录](https://nextspaceflight.com/starship/hardware/72/) · [NSF / Ceaser G 白天转运照](https://www.youtube.com/watch?v=57Gn1iTnYcI&t=704s) · [NSF 裸罐回运](https://www.youtube.com/watch?v=9viJ-scaymc&t=457s) · [NSF 厂房和裙底近景](https://www.youtube.com/watch?v=j-4yhGqK2qU&t=205s) · [尾段试验件用途](https://starpath.global/news/booster-18-suffers-anomaly-during-proof-testing/)

选取马西试验场的低温试验姿态。上方蓝色加载架连着两层作业平台，20 根拉杆沿周向分布。按照片中的 9 m 筒径、环缝和拉杆间距估测筒高约 18.29 m，含装具约 21 m。分别配准结霜正面和侧面转运镜头，核对灰模、金属反射、吊点、顶部立管及两道霜线。

从 2025 年 12 月到 2026 年 1 月的回运和厂房影像补齐被遮挡部分。按可见间距估算 96 根长筋、216 根窄筋、160 块裙底支片。临时白色软管按转运镜头补入，与工装一起隐藏后可检查约 0.60 × 0.59 m 的侧孔。沿孔缘内外取 48 条射线检查开口与霜层覆盖。两个状态用于查看不同部位，各次试验的上盖、附件和软管可能有变化。

加载环内部、底缘托座、封头和底部封板、管件连接、背面仪表与吊点形式按影像近似。未添加转运车、整座地面台架或厂房。

## 星舰 S43.1 鼻锥与载荷舱试验件 · 2026 年 8 月

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-s43-1) · [Next Spaceflight 试验记录](https://nextspaceflight.com/starship/hardware/79/) · [厂房内装配特写](https://www.youtube.com/watch?v=OWqDG2gNPko&t=1055s) · [转运侧面](https://www.youtube.com/watch?v=1qaJ6T_kt_4) · [加载架内的开孔状态](https://www.youtube.com/watch?v=wzCO9eIlUnQ&t=41s) · [RGV 远景](https://x.com/RGVaerialphotos/status/2118614364983066746) · [马西试验场记录](https://starpath.global/news/spacex-expands-starbase-as-flight-14-vehicles-complete-testing/)

按 9 m 筒径和下段环缝间距配准远景和鼻锥近景，估算总高约 23.8 m。外形取转运时未加盲盖的构型。以灰模和金属反射检查锥面、锥顶三道吊带、20 孔法兰、六个管路接口和侧向捕获销。两侧各按四排、共 22 块深色隔热瓦铺设，红色护盖藏在最下排瓦的下沿。其余筒身保持裸钢。

在实曲面上切出鼻锥侧孔、长圆形载荷出口和下方圆孔。对导出的 GLB 沿孔内外和长槽上下取 192 条射线检查贯通情况。沿下段环缝抬升外壳 12.81 m 可检查舱内支架与两列共 28 个滚轮，底段和分配器保持不动。

法兰、孔径、焊点数量、锥面分片、加强筋、内封头和支座均按影像估算。分配器只在装配画面中露出部分轮廓，内部导轨和滚轮按照早期 PEZ 试验装置近似。吊装距离仅供观察。省略地面加载架、临时软管和转运车。

## 星舰 NC12 · 鼻锥结构试验件，2021 年 5 月

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-nc12) · [Next Spaceflight 试验履历](https://nextspaceflight.com/starship/hardware/17/) · [Ringwatchers 试验笼沿用记录](https://ringwatchers.com/article/test-tank-24-2) · [下段入架](https://www.youtube.com/watch?v=gBNk97u3ENo&t=46s) · [上框安装](https://www.youtube.com/watch?v=Y-YuHUoNSDY&t=45s) · [回运及底梁特写](https://www.youtube.com/watch?v=gpkd6-8Akxo&t=980s)

按 SN12 鼻锥完成 4 月 29 日结构试验后的回运状态建模。用 9 m 筒径、环缝和试验笼六根立柱配准两个机位。估算裸件高约 28.2 m，含下部转运底座约 33.1 m。可隐藏整个试验笼，独立检查钝头、锥面接缝、筒身圆孔和接线盖板。

下段使用黑色交叉梁，中段仅两面有凸出的加载支座，另四面及上段用交叉拉索。沿回运近景补入底梁、链条和端板。用灰模和钢材反射核对外形，沿筒身侧孔内外采样 64 条射线。锥顶黑环下方的不规则起伏按画面近似，未推定成因。

立柱间距、横梁高度、锥面分片、吊耳和管线尺寸由透视影像估算。底座背侧、封板、受遮挡的支点、紧固件和链环排布为外观近似。省略内部管路、平板运输车及地面设备。

## 星舰 NC31 · 短筒鼻锥试验件，2023 年 3 月

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-nc31) · [马西试验场整架](https://www.youtube.com/watch?v=kiU7wTSuvxw&t=688s) · [试验帽安装前](https://www.youtube.com/watch?v=WWA5NRWfhYE&t=149s) · [短筒和试验帽近景](https://www.youtube.com/watch?v=sMwdvXSI7f4&t=15s) · [帽缘和侧孔](https://www.youtube.com/watch?v=sMwdvXSI7f4&t=35s) · [Ringwatchers 试验笼改装记录](https://ringwatchers.com/article/test-tank-24-2)

按 9 m 筒径配准单独的鼻锥、试验帽特写和装入试验笼后的远景。裸件估高约 15.3 m，含底座及侧面窄桁架约 21.9 m。六根立柱围成上下两层，侧面的加载臂、外伸横梁、拉索和窄桁架都随试验笼隐藏。

按灰模和钢材反射检查曲面、纵向接缝及六个吊耳。试验帽边缘有一圈褐色夹箍，锁扣下方的细线沿锥面走向短筒。保留侧孔周围削角的补板，在试验帽和底段分别做出贯穿外壳的开口，沿两处孔缘内外共采样 128 条射线。

试验帽坡度、底筒高度、开口尺寸、焊印、紧固件、背侧加载装置和底座按照片近似。窄桁架分成 23 节以匹配可见间距，顶部和被遮住的下端为估算。省略运输车、场地和工装内部。

## 超级重型 TT20 · 三代液氧着陆罐试验件，2026 年 8 月

[查看模型](https://3d-studio-hazel.vercel.app/#models/super-heavy-landing-tank) · [NASASpaceflight 试验架和罐顶](https://www.youtube.com/watch?v=wzCO9eIlUnQ&t=93s) · [阀组及弯管近景](https://www.youtube.com/watch?v=wzCO9eIlUnQ&t=103s) · [早期内框与立柱](https://www.youtube.com/watch?v=0skHtwUOEtU&t=40s) · [RGV 拆架后的筒身](https://x.com/RGVaerialphotos/status/2125771529749184892) · [BLT-TA 试验日期](https://starshipdesk.com/strips/#strip-BLT-TA) · [TT20 拆架记录](https://starshipdesk.com/strips/#strip-TT20)

采用 8 月 14 日在架检修镜头所见的外观。Starship Desk 对 TT20 和 BLT-TA 分别列出记录，试验起止日期及 11 月 19 日拆架日期相符，模型库归为同一试验件。按内框立柱、操作平台和拆架照片估算，包覆层外径约 2.3 m，罐体连顶板长约 8.3 m，含阀组及地面架约 15.9 m。尺寸未经官方确认。

按两个焦距分别核对六边形平台、灰色小罐、阀组和左侧弯管。拆架航拍用来校对罐身长宽比、黑色包覆层、白色贴片、四组底部夹具以及顶板加强片。对照拆架机位时去掉了阀组。模型用独立网格构成平台格栅。隐藏支架时，外接管线也随平台移走，罐顶阀组和弯管保留。

4 月底影像只用于估计早期内框与立柱比例。外框下半部、背面、加载臂数量和角度、接头与线缆走向、底部承托、受遮挡的贴片和纹理均为近似。省去内部系统、吊车、检修人员和周围地面设施。

## 星舰 S26 · 无翼试车舰，2023 年 10 月

[查看模型](https://3d-studio-hazel.vercel.app/#models/starship-s26) · [SpaceX 试车影像](https://x.com/SpaceX/status/1715518177508282454) · [Starship Gazer 吊装照](https://www.teslarati.com/spacex-rolls-naked-starship-prototype-to-test-site/) · [正面实拍与试验记录](https://nextspaceflight.com/starship/hardware/30/) · [点火前画面](https://www.youtube.com/watch?v=PJnZoaz0Kik) · [发动机安装](https://www.youtube.com/watch?v=CM88GoHMRW8) · [单机试车报道](https://www.space.com/spacex-starship-deorbit-burn-test-video)

采用 10 月 20 日地面试车前的构型。按 9 m 筒径估算全高约 50 m，筒段由 20 道钢卷组成。整船无襟翼、隔热瓦或载荷舱门。尾裙里有三台海平面猛禽、三台真空猛禽。这次只点燃一台。另一个条目 [S26.1](https://3d-studio-hazel.vercel.app/#models/starship-s26-1) 是尾段试验罐。

吊装照和近正面照片用于核对鼻锥过渡、错排六角孔、侧孔、八角接线盒和三联管路。六角孔沿曲面开口，内壁和孔底有独立深度。第三个机位用点火前画面核对下部霜带和鼻尖附近的亮线。切换裸钢仅隐藏这两层表面，保留管线、卡箍和舰底总成。

鼻尖亮线按结霜表现，其成因和背侧延伸范围未经确认。孔深、焊点排列、管夹、接头、背面附件及尾舱遮蔽处按影像和同系列构型近似。省略试车台、外接地面管线和尾焰。

## 星舰第 16 飞

[直播分镜与部件清单](STARSHIP_FLIGHT_16.md)记录了外观来源、场景比例和近景核验范围。用 `IFT-16` 可集中筛选。

- `super-heavy-b23` 为 2 号塔接住的第 16 飞一级。查看返场可切换霜层、翼面和级间导向件。可分别看穹顶、翼根下方的捕获垫、尾部接口、双快断面板和发动机组。

- `starship-s43` 为第 16 飞飞船。切到在轨开舱时可透过舱门查看滚轮。返场时舱门关闭，前后襟翼折转，鼻锥出现浅色斑痕。

- `starbase-tower-2` 为星基地 2 号塔的固定结构。主立柱和前导轨独立布置，顶端吊索长度随接合高度变化。双臂和快拆臂分别装配。详见 [第 16 飞](STARSHIP_FLIGHT_16.md)。

- `starbase-chopsticks` 为 2 号塔两条短臂和共用升降滑架，含四个滚轮架、两条独立托轨和开放格栅走道。按两级捕获镜头核对接触面，见 [第 16 飞](STARSHIP_FLIGHT_16.md)。

- `starbase-ship-qd` 是飞船尾部的快断臂，保留独立的转轴和后撤滑座。用回摆机位检查离开箭体后的通道。详见 [第 16 飞](STARSHIP_FLIGHT_16.md)。

- `starbase-viewpoint` 为[第 16 飞](STARSHIP_FLIGHT_16.md)固定机位的近景。独立 GLB 含围绳、七根木桩、低草和车辙，按摄影构图估算。

- `starbase-mount-2` 为 2 号台的钢制发射台。可单独看支臂、快断端头、护罩和水冷板孔阵，离台状态下端头收回，挡板遮住开口。详见[第 16 飞](STARSHIP_FLIGHT_16.md)。

- `starbase-pad-2` 为钢制发射台下方的基座和导流槽。打开剖面后可以从侧面查看两道弧面、钢衬板和喷口，防护门视角恢复外墙。详见[第 16 飞](STARSHIP_FLIGHT_16.md)。

- `starbase-tank-farm` 为[星基地发射场罐区](STARSHIP_FLIGHT_16.md)的外观重建。托座、端盖、爬梯和步道随各排罐体复用。两种状态下均可查看沿线管廊。

- `starbase-deluge-yard` 为[二号台喷淋供水区](STARSHIP_FLIGHT_16.md)的外观重建。复用罐体部件，独立构造回弯管、双层钢架和阀组。

- `starbase-pad-1` 记录[第 16 飞期间的一号塔](STARSHIP_FLIGHT_16.md)。对照两张叠装照检查残留臂架和裸露桁架。塔内梯、轴座及施工设施按外观估计。

- `starbase-crawler-crane` 为[一号塔旁的施工吊车](STARSHIP_FLIGHT_16.md)外观重建。参考 LR 11000 公开外形，现场型号未确认。

- `starbase-trench-1` 为一号台改造期的导流槽。移开斜面可见中央支架和供水总管，见[第 16 飞](STARSHIP_FLIGHT_16.md)。

- `starlink-group-31-3` 是第 16 飞的 24 颗折叠星链，双列布置和推出姿态按模型估算。另见 [装配依据与复核](STARSHIP_FLIGHT_16.md#星链-v3-组)。

- `starship-pez-dispenser` 补足星舰第 16 飞投放器，独立于飞船与卫星组。以早期公开照片估算，详见[装配与运动检查](STARSHIP_FLIGHT_16.md#星链投放器)。

- `starbase-coast` 为独立地形，实际范围 5.44 × 2.688 km。原创建模时生成地表颜色、金属度和粗糙度贴图。场站与机位见[第 16 飞](STARSHIP_FLIGHT_16.md)。

- `starbase-build-site` 为得州生产区的航拍外观重建，三座总装楼和分段工厂按现场照片校对，门帘用独立铰链。见[第 16 飞](STARSHIP_FLIGHT_16.md)。

- `starbase-booster-transport` 为 B23 返厂时的转运架和自行式底盘，承托位置与已发布的一级对齐。见[第 16 飞](STARSHIP_FLIGHT_16.md)。

- `starbase-ship-transport` 为 S43 进场和离场使用的低位承载环和加长底盘，按照片重建。见[第 16 飞](STARSHIP_FLIGHT_16.md)。

- `dragon-c101` 为霍桑玻璃幕墙外的展品。与在轨版龙飞船分开，建模说明见[第 16 飞](STARSHIP_FLIGHT_16.md)。

- `hawthorne-mission-control` 重建玻璃墙内外，C101 复用上一件的轻量版。实拍来源和视角见[第 16 飞](STARSHIP_FLIGHT_16.md)。

- `flight16-earth` 为第 16 飞提供按百万分之一缩比的轨道地球和可切换的示意航迹。四幅 NASA 地球影像的署名、来源和重建方法见[第 16 飞](STARSHIP_FLIGHT_16.md)。

- `flight16-webcast-studio` 按回放开场左窗的电脑宽度、玻璃接缝和前排显示器估算单人演播室。外景和器材范围见[第 16 飞](STARSHIP_FLIGHT_16.md)。

- `starbase-raptor-gallery` 依据第 16 飞回放双人主持机位和三代猛禽的照片拟合展厅与展品。详见[第 16 飞](STARSHIP_FLIGHT_16.md)。

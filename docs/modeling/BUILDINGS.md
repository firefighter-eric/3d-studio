# 米制建筑地标

[进入专题](https://3d-studio-hazel.vercel.app/#models?type=building) · [如何在楼前观看](../USER_GUIDE.md#建筑地标)

## 口径与复现

建筑均通过 Blender MCP 制作，属于外观重建。优先采用设计方、业主、主管部门公开的标注和建成影像。只有部分尺寸可核验时，按已知尺寸标定其余轮廓。文件中的米制坐标、三角面数和外廓可复查，实际建筑与模型之间的误差需结合各项说明判断。请勿将这些外观模型用于施工、测绘或结构计算。

- 原始编辑参数在 `scripts/architecture/<id>.py`。同名 JSON 记录来源、估算范围、检查维度、楼前站位和相机。坐标为 X 向右、−Y 正面、Z 向上。导出的 glTF 采用 Y 向上。层级中的 `part` 字段保留构件名称。
- 运行 `node scripts/architecture/prepare.mjs <id>`，若命令列出了 `MCP` 文件，在同一 Blender 会话按列出的顺序逐个执行，最后一个部件负责导出。否则用 Blender MCP 执行 `output/architecture/<id>/<id>.py`。两种流程都在独立场景中生成米制 GLB，导出后切回原场景并保留新场景。建议先用 `node scripts/architecture/prepare.mjs <id> archive` 在独立后台进程保存同源的 `.blend`，便于分开编辑和复核。可用 `BLENDER_PATH` 指定本机 Blender 路径。
- 运行 `node scripts/architecture/package.mjs <id> prepare`，再用 `blender -b --factory-startup --python-exit-code 1 -P scripts/architecture/review.py -- <id>` 检查发布文件的灰模、反射与各机位细部。在同名 JSON 里设置 `"draco": true` 可让尺寸较小、重复构件较多的建筑也启用几何压缩。参考照片留在本地校核目录，未嵌入模型或发布资源。
- 确认后运行 `node scripts/architecture/package.mjs <id> publish`，从模型渲染图生成 WebP，更新 [文件校验清单](../../src/architecture/published.json)。`npm test` 验证层级、锚点、每个实例的世界坐标、三角面数与图像校验值。另用浏览器检查机位、真实比例与楼前视角。开发版在 `/?stats=1#models/<id>` 启用自动旋转后显示实时绘制次数和帧率。
- [楼前位置](../../src/scale/layout.ts)按各建筑的局部坐标选取，人物和镜头相对地面分别高 1.75 米和 1.62 米。打开多个模型时按统一尺度重新排列。发射基地继续采用适配展台的缩放。

## 逐件记录

外廓顺序为宽、高、深。三角面按场景中实际出现的实例数计算。每项链接可打开模型、参数与来源清单。

### 01 · [Apple Park](https://3d-studio-hazel.vercel.app/#models/apple-park)

469.748 × 22.86 × 469.748 米 · 5,351,648 个三角面 · 8.31 MiB · [参数与参考](../../scripts/architecture/apple-park.json) · [可编辑建模脚本](../../scripts/architecture/apple-park.py)

报审图的外墙与内墙半径分别为 231.826 和 177.063 米。层高 4.115 米，屋面中央顶标高取 22.86 米。沿环楼校对 104 段结构节距、四道遮阳檐、双坡光伏区和中央采光带。餐厅两扇滑门分别按供应商公布的 28 × 16 米制作。匹配 2022 年东侧航拍的屋顶前后缘和餐厅位置，调整果园行向、树冠、天窗与面板接缝。

范围为主环楼及内庭。屋顶分缝、树种与树位、舞台及室内可见陈设按照片估算。未包含环外园区、剧院和地下空间。

[库比蒂诺市规划档案](https://www.cupertino.gov/applecampus2) · [Foster + Partners 报审图 2、6、13–15 页](https://s3.amazonaws.com/apple-campus2-project/Floor_Plan1_Submittal7.pdf) · [seele 餐厅双扇门](https://seele.com/project/apple-headquarters) · [Arquitectura Viva 幕墙及屋顶实景](https://arquitecturaviva.com/works/apple-park-1) · [2022 年庭院航拍](https://commons.wikimedia.org/wiki/File:Apple_Park_2022.jpg)

### 02 · [NVIDIA Endeavor](https://3d-studio-hazel.vercel.app/#models/nvidia-endeavor)

220.859 × 15.24 × 211.453 米 · 851,191 个三角面 · 3.47 MiB · [参数与参考](../../scripts/architecture/nvidia-endeavor.json) · [可编辑建模脚本](../../scripts/architecture/nvidia-endeavor.py)

屋面高点取 50 英尺（15.24 米）。幕墙板采用 12 × 4 英尺模数。按照片中的分格推算结构网格，平面约 2.27 万平方米。按正面和转角航拍校正檐口的高低折线，按地面近景调整倾斜幕墙、入口、坡地和斜桥。72 英尺三角网格由每跨六块板推算，文件外廓包含两侧台阶平台和步桥。

范围为 Endeavor 主楼与局部步桥。边长、折面节点、245 个小天窗的分布及内庭设备按公开照片复原。未含 Voyager、地下车库及完整园区。

[Gensler 设计资料](https://www.gensler.com/projects/nvidia) · [Enclos 幕墙模数与结构](https://enclos.com/project/nvidia/) · [The Architect’s Newspaper 屋面高度与采光](https://www.archpaper.com/2018/04/genslers-nvidia-headquarters-super-roof/) · [Kier + Wright 竣工实景](https://kierwright.com/project/nvidia-corporate-headquarters/)

### 03 · [特斯拉得州超级工厂](https://3d-studio-hazel.vercel.app/#models/giga-texas)

1179.783 × 29.619 × 353.87 米 · 3,480,720 个三角面 · 4.47 MiB · [参数与参考](../../scripts/architecture/giga-texas.json) · [可编辑建模脚本](../../scripts/architecture/giga-texas.py)

主厂房长 3,826 英尺（1,166.16 米），外墙高 80 英尺（24.38 米）。据航拍反推宽约 344 米、四角各切去约 66 米。整件外廓包括收货平台、门廊和排气筒。按北端切角、墙脚与檐口反推横截面。采用 1,128 英尺宽、216 英尺等距切角，主体包络约 3.378 亿立方英尺，与投产活动公布的 3.38 亿立方英尺相符。西面航拍与校正后的顶视图用于对齐五组留白。模型中共有 25,078 块独立几何光伏板，数量仅描述本次复原。

以 2022 年二季度屋顶和当年地面影像为准。板件数量、设备高度、门厅及背面月台按照片估算。未包含生产线、停车场、后续南端扩建和独立厂房。

[Tesla 厂区资料](https://www.tesla.com/giga-texas) · [投产活动公布的长度和体积](https://teslanorth.com/2022/04/08/elon-musk-details-teslas-giga-texas-worlds-largest-factory-by-volume/) · [投产时的高度记录](https://www.powernationtv.com/post/elon-musk-announces-cybertruck-release-optimus-robot-production-at-teslas-cyber-rodeo-event) · [Sendero Industries 北立面航拍](https://senderoindustries.com/project/giga-texas/) · [Tesla 二季度屋面全景及卫星对照](https://www.teslarati.com/teslas-giga-texas-solar-roof-space/) · [北端机组与光伏排布](https://www.teslarati.com/teslas-self-inscription-atop-gigafactory-texas-with-solar-panels-continues/)

### 04 · [NASA 飞行器装配大楼](https://3d-studio-hazel.vercel.app/#models/nasa-vab)

169.843 × 171.76 × 223.307 米 · 341,292 个三角面 · 2.63 MiB · [参数与参考](../../scripts/architecture/nasa-vab.json) · [可编辑建模脚本](../../scripts/architecture/nasa-vab.py)

主楼按 NASA 公布的宽 518、总长 716、高 525 英尺建模（157.89 × 218.24 × 160.02 米）。低跨高 64.01 米，巨门高 138.99 米。整件外廓计入外挑导轨、雨篷及约 11.74 米高的屋顶天线。四组门各有 4 扇横移门与 7 块升降板。按肯尼迪航天中心的两张不同年代照片配准南面与东侧，保留 2024 年南面标牌，校正门罩、压型钢板、旗帜的 50 颗星、转运门内桁架和顶面检修平台。

按 2024 年 7 月芯级转运时的南门状态重建。采光板分格、北面观景台与细节、屋面设备、天线与门内桁架据照片和历史调查估算。未含发射控制中心、运载器和完整内部工位。

[NASA · 高低跨与总体尺寸](https://www.nasa.gov/kennedy/partnerships/vehicleassemblybuilding/) · [NASA · 航天飞机设施调查，第 161–162 页](https://tdglobal.ksc.nasa.gov/servlet/sm.web.Fetch/SpaceShuttleSurvey.pdf?did=941647&rhid=1000&type=released#page=161) · [NASA · 南墙旗帜与徽记](https://www.nasa.gov/image-article/a-floridian-sunset/) · [NASA · Artemis II 芯级转运航拍](https://commons.wikimedia.org/wiki/File:Artemis_II_Core_Stage_Offload_and_Transport_to_VAB_%28KSC-20240724-PH-JBP01_0035%29.png) · [NASA · 四个装配间布局](https://commons.wikimedia.org/wiki/File:VAB_Layout.jpg)

### 05 · [上海中心大厦](https://3d-studio-hazel.vercel.app/#models/shanghai-tower)

124.113 × 632 × 129.603 米 · 2,373,552 个三角面 · 10.68 MiB · [参数与参考](../../scripts/architecture/shanghai-tower.json) · [可编辑建模脚本](../../scripts/architecture/shanghai-tower.py)

建筑最高点 632 米，主体结构约 580 米。以 45 米处为基准面，主弧半径 88.38 米，小弧半径约 19.453 米，凹口 95°。按分区加强层标高放样，外墙转至 605 米累计 120°，顶部随标高延续。按 9 个分区分离内外幕墙，环梁、吊杆、双层加强桁架、270 台风机、悬挑裙房、石材入口和旋转门均用几何制作。用两张街景回推相机，复核斜切塔冠、V 形折线、设备层和裙楼位置，另做灰模及局部检查。玻璃使用程序生成的城市反射。

按建成实拍还原主塔及相连裙房。逐层收分、楼板半径、裙房外廓、塔冠收边、风机叶片与入口细部含估算。玻璃内只制作可见构件，未含地下层和周边街区。

[上海中心 · 双层幕墙与造型](https://www.shanghaitower.com/news_2/14.html) · [Gensler · 幕墙设计与分格](https://www.gensler.com/uploads/document/242/file/Shanghai_Tower_Facade_Design_Process_11_10_2011.pdf) · [Sustainability · 基准截面与旋转表](https://www.mdpi.com/2071-1050/16/10/4146) · [香港理工大学 · 结构分区及标准层平面](https://ira.lib.polyu.edu.hk/bitstream/10397/6740/1/SHM%20of%20Shanghai%20Tower%20-%20R1.pdf#page=6) · [远大铝业 · 直立阶梯式幕墙](https://www.yuandacn.com/index.php/zh/projects-cn/69-domestic/shanghai/200-shanghai-center-building.html) · [上海中心 · 270 台风机](https://www.shanghaitower.com/news_2/34.html) · [Gensler · 裙房](https://www.gensler.com/projects/shanghai-tower-retail-podium) · [SWA · 露台和景观](https://www.swagroup.com/projects/shanghai-tower/) · [谷德 · 幕墙与入口实拍](https://www.gooood.cn/shanghai-tower-by-gensler.htm) · [The Facade Atlas · 街道实景与施工细节](https://www.thefacadeatlas.com/projects/tfa-000010-shanghai-tower-shanghai)

### 06 · [东方明珠广播电视塔](https://3d-studio-hazel.vercel.app/#models/oriental-pearl)

158.4 × 468 × 158.4 米 · 1,640,358 个三角面 · 6.87 MiB · [参数与参考](../../scripts/architecture/oriental-pearl.json) · [可编辑建模脚本](../../scripts/architecture/oriental-pearl.py)

以塔脚地坪到天线顶端 468 米为准。直筒直径 9 米，斜撑直径 7 米。下球直径 50 米，位于 68 至 118 米。上球直径 45 米，位于 250 至 295 米。塔座外径 158.4 米，中央大厅直径 60 米。顶部球心标高 342 米，观光层标称 351 米。竖筒与斜撑错位 60° 排列，十一颗球分别连接框架、旅馆或观光层。用金茂大厦俯拍和北外滩长焦实拍拟合相机，检查球心、连廊标高、支架与天线平台，另看玻璃节点、观景台、门厅及扇形雨篷。

太空舱外球有直径 14 米和 16 米两种记录，斜撑也有 58° 和 60° 两种记录。按两个机位校核后采用 16 米及 60°。五颗小球各约 12 米。斜撑节点、连廊间距、幕墙分格、天线设备与入口广场按照片估算。未含地下层、内部展陈和外围场馆。

[上海市土木工程学会 · 筒径、球径及结构](https://www.cnssce.org/50/201308/1220.html) · [第一财经 · 三个球体的上下标高](https://www.yicai.com/news/3009664.html) · [东方明珠 · 观光层及太空舱](https://www.opg.cn/cn/newsCenter/newsInfo/1542348219159158784.html) · [上海市文化和旅游局 · 总高及观光层](https://www.meet-in-shanghai.net/en/pudong-new-area/the-oriental-pearl-tv-tower-341119/) · [上海发布经凤凰网转载 · 塔座、太空厅及小球](https://news.ifeng.com/c/7i5hGcS1Uy6) · [上观新闻 · 江欢成回忆与结构手稿](https://www.jfdaily.com/wx/detail.do?id=113743) · [上观新闻 · 斜撑与设计沿革](https://www.jfdaily.com/wx/detail.do?id=12785) · [档海拾珍 · 结构方案及支撑角度](https://www.cngsda.net/dhsz/46458.jhtml) · [北外滩远景 · 比例复核](https://commons.wikimedia.org/wiki/File:Oriental_Pearl_Tower_view_from_the_North_Bund,_Oct._21st,_2026.jpg) · [金茂大厦俯拍 · 全塔与入口](https://commons.wikimedia.org/wiki/File:Oriental_Pearl_Tower_from_Jin_Mao_Tower.jpg) · [上球 · 幕墙网格实拍](https://commons.wikimedia.org/wiki/File:Fernsehturm_en_detail_%286923007840%29.jpg) · [下球 · 玻璃与连接件实拍](https://commons.wikimedia.org/wiki/File:CN_Shanghai_0806_%2875%29_%2817006642867%29.jpg) · [陆家嘴广场 · 近景](https://commons.wikimedia.org/wiki/File:Oriental_Pearl_Tower_20251126.jpg)

### 07 · [深圳平安金融中心](https://3d-studio-hazel.vercel.app/#models/ping-an-finance-centre)

175.4 × 599.1 × 133 米 · 1,959,200 个三角面 · 2.69 MiB · [参数与参考](../../scripts/architecture/ping-an-finance-centre.json) · [可编辑建模脚本](../../scripts/architecture/ping-an-finance-centre.py)

以 CTBUH 收录的北塔建筑高度 599.1 米、地上 115 层为准。依 KPF 剖面布置七个办公区和两组空中大堂。地面至第 35 层外墙按约 2.7° 外撇，中段竖直，第 97 层起内收。用地南北长约 175.4 米，东西最宽约 133 米。八根巨柱分段放样，转角由小切角逐步收成深槽。按两个远景和 KPF 的塔冠、雨棚特写回推机位，检查塔顶开口、竖鳍下沿、斜撑落点及设备层位置。按总图重建中庭、裙房和落客区，保留独立玻璃索网、错层面板和屋面构件。

取 KPF 竣工照片时期的北塔。塔身各层标高、宽度、斜切转角、窗格、塔顶设备和原商业裙房按图像与早期图纸推算。仅刻画从室外可见的门厅。未含早期方案天线、南塔、跨街天桥及 2025 年商场更新。

[KPF · 竣工照片与商业裙房](https://www.kpf.com/project/ping-an-finance-centre) · [CTBUH · 北塔高度、楼层与实拍](https://www.skyscrapercenter.com/shenzhen/ping-an-finance-center/54) · [ArchDaily · KPF 标准层与竖向分区图](https://www.archdaily.com/886473/ping-an-finance-centre-kpf) · [远大中国 · 幕墙类型与倾角](https://www.yuandacn.com/index.php/zh/projects-cn/85-domestic/guangdong/199-pingan-ifc.html) · [土木在线 · 原方案总图及裙房布局](https://bbs.co188.com/thread-9928495-1-1.html) · [深圳福田 · 商场改造时间](https://www.szft.gov.cn/en/news/news/content/post_12187128.html) · [土木在线 · 早期结构方案的标准层高](https://bbs.co188.com/thread-9330602-1-1.html) · [AICO · 商业裙房更新前实拍](https://www.sohu.com/a/969000035_121124642)

### 08 · [广州塔](https://3d-studio-hazel.vercel.app/#models/canton-tower)

177 × 600 × 195 米 · 3,587,632 个三角面 · 11.93 MiB · [参数与参考](../../scripts/architecture/canton-tower.json) · [可编辑建模脚本](../../scripts/architecture/canton-tower.py)

按广州市公布的 600 米总高和 450 米控制截面建模。外筒在 −10 米为 80 × 60 米，278.8 米腰部为 27.5 × 20.65 米，450 米处为 54 × 40.5 米。核心筒 17 × 14 米。主柱直径从 2 米过渡到 1.2 米，环梁直径 0.8 米，斜撑直径 0.85 至 0.7 米。依 2011 年公开信息布置 1,088 级云梯和 16 个直径约 3.2 米的球舱，轨道沿 15.5° 倾斜平面。按南面全塔照片、江对岸视图、塔脚仰视和塔顶斜轨俯视校对剪影。斜环和外筒柱用相交平面求交，主柱和斜撑按相邻节点相接。压缩文件重新导入后，云梯踏步、护栏和玻璃与外筒五组构件的 15 组网格相交检查均为零。

CTBUH 另记 604 米。主体与天线分界有 450 米及 454 米两种记录，按斜屋顶分别处理。外筒偏心、钢管中间线形、环梁逐圈位置、灯具、玻璃分格、步道的 18 个螺旋圈与平台转角、桅杆设备和地面入口位置和广场边界均含估算。只做外露楼层和塔前广场，不含地下室与外围商业街。

[广州市委网信办 · 总高及三个控制椭圆](https://www.gzwxb.gov.cn/context/contextId/205808) · [香港理工大学 · 第 54 至 58 页，核心筒与桅杆](https://theses.lib.polyu.edu.hk/bitstream/200/8475/1/b28906081.pdf#page=54) · [安全管理网 · 施工期钢管外径](https://www.safehoo.com/Essay/Build/201004/42495.shtml) · [土木在线 · 斜交网格和牛腿](https://bbs.co188.com/thread-9937099-1-1.html) · [设计方 IBA · 塔身及幕墙](https://www.archdaily.com/89849/canton-tower-information-based-architecture) · [广州塔运营方 · 公开转让说明书第 54 至 55 页，功能分区](https://spdf.askci.com/870972-%E8%82%A1%E8%BD%AC%E4%B9%A6.pdf#page=54) · [中国水业网 · 塔楼分段和标高](https://www.water8848.com/news/201406/12/18561.html) · [羊城晚报 · 设计阶段的中心错位与扭转](https://news.sina.com.cn/o/2006-11-08/151710446296s.shtml) · [中新网 · 摩天轮轨道坡度](https://www.chinanews.com/df/2011/10-01/3367338.shtml) · [新快报 · 球舱直径及调平机构](https://news.sina.com.cn/c/2011-08-24/045523040447.shtml) · [CTBUH · 另一高度记录及近景照片](https://www.skyscrapercenter.com/guangzhou/canton-tower/9385/) · [南侧实拍 · 全塔与广场](https://commons.wikimedia.org/wiki/File:Canton_Tower_20241027_%28cropped%29.jpg) · [江对岸 · 北面](https://commons.wikimedia.org/wiki/File:Canton_Tower_from_Haixinsha_Bridge_5.jpg) · [下层主柱与幕墙实拍](https://commons.wikimedia.org/wiki/File:广州塔_-_2026-05-11_03.jpg) · [早期步道 · 1,088 级台阶](https://news.sina.com.cn/c/2011-01-22/030921855914.shtml) · [坚朗 · 钢结构](https://www.kinlong.com/case-landmark/13.html)

### 09 · [国家体育场「鸟巢」](https://3d-studio-hazel.vercel.app/#models/beijing-national-stadium)

296.4 × 69.21 × 332.3 米 · 10,112,149 个三角面 · 14.43 MiB · [参数与参考](../../scripts/architecture/beijing-national-stadium.json) · [可编辑建模脚本](../../scripts/architecture/beijing-national-stadium.py)

以 2008 年田径赛时构型为参照。屋盖投影南北长 332.3 米，东西宽 296.4 米。按结构设计论文控制高低檐标高 68.5 和 40.1 米，并用竣工资料中的 69.21 米校核含屋面构造的总高。24 个柱位在 313 × 266 米椭圆上约每 37.958 米设一组，屋盖开口 185.3 × 127.5 米。看台按相切圆弧和不同层的排距放样，为走道、出入口及短边大屏留空后排入 91,000 个独立座椅。依据钢构平面分割屋膜，保留内外两套膜面与中间桁架。九道跑道内缘半径 36.5 米，直段各长 84.39 米。对照北侧航拍、西广场、临水及场内实拍，另检查柱脚、交叉楼梯和座椅特写。对导出模型的 24 道外廊楼梯做 43,200 次向上射线抽查，检查斜撑、楼板等是否侵入行走空间。屋面分区在排序前区分内外边界，校验两者之间的平面覆盖面积，允许折线逼近产生 0.1% 的偏差。

尺寸按文献中不同部位的测量口径分别控制。主弦线形依结构平面拟合，次梁位置、楼梯平台、看台分区配色、灯光和器材含推算。座位按赛时总数分配。台基裁至屋盖投影，立面收边为示意，不含地下空间、园区和临时开幕式装置。

[中国建筑设计研究院 · 建筑说明及临水立面](https://cadg.com.cn/cn/works/549/) · [Herzog & de Meuron · 设计及建造记录](https://www.herzogdemeuron.com/projects/226-national-stadium/) · [奥雅纳 · 建筑与双层膜](https://www.arup.com/en-us/projects/chinese-national-stadium/) · [The Arup Journal 2009(1) · 第 8 至 18、32、36 页](https://www.arup.com/globalassets/downloads/arup-journal/the-arup-journal-2009-issue-1.pdf#page=12) · [范重等 · 结构尺寸、布置图 2 与立面楼梯](https://www.xiaonianduan.com/media/Design_and_reserach_of_large-span_steel_structure_for_the_National_Stadium.pdf#page=3) · [纪晓东等 · 钢屋盖控制尺寸](https://pubs.cstam.org.cn/data/article/jdc/preview/pdf/dlxykzxb200703016.pdf#page=3) · [湖北省住建厅 · 竣工资料](https://zjt.hubei.gov.cn/bmdt/ztzl/hbcjda/gzdt_7471/201910/t20191028_80142.shtml) · [北京奥促会 · 看台、桁架及北侧高位实拍](https://en.beijing2008.cn/c/2021-11-11/6466.shtml) · [杨嗣信 · 箱形截面与组合柱](https://www.haoguliao.com/grow/hnt/3103.html) · [国家体育场 · 建筑及座席总数](https://www.n-s.cn/aboutindex.html) · [国家体育场 · 梯段与环形带](https://www.n-s.cn/article_9ffcad28ddb441c7ba0ce61a8335b980.html) · [北京旅游网 · 田径场及草坪规格](https://www.visitbeijing.com.cn/article/47QrGo22VJI?device=amp) · [世界田联 · 400 米跑道放样图 2.2.1.1](https://worldathletics.org/download/download?filename=7d39b677-8043-45f4-89f4-6c8814023057.pdf&urlslug=Track+and+Field+Facilities+Manual+2019+Edition+-+Chapters+1-3#page=30)

### 10 · [北京大兴国际机场](https://3d-studio-hazel.vercel.app/#models/daxing-airport)

1232.38 × 50 × 1077.554 米 · 8,117,638 个三角面 · 18.62 MiB · [参数与参考](../../scripts/architecture/daxing-airport.json) · [可编辑建模脚本](../../scripts/architecture/daxing-airport.py)

混凝土结构东西宽 1,144 米、南北长 996 米。中央采光顶直径约 80 米，顶点标高约 50 米。外廓另计出挑屋檐和接机设备。79 个登机口、104 座登机桥与 168 个桥头分别计数。用首层和屋顶平面分别放样楼板、檐口和花园开口，再以北京建院斜俯视、北侧航拍及正上方特写核对指廊端点、中央六向肋条和气泡窗。保留双层出发平台、八根 C 形柱、值机岛、连桥、三种接机组合和五座庭院。检查压缩后楼板网格的实际边界和接机设备实例数。

参考通航初期平面与照片重建地上主航站楼。屋面曲率、层高、庭院和可见室内陈设近似。机位分配、编号、桥型和停放姿态为示意。未含地下部分、北侧独立楼群、跑道和机坪。

[北京市建筑设计研究院 · 航站区技术指标](https://www.biad.com.cn/view/id/118/) · [民航局 · 2.2 大兴机场混凝土结构范围](https://www.caac.gov.cn/XXGK/XXGK/GFXWJ/202301/P020230130321049517480.pdf#page=29) · [北京市重点站区管委会 · 五指廊及登机桥数量](https://zdzqgw.beijing.gov.cn/zqfw/bjdxgjjc/bjdxgjjcjs/202410/t20241012_3917907.html) · [中国国家博物馆 · 网架厚度与起伏](https://www.chnmuseum.cn/zp/zpml/gshww/202209/t20220907_257313.shtml) · [北京建院 · 指廊轴线及双层出港平台](https://www.biad.com.cn/project/id/10/) · [ArchDaily · 屋顶平面](https://www.archdaily.com/925536/beijing-daxing-international-airport-zaha-hadid-architects/5d8cb32a284dd1becc000215-beijing-daxing-international-airport-zaha-hadid-architects-roof-plan) · [ArchDaily · 首层平面](https://www.archdaily.com/925536/beijing-daxing-international-airport-zaha-hadid-architects/5d8cb35f284dd1becc000217-beijing-daxing-international-airport-zaha-hadid-architects-floor-plan-l1) · [ArchDaily · 四层平面](https://www.archdaily.com/925536/beijing-daxing-international-airport-zaha-hadid-architects/5d8cb316284dd1becc000214-beijing-daxing-international-airport-zaha-hadid-architects-floor-plan-l4) · [建筑实景 · 北侧鸟瞰、六向天窗及室内](https://www.sohu.com/a/350580308_99964701) · [北京城建 · C 形柱、网架和采光顶](https://www.bucg.com/xwxx/mtjj/20190703/15362.shtml) · [北京建院 · 五座庭院景观](https://www.biad.com.cn/project/id/49/) · [实地探访 · 各指廊庭园](https://m.thepaper.cn/baijiahao_14638113) · [北京工程勘察设计协会 · 五园点位与设计](https://bp.bjkcsj.com/html/2023-03/1307.html) · [中国民用机场协会 · 登机桥和桥头统计，第 140 页](https://www.chinaairports.org.cn/u/cms/www/202112/13095132i1mv.pdf#page=140) · [大兴区 · 单桥、双桥与三桥](https://dxjjjc.bjdx.gov.cn/jjjcw/xwdt35/bddt/1469581/index.html)

### 11 · [故宫太和殿](https://3d-studio-hazel.vercel.app/#models/hall-of-supreme-harmony)

130.917 × 35.05 × 97.541 米 · 12,823,408 个三角面 · 12.28 MiB · [参数与参考](../../scripts/architecture/hall-of-supreme-harmony.json) · [可编辑建模脚本](../../scripts/architecture/hall-of-supreme-harmony.py)

太和殿高 26.92 米，连台基高 35.05 米。台明按殿阔 63.93 米、进深 37.17 米定位。柱网东西 60.13 米、南北 33.35 米。整件外廓包含三台南部、台阶和螭首。龙椅座宽 1.585 米、通高 1.725 米。按十一间面阔、五间进深独立复核 72 个柱位，六根贴金云龙柱随内圈落位。八列角脊各有骑凤仙人、十兽和垂兽。月台含日晷、嘉量、龟鹤和十八座铜鼎。按故宫太和门方向照片核对檐口、正吻和丹陛，再以背面、灰模、走兽、匾额、门扇、龙椅与藻井近景复核。室内离线检查加柔光，导出的 GLB 不含灯光。

据故宫院藏资料、柱网研究和照片重建。三台只取太和殿一段，北侧收于通往中和殿的连接处。各级台面、举折曲线、斗栱细部、瓦垄数量、彩画、脊兽雕饰和殿内陈设按图推定。不含两翼廊庑及相邻殿宇。

[故宫博物院 · 殿高、形制、大吻与陈设](https://www.dpm.org.cn/explore/building/236465.html) · [结构分析 · 第一图柱距及殿身剖面](https://multimedia.scmp.com/culture/article/forbidden-city/downloads/M2014.pdf#page=2) · [广东工业大学 · 座基尺寸、平面与南立面](https://jianzhushi.gdut.edu.cn/zgjzs/gdmtlm/gd.htm) · [故宫博物院 · 大木结构与营造尺度](https://www.dpm.org.cn/Uploads/File/pdf/63/8e/ce/638ece58a915fc2274f338f82f53209e.pdf#page=1) · [故宫博物院 · 工字形三台](https://artsandculture.google.com/story/1AWx0BllwxhDJg?hl=zh-CN) · [故宫博物院 · 走兽与瓦件规格](https://img.dpm.org.cn/Uploads/File/2018/06/04/u5b1530b6437db.pdf#page=3) · [西南交通大学 · 溜金斗栱构造](https://xnjdxb.swjtu.edu.cn/cn/article/doi/10.3969/j.issn.0258-2724.2015.05.017) · [三台排水 · 螭首尺寸](https://www.thepaper.cn/newsDetail_forward_24057721) · [太和殿木构图解与实景](https://www.thepaper.cn/newsDetail_forward_8974236) · [太和殿与广场 · 外朝平面](https://www.sohu.com/a/312794936_100189232) · [故宫博物院 · 雕龙髹金大椅](https://young.dpm.org.cn/info/305)

### 12 · [天坛祈年殿](https://3d-studio-hazel.vercel.app/#models/hall-of-prayer)

97.196 × 38.2 × 97.196 米 · 16,041,110 个三角面 · 11.84 MiB · [参数与参考](../../scripts/architecture/hall-of-prayer.json) · [可编辑建模脚本](../../scripts/architecture/hall-of-prayer.py)

祈谷坛底到宝顶 38.2 米。三层坛合高 5.2 米，直径依次为 90.3、79.3、68.2 米。外檐柱中心圆直径 24.2 米，下檐瓦当外缘直径 32.72 米。四根龙井柱各高 19.2 米、直径 1.2 米。总宽和进深含出阶。以实心瓦当、滴水和分段曲面逐垄放样，下、中、上檐分别采用五、七、九踩斗栱。核验 24 道九级台阶、12 扇五抹格扇、36 扇三抹槛窗、28 根主柱与中檐下 120 格天花，另从导出柱身网格反算柱圈和龙井柱直径。对照南立面、侧拍匾额、彩画、祭台和龙凤藻井检查近景。用南面照片拟合机位，统一到 893 像素宽后沿三层屋面左右边缘取 262 个竖向截面，轮廓纵坐标平均绝对差约 2.4 像素，仅反映这一机位的画面差。

参考现存殿坛、剖面和照片作外观重建。各层檐口标高、内圈柱距、台阶角度和祭台尺度由图像推算。瓦垄、斗栱、栏板、彩画、题字和供器纹样为近似复原。只含祈年殿及祈谷坛，省略院墙、配殿与游览设施。

[天坛公园 · 祈年殿与祈谷坛](https://www.tiantanpark.cn/scenic_spot_list_g7yU_96/detail/1169.html) · [北京市公园管理中心 · 三层坛与柱网](https://gygl.beijing.gov.cn/mlgy/mlgy_gyjg01/201912/t20191211_1048233.html) · [北京市政府 · 坛殿总高与外檐柱圈](https://japanese.beijing.gov.cn/specials/parktours/guidevisitors/templeofheaven/mustsee/202301/t20230113_2899002.html) · [北京市文物局 · 檐口外径](https://wwj.beijing.gov.cn/bjww/resource/cms/article/362762/515628/2018052316192538218.pdf#page=39) · [北京市文物局 · 八陛与御路雕刻](https://wwj.beijing.gov.cn/bjww/resource/cms/article/bjww_362762/10861809/2020090816561436486.pdf#page=66) · [中国文化研究院 · 门窗、格井与彩画](https://chiculture.org.hk/sc/china-five-thousand-years/3667) · [故宫博物院 · 李乾朗绘祈年殿剖视](https://img.dpm.org.cn/Uploads/File/pdf/c8/dd/c5/c8ddc5fc1b0f233006a9fbd3a2d263d9.pdf) · [澎湃新闻 · 祈年殿分层解析](https://m.thepaper.cn/newsDetail_forward_6948987) · [北京旅游网 · 祈年殿图集](https://s.visitbeijing.com.cn/gallery/16389) · [土木在线 · 斗栱层次](https://bbs.co188.com/thread-10496402-1-1.html)

### 13 · [哈利法塔](https://3d-studio-hazel.vercel.app/#models/burj-khalifa)

181.225 × 829.8 × 172.131 米 · 6,205,704 个三角面 · 5.59 MiB · [参数与参考](../../scripts/architecture/burj-khalifa.json) · [可编辑建模脚本](../../scripts/architecture/burj-khalifa.py)

最低前场为零点。建筑高度 828 米，计入尖端附属件为 829.8 米。124 层和 148 层观景台分别为 452 米和 555 米。三翼按 9 米开间逐段收进，核心筒与塔冠转换方向。三座入口亭各设十柱，按承包商资料给双层索网幕墙留 1.5 米空腔。从压缩后的网格量取柱心距为 3.40 米，尖端下方直径 1.50 米圆台的顶面落在 828 米。按 SOM 远景和入口承建方仰拍图校对，另检查灰模、玻璃、百叶、露台、检修吊臂、塔尖。远景统一为 1,034 像素高，避开低处邻楼，在第 95 至 770 行每隔 3 行测左右轮廓，共 226 个截面，两侧平均绝对差约 1.4 像素，仅反映该机位的配准结果。

依据公开平面、剖面、吊装图和实拍重建。层间标高、退台细分、幕墙排版、屋顶设备和入口景观按图估算。前场只保留近塔部分，未还原所有内装与周边城区。

[SOM 事务所 · 建成照片与三翼设计](https://www.som.com/projects/burj-khalifa/) · [CTBUH · 建筑高度、尖端与测量起点](https://www.skyscrapercenter.com/building/burj-khalifa/3-2) · [哈利法塔 · 幕墙与结构](https://www.burjkhalifa.ae/the-tower/structures/) · [哈利法塔 · 分层观景台](https://www.burjkhalifa.ae/experiences/observation-decks/) · [纽约摩天大楼博物馆 · 剖面与幕墙样板](https://www.skyscraper.org/exhibitions/worlds-tallest-building-burj-dubai/) · [SOM · 电梯分区图](https://www.skyscraper.org/wordpress/wp-content/uploads/2019/07/Burj-Khalifa-Elevators-Stacking-Diagram.jpg) · [摩天大楼博物馆 · 塔冠吊装与平面](https://old.skyscraper.org/EXHIBITIONS/TEN_TOPS/burj.php) · [建筑实录 · 结构开间与退台](https://www.fmsp.com/pdf/BurjKhalifa_ArchRec_Aug2010_web.pdf#page=14) · [Waagner Biro · 三座双层索网入口亭](https://www.wb-sg.com/projects/burjkhalifa/) · [VSL · 顶升钢管构造](https://vsl.com/projects/pinnacle-of-burj-khalifa) · [分层平面图 · 图 5](https://dergipark.org.tr/en/download/article-file/3845425#page=4) · [Ray Fleury · 退台序列示意](https://www.burjdubaiskyscraper.com/2007/Fury_plans/The%20Tier%20Methodology%20of%20the%20Burj%20Dubai.pdf#page=2) · [观景台与裙房平面参考](https://www.bernardsmith.name/visiting_dubai/dubai_burj_khalifa/)

### 14 · [埃菲尔铁塔](https://3d-studio-hazel.vercel.app/#models/eiffel-tower)

125 × 330 × 125 米 · 8,536,332 个三角面 · 11.67 MiB · [参数与参考](../../scripts/architecture/eiffel-tower.json) · [可编辑建模脚本](../../scripts/architecture/eiffel-tower.py)

广场为零点，四脚外包 125 米见方，支座组中心距 101.4 米。三层地板标高为 57.63、115.73、276.13 米，含 2022 年加装的 6 米天线总高 330 米。以埃菲尔原始图册控制四支座组、分段宽度、格构与装饰拱，按现代资料复原第一层展亭与顶部 DAB+ 天线。回读成品核实 125 米见方、330 米总高、四组各 29 段、72 个铭名和三层地面标高。沿 1,665 级踏步各取三点，4,995 条向上 2.02 米的净空射线通过。比对战神广场正立面、塔下仰视、第一层露台与塔尖。正面单张照片裁至 1,316 × 2,106 像素，选取未被前景树木遮挡的 516 个横截面，双侧轮廓绝对偏差平均 1.51 像素，中位 1 像素，局部最大 40 像素，仅用来核对该机位的投影。重读 GLB 确认四座塔脚共有八个独立向内的入口，每座两面朝向相互垂直。

按 2025 年日间外观重建。原始图册控制主结构，现代二层挑檐、楼梯分跑、栏网、铆钉和通信设备按照片及图纸估算，电梯与展亭仅表现可见部分。未包含地下机械、外围公园和临时活动装饰。

[Gustave Eiffel · La Tour de trois cents mètres, Texte et Planches I, III, V, VII–XVII, XXXI](https://doi.org/10.3931/e-rara-28271) · [Tour Eiffel · Construction et assemblage](https://www.toureiffel.paris/fr/le-monument/histoire) · [Eiffel · La Tour Eiffel en 1900, repères d’altitude](https://fr.wikisource.org/wiki/Page%3AEiffel_-_La_tour_Eiffel_en_1900%2C_1902.djvu/40) · [Tour Eiffel · Les 72 noms](https://www.toureiffel.paris/fr/actualites/130-ans/les-72-noms-inscrits-sur-la-tour-eiffel-qui-pourquoi) · [MOATTI STUDIO · Tour Eiffel, 1er étage](https://www.moattistudio.com/fr/projets/tour-eiffel-1er-etage) · [ArchDaily · Moatti, plan et coupe du sol vitré](https://www.archdaily.com/577005/eiffel-tower-s-first-floor-refurbushment-agence-moatti-riviere) · [Tour Eiffel · 327, 347, 1 665 marches](https://www.toureiffel.paris/fr/actualites/visite/les-escaliers-decouvrez-la-tour-eiffel-autrement) · [Ville de Paris · Ascenseur du pilier nord](https://www.paris.fr/pages/le-pilier-nord-de-la-tour-eiffel-a-retrouve-son-ascenseur-30100) · [TDF · Antenne DAB+ du 15 mars 2022](https://www.tdf.fr/la-tour-eiffel-prend-de-la-hauteur-le-groupe-tdf-installe-une-nouvelle-antenne/) · [Commons · Champ-de-Mars, contrôle de face](https://commons.wikimedia.org/wiki/File%3AEiffel_Tower_located_on_the_Champ_de_Mars_in_Paris%2C_France.jpg) · [Commons · Avril 2025, contre-plongée](https://commons.wikimedia.org/wiki/File%3ALa_tour_Eiffel_sous_le_soleil.jpg)

### 15 · [悉尼歌剧院](https://3d-studio-hazel.vercel.app/#models/sydney-opera-house)

157.498 × 67 × 227.407 米 · 11,520,910 个三角面 · 21.76 MiB · [参数与参考](../../scripts/architecture/sydney-opera-house.json) · [可编辑建模脚本](../../scripts/architecture/sydney-opera-house.py)

主厅两端壳尖纵向间距 121 米，球面半径 246 英尺（74.98 米）。主梯宽 86 米，东侧另有 10 米。按水面至主壳尖 67 米、主梯至北端约 186 米定位。前庭、滨海步道和海堤计入总外包，前庭标高 3.60 米。用 14 组对称扇面定位 264 根拱肋和 2,026 段预制肋块。合并统计为 4,228 块人字板，主面 976,234 片、侧面 154,678 片（均含切边）。主梯下保留 26 根短梁和 21 根长梁。对照北岸、西立面和南侧主梯三组照片，并检查灰模、板缝、拱底、柱廊和玻璃角部。西立面 1,512 像素宽的同机位图抽取 1,137 列天际线，平均绝对偏差约 1.84 像素，壳尖遮挡突变处仍有偏差。压缩 GLB 的 42 级主梯共 1,974 个采样点，高度相对脚本设定最大误差 0.04 毫米。主厅与歌剧厅的屋面基层最近相距约 6.46 米。

按 2017 年保护规划与历年照片重建。壳脚、侧帆、玻璃分格、梯级、标牌与海堤轮廓为推定。4,228 块屋面板按名义 120 毫米瓷砖铺排，切边另计，铺片数与实物砖数有别。仅表现玻璃后的可见构件，未含完整观众厅、后台、地下空间及整个南广场。

[Sydney Opera House · The Spherical Solution](https://www.sydneyoperahouse.com/our-story/the-spherical-solution) · [Sydney Opera House · CMP 2017, plans and sections](https://www.sydneyoperahouse.com/sites/default/files/collaborodam_assets/soh-cmp-interactive-1.pdf#page=13) · [CMP · Monumental Steps and Podium](https://www.sydneyoperahouse.com/sites/default/files/collaborodam_assets/soh-cmp-interactive-1.pdf#page=55) · [CMP · Primary datum and AHD levels](https://www.sydneyoperahouse.com/sites/default/files/collaborodam_assets/soh-cmp-interactive-1.pdf#page=117) · [Jørn Utzon · 1962 Yellow Book](https://www.sydneyoperahouse.com/our-story/construction-begins) · [The Arup Journal · September 1973, pp. 10–13, 22–25, 30–33](https://www.arup.com/en-us/projects/the-arup-journal-1970s/the-arup-journal-1973-issue-3/) · [Biomimetics 7(1), 24 · Height and length](https://www.mdpi.com/2313-7673/7/1/24) · [Behind a Great Project · Roof and foyer sections](https://behindagreatproject.com/structure/sydney-opera-house/) · [Commons · W elevation](https://commons.wikimedia.org/wiki/File:Sydney_opera_house_side_view.jpg) · [Commons · Harbour elevation](https://commons.wikimedia.org/wiki/File:Sydney_Opera_House_mid-morning_b.jpg) · [Commons · Forecourt](https://commons.wikimedia.org/wiki/File:Sydney_Opera_House_%28Front_2%29.jpg) · [Commons · Chevron detail](https://commons.wikimedia.org/wiki/File:Sydney_Opera_House_Ceramic_Tile_Pattern.jpg)

### 16 · [圣家堂](https://3d-studio-hazel.vercel.app/#models/sagrada-familia)

124 × 174.8 × 144 米 · 11,556,413 个三角面 · 27.70 MiB · [参数与参考](../../scripts/architecture/sagrada-familia.json) · [可编辑建模脚本](../../scripts/architecture/sagrada-familia.py)

以 2026 年 9 月工程通报为时间点，保留已立起的 14 座塔。十字架高 17 米、横跨 13.5 米，最高点距中殿地面 172.5 米。圣母塔高 138 米，四福音塔高 135 米。场地按室内外高差约 2.3 米放样，故整件含底板高 174.8 米。中殿开间 7.5 米，侧廊、中殿、交叉部和后殿拱顶按 30、45、60、75 米定位。主塔石梯连接 85 和 143.5 米两座平台。以 60 根树状石柱支持券拱和采光井，保留 122 组长椅、七边形华盖、50 盏灯、七座放射状小堂和西圣器室。按两张 2026 年现场照拟合相机，以十字架顶轴、星体中心和四个钟塔顶作为每张图的六个锚点，投影平均偏差约 2.14 像素和 7.25 像素（图宽 813 和 748 像素）。该偏差仅反映同机位轮廓对齐。压缩后复查 488 个分枝端部与穹顶构件的交接，并在主塔石梯、东西入口台阶和楼前站位检查 1,430 处落脚与上方空间。

按图册与多角度照片重建，广场和街区边缘按简化平地处理。塔位、彩窗拼片、人物雕像、刻字、校舍、施工区域与局部接缝含推算。主塔石梯暂按七圈 336 级放样。未建四座未来的荣耀面钟塔、跨街阶梯、升天小堂蓝顶、地下空间与临时塔吊。另有室内补光用于渲染复核。

[Sagrada Família · 2026 年 9 月工程进度](https://sagradafamilia.org/en/detalle/-/asset_publisher/7JWibz9G2KUY/content/la-sagrada-familia-avanca-en-la-darrera-fase-de-construccio-del-temple-projectat-per-antoni-gaudi) · [Sagrada Família · 钟塔、灯塔及圣器室](https://sagradafamilia.org/documents/20142/1693659/SF_Booklet_10_20260227_digital_AF.pdf/b2061581-3ab8-b179-44b6-7825004f4162) · [Sagrada Família · 中殿平面与拱顶](https://sagradafamilia.org/documents/20142/1693659/SF_Booklet_09_20260227_digital_AF.pdf/96d648e4-1172-58bd-fa7b-886ebb516b36) · [Sagrada Família · 诞生立面](https://sagradafamilia.org/documents/20142/1693659/SF_Booklet_06_20260227_digital_AF.pdf/df0f7f01-0ebc-3bae-02a2-2e591e41a2ed) · [Sagrada Família · 受难立面](https://sagradafamilia.org/documents/20142/1693659/SF_Booklet_07_20260227_digital_AF.pdf/e90939fd-d839-84dd-e6fb-d978903421f6) · [Sagrada Família · 荣耀立面](https://sagradafamilia.org/documents/20142/1693659/SF_Booklet_08_20260227_digital_AF.pdf/5b1ae4de-8917-2c03-b419-9d28450194c7) · [Sagrada Família · 主塔施工剖面](https://blog.sagradafamilia.org/en/phases-construction-jesus-tower/) · [Sagrada Família · 143.5 米平台与石梯](https://sagradafamilia.org/en/-/la-torre-de-jesus-continua-avancant) · [Sagrada Família · 十字架吊装和铭文](https://sagradafamilia.org/en/-/una-creu-que-arriba-al-cel-de-barcelona) · [Sagrada Família · 圣母塔冠与星体](https://sagradafamilia.org/en/-/ultim-pas-abans-de-culminar-la-torre-de-la-mare-de-deu) · [Sagrada Família · 四福音塔](https://sagradafamilia.org/en/detalle/-/asset_publisher/7JWibz9G2KUY/content/culminen-les-torres-dels-evangelistes-mateu-i-joan) · [Sagrada Família · 象征物与九米翼面](https://sagradafamilia.org/en/-/la-sagrada-familia-comenca-a-col-locar-les-peces-que-culminaran-les-torres-dels-evangelistes-lluc-i-marc) · [Sagrada Família · 石柱几何](https://blog.sagradafamilia.org/en/columns-sagrada-familia-geometry-mechanics-materials-stone-forest/) · [Sagrada Família · 彩窗分区](https://blog.sagradafamilia.org/en/stained-glass-light-colour-creation/) · [Sagrada Família · 祭坛华盖](https://blog.sagradafamilia.org/en/significat-baldaqui/) · [Sagrada Família · 圣母升天小堂雕塑](https://blog.sagradafamilia.org/en/how-are-the-sculptures-for-the-chapel-pf-the-assumption-being-made-and-symbology/) · [Sagrada Família · 玫瑰回廊](https://blog.sagradafamilia.org/en/discovering-portal-of-the-rosary/) · [Granits Barbany · 西侧四座钟塔与过桥](https://www.granitsbarbany.com/en/the-facade-of-the-passion-history-and-symbolism-of-the-most-terrifying-facade-of-the-sagrada-familia/) · [El Nacional · 塔群高度和建造顺序](https://www.elnacional.cat/ca/barcelona/18-torres-sagrada-familia-les-fetes-pendents_678308_102.html) · [Marius Comper · 中殿与地面高程差](https://mariuscomper.uk/sagrada-familia-montjuic/en/) · [Gaudí · 校舍平剖面，第 83 页](https://www.almendron.com/blog/wp-content/images/2014/07/CatalogoGaudi.pdf#page=83) · [Google Arts & Culture · 校舍曲面](https://artsandculture.google.com/asset/conoid-roof-of-the-sagrada-fam%C3%ADlia-school-antoni-gaud%C3%AD-i-cornet/ywFReZ11KXH3zg) · [Wikimedia Commons · 规划示意与方位](https://commons.wikimedia.org/wiki/File%3ASagrada_Familia_Color_Diagram.svg) · [Wikimedia Commons · 2026 年诞生面实拍](https://commons.wikimedia.org/wiki/File%3AView_of_Sagrada_Familia_2026.jpg) · [Wikimedia Commons · 2026 年受难面实拍](https://commons.wikimedia.org/wiki/File%3ASagrada_Fam%C3%ADlia_exterior_Barcelona_2026.jpg) · [Wikimedia Commons · 东入口与台阶](https://commons.wikimedia.org/wiki/File%3ASagrada_Fam%C3%ADlia._Fa%C3%A7ana_del_Naixement_%28cropped%29.jpg) · [Wikimedia Commons · 普罗旺斯街侧后殿](https://commons.wikimedia.org/wiki/File:142_Bas%C3%ADlica_de_la_Sagrada_Fam%C3%ADlia_%28Barcelona%29,_fa%C3%A7ana_nord,_absis,_c._Proven%C3%A7a.jpg) · [Wikimedia Commons · 中殿天窗](https://commons.wikimedia.org/wiki/File%3ACeiling_of_the_nave_-_Interior_of_Sagrada_Fam%C3%ADlia_-_Barcelona_2014.JPG)

### 17 · [东京晴空塔](https://3d-studio-hazel.vercel.app/#models/tokyo-skytree)

157.614 × 634 × 96.875 米 · 10,641,150 个三角面 · 12.06 MiB · [参数与参考](../../scripts/architecture/tokyo-skytree.json) · [可编辑建模脚本](../../scripts/architecture/tokyo-skytree.py)

以塔脚地面为零，避雷针顶高 634 米。正三角形边长约 68 米，钢管轴线在 315 米处过渡到直径 32 米的圆，至 495 米处收至约 18 米。心柱直径 8 米、高 375 米。第一展望台的三层在 340、345、350 米。上层回廊按 114 米斜长从 445 米接到 450 米。两台 6 × 6 × 4.2 米的倒立摆阻尼器分别位于 620 和 625 米。核对 50 个机位和整体灰模。压缩模型复测 634 米，心柱内计 2,552 级。复核两座 6 × 6 × 4.2 米配重装置、16 排各 40 面的 UHF 天线。对心柱、第一展望台、回廊、塔顶、三段广场楼梯与步道抽测 23,548 处脚面和 2.108 米净空，最大落差约 1.49 毫米。广场起步点在 10 毫米包边外 3 毫米取样。全塔实拍匹配图（957 × 997）天空段的 1,398 个轮廓点平均横差 2.17 像素，双展望台长焦图（694 × 1,240）2,480 点平均 4.79 像素，误差集中于中继天线和上层回廊。只衡量对应机位的可见轮廓。

依据日建设计图册、施工记录、塔院平面与实拍重建。整件宽深含广场及商场局部。下部钢管分段与接头、2,552 级的逐层分配、入口平台高差、回廊转弯、设备位置、配重内部和绿化均有推算。未建全部商场、地基、地下空间和东京城市背景。渲染复核另设室内补光。

[东京晴空塔 · 概要与尺寸](https://www.tokyo-skytree.jp/about/outline/) · [东京晴空塔 · 塔身与心柱](https://www.tokyo-skytree.jp/group/pre-learning/skytree/construction/parts.php) · [日建设计 · 建筑照片与设计资料](https://www.nikken.co.jp/ja/projects/highrise/tokyo_sky_tree.html) · [Nikken Journal 12 · 平剖面与钢管曲线（第 10 至 19 页）](https://www.nikken.co.jp/ja/insights/publication/journal_archive/p4iusj0000001hyd-att/Journal-2012_Autumn.pdf#page=6) · [大林组 · 鼎型塔脚合拢](https://www.obayashi.co.jp/solution_technology/detail/skytree07.html) · [电气设备学会 · 塔体结构与节距](https://www.jstage.jst.go.jp/article/ieiej/32/10/32_721/_pdf/-char/ja#page=3) · [墨田区 · 2,552 级台阶](https://www.city.sumida.lg.jp/wkg/kuhou/backnum/241011/kuhou03.html) · [东京晴空塔 · 天望回廊](https://www.tokyo-skytree.jp/floor/tembogalleria/) · [大林组 · 玻璃回廊截面](https://www.obayashi.co.jp/solution_technology/detail/skytree16.html) · [东武铁道 · 四楼广场平面 1∶300](https://www.tobu.co.jp/pdf/corporation/skyarenamap.pdf?2026) · [东京晴空街道 · 塔院楼层图](https://www.tokyo-solamachi.jp/pdf/floorguide/floorguide_ja.pdf#page=2) · [映像信息媒体学会 · 电视天线排列](https://www.jstage.jst.go.jp/article/itej/66/7/66_541/_pdf#page=1) · [电子信息通信学会 · 面板规格](https://www.ieice.org/cs/ap/wpdat/history/lecture/rekishi201201.pdf#page=10) · [三菱重工 · 顶部双阻尼器](https://www.mhi.com/jp/news/1102015027.html) · [大林组 · 塔顶钢架与避雷针](https://www.obayashi.co.jp/solution_technology/detail/skytree23.html) · [しくいちの散歩道 · 广播天线实拍](https://491mhz.net/soushinjo/tokyo/skytree.html) · [Wikimedia Commons · 双观景台长焦实拍](https://commons.wikimedia.org/wiki/File:Fly_to_Skytree_-_Sony_A7R_%2812968595073%29.jpg)

### 18 · [台北 101](https://3d-studio-hazel.vercel.app/#models/taipei-101)

199.5 × 508 × 199.5 米 · 8,146,038 个三角面 · 11.47 MiB · [参数与参考](../../scripts/architecture/taipei-101.json) · [可编辑建模脚本](../../scripts/architecture/taipei-101.py)

以办公入口地坪为基准，建筑顶与尖端均高 508 米。按施工图将 89 层设在 382.2 米、91 层设在 390.6 米、101 层设在 438 米，塔尖自 448 米继续上升 60 米。中段八节每节高 33.6 米。660 吨阻尼球直径 5.5 米，41 层钢板各厚 125 毫米，8 根悬索各长 42 米。校对入口、钱币、如意和塔尖，比较信义区街景、象山全塔与长焦轮廓、商场入口及两张阻尼球内景。按两张固定机位照片抽取可辨外缘，与同机位渲染比较，1179 像素宽的全塔裁图采样 4,894 处，平均绝对横向偏差 5.29 像素，1219 像素宽的高区照片采样 3,456 处，平均 5.70 像素。只描述照片投影。压缩后复测建筑标高及阻尼球。在入口、空桥、14 路扶梯、88 和 89 层环廊、91 层露台及 460 米平台等处检查 26,232 个点，均有落脚面且向上至 2.108 米未遇遮挡。保留可编辑场景和 65 组相机及灰模。

依据规划设计、施工记录、商场平面与实拍作外观重建。场地宽深含道路裁切和两段空桥，入口周围地面按同一标高简化。转角、门廊、幕墙分格、裙楼尺寸、扶梯和店铺布局、悬索下绕路径及塔尖小型阻尼器位置为推算。只展示部分公共空间和典型结构，省略地下室、租户装修和周边楼群。室内对照渲染另设补光。

[建筑研究所 · 台北 101 规划设计 2003，楼高、钢构、塔尖及阻尼器](https://www.abri.gov.tw/News_Content_Table.aspx?n=807&s=37438&sms=9489) · [建筑研究所 · 台北 101 施工监造纪实 2004，152 及 168–170 页](https://www.abri.gov.tw/News_Content_Table.aspx?n=807&s=38016) · [CTBUH · 台北 101 建筑顶、尖端和最高使用楼层](https://awards-api.skyscrapercenter.com/building/taipei-101/117) · [台北 101 · 建筑结构](https://www.taipei-101.com.tw/tw/concept/structure) · [李祖原联合建筑师事务所 · 设计及外观](https://www.cylee.com/project/Taipei-101?lang=tw) · [台北 101 · 风阻尼器及参观视角](https://www.taipei-101.com.tw/tw/observatory/feature/damper) · [台北 101 · 101 层平面图与花园](https://www.taipei-101.com.tw/tw/observatory/garden101) · [台北 101 · 楼层介绍](https://www.taipei-101.com.tw/tw/explore/floor) · [台北 101 商场 · 1 层平面图](https://www.taipei-101.com.tw/tw/shopping/floorcon/1F) · [台北 101 商场 · 4 层平面图](https://www.taipei-101.com.tw/tw/shopping/floorcon/4F) · [台北 101 商场 · 5 层平面图](https://www.taipei-101.com.tw/tw/shopping/floorcon/5F) · [实景 · 象山远眺 · 2026](https://commons.wikimedia.org/wiki/File:Taipei_101_from_Xiangshan_20260927.jpg) · [实景 · 塔尖长焦](https://commons.wikimedia.org/wiki/File:Taipei_Taiwan_Taipei-101-Tower-02.jpg) · [实景 · 街道仰角](https://commons.wikimedia.org/wiki/File:Taipei_101_%2823678404484%29.jpg) · [实景 · 立面转角](https://commons.wikimedia.org/wiki/File:Taipei_101_%2824306623205%29.jpg) · [实景 · 大堂石材 · 2024](https://commons.wikimedia.org/wiki/File:Lobby_of_Taipei_101_01._20241202.jpg) · [实景 · 商场 E 门 · 2024](https://commons.wikimedia.org/wiki/File:Exit_E,_Taipei_101_Mall_20240204.jpg) · [实景 · 商场拱顶 · 2026](https://commons.wikimedia.org/wiki/File:Taipei_101_Mall_atrium_and_skylight,_March_2026.jpg) · [实景 · 商场中庭 · 2026](https://commons.wikimedia.org/wiki/File:Atrium_of_Taipei_101_Mall,_March_2026.jpg) · [实景 · 商场天际线 · 2003](https://commons.wikimedia.org/wiki/File:2003-03-15_101_Tower,_Ground_Section,_Taipei.jpg) · [实景 · 市府路 · 2010](https://commons.wikimedia.org/wiki/File:2010_07_22090_6910_Xinyi_District,_Taipei,_Shifu_Road,_Buildings,_Taipei_101,_Taiwan.JPG)

### 19 · [卢浮宫玻璃金字塔](https://3d-studio-hazel.vercel.app/#models/louvre-pyramid)

110.2 × 30.74 × 99.1 米 · 7,701,513 个三角面 · 11.26 MiB · [参数与参考](../../scripts/architecture/louvre-pyramid.json) · [可编辑建模脚本](../../scripts/architecture/louvre-pyramid.py)

以庭院铺地为零点。主金字塔高 21.64 米，方形基座边长 35.42 米。展厅入口平台与大厅地面相差约 9 米，另计 0.10 米剖面底板。主塔分为 603 块菱形和 70 块三角形玻璃，加上三座小塔共 675 块菱形、118 块三角形。夹层总厚 21.52 毫米。主塔设 128 榀斜向桁架和 16 道水平索。地下部分在真实比例模式按广场标高下沉，地面网格在建筑占地处留空。用导出的网格核对五张参考图，四张外景共 49 个标定点，另有 31 个旋梯踏面角点。各图平均重投影偏差约为画幅宽度的 0.11% 至 0.54%，只反映同机位图像配准。三张远景的原始对照构图保存在 `alignmentFrames`，网页另收紧取景。入馆通道、旋梯、十段扶梯与夹层共做 8,612 次落脚及净空检查。

按设计图、工程记录和不同时期照片重建，取入口改造后的布局。小塔、水池、节点和室内尺寸按图像估算。旋梯按 60 次抬升、每级 150 毫米近似，升降台与水花为静态。横幅是原创示意图，排队区与导览设施为示意布置。宽深含庭院裁切和地下通道，剖面止于公共区，省略宫殿、展室和卡鲁塞尔倒金字塔。室内对照渲染另设补光。

[卢浮宫 · 金字塔与三座采光天窗](https://www.louvre.fr/decouvrir/le-palais/une-pyramide-pour-symbole) · [Pei Cobb Freed & Partners · 大卢浮宫工程](https://www.pcf-p.com/projects/grand-louvre-modernization/) · [NCK · 玻璃分格、构造与悬空旋梯](https://nck.ca/realisations/pyramide-du-grand-louvre-et-escalier-helicoidal-monumental-du-musee-du-louvre/) · [1989 年欧洲钢结构奖 · 斜向桁架与环索](https://www.newsteelconstruction.com/wp/20-years-ago-la-pyramide-du-louvre-1989-eccs-design-award-winner/) · [Vinci · 大厅与预制构件](https://www.vinci-construction-projets.com/fr/realisations/amenagement-grand-louvre/) · [Nautes de Paris · 边长与塔高](https://www.nautesdeparis.fr/histoire-de-la-pyramide-du-louvre-un-hommage-a-larchitecte-ieoh-ming-pei/) · [法国教育部 · 玻璃夹层厚度](https://cache.media.education.gouv.fr/file/Geometrie_et_espace/47/5/RA16_C4_MATH_geo_espace_initiative_pyramide_louvre_567475.pdf) · [CRESSON · 大厅高差，第 14 页](https://cressound.grenoble.archi.fr/fichier_pdf/num/2003_JP_T_BS_ParolePublicEnMarche.pdf#page=14) · [PCF 平立面与天花图 · Architecture Lab](https://www.architecturelab.net/louvre-pyramid-im.pei) · [卢浮宫 · 无障碍动线与平面](https://api-www.louvre.fr/sites/default/files/2026-04/2026_circuits_conseilles_PMR_2.pdf) · [卢浮宫 · 2016 年入口改造](https://presse.louvre.fr/projetpyramide/?lang=fr) · [Dubuisson · 导览柱及接待区](https://dubuisson.eu/projets/projet-pyramide) · [Schindler · 伸缩升降台](https://group.schindler.com/en/media/stories/a-lift-for-the-louvre.html) · [广场平面与水池分布](https://commons.wikimedia.org/wiki/File:Plan_of_the_Cour_Napol%C3%A9on,_Louvre.svg) · [从苏利馆看广场与喷泉](https://commons.wikimedia.org/wiki/File:Cour_Napol%C3%A9on_%28Palais_du_Louvre%29-Paris.jpg) · [西入口与铭文](https://commons.wikimedia.org/wiki/File:Louvre_Pyramid_and_Cour_Napol%C3%A9on_in_Paris%2C_July_2026_03.jpg) · [拿破仑厅和扶梯](https://commons.wikimedia.org/wiki/File:Hall_Napol%C3%A9on_%2846684722475%29.jpg) · [螺旋楼梯与栏板](https://commons.wikimedia.org/wiki/File%3ASpiral_stairs_of_the_hall_Napol%C3%A9on_%28460943456%29.jpg) · [Bluffton 大学 · 旋梯与承托细部](https://homepages.bluffton.edu/~sullivanm/peilouvre/peilouvre.html) · [2025 年苏利馆方向实拍](https://commons.wikimedia.org/wiki/File:Mus%C3%A9e_du_Louvre_%2806.02.2025%29_75.jpg) · [拿破仑厅全景与两段扶梯](https://commons.wikimedia.org/wiki/File:Napoleon_Hall_panoramic.jpg) · [1991 年楼梯与入口平台](https://commons.wikimedia.org/wiki/File:Paris-Louvre-085-in_der_Pyramide-1991-gje.jpg)

### 20 · [拉斯维加斯 Sphere](https://3d-studio-hazel.vercel.app/#models/sphere-las-vegas)

248.038 × 111.557 × 212.925 米 · 29,200,536 个三角面 · 28.06 MiB · [参数与参考](../../scripts/architecture/sphere-las-vegas.json) · [可编辑建模脚本](../../scripts/architecture/sphere-las-vegas.py)

以到达广场为零点。外球直径 516 英尺（157.2768 米），顶高 366 英尺（111.5568 米）。内穹顶顶高取 285 英尺（86.868 米），屋盖钢结构总高约 90 英尺。32 榀桁架按 400 英尺跨度布置，外拉环直径 440 英尺（134.112 米）。内屏顶高 73.152 米，中庭高 24.384 米。外网 368 个铸钢节点，下承 32 个支点。按约 8 英寸点距排布 720 圈灯盘，含顶点共 1,210,473 组。内屏按导出三角面实测约 14,866.38 平方米（160,020 平方英尺）。四层看台 17,186 席，另有 23 间包厢共 414 席。钢网的南面和冠顶机位分别按两张施工照对齐。将导出节点球心投回 1,500 × 844 和 1,272 × 847 的对照画面，44 点和 46 点的平均误差分别为 2.01 和 3.63 像素，90 点最大偏差 22.58 像素。这是图像配准误差，不能用来推断施工公差。

外形按设计与施工资料重建，图幅含入口广场和连桥近端，桥身取约 37 米。按 Severud 的 17,600 席口径分配看台和包厢。座位分区、层高、连接件、三圈内屏检修步道、舞台、音响和室内陈设按照片及导览图推估。裙墙以上发光曲面约 5 万平方米，未强行拉伸到宣传面积。检修区 121 盏和顶灯各细建 48 颗二极管，其余使用简化灯盘和光斑贴图。两幅屏画为原创静帧。对照渲染另加室内补光。

[Populous · 设计、内屏和中庭](https://populous.com/showcases/sphere) · [Severud · 尺寸、承重体系和座席](https://www.severud.com/icons/sphere/) · [STRUCTURE · 网格、看台与穹顶剖面](https://www.structuremag.org/article/the-structural-genome-of-sphere/) · [AISC · 结构和连桥](https://www.aisc.org/awards-and-honors/ideas-awards-archive/sphere/) · [ENR · 屋盖总高度与 32 个扇区](https://www.enr.com/articles/55723-southwest-snapshot-january-2023) · [Las Vegas Review-Journal · 两层屋顶标高](https://www.reviewjournal.com/business/tourism/massive-msg-sphere-frame-in-place-work-continues-2380623/) · [Las Vegas Review-Journal · 拉环和临时支撑](https://www.reviewjournal.com/?p=2312883) · [Cast Connex · 铸钢节点及施工照](https://www.castconnex.com/projects/sphere-las-vegas) · [Sphere Entertainment · 外屏规格](https://www.sphereentertainmentco.com/hello-world-sphere-illuminates-entire-exterior-for-the-first-time/) · [MSG · 外球壳封顶](https://www.msgentertainment.com/msg-entertainment-celebrates-topping-out-the-exosphere-of-msg-sphere-at-the-venetian/) · [CFSEI · 倾斜裙墙构造](https://cfsei.memberclicks.net/2024-design-excellence-winner---2nd-place---ensign---the-sphere-at-the-venetian-resort) · [Wikimedia Commons · 灯盘近照](https://commons.wikimedia.org/wiki/File%3ACloseup_of_Sphere_exosphere_LED_pucks.jpg) · [ICRAVE · 中庭、商业空间与灯光](https://icrave.com/case-study/sphere/) · [KTNV · 屋面吊装过程](https://www.ktnv.com/positivelylv/170-ton-roof-of-msg-sphere-lifted-into-place-in-las-vegas) · [Sphere · 七层导览图](https://thesphere.com/plan-your-visit/maps) · [Informed Infrastructure · 双柱和桁架布置](https://informedinfrastructure.com/index.php/post/las-vegas-sphere-the-engineers-perspective-1) · [PCI · 扇形连桥前厅与门洞，页 4–6](https://uploads.performancecontracting.com/2017/11/01201417/PCI_WWCCA-2023-POTY_MSG-SPHERE.pdf#page=4) · [Mapaplan · 分区和座席图](https://www.mapaplan.com/seating-plan/las-vegas-sphere-arena-msg-dome-globe-detailed-seat-row-numbers-chart/las-vegas-sphere-msg-seating-chart-plan.htm) · [RateYourSeats · 106 区视角](https://www.rateyourseats.com/the-sphere-las-vegas/seating/sections/106) · [RateYourSeats · 206 区视角](https://www.rateyourseats.com/the-sphere-las-vegas/seating/sections/206) · [RateYourSeats · 306 区视角](https://www.rateyourseats.com/the-sphere-las-vegas/seating/sections/306) · [RateYourSeats · 406 区视角](https://www.rateyourseats.com/the-sphere-las-vegas/seating/sections/406)

### 21 · [布达拉宫](https://3d-studio-hazel.vercel.app/#models/potala-palace)

370 × 115.703 × 218 米 · 7,381,424 个三角面 · 9.71 MiB · [参数与参考](../../scripts/architecture/potala-palace.json) · [可编辑建模脚本](../../scripts/architecture/potala-palace.py)

以南麓入口铺地基准为零点，红宫最高点取 115.703 米。模型东西 370 米，含山体截面。东庭院铺地按 37.5 × 40 米布置。按文旅厅修缮记录分设 5 座歇山金顶、2 座六角金顶。外窗、庭院窗和通风小窗共 2,642 处，包含被相邻翼楼遮挡的构件。8 段水平连廊独立校验跨度及上下两层网格，不计入踏步。对 29 段登宫阶梯，从导出前的踏面采集中心及左右各 0.681 米的点，在重新导入的 GLB 中垂直投射 6,393 条射线，所测高度差均在 25 毫米以内。南广场和东南侧照片各取 19 个檐口、门楼及转角控制点，压缩后网格的平均重投影误差分别为 5.31 和 7.98 像素，约占原图宽度的 0.28% 和 0.42%。这组误差反映上部宫殿在两张照片中的对齐程度，不能用来推断测绘精度。

按历史平面和不同时期照片重建红山主体。南北截取约 218 米，地形、附楼、登宫梯段、细部和金顶位置按图估算。仅表现外观，省略殿内和山下雪城主体、宗角禄康公园。

[西藏自治区政府 · 红宫高度](https://www.xizang.gov.cn/xwzx_406/bmkx/202409/t20240902_434186.html) · [西藏政法网 · 主体与附属建筑](https://zfw.xzdw.gov.cn/zfjj/xyfq/201907/t20190719_164115.html) · [西藏自治区文旅厅 · 七座金顶修缮](https://wlt.xizang.gov.cn/xwzx_69/jdxw/201811/t20181119_119874.html) · [联合国教科文组织 · 建筑群](https://whc.unesco.org/en/list/707/) · [ICOMOS · 宫堡和庭院](https://whc.unesco.org/document/154063#page=2) · [宫殿平面及坡道走向](https://commons.wikimedia.org/wiki/File:Potala_Palace_plan..jpg) · [广场正面](https://commons.wikimedia.org/wiki/File:Potala_from_square.jpg) · [东南侧窗列](https://commons.wikimedia.org/wiki/File:Lhasa-Potala-02-Suedseite-2014-gje.jpg) · [东坡转折](https://commons.wikimedia.org/wiki/File:Lhasa-Potala-04-Suedseite-2014-gje.jpg) · [北坡](https://commons.wikimedia.org/wiki/File:L%27arri%C3%A8re_du_Potala.JPG) · [白宫东立面](https://commons.wikimedia.org/wiki/File:White_Palace_of_the_Potala.jpg) · [金顶和吉祥结](https://commons.wikimedia.org/wiki/File:Potala_roof.jpg) · [东庭院](https://commons.wikimedia.org/wiki/File:Potala_courtyard.jpg) · [白宫门帘与木阶](https://commons.wikimedia.org/wiki/File:Potala_in_Lhasa%2C_Tibet_-5519_-_Entrance.jpg)

### 22 · [黄鹤楼](https://3d-studio-hazel.vercel.app/#models/yellow-crane-tower)

39.4256 × 51.4 × 39.4256 米 · 7,064,914 个三角面 · 5.09 MiB · [参数与参考](../../scripts/architecture/yellow-crane-tower.json) · [可编辑建模脚本](../../scripts/architecture/yellow-crane-tower.py)

自入口阶下至宝顶尖 51.4 米。按底层边宽 30 米、顶层边宽 18 米定标，另计出檐、栏杆及台阶。按公开数量布置 72 根圆柱及五层共 60 个翘角。东面照片取 36 个标记点，西面取 39 个，按各自机位复核压缩模型的宝顶、檐角及楼层关系。该图像对照用于校形，无法给出实物误差。网页西面机位移到台前，避免看到截去山体后的台底。

1985 年重建主楼外观。柱网、分层标高、出檐曲线、彩绘和构件截面由展览图纸照片及不同年代的外景估计，题匾用自绘笔划，灯笼按东侧照片布置。未复原室内楼梯、壁画、周边园林或山体。

[武汉市政府 · 图纸展与总设计师](https://www.wuhan.gov.cn/zjwh/whrw/202608/t20260826_2838750.shtml) · [湖北省住建厅 · 主楼](https://zjt.hubei.gov.cn/bmdt/ztzl/hbcjda/gzdt_7471/201910/t20191028_79891.shtml) · [武汉大学 · 楼高与两层边宽](https://apps.lib.whu.edu.cn/haixia/tour.asp) · [商洛学院 · 圆柱与翘角](https://jjc.slxy.edu.cn/info/1992/1953.htm) · [武汉市政府 · 宝顶](https://www.wuhan.gov.cn/sy/whyw/202311/t20231123_2305763.shtml) · [四面八块题匾](https://you.ctrip.com/travels/Changgang1958924/3969141.html) · [西面仰视](https://commons.wikimedia.org/wiki/File:黄鹤楼前.jpg) · [东面正视](https://commons.wikimedia.org/wiki/File:CN_-_Hubei_-_Wuhan_-_Kranichpagode.jpg) · [翘角近照](https://commons.wikimedia.org/wiki/File:Yellow_Crane_Tower_61452-Wuhan_%2849149983263%29.jpg) · [北侧转角](https://commons.wikimedia.org/wiki/File:20240621_Yellow_Crane_Tower.jpg) · [东门柱廊](https://commons.wikimedia.org/wiki/File:61439-Wuhan_%2849150657017%29.jpg) · [檐口与匾额](https://commons.wikimedia.org/wiki/File:TheYellowCraneTower.jpg)

### 23 · [应县木塔](https://3d-studio-hazel.vercel.app/#models/yingxian-wooden-pagoda)

49.697 × 65.838 × 53.3655 米 · 5,312,320 个三角面 · 8.13 MiB · [参数与参考](../../scripts/architecture/yingxian-wooden-pagoda.json) · [可编辑建模脚本](../../scripts/architecture/yingxian-wooden-pagoda.py)

以 2011 年测量的正南地面至刹顶 65.838 米为准。常见 67.31 米为复原高度。底层含副阶面阔取 30.27 米，按相对两排柱脚的轴线计。明层柱高、内槽与外槽开间参照发表的测绘均值。三张照片共取 95 个参照点，压缩后按同机位复核了六重出檐、南门和台基转角。三个视角的平均投影偏差在画幅宽度的 0.76% 至 1.05% 之间，反映画面吻合度。

依据公开调查、图表和照片重建。台基和出檐、彩画、题匾笔画、斗拱组合及二层向东北偏斜的局部形态均为近似。剖视展示构架关系，省略细部榫卯、部分匾额、塑像、楼梯、文保设施和寺院附属建筑。

[应县木塔变形的过去、现在与将来 · 2011 年测量基准](https://www.cactch.org.cn/webfile/upload/2020/12-21/16-01-480186-1686115651.pdf#page=1) · [测量者讲述 · 实测与复原高度的差别](https://www.lifeweek.com.cn/article/153716) · [中国科技馆 · 通行复原高度与结构](https://www.cdstm.cn/museum/zphc/hxzg2017x/art/2017/art_47e4f5a92fd24944b0757e46969df732.html) · [柱高与开间 · 表 4、7、8](https://www.thepaper.cn/newsDetail_forward_14552300) · [清华大学 · 明层和暗层](https://www.tsinghua.edu.cn/info/1182/51169.htm) · [二层西南柱的历史偏移记录](https://www.jyxjjjc.gov.cn/jyjwqfy/jyjwlswh/202012/t20201203_254235.html) · [副阶柱脚与木柱数量](https://www.fjdh.cn/wumin/2009/04/07115774100.html) · [月台石狮与梁架](https://fo.ifeng.com/foyibolan/200912/1202_296_59501.shtml) · [南面题匾](https://gs.ctrip.com/html5/you/travels/3006/4036393.html) · [题匾档案与方位](https://yingxian.huaye.art/cn/archive?category=plaque) · [南面](https://commons.wikimedia.org/wiki/File:Fogong_Pagoda_1.jpg) · [中轴航拍](https://commons.wikimedia.org/wiki/File:Pagodaoffogongtemple2019.jpg) · [台阶走向](https://commons.wikimedia.org/wiki/File:Pagoda_of_Fogong_Temple_at_Dust.jpg) · [顶面](https://commons.wikimedia.org/wiki/File:Pagoda_of_Fogong_Temple_from_the_Top.jpg) · [东南侧](https://commons.wikimedia.org/wiki/File:Muta_2.jpg) · [转角](https://commons.wikimedia.org/wiki/File:Fogong_temple_corner_dougong.JPG) · [下昂](https://commons.wikimedia.org/wiki/File:Fogongsi_ang.JPG) · [檐下](https://commons.wikimedia.org/wiki/File:24应县辽释迦塔2.jpg) · [塔刹](https://commons.wikimedia.org/wiki/File:Yingxian_Fogong_Si_Shijia_Ta_2013.08.30_12-38-24.jpg)

### 24 · [央视总部大楼](https://3d-studio-hazel.vercel.app/#models/cctv-headquarters)

176 × 234 × 176 米 · 2,998,662 个三角面 · 10.70 MiB · [参数与参考](../../scripts/architecture/cctv-headquarters.json) · [可编辑建模脚本](../../scripts/architecture/cctv-headquarters.py)

按建筑总高 234 米、低塔端高 194 米和两轴各内倾 6° 重建。以钢结构合龙标高 162.2 米及两个方向 67.165 米、75.165 米的出挑控制两端，外露底面估在 160.86 米。塔身截面按公开平面图约取 60 × 40 米和 40 × 52 米。圆台直径取 27 米，模型外廓含 176 米见方的局部前庭。用 OMA 城市俯视及街景和两张仰视照片共 46 个点核对成片。四个视角的平均投影偏差分别约为画幅宽度的 0.99%、1.10%、0.16% 和 0.25%，不代表工程测量精度。

参照建成前后的图纸和照片，外墙轴距、倾斜屋面、凹槽走向、检修设备、天线、窗框、圆台标线和入口有推算。近景仅含建筑可见外部，基座在主楼附近截断，不含地下室、电视文化中心、服务楼及园区整体。

[OMA · 设计说明及实景](https://www.oma.com/projects/cctv-headquarters) · [Arup · 结构方案与斜撑](https://www.arup.com/globalassets/downloads/arup-journal/the-arup-journal-2005-issue-2.pdf#page=4) · [Arup · 施工记录](https://www.arup.com/globalassets/downloads/arup-journal/the-arup-journal-2008-issue-2.pdf#page=40) · [中建钢构 · 竣工资料](https://ccsic.cscec.com/xwzx31/gskx31/201305/2712320.html) · [人民网 · 两端高度](https://www.kflz.gov.cn/sitesources/sqlzw/page_pc/gzdt/jcfc/articlea1dedf4230d6459586f466a2a2583d25.html) · [合龙标高与悬臂出挑](https://www.guifanku.com/899318.html) · [ArchDaily · OMA 立面和标准层平面图](https://www.archdaily.com/236175/cctv-headquarters-oma/50181f8228ba0d48240005f0-cctv-headquarters-oma-elevation-01) · [薄型单元玻璃幕墙](https://www.sohu.com/a/203961969_661140) · [屋顶圆台](https://news.sina.cn/sa/2008-07-05/detail-ikftpnny4036851.d.html) · [转角照片](https://commons.wikimedia.org/wiki/File:Beijing_-_Hujialou_Subdistrict_-_Tagzania_-_1777090034460.jpg) · [幕墙细部](https://commons.wikimedia.org/wiki/File:CCTV_Beijing_6_%286805980185%29.jpg) · [底面圆窗](https://commons.wikimedia.org/wiki/File:CCTV_Headquarters_%286349184617%29.jpg)

### 25 · [国家大剧院](https://3d-studio-hazel.vercel.app/#models/national-centre-performing-arts)

250.7599 × 54.08 × 290.12 米 · 7,395,080 个三角面 · 13.28 MiB · [参数与参考](../../scripts/architecture/national-centre-performing-arts.json) · [可编辑建模脚本](../../scripts/architecture/national-centre-performing-arts.py)

以人工湖水面为零标高，半椭球壳体长轴 212.2 米、短轴 143.64 米，地上高 46.68 米。按剧院公布的 18,398 块钛板和 1,226 块玻璃排布，钢架共 148 榀。北水下长廊长约 80 米、宽约 24 米。模型包含湖岸与北门局部，水面以下仅截取 7.4 米。压缩文件中的椭圆基环校验两条轴线，廊道地坪校验南北两段长度。单模型页根据两块原始水面网格渲染实时倒影，钢架机位可单独查看梁肋。

以建成实景为主，曲面方程、分块边界、灯具、杆件、湖形、门厅题字、廊道灯柱和橄榄厅细节据照片与资料推算。三座剧场只表现面向公共空间的体量和外壁，未还原内部舞台、观众席或最深 32.5 米的完整地下工程。单模型页在兼容的设备上显示实时湖面倒影。VR、比例对比和下载文件使用常规材质。

[国家大剧院 · 壳体、面板和第五空间](https://www.chncpa.org/cgylx/jyjg/) · [国家大剧院 · 水下廊道与公共空间](https://www.chncpa.org/zwzt/zlzt/djyysg/) · [竣工报道 · 钢架合龙与标高](https://news.sina.com.cn/c/2003-12-03/09091244410s.shtml) · [北京旅游网 · 建筑景观与照明](https://s.visitbeijing.com.cn/attraction/101362) · [施工报道 · 人工湖和南北廊道](https://ent.sina.com.cn/s/m/2007-06-11/10041591056.shtml) · [壳体钢结构工艺与梁架分类](https://xiquebiaoshu.com/bidTemplate/detail/6752) · [壳体施工方案 · 顶环梁](https://www.fanpusoft.com/jianzhu/gccl/526875.html) · [蓬皮杜中心 · 安德鲁纵剖图](https://www.centrepompidou.fr/en/ressources/oeuvre/8KjZFio) · [《建筑创作》· 设计者访谈](https://jzcz.cbpt.cnki.net/portal/journal/portal/client/paper/65a07b9fb260fbcfd1127834caf5b218) · [北门照片](https://commons.wikimedia.org/wiki/File:North_gate_of_NCPA_%2820150409172850%29.JPG) · [端面窄窗照片](https://commons.wikimedia.org/wiki/File:201611_Beijing_National_Centre_for_the_Performing_Arts_exterior_2.jpg) · [接缝细部照片](https://commons.wikimedia.org/wiki/File:Edificio_ahuevado_%2848806225317%29.jpg) · [斜侧实景](https://commons.wikimedia.org/wiki/File:China_National_Centre_for_the_Performing_Arts.jpg) · [湖岸照片](https://commons.wikimedia.org/wiki/File:20160503_China_5704_Beijing_sRGB_%2829881843472%29.jpg)

### 26 · [香港中银大厦](https://3d-studio-hazel.vercel.app/#models/bank-of-china-tower)

96 × 367.4 × 82 米 · 4,054,208 个三角面 · 9.13 MiB · [参数与参考](../../scripts/architecture/bank-of-china-tower.json) · [可编辑建模脚本](../../scripts/architecture/bank-of-china-tower.py)

以中银香港公布的楼体 315 米、含双桅 367.4 米为准。塔身平面按 52 米见方，以 1⅓ 米为分格基准，沿对角线切成四块。按多视角估计裙楼上缘为 29 米，四处斜屋面的外缘标高取 81、133、185 和 289 米。96 × 82 米为局部基座与庭园范围。以五幅公开实景中的 88 个点校准镜头，核对压缩文件的折角、斜撑交点、双桅和入口轮廓。各组平均投影偏差为画宽的 0.25%–0.96%，不代表实测施工误差。

外观重建。屋面钢架、双桅间距、设备带、入口字样、玻璃色泽及两侧水园按照片近似。拱内只延伸到入口门厅，未制作办公内装、四层地库和周边道路建筑。

[中银香港 · 四棱柱与总高](https://www.bochk.com/tc/aboutus/corpprofile/boctower.html) · [M+ · 贝礼中谈塔楼和水园](https://www.mplus.org.hk/sc/magazine/a-conversation-with-sandi-pei-about-designing-i-m-peis-bank-of-china-tower/) · [明周文化 · 1.33 米模数与 52 米平面](https://www.mpweekly.com/culture/%E8%A8%AD%E8%A8%88/%E8%B2%9D%E8%81%BF%E9%8A%98-%E4%B8%AD%E9%8A%80%E5%A4%A7%E5%BB%88-%E5%BB%BA%E7%AF%89-240220) · [Architecture 1990 年 2 月 · 第 35 页](https://www.usmodernist.org/AJ/A-1990-02.pdf#page=35) · [幕墙承建方](https://www.permasteelisagroup.com/historic-project/bank-of-china-tower/) · [双桅及低面实景](https://commons.wikimedia.org/wiki/File:Back_of_China%28Hong_Kong%29_tower_10-07-2015_%28cropped%29.jpg) · [折角与斜撑实景](https://commons.wikimedia.org/wiki/File:Bank_of_China_Tower_%28Hong_Kong%29_20170808.jpg) · [双菱面实景](https://commons.wikimedia.org/wiki/File:Bank_of_China_Tower_%28Hong_Kong%29%2C_2019.jpg) · [高棱背面实景](https://commons.wikimedia.org/wiki/File:Hongkong_Bank_of_China.JPG) · [拱门实景](https://commons.wikimedia.org/wiki/File:Bank_of_China_Entrance_2.jpg) · [车行入口实景](https://commons.wikimedia.org/wiki/File:Bank_of_China_tower_south_entrance.JPG) · [叠水实景](https://commons.wikimedia.org/wiki/File:Bank_of_China_Tower_Outside_Fountain_2008.jpg) · [壁柱与格栅实景](https://commons.wikimedia.org/wiki/File:HK_Central_%E8%8A%B1%E5%9C%92%E9%81%93_Garden_Road_footbridge_view_Bank_of_China_Tower_facade_Sept-2010.JPG)

### 27 · [滨海湾金沙酒店](https://3d-studio-hazel.vercel.app/#models/marina-bay-sands)

389.6694 × 206.9 × 125.5482 米 · 5,027,972 个三角面 · 9.09 MiB · [参数与参考](../../scripts/architecture/marina-bay-sands.json) · [可编辑建模脚本](../../scripts/architecture/marina-bay-sands.py)

酒店按地面至屋顶 206.9 米建模，空中花园长向投影 340 米，标准横断面宽 38 米。北端从末排支座沿中线挑出 66.5 米。以设计方正文中的 151 米为池体全长，沿水面中线计入分隔平台。结构在第 23 层相连。模型外廓含酒店车道、入口和北翼。压缩后抽查 5 个方向共 74 个轮廓与楼板点，各图平均投影偏差约为图宽的 0.41% 至 1.21%。花园和南端仰视的离线复核另做了镜头移轴，网页可自由转动。此项只衡量视角与轮廓吻合程度。

外观重建。塔间距、斜腿曲率、屋顶高差、设备屏、泳池分隔、绿化和餐厅家具按设计图及不同时期照片近似。模型只含酒店、空中花园和相邻步道局部，未制作客房内装、地下层、商场、会展中心、博物馆和扩建项目。

[萨夫迪 · 酒店平面、空中花园与泳池](https://www.safdiearchitects.com/projects/marina-bay-sands-hotel-and-skypark) · [奥雅纳 · 空中花园尺寸](https://www.arup.com/en-us/projects/marina-bay-sands-integrated-resort/) · [奥雅纳 · 酒店结构与连接层](https://www.arup.com/globalassets/downloads/arup-journal/the-arup-journal-2012-issue-1.pdf#page=17) · [奥雅纳 · 玻璃遮阳翼](https://www.arup.com/globalassets/downloads/arup-journal/the-arup-journal-2012-issue-1.pdf#page=64) · [CVU · 塔楼高度](https://www.skyscrapercenter.com/complex/549) · [金沙 · 酒店与观景层](https://www.marinabaysands.com/guides/exceptional-experiences/marina-bay-sands-architecture.html) · [双龙建设 · 斜腿](https://www.ssyenc.com/file/pds/20120821_MBS_ArtBook_English.pdf#page=19) · [设计方总平面与立面](https://www.archdaily.com/70186/marina-bay-sands-safdie-architects) · [海湾](https://commons.wikimedia.org/wiki/File:Singapore_Marina_Bay_Sands_Front_View.JPG) · [海堤](https://commons.wikimedia.org/wiki/File:Marina_Bay_Sands_Hotel_View_from_Marina_Barrage_20130211.JPG) · [南端](https://commons.wikimedia.org/wiki/File:Marina_Bay_Sands_side_from_MRT_1.jpg) · [花园步道](https://commons.wikimedia.org/wiki/File:Marina_Bays_Sands_Hotel_from_the_bridge_connecting_to_the_Gardens_By_The_Bay_in_Singapore.jpg) · [屋顶航拍](https://commons.wikimedia.org/wiki/File:Aerial_of_the_roof_top_pool_Marina_Bay_Sands_Hotel_%2836592484922%29_%282%29.jpg) · [北翼](https://commons.wikimedia.org/wiki/File:Marina_Bay_Sands_from_Flyer.jpg)

### 28 · [吉隆坡双子塔](https://3d-studio-hazel.vercel.app/#models/petronas-twin-towers)

196 × 451.9 × 148 米 · 8,658,568 个三角面 · 4.50 MiB · [参数与参考](../../scripts/architecture/petronas-twin-towers.json) · [可编辑建模脚本](../../scripts/architecture/petronas-twin-towers.py)

高度取高层建筑数据库的 451.9 米，运营方常写作 452 米。主塔 88 层，圆形附楼 44 层。第 41 层桥面高 170 米，桥身长 58.44 米、宽 5.29 米、高 9.45 米。四根直径 1.10 米的斜撑从第 29 层球座升至桥底横梁。每座塔顶部 73.5 米包含阶梯状金属屋面、十四道环管组成的球体与尖杆。对压缩后的模型复查 7 张照片上的 136 个特征点。各图平均投影偏差约占图宽 0.33% 至 2.34%，其中入口街景的连桥与底座偏差较大。照片机位和畸变参数不全，结果只反映轮廓和取景吻合度。

外观重建。塔心间距、附楼高度、各层的退台宽度和幕墙分格参考平面图与多张照片推算。音乐厅、屋面设备、喷泉和棕榈树按实景近似。只保留商场衔接处的一段屋顶与立面，省略地下层、室内、商场其余部分、周围街区和临时装饰。

[佩里事务所 · 塔形与夜景](https://pcparch.com/work/petronas-towers) · [国油双子塔 · 楼层与连桥](https://www.petronastwintowers.com.my/the-towers/design-structure/) · [高层建筑数据库 · 建筑高度](https://www.skyscrapercenter.com/building/petronas-tower-1/149) · [阿迦汗建筑奖 · 模数、天桥与裙楼](https://s3.amazonaws.com/media.archnet.org/system/publications/contents/8922/original/AS07032.pdf#page=8) · [阿迦汗建筑奖 · 塔尖构造](https://s3.amazonaws.com/media.archnet.org/system/publications/contents/8922/original/AS07032.pdf#page=10) · [结构工程师 · 第 29 层球座](https://www.thorntontomasetti.com/project/petronas-twin-towers) · [桥身剖面及斜撑](https://koerstue.nl/media/KOersief/Online%20artikelen/2023-2024/The%20Petronas%20Twin%20Towers/Petronas%20Twin%20Towers.pdf#page=3) · [退台与平面](https://www.usmodernist.org/AJ/A-1996-09.pdf#page=92) · [标准层示意](https://commons.wikimedia.org/wiki/File:Petronas_Towers_level_43_plan.svg) · [街道正立面](https://commons.wikimedia.org/wiki/File:2016_Kuala_Lumpur%2C_Petronas_Towers_%2810%29.jpg) · [幕墙与遮阳](https://commons.wikimedia.org/wiki/File:2016_Kuala_Lumpur%2C_Petronas_Towers_%2801%29.jpg) · [钢塔尖](https://commons.wikimedia.org/wiki/File:Top_of_the_Spire_-_Petronas_Twin_Towers%2C_KL_%289972125775%29.jpg) · [入口正立面](https://commons.wikimedia.org/wiki/File:Kuala_Lumpur_Malaysia_Petronas-Tower-Philharmony-Entrance-01.jpg) · [下客廊](https://commons.wikimedia.org/wiki/File:One_of_Petronas_towers_entrances.jpg) · [裙楼天窗](https://commons.wikimedia.org/wiki/File:KLCC_from_Menara_Kuala_Lumpur_Tower_%283325047681%29.jpg) · [连桥侧立面](https://commons.wikimedia.org/wiki/File:2016_Kuala_Lumpur%2C_Petronas_Towers_%2827%29.jpg) · [公园远望](https://commons.wikimedia.org/wiki/File:View_of_Petronas_Towers_from_KLCC_Park%2C_Kuala_Lumpur%2C_Malaysia%2C_20250819_1316_1906.jpg) · [上部退台](https://commons.wikimedia.org/wiki/File:Petronas_Twin_Towers._Details._2019-12-14_11-21-03.jpg) · [不锈钢遮阳板](https://commons.wikimedia.org/wiki/File:Petronas_Towers%2C_Kuala_Lumpur_%2815155426092%29.jpg) · [湖畔仰望](https://commons.wikimedia.org/wiki/File:Petronas_Twin_Towera_from_KLCC_Park.jpg) · [水景与音乐厅](https://commons.wikimedia.org/wiki/File:Petronas_Towers_%2818359369753%29.jpg) · [连桥近看](https://commons.wikimedia.org/wiki/File:Skybridge.JPG) · [桥底设备](https://commons.wikimedia.org/wiki/File:Petronas_Towers_-_Kuala_Lumpur_%2818145552928%29.jpg)

### 29 · [迪拜帆船酒店](https://3d-studio-hazel.vercel.app/#models/burj-al-arab)

190.124 × 326.5 × 328.292 米 · 4,054,120 个三角面 · 13.31 MiB · [参数与参考](../../scripts/architecture/burj-al-arab.json) · [可编辑建模脚本](../../scripts/architecture/burj-al-arab.py)

从人工岛地面到桅杆尖为 321 米。岛面高出海面约 5.5 米，连同水面以上的护坡共高 326.5 米。桅杆长 60 米。28 层复式客房每层高 7 米。入口玻璃墙高 14 米，上方 12 跨双层张拉膜延伸至 182 米标高。停机坪高出海面 212 米，圆面直径 27 米。海上露台向外延伸约 100 米，淡水池和海水池的设计面积分别取 612 和 824 平方米，弧形溢水边长 80 米。人工岛按工程资料中约 7.5 米的迪拜高程基准标高和约 2 米的海面标高换算。用压缩模型核对了 5 个实拍视角下的 133 个标记点，各视角平均投影差约为图宽的 0.85% 至 1.58%。近岸旧照尚无海上露台。投影差只衡量所选标记点的画面对齐程度。

外观重建，呈现 2016 年海上露台启用后、酒店翻修前的外貌。弧梁曲率、桁架节点、帆面预张形状、玻璃分格、餐厅端窗、护岸、泳池外形、入口与绿化按图照拟合。海水池采用设备商的面积数据，部分资料取 828 平方米。引桥只保留靠岛一端约 50 米。省略海面、海底基础、地下层和室内。

[卓美亚 · 建筑师与帆形构思](https://www.jumeirah.com/en/article/stories/dubai/the-story-of-an-icon) · [卓美亚 · 酒店正面与空中视角](https://www.jumeirah.com/en/stay/dubai/jumeirah-burj-al-arab-a-jumeirah-icon) · [高层建筑数据库 · 建筑高度与层数](https://www.skyscrapercenter.com/dubai/burj-al-arab/402) · [工程记录 · 人工岛、标高、受力体系与桅杆](https://www.e-architect.com/dubai/burj-al-arab-tower) · [建筑师杂志 · 立面与剖面图](https://www.usmodernist.org/AJ/A-2000-08.pdf#page=83) · [世界建筑 · 钢结构与曲面](https://www.usmodernist.org/WORLD/WA-2000-85.pdf#page=98) · [幕墙构造手册 · 双层张拉膜与桁架详图](https://bpb-us-e1.wpmucdn.com/blogs.uoregon.edu/dist/1/16902/files/2019/02/Facade-Construction-Manual-2h2g0dz.pdf#page=115) · [TensiNet · 膜面构造与工地照片](https://www.tensinet.com/index.php/projects-database/projects/4237) · [Al Abbar · 金属包板与客房幕墙](https://www.alabbargroup.com/projects/burj-al-arab/) · [红牛 · 直升机坪尺寸及鸟瞰](https://www.redbull.com/us-en/projects/bullseye-landing) · [Bernard Smith · 人工岛、护岸与钢桁架](https://www.bernardsmith.name/visiting_dubai/dubai_architecture/) · [Sarc + Sigge · 露台、遮阳顶棚与泳池](https://sarcsigge.fi/projects/burj-al-arab-terrace/) · [Bluetech · 海上平台设计](https://www.bluetechfinland.com/post/burj-al-arab-hotel-terrace) · [Vagnerpool · 双池面积、溢流边与按摩池](https://www.vagnerpool.com/en/about-the-company/burj-al-arab/) · [Triolight · 水吧与步桥](https://www.triolight.com/en/cases/burj-al-arab-terrace/) · [入口引桥 · 维基共享资源](https://commons.wikimedia.org/wiki/File:Entrance_to_the_Burj_Al_Arab_2.jpg) · [机坪底部 · 维基共享资源](https://commons.wikimedia.org/wiki/File:Agusta_A-109E_Power%2C_Heli_Dubai_AN1311979.jpg)

### 30 · [泰姬陵](https://3d-studio-hazel.vercel.app/#models/taj-mahal)

150.591 × 82.27 × 273.77 米 · 6,833,401 个三角面 · 13.19 MiB · [参数与参考](../../scripts/architecture/taj-mahal.json) · [可编辑建模脚本](../../scripts/architecture/taj-mahal.py)

白石台基边长 95.69 米、高 5.60 米。陵墓平面控制宽 56.90 米，从白石台面至铜饰尖顶 67.97 米，四座宣礼塔各高 43.02 米。尖顶高出红砂岩平台 73.57 米。计入北侧露出的 8.70 米河岸券墙，模型总高 82.27 米。 主体尺寸取 Koch 与 Barraud 测绘数据的转引，台基边长取 Balasubramaniam 表 2。大拱净宽 12.91 米。主穹顶按 Rihal 等图 3 的外径 26.52 米、弧半径 13.44 米和起拱以上 23.50 米拟合，上方铜饰按照片分配剩余高度。单模型查看器在支持浮点渲染的非 VR 设备上为北段长池提供实时倒影，真实比例模式、中池和 VR 保留原水面材质。 用导出后的模型与 7 张照片比对 305 个位置，含拱尖、檐线、塔尖以及由同高截面求得的挑台中心。分图平均重投影偏差为图宽的 0.19% 至 0.47%，只说明这批标定点的画面对齐程度。花园远景和东西庭院三处对照机位在网页中移到场地内。

米制外观重建。范围包括主陵、四座宣礼塔、河台中段和四分花园北段至中池，东西配殿、南门、墓室和地下空间未建。不同测绘对尖饰、台高和塔高的口径有差异。小亭、塔身外倾、阶梯、水景、植栽与石纹按照片近似。铭文带用抽象纹样表现密度，未摹写经文。

[印度考古局 · 阿格拉](https://www.asi.nic.in/pages/WorldHeritageAgra) · [印度旅游部门 · 主陵空间](https://www.tajmahal.gov.in/the-taj-interiors.aspx) · [Archnet · 泰姬陵](https://next.archnet.org/sites/1557) · [Archnet · 河岸台地](https://next.archnet.org/sites/1559) · [Balasubramaniam · 表 2 与图 8](https://www.pnoak.org/wp-content/uploads/2024/02/New_insight_Taj_Mahal.pdf#page=9) · [Koch 与 Barraud · 尺寸表转引](https://en.wikipedia.org/wiki/Origins_and_architecture_of_the_Taj_Mahal) · [尺寸交叉核对](https://www.wonders-of-the-world.net/Taj-Mahal/Dimensions-of-the-Taj-Mahal.php) · [Rihal 等 · 主穹顶剖面图 3](https://www.scipedia.com/wd/images/3/35/Draft_Content_778373233p726.pdf#page=5) · [Puratattva 26 · 页 82](https://ignca.gov.in/Asi_data/82052.pdf#page=95) · [国际地质大会 · 阿格拉考察手册](https://www.researchgate.net/publication/362658381_PRE-CONGRESS_FIELD_TRIP_FIELD_TRIP_GUIDE_36th_International_Geological_Congress) · [IGNOU · 陵台高度记载](https://egyankosh.ac.in/bitstream/123456789/60131/1/Unit-6%20Describing%20a%20monument%20The%20Taj%20Mahal.pdf#page=8) · [花园正立面](https://commons.wikimedia.org/wiki/File:2_Taj_Mahal.jpg) · [水池与人行道](https://commons.wikimedia.org/wiki/File:A_view_of_Taj_Mahal.jpg) · [草坪斜望](https://commons.wikimedia.org/wiki/File:20191204_Taj_Mahal%2C_Agra_0702_6568.jpg) · [台阶仰视](https://commons.wikimedia.org/wiki/File:A_view_from_side.jpg) · [东侧立面](https://commons.wikimedia.org/wiki/File:Agra_tajmahal_side_view_1.jpg) · [亚穆纳河对岸](https://commons.wikimedia.org/wiki/File:Taj_Mahal_North_Face.jpg) · [西侧红砂岩庭院](https://commons.wikimedia.org/wiki/File:Sacle_of_taj_mahal.JPG) · [宣礼塔挑台](https://commons.wikimedia.org/wiki/File:Agra%2CUttar_Pradesh%2CIndia_%281%29.jpg) · [八角亭](https://commons.wikimedia.org/wiki/File:Chhatri_-_South-eastern_Minaret_-_Taj_Mahal_-_Agra_2014-05-14_3800.JPG) · [月牙与铜饰](https://commons.wikimedia.org/wiki/File:Agra%2C_Taj_Mahal_%282002%29_24.jpg) · [石材嵌花](https://commons.wikimedia.org/wiki/File:India_DSC01539_%2816536153489%29.jpg) · [拱门与花窗](https://commons.wikimedia.org/wiki/File:Inset_%285580839655%29.jpg) · [庭院铺装](https://commons.wikimedia.org/wiki/File:Banke_bihari_%28359%29.JPG) · [屋顶转角](https://commons.wikimedia.org/wiki/File:Angle_changed_%28taj%29.JPG) · [中轴水渠](https://commons.wikimedia.org/wiki/File:Banke_bTaj_Mahalihari_%28251%29.JPG)

### 31 · [姬路城](https://3d-studio-hazel.vercel.app/#models/himeji-castle)

69.5661 × 48.349 × 65.29 米 · 8,864,453 个三角面 · 34.59 MiB · [参数与参考](../../scripts/architecture/himeji-castle.json) · [可编辑建模脚本](../../scripts/architecture/himeji-castle.py)

以备前丸为局部标高零点。天守台石垣高 14.85 米，台顶至大天守屋脊 31.50 米，合计 46.35 米。两端的鯱按约 1.90 米复原，底座嵌入屋脊。总包围盒另含鯱和 0.287 米厚的场地截面，不叠加姬山海拔。大天守一、二层柱网按 25.8 × 20 米放样，东壁向南收约 0.68 米。三层、四五层和顶层分别按 21.8 × 15.8、17.8 × 11.8 和 12.8 × 9 米控制，另加粉墙、附间和出檐。导出后复核了主楼柱网外墙、檐脊、门洞、16 处石落和鯱等构件。正侧和斜向共 8 张照片选取 234 个对应点，按压缩后网格的近邻顶点投影，各图平均距离为画宽的 0.35% 至 1.02%。这些数字用于校核构图，不能换算成实地测量精度。网页远景移至场地以上，不展示山下视角的截面底部。

米制外观重建。范围为大天守、东、西、乾小天守、四道渡橹、附台所、水五门与周边一段石垣及土墙。未延伸至全城郭、护城河和山体，未建各阁室内和地下层。小天守标高、附属屋面、台地折线、金具、翼角和鯱按多角度资料近似。石块、瓦纹、窗饰和植栽为独立构造，未逐件复原文物。

[姬路市 · 城与大天守尺度](https://www.city.himeji.lg.jp/castle/0000007746.html) · [官方导览 · 大天守各层和小天守](https://www.city.himeji.lg.jp/castle-archive/cmsfiles/contents/0000018/18089/11724.pdf#page=15) · [姬路市 · 天守群平面与各立面](https://www.city.himeji.lg.jp/castle/0000015570.html) · [姬路市 · 小天守、渡橹和水五门](https://www.city.himeji.lg.jp/castle/0000015616.html) · [乾小天守 · 外观特征](https://www.city.himeji.lg.jp/kanko/0000001659.html) · [特展 · 乾小天守与花头窗](https://www.shirofan.com/shiro/kinki/himeji/special/inui_kotenshu.html) · [姬路观光 · 北廊](https://digitalpr.jp/amp/118741/) · [东侧鯱实物记录](https://himeji.keizai.biz/headline/462/) · [南面远景](https://commons.wikimedia.org/wiki/File:Shirasagi_Castle.JPG) · [南面屋顶](https://commons.wikimedia.org/wiki/File:Himeji_%28263427989%29.jpeg) · [备前丸](https://commons.wikimedia.org/wiki/File:From_the_Main_Viewing_Point_%282856040672%29.jpg) · [西南全景](https://commons.wikimedia.org/wiki/File:Himeji_Castle_Keep_Tower_after_restoration_2015.jpg) · [西小天守与水五门](https://commons.wikimedia.org/wiki/File:20160403_Himeji-Castle_3378_%2826791544156%29.jpg) · [乾小天守](https://commons.wikimedia.org/wiki/File:Himeji_Castle_No09_051.jpg) · [北面](https://commons.wikimedia.org/wiki/File:Himeji_castle_May09_11.jpg) · [东面](https://commons.wikimedia.org/wiki/File:Himeji_Himeji-jo_Keep_Exterior_East_Side_01.jpg) · [瓦鯱近景](https://commons.wikimedia.org/wiki/File:Himeji_Castle_Keep_Tower_15.jpg) · [门洞近景](https://commons.wikimedia.org/wiki/File:Himeji_Castle_No09_099.jpg)

### 32 · [罗马斗兽场](https://3d-studio-hazel.vercel.app/#models/colosseum)

199.12 × 54.55 × 167.1201 米 · 5,297,602 个三角面 · 29.81 MiB · [参数与参考](../../scripts/architecture/colosseum.json) · [可编辑建模脚本](../../scripts/architecture/colosseum.py)

外墙基准线长、短轴取 188 × 156 米，按近似等弧长分为 80 跨。竞技区净轴取 76 × 44 米，首层标准拱口净宽 4.20 米。以外侧广场为零点，最高檐口按 48.50 米放样。地下区地板低于竞技台约 6 米。总包围盒还包括外围一段铺地和向下 6.05 米的地层截面。已从压缩网格的场地内唇复核净轴，两端分别为 ±38 和 ±22 米。40 个机位包括四个拆层视角。以 9 张立面、俯视和长轴内景照片标定机位，在导出网格上以最近顶点复查 494 个投影位置，每张平均偏移为图宽的 0.46% 至 0.84%。其中包括按轮廓拟合的采样点，断墙处的局部偏差较大。这组数据只描述画面对齐程度。

以不同时期遗址照片为准的米制外观重建。文献对轴线尺寸及多心圆放样有不同解释，这里选用一组名义尺寸，用椭圆近似，内外圈分段角度有别。残墙高度、封堵与修补、门号、石块、拱顶、楼梯、局部座席、地下隔间及参观设施按影像估算。未复原全部交通路线、古代升降设备、遮阳帆、临时脚手架和周边城区。

[斗兽场形制、开间和尺寸](https://the-colosseum.net/wp/en/description/) · [外圈与内圈的平面放样](https://the-colosseum.net/wp/en/ellipse/) · [考古公园 · 南面两圈廊道与旧址](https://colosseo.it/en/southern-ambulatories/) · [受力分析研究 · 拱券编号和平面](https://the-colosseum.net/docs/Coccia%20Como%20Conforto%20-%20Statical%20analysis.pdf#page=7) · [考古公园 · 地下通道和升降平台](https://colosseo.it/en/opere/elevators-and-platforms-or-the-machinery-behind-the-show/) · [考古公园 · 地下层](https://colosseo.it/en/marvels/the-underground-levels-of-the-colosseum/) · [意大利文建筑记录 · 各层尺度](https://it.wikisource.org/wiki/L%27Anfiteatro_Flavio_detto_il_Colosseo/Esterno_del_Coloss%C3%A8o) · [东面高空俯视](https://commons.wikimedia.org/wiki/File:Rom_Colosseum_Sept_2021_4.jpg) · [北面高空俯视](https://commons.wikimedia.org/wiki/File:Rom_Colosseum_Sept_2021_7.jpg) · [东扶壁](https://commons.wikimedia.org/wiki/File:Rom_Colosseum_Sept_2021_1.jpg) · [南面损毁区](https://commons.wikimedia.org/wiki/File:Rome_-_Exterior_of_the_Colosseum_%285178267201%29.jpg) · [西侧补拱](https://commons.wikimedia.org/wiki/File:Colosseo_2020.jpg) · [西北立面](https://commons.wikimedia.org/wiki/File:00000_-_Rome_-_Colosseum_%283505798859%29.jpg) · [东段门廊](https://commons.wikimedia.org/wiki/File:001Rome_1.jpg) · [向西看地下区](https://commons.wikimedia.org/wiki/File:0_Colosseum_-_Rome_111001_%282%29.JPG) · [向东看竞技台](https://commons.wikimedia.org/wiki/File:0_Colosseum_-_Rome_111001_%284%29.JPG) · [参观平面](https://commons.wikimedia.org/wiki/File:Colosseum_tourist_plan.jpg)

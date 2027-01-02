# 飞机模型

[模型资产](../ASSETS.md) · [在线航空模型](https://3d-studio-hazel.vercel.app/#models?type=aircraft) · [交付指纹](../../src/aviation/published.json)

本系列用 Blender MCP 按公开尺寸、三面图和实机照片制作。网页与下载保留米制坐标。独立查看器提供机位切换、部件演示、暂停与复位。进入真实比例对比可按同一米尺观察飞机与其他实物。普通组合场景按展位适配大小。

## 可复查的制作流程

1. 每架飞机的建模参数、涂装和几何在 `scripts/aviation/<id>.py`，相机、尺寸检查项、照片出处和估算范围在同名 JSON。采用 Blender XYZ，+X 为左舷，机头指向 −Y，Z 向上。交付 GLB 采用 Y 向上，机头指向 +Z。
2. 运行 `node scripts/aviation/prepare.mjs <id>`，把列出的文件在同一个 Blender MCP 会话中依次执行。每次准备会生成新的装配标记，勿在装配途中重新准备。最后一段从独立场景导出。另用 `node scripts/aviation/prepare.mjs <id> archive` 在后台生成可编辑的 `.blend` 副本。中间成果保留在 `output/aviation/<id>/`。
3. 运行 `node scripts/aviation/package.mjs <id> prepare`，先完成 Zstandard 归档，再用 Meshopt 无损打包。复原数据须逐字节等于原始导出。运行 `blender -b --factory-startup --python-exit-code 1 -P scripts/aviation/review.py -- <id>` 从复原文件生成灰模、反射与细节检查图。对照照片只供本地核验。
4. 核对后运行 `node scripts/aviation/package.mjs <id> publish` 更新模型清单、预览与校验记录。用 `npm run verify:aircraft` 检查三角面、层级和实际尺寸，再在浏览器中核对近景、动态、全屏和真实比例。按[发布流程](../RELEASE.md)逐架合入飞机汇总分支，整批统一部署。

## 材质与反射

采用分层材质的机型在建模脚本最后一节 `surface_materials` 指定每种漆面、玻璃和金属的参数。按下方各机型列出的实机照片估计色调、高光宽度、透光和使用痕迹。涂层参数、纹理间距、织纹、吸声孔和氧化色均为外观近似，未测量实际材料的光学或功能特性。

- [纹理生成器](../../scripts/aviation/surface-maps.mjs)在准备阶段生成可平铺的切线空间法线、粗糙度和局部着色贴图。粗糙度用绿色通道乘以各层的设定值，金属度单独指定。纹理打包进可编辑 Blender 文件与下载 GLB，不依赖外部图片服务。
- [材质装配](../../scripts/aviation/finishes.py)按实际长度设置 UV，每个面沿主要法线方向投影。按 glTF 的单精度和 V 轴方向检查每个带贴图的三角面。若三点在纹理空间共线，仅给所在多边形重新选择原点或投影平面。实例共用原型的 UV，转动和开合时纹理随部件一起移动。保留原来的顶点涂装、玻璃透明度和发光通道。
- [机坪环境](../../src/aviation/apron.ts)为详情页提供天空、机库和地面反射。下载模型和真实比例对比使用各自场景的照明。同机位前后对照图用原有 Blender 光照，以便单独判断材质变化。

## 数据含义

- 下列长 × 宽 × 高取自解码后、活动部件位于初始姿态时的全部网格。三角面含所有重复实例。尺寸检查的容差用于发现导出偏差，不能表示整个曲面的测绘精度。
- 具名零件使用 `part` 标签。活动节点的 `motion` 标记机构，`axis` 是 Blender 局部轴，`travel` 是父坐标系中的位移，单位为米。旋转件的 `degrees` 表示演示角速度，其他部件为全程转角。网页根据原点和静止姿态实时求值。角速度、行程和动作次序只供观察。
- 下载文件可用 `npm run models:unpack -- aviation/comac-c919` 一类命令还原成未打包的 GLB。原文件与网页文件的 SHA-256 均在清单内。

## 中国商飞 C919 · COMAC C919

38.9 × 35.8 × 11.95 米 · 2,104,926 个三角面 · 26.35 MiB · 18 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/comac-c919) · [参数与参考](../../scripts/aviation/comac-c919.json) · [建模脚本](../../scripts/aviation/comac-c919.py)

首架交付中国东航的 B-919A。四片弧形风挡沿机头包向两侧，垂尾上是红蓝相间的飞燕。两台 LEAP-1C 发动机各有 18 片弯掠风扇叶片。

从驾驶舱机位可分辨偏暖的雷达罩、白色机身清漆和带色风挡。短舱近景可见进气唇口的加工纹、风扇叶面和吸声衬层，尾喷口保留了冷热端的色差。

采用中国商飞机场规划手册的 38.90 米机长、35.80 米翼展和 11.95 米高度。停机姿态下主轮轮距 7.62 米，前后轮轴距约 13.47 米，短舱距地约 0.67 米。 四组实机对照覆盖机头右前方、机场展示位、右后侧与进近视角。主轮外缘宽 8.979 米，两侧合计 76 扇客舱舷窗。两台风扇、四段襟翼、两侧副翼、两侧升降舵和方向舵分别保留转轴。

依据公开三面图与实机照片重建首架交付涂装。翼身过渡、玻璃曲率、机身字样及起落架附件按照片估形。驾驶舱与发动机仅表现外部可见结构，未重建客舱。活动部件用于观察机构位置和运动方向。

[中国商飞 · C919 飞机机场规划手册](https://www.comac.cc/fujian/c919acap_cn.pdf#page=31) · [中国商飞 · C919 飞机三面图](https://www.comac.cc/cpyzr/jszl/jszl/) · [中国商飞 · 首架交付](https://m.comac.cc/cp/c919/202212/09/t20221209_7353393.shtml) · [赛峰 · LEAP-1C 发动机](https://www.safran-group.com/products-services/leap-1c-new-generation-engine-single-aisle-commercial-jets) · [维基共享资源 · B-919A 实机照片](https://commons.wikimedia.org/wiki/Category:B-919A_%28aircraft%29)

## 洛克希德 SR-71A 黑鸟 · Lockheed SR-71A Blackbird

32.7406 × 16.9418 × 5.6388 米 · 1,761,149 个三角面 · 33.13 MiB · 20 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/lockheed-sr-71a) · [参数与参考](../../scripts/aviation/lockheed-sr-71a.json) · [建模脚本](../../scripts/aviation/lockheed-sr-71a.py)

美国空军国家博物馆收藏的 61-7976 号机。两条机身边条从尖鼻延伸到三角翼，机背红线围住波纹翼面。内倾的双垂尾上绘有虎头和红色编号 17976。

机身黑漆保留原有磨损，机脊和进气锥的高光更集中。分别处理受热尾喷口的蓝灰、青铜色金属，前轮的黑橡胶与主轮的银灰色胎壁也保留不同反光。

按博物馆标注的 107 英尺 5 英寸机长、55 英尺 7 英寸翼展和 18 英尺 6 英寸高度换算。长度含机鼻探管，主轮组中心距约 5.09 米，前后轮轴距约 11.55 米。轮胎按停放受压状态塑形。

依据公开三视图与馆藏照片重建外观。机身曲率、盖板分缝、钛合金蒙皮色差、座舱仪表和喷口深处按照片估形。双舱盖、双垂尾及四片升降副翼的活动范围仅用于展示。省略展台、展品旁单独陈列的发动机和临时撑杆。

[美国空军国家博物馆 · SR-71A 机号与尺寸](https://www.nationalmuseum.af.mil/Visit/Museum-Exhibits/Fact-Sheets/Display/Article/198054/AFmuseum/lockheed-sr-71a/) · [美国国防部 · 展机左前侧](https://media.defense.gov/2020/Feb/25/2002254557/2000/2000/0/200225-F-IO108-016.JPG) · [美国国防部 · 串列双座舱与警示字样](https://media.defense.gov/2020/Feb/05/2002244431/2000/2000/0/200205-F-IO108-015.JPG) · [美国国防部 · 垂尾 17976 与虎头近照](https://media.defense.gov/2020/Feb/05/2002244430/2000/2000/0/200205-F-IO108-014.JPG) · [维基共享资源 · SR-71A 三视图](https://commons.wikimedia.org/wiki/File:Lockheed_SR-71A_3view.png) · [美国陆军工程兵团 · 起落架轮距与轴距](https://transportation.erdc.dren.mil/tsmcx/downloads/Military%20Aircraft%20Characteristics%20TSC%2013-2%20Dec%2013%20Rev%202.pdf#page=361) · [米其林 · 航空轮胎规格表，第 70 页](https://www.jupitor.co.jp/pdf/michelin_aircraft.pdf#page=36) · [维基共享资源 · 短舱与翼面细节](https://commons.wikimedia.org/wiki/File%3ASr-71_Blackbird_top-down_view.jpg) · [维基共享资源 · 起落架及舱门](https://commons.wikimedia.org/wiki/File%3ASR-71_Landing_Gear_and_Entry_Door_%2849071408071%29.jpg) · [维基共享资源 · 后视轮廓](https://commons.wikimedia.org/wiki/File:SR-71_Blackbird_rear_view_%2848993867391%29.jpg)

## 歼-20 · Chengdu J-20

21.2 × 13.01 × 4.69 米 · 1,431,672 个三角面 · 22.88 MiB · 20 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/chengdu-j-20) · [参数与参考](../../scripts/aviation/chengdu-j-20.json) · [建模脚本](../../scripts/aviation/chengdu-j-20.py)

这架单座歼-20 采用 62103 号机的灰色迷彩和浅色轮廓机徽。三角翼前方是一对上反鸭翼，机尾的双垂尾向外倾斜。掀起舱盖，能看到弧形舱框、绿色平显玻璃和座椅织带。

保留 62103 号机的逐点迷彩，在机背、前缘和雷达罩上分别控制哑光程度。舱盖保留烟紫色反射，喷口外片与内衬可见不同程度的热变色。

按第十三届中国航展展板公布的机长 21.20 米、翼展 13.01 米和高度 4.69 米建模。长度从机鼻量至尾部整流罩末端，高度从轮胎接地面量至垂尾尖。

以 2022 年长春航空开放活动中的 62103 号机为涂装参考，结合珠海和长春地面展示的同型机照片重建外观。翼身曲面、迷彩图形、座舱、轮舱和喷口细节按照片估形。起落架固定放下，舱盖与舵面的活动角度仅供展示。

[《紫荆》· 第十三届中国航展展板尺寸](https://zijing.com.cn/article/2021-10/27/content_926232419356020736.html) · [维基共享资源 · 长春航展 62103 号机与着陆姿态](https://commons.wikimedia.org/wiki/File:Two_J-20s_at_CCAS2022_%2820220827103223%29.jpg) · [维基共享资源 · 鸭翼、翼面机徽与灰色迷彩](https://commons.wikimedia.org/wiki/File:J-20_at_CCAS2022_%2820220827103424%29.jpg) · [新浪图片 · 珠海航展地面展示与开启的舱盖](https://photo.sina.cn/album_8_193_137480.htm) · [维基共享资源 · 左前方的进气口和主起落架](https://commons.wikimedia.org/wiki/File:J-20_at_China%27s_Air_Force_Aviation_Open_Activity_20250921.jpg) · [维基共享资源 · 右前方的机鼻与前轮舱门](https://commons.wikimedia.org/wiki/File:J-20_at_Changchun_Air_Show_20250921.jpg) · [维基共享资源 · 双喷口与尾部整流罩](https://commons.wikimedia.org/wiki/File:J-20_%28cropped%29.jpg)

## 安-225 梦想号 · Antonov An-225 Mriya

84 × 88.4 × 18.2 米 · 2,663,005 个三角面 · 29.35 MiB · 20 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/antonov-an-225) · [参数与参考](../../scripts/aviation/antonov-an-225.json) · [建模脚本](../../scripts/aviation/antonov-an-225.py)

采用 UR-82060 的白色机身和乌克兰蓝黄飘带涂装。抬起机鼻能看到驾驶舱下方的货舱、吊车和地板滚道。两侧高翼各挂三台 D-18T，主起落架每侧排开七组双轮。

蓝黄条带和白色机身分别设置清漆，前风挡保留暖色反射。六台发动机区分进气唇、叶片和排气隔热罩，机鼻内的底漆、货舱地板和多排轮胎也分开处理。

按安东诺夫机型资料取机长 84 米、翼展 88.4 米、机高 18.2 米。运输手册的三视图标高 18.1 米，此处取机型页数据。按手册剖面图设置货舱长 43.32 米、最大宽度 6.4 米、舱体高度 4.4 米。 模型以 UR-82060 停机姿态为基准，共 28 个主轮和 4 个前轮。

按厂方尺寸、公开三视图和实机照片重建外观。机身截面、翼面挠度、进气道、起落架附件及货舱内部按照片估形，部分细字和标志简化。按正常停机高度展示，前起落架不下跪，未展开装卸坡道。机鼻、舵面和风扇动作仅演示机构运动。

[安东诺夫 · 安-225 外廓尺寸和机翼面积](https://antonov.com/en/history/an-225-mriya) · [安东诺夫航空 · 安-225 三视图及技术规格](https://www.antonov.com/en/file/V5hQc2hGrJGRs?inline=1#page=5) · [安东诺夫航空 · 货舱剖面和装卸尺寸](https://www.antonov.com/en/file/V5hQc2hGrJGRs?inline=1#page=6) · [马达西奇 · D-18T 涡扇发动机](https://motorsich.com/files/92-D-18T.pdf#page=1) · [涡轮发动机数据手册 · D-18T 风扇直径](https://ptabdata.blob.core.windows.net/files/2017/IPR2017-00999/v20_GE-1019%20Turbofan%20and%20Turbojet%20Engines%20Database%20Handbook.pdf#page=154) · [Tokyo Express · 前轮与主轮规格](https://tokyoexpress.info/2014/02/16/%E4%B8%96%E7%95%8C%E6%9C%80%E5%A4%A7%E3%81%AE%E8%B2%A8%E7%89%A9%E8%BC%B8%E9%80%81%E6%A9%9F%E3%80%81%E3%82%A2%E3%83%B3%E3%83%88%E3%83%8E%E3%83%95an-225%E3%83%A0%E3%83%AA%E3%83%A4%E3%81%AE%E5%86%99/) · [维基共享资源 · 蓝黄涂装与左侧轮廓](https://commons.wikimedia.org/wiki/File:Antonov_An-225_front_left_view.jpg) · [维基共享资源 · 机鼻和六发布局](https://commons.wikimedia.org/wiki/File:Antonov_AN-225_UR-82060_%289144582918%29.jpg) · [维基共享资源 · 主翼与双垂尾俯视](https://commons.wikimedia.org/wiki/File:Above_Antonov_An-225_Mriya.jpg) · [维基共享资源 · 尾翼与徽记](https://commons.wikimedia.org/wiki/File:The_Antonov_An-225_Mriya_-_back.JPG) · [维基共享资源 · 上翻机鼻与货舱入口](https://commons.wikimedia.org/wiki/File:Antonov_An-225_Mriya_%2814219244720%29.jpg) · [维基共享资源 · 短舱、挂架和注册号](https://commons.wikimedia.org/wiki/File:Antonov_An-225_Mriya_%2814426024123%29.jpg) · [维基共享资源 · D-18T 风扇正面](https://commons.wikimedia.org/wiki/File:Antonov_An-225_Mriya_%2814402454771%29.jpg) · [维基共享资源 · 主起落架](https://commons.wikimedia.org/wiki/File:Antono_An-225_undercarriages.JPG) · [维基共享资源 · 机腹和前起落架](https://commons.wikimedia.org/wiki/File:Antonov_An-225_Mriya%2C_Antonov_Design_Bureau_AN1886670.jpg)

## 空客 A380-800 · Airbus A380-800

72.73 × 79.75 × 24.17 米 · 4,484,742 个三角面 · 43.09 MiB · 22 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/airbus-a380-800) · [参数与参考](../../scripts/aviation/airbus-a380-800.json) · [建模脚本](../../scripts/aviation/airbus-a380-800.py)

阿联酋航空 A6-EOE 换上 2023 年新涂装时的样子。两排客舱窗一路延伸到机尾，金色字标绕过舱门，尾部旗帜横跨机身和两段方向舵。可从翼下近看四台 GP7200 和 22 个机轮。

白色机身和金色字标分别设置清漆与金属反射，尾翼旗帜保留原有色带。GP7200 唇口、吸音衬层和尾锥的纹理各不相同，22 个机轮区分胎面与胎壁。

采用空客机场规划手册所列的前重心、最大停机重量姿态。机长量至水平尾翼后缘，翼展量至两侧翼尖灯，垂尾顶端高 24.17 米。机身宽 7.14 米，前轮轴距机鼻 4.97 米。

依据空客三视图、发动机资料和实机照片重建外观。翼身曲面、座舱、舱门附件、设备整流罩和涂装细节为估形。保留停机翼形和放下的起落架，风扇转速与舵面行程仅作演示。未制作客舱内部和后续广告涂装。

[空客 · A380 机场规划手册，第 34–37、56–61、107、287–288 页](https://www.aircraft.airbus.com/sites/default/files/2025-12/AC_A380_20251201.pdf) · [阿联酋航空 · A6-EOE 新涂装及翼尖照片](https://www.emirates.com/media-centre/emirates-unveils-new-signature-livery-for-its-fleet/) · [Engine Alliance · GP7200 风扇与发动机](https://enginealliance.com/gp7200/) · [Wikimedia Commons · A6-EOE 多角度实机照片](https://commons.wikimedia.org/wiki/Category:A6-EOE_%28aircraft%29)

## 波音 787-9 梦想客机 · Boeing 787-9 Dreamliner

62.81 × 60.12 × 17.02 米 · 3,039,925 个三角面 · 36.77 MiB · 24 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/boeing-787-9) · [参数与参考](../../scripts/aviation/boeing-787-9.json) · [建模脚本](../../scripts/aviation/boeing-787-9.py)

以试飞机 N789EX 在 2014 年范堡罗航展时的蓝白涂装为参考。四片驾驶舱风挡下方是流线形的机鼻，细长的机翼向后掠起。两台 Trent 1000 各有 20 片风扇叶，短舱后缘呈锯齿状。切换到垂尾机位，可以看到「9」字随方向舵分开。

N789EX 的多层蓝色波浪和白色机腹使用不同的清漆反射，风挡和舷窗分别调光。Trent 1000 进气口区分银色唇缘、吸音内衬和风扇，后方锯齿保留热变色。

按照波音机场规划手册的机长 62.81 米、翼展 60.12 米、机高 17.02 米校准。机身最大宽度 5.77 米，前轮轴距机鼻 5.41 米，主起落架轮距 9.8 米。机长量至水平尾翼后缘，机翼保持地面停放时的弯曲程度。 以同一架试飞机的四张照片校对侧面、右前方、机尾和机鼻，兼顾地面姿态和舱门、轮轴的位置。

依据波音的初步三视图、手册截面和多角度实机照片重建外观。翼根曲面、座舱、舱门附件、发动机内部及细小标识为估绘。采用航展时的白色注册号，首飞照片中的临时标牌未保留。起落架固定放下，未建客舱内部。舵面、襟翼和风扇动作仅作演示。

[波音 · 787 机场规划手册，第 22、25、32–35、158 页](https://www.boeing.com/content/dam/boeing/v2/airports/acaps/787_ACAP_Rev_Q.pdf) · [波音 · 787-9 机场规划三视图](https://www.boeing.com/commercial/airports/3-view) · [罗尔斯·罗伊斯 · Trent 1000 剖面及风扇规格](https://www.rolls-royce.com/~/media/Files/R/Rolls-Royce/documents/civil-aerospace-downloads/High-Res-posters/High-Res-poster-trent-1000.pdf#page=1) · [波音 · 首架 787-9 试飞与动力配置](https://boeing.mediaroom.com/2013-09-17-Boeing-Flies-First-787-9-Dreamliner) · [Wikimedia Commons · N789EX 不同阶段的实机照片](https://commons.wikimedia.org/wiki/Category:N789EX_%28aircraft%29) · [Wikimedia Commons · 2014 年范堡罗航展近照](https://commons.wikimedia.org/wiki/Category:Boeing_787-9_at_the_2014_Farnborough_Airshow)

## 诺斯罗普 B-2A 幽灵 · Northrop Grumman B-2A Spirit

21.0312 × 52.4256 × 5.1813 米 · 1,622,587 个三角面 · 25.55 MiB · 20 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/northrop-b-2a) · [参数与参考](../../scripts/aviation/northrop-b-2a.json) · [建模脚本](../../scripts/aviation/northrop-b-2a.py)

82-1070 号「俄亥俄之魂」的停机姿态。四扇风挡沿机背弧面展开，两侧进气罩嵌入飞翼，后缘折成连续的锯齿。主轮舱门印有机名和虎纹，机腹左侧的登机梯可以翻下并伸长。

大面积上翼面保留原本的斑驳，翼缘、补漆区和下翼面分别控制粗糙度。进气道加入细孔衬层，排气槽用不同程度的氧化色区分受热金属与积碳边缘。

翼展、机长、机高采用美国空军与国家博物馆一致的 172、69、17 英尺，换算为 52.4256、21.0312、5.1816 米。轮胎按米其林尺寸表塑形，并按照片估计静载变形和三点起落架的位置。

依据量产型 B-2A 的公开照片和三视图重建外观。以 82-1070 为涂装参考，缺失角度参考同型机。风挡与机翼曲率、表面色差、徽章细字、座舱和轮舱内部均为估绘。进气辅助门、升降副翼、上下对开的减速板和登机梯仅演示外观动作。起落架固定放下，发动机只展示出入口，机腹中部舱盖保持关闭。

[美国空军 · B-2 Spirit 外廓尺寸](https://www.af.mil/About-Us/Fact-Sheets/Display/Article/104482/b-2-spirit/) · [美国空军国家博物馆 · B-2 三项英制尺寸](https://www.nationalmuseum.af.mil/Visit/Museum-Exhibits/Fact-Sheets/Display/Article/195832/USAFmuseum/northrop-b-2-spirit/) · [维基共享资源 · B-2 三视图](https://commons.wikimedia.org/wiki/File%3ANorthrop_B-2_3-view_line_drawing.png) · [米其林 · 航空轮胎尺寸表，第 71 页](https://www.jupitor.co.jp/pdf/michelin_aircraft.pdf#page=36) · [维基共享资源 · 82-1070 号机鼻、徽章和轮组](https://commons.wikimedia.org/wiki/File:131st_Bomb_Wing_B-2_Spirit_82-1070_Spirit_of_Ohio.jpg) · [维基共享资源 · 俄亥俄之魂与 393d Tigers 舱门涂装](https://commons.wikimedia.org/wiki/File:NAFB_Red_Flag%2C_Nellis_AFB%2C_NV_-_Northrop_Grumman_B-2_Spirit_AV-5_82-1070_Spirit_of_Ohio_-_393d_Bomb_Squadron_%22Tigers%22_%2812195141603%29.jpg) · [美国国防部 · 飞翼轮廓、进气唇和机背走道](https://media.defense.gov/2003/Feb/10/2000030307/2000/2000/0/021105-O-9999G-009.JPG) · [美国国防部 · 后缘和翼尖灯](https://media.defense.gov/2003/Sep/22/2000597310/2000/2000/0/030922-F-0000J-888.JPG) · [维基共享资源 · 机背色差和编号](https://commons.wikimedia.org/wiki/File:A_B-2_flies_over_Shreveport_%28cropped%29.jpg) · [维基共享资源 · 风挡、舱顶和边缘封条](https://commons.wikimedia.org/wiki/File:351st_ARS_female_flyers_conduct_B-2_aerial_refueling_%286294211%29.jpg) · [维基共享资源 · 前视与地面姿态](https://commons.wikimedia.org/wiki/File:B-2_Spirit_stealth_bombers_deploy_to_RAAF_Base_Amberley%2C_Australia_%287310062%29.jpg) · [维基共享资源 · 侧视和起落架比例](https://commons.wikimedia.org/wiki/File:B-2_Spirit_and_BTF_mission_support_aircraft_complete_BTF_mission_%288622467%29.jpg) · [维基共享资源 · 机腹与展开的登机梯](https://commons.wikimedia.org/wiki/File:B-2_Bomber_crew_chiefs_launch_and_recovery_from_RAF_Fairford_%286138972%29.jpg) · [维基共享资源 · 登机梯和前轮特写](https://commons.wikimedia.org/wiki/File:B-2_Spirit_operates_at_NSF_Diego_Garcia_%286320199%29.jpg) · [维基共享资源 · 后视和扁平排气口](https://commons.wikimedia.org/wiki/File:B-2A_Spirit_rear_view_at_RIAT_1999.jpg) · [维基共享资源 · 从下方观察飞翼](https://commons.wikimedia.org/wiki/File:210502-Z-YI114-1260_%2851191298407%29.jpg)

## F-22A 猛禽 · Lockheed Martin F-22A Raptor

18.923 × 13.5636 × 5.08 米 · 1,674,859 个三角面 · 29.11 MiB · 20 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/lockheed-f-22a) · [参数与参考](../../scripts/aviation/lockheed-f-22a.json) · [建模脚本](../../scripts/aviation/lockheed-f-22a.py)

两片外倾的垂尾下方是并列的矩形喷口，四片折角金属调节板上留有深浅不一的热斑。绕到左侧可以看到 TY 尾码、099 机号和机翼上的星条机徽。掀开舱盖还能看到座椅织带和仪表遮光罩。

机背灰色迷彩随观察角度改变光泽，座舱保留原有金色渐变。矩形喷口区分了受热调节板、两侧金属压条和深色内衬。

按美国空军公布的英制尺寸换算，翼展 44 英尺 6 英寸，机高 16 英尺 8 英寸，机长 62 英尺 1 英寸。模型全长从机鼻量至平尾后缘，机高从轮胎接地面量至垂尾尖。

以 2014 年 Sun ’n Fun 航展上尾码 TY、机号 05-099 的 F-22A 为涂装参考，结合多架同型机的公开照片重建外观。起落架固定放下，座舱无人，省略临时防护罩和地勤附件。涂层、座舱、轮舱、进气道及喷口细节按照片估形，活动部件的转轴与行程仅供展示。

[美国空军 · F-22 概览与外廓尺寸](https://www.af.mil/About-Us/Fact-Sheets/Display/Article/104506/f-22-raptor/) · [维基共享资源 · 2014 年 Sun ’n Fun 航展 · 05-099 左前方](https://commons.wikimedia.org/wiki/File:Lockheed-Martin_F-22A-30-LM_Raptor_05-099_LSideFront_Dawn_SNF_04April2014_%2814399750798%29.jpg) · [维基共享资源 · 同一架飞机的尾码、机号和垂尾涂装](https://commons.wikimedia.org/wiki/File:Lockheed-Martin_F-22A-30-LM_Raptor_05-099_LSideRear_Dawn_SNF_04April2014_%2814399676690%29.jpg) · [维基共享资源 · 机尾轮廓和停放时的平尾姿态](https://commons.wikimedia.org/wiki/File:Lockheed-Martin_F-22A-30-LM_Raptor_05-099_Rear_Dawn_SNF_04April2014_%2814586358585%29.jpg) · [维基共享资源 · 起落架和轮毂近景](https://commons.wikimedia.org/wiki/File:02-4032_Lockheed_Martin_F-22A_Raptor_1st_Fighter_Wing_at_Joint_Base_Langley-Eustis_%2854039443744%29.jpg) · [维基共享资源 · 开启的舱盖与座舱侧面](https://commons.wikimedia.org/wiki/File:Cope_Taufan_140610-F-XT249-079.jpg) · [维基共享资源 · 舱框、机身侧板和机鼻轮廓](https://commons.wikimedia.org/wiki/File:Capt._Michael_Broch_performs_his_preflight_inspection_at_Peterson_Air_Force_Base_%2829215362090%29.jpg) · [维基共享资源 · 翼面分区、前缘和机徽](https://commons.wikimedia.org/wiki/File:154th_Wing_Hawaii_Air_National_Guard_F-22_Raptor_during_the_RIMPAC_2018.jpg) · [维基共享资源 · 机背、翼根与平尾的色块](https://commons.wikimedia.org/wiki/File:180305-Z-FF470-154_%2838978273700%29.jpg) · [维基共享资源 · 机腹与翼下整流罩](https://commons.wikimedia.org/wiki/File:09-4173-FF_YMAV_20130227_0301_%2812692677785%29.jpg) · [维基共享资源 · 矩形喷口与尾部金属表面](https://commons.wikimedia.org/wiki/File:F-22_thrust_vectoring_nozzles_at_SIAF-2022.jpg)

## 波音 747-8I · Boeing 747-8 Intercontinental

76.25 × 68.4 × 19.4 米 · 2,803,640 个三角面 · 33.20 MiB · 20 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/boeing-747-8i) · [参数与参考](../../scripts/aviation/boeing-747-8i.json) · [建模脚本](../../scripts/aviation/boeing-747-8i.py)

按汉莎航空 D-ABYA「勃兰登堡」号重建。上层客舱从驾驶舱后方延伸到翼根上方，深蓝色垂尾上的白鹤跨过两段方向舵。四台 GEnx-2B 发动机各有 18 片风扇叶片，内、外涵道喷口都有锯齿边缘。

保留 D-ABYA 的白色机身、深蓝尾翼和白鹤标识。前风挡、镀膜侧窗和两层客舱舷窗分别调光，四台发动机补上进气道细孔、复材扇叶与锯齿喷口的热变色。

波音 747-8 客机机场规划手册标注机长 76.25 米、翼展 68.4 米、机身宽 6.5 米。停机高度随载重和支柱压缩量变化，取汉莎公布的 19.4 米。按 GE 数据设置风扇直径 104.7 英寸，约 2.66 米。

参照波音三视图、汉莎涂装及实机照片重建外观，选用 2018 年起的常规涂装，未加临时活动贴花。机身截面、机翼挠度、风扇扭角、起落架附件和小字按照片估形。客舱和发动机深处未建。起落架保持接地姿态，舵面、襟翼和风扇行程用于展示。

[波音 · 747-8 客机外廓与发动机位置](https://www.boeing.com/content/dam/boeing/v2/airports/acaps/747-8_Rev_E.pdf#page=16) · [波音 · 离地间隙和高度范围](https://www.boeing.com/content/dam/boeing/v2/airports/acaps/747-8_Rev_E.pdf#page=18) · [波音 · 轮距、轴距及轮胎规格](https://www.boeing.com/content/dam/boeing/v2/airports/acaps/747-8_Rev_E.pdf#page=99) · [波音 · 747-8 客机三视图](https://www.boeing.com/commercial/airports/3-view) · [汉莎航空 · 机队尺寸及客舱布局](https://www.lufthansa.com/ee/en/74h) · [汉莎集团 · D-ABYA 新涂装首航](https://newsroom.lufthansagroup.com/gude-moin-und-servus---lufthansa-jumbo-grusst-heute-im-neuen-design-ganz-deutschland/) · [GE 航空 · GEnx-2B67 风扇直径](https://www.geaerospace.com/sites/default/files/2022-01/GEnx-Datasheet.pdf#page=2) · [GE 航空 · 复合材料风扇叶片](https://www.geaerospace.com/sites/default/files/microsite_GE9Xslides.pdf#page=1) · [国际航空科学理事会 · 747-8 机翼与襟翼设计](https://www.icas.org/icas_archive/ICAS2008/PAPERS/073.PDF#page=5) · [维基共享资源 · D-ABYA 左侧涂装](https://commons.wikimedia.org/wiki/File:Lufthansa%2C_D-ABYA%2C_Boeing_747-830_%2844339369282%29.jpg) · [维基共享资源 · 机头舱门及驾驶舱](https://commons.wikimedia.org/wiki/File:2018-02-26_Frankfurt_Flughafen_Ankunft_Olympiamannschaft-5764.jpg) · [维基共享资源 · 地面前视](https://commons.wikimedia.org/wiki/File:Boeing_747-830_%28cn_37847%2C_D-ABYA%29_2018-04-28_Andre_Gerwing_Collection_ID_004230.jpg) · [维基共享资源 · 白鹤尾徽和机尾](https://commons.wikimedia.org/wiki/File:D-ABYA_AIRCRAFT_Boeing_747-830_-1c.jpg) · [维基共享资源 · 进近时的襟翼及起落架](https://commons.wikimedia.org/wiki/File:D-ABYA%40PEK_%2820220201101741%29.jpg) · [维基共享资源 · GEnx-2B 风扇](https://commons.wikimedia.org/wiki/File:Kiefer_B748_GEnX_%2813121538975%29.jpg) · [维基共享资源 · 喷口与耐热锥](https://commons.wikimedia.org/wiki/File:So_thats_what_one_hundred_thirty_thousand_odd_pounds_of_thrust_looks_like_%288944247331%29.jpg) · [维基共享资源 · 翼下主起落架](https://commons.wikimedia.org/wiki/File:Left_landing_gear_of_747-8.jpg) · [维基共享资源 · 机腹主起落架](https://commons.wikimedia.org/wiki/File:Center_left_landing_gear_of_747-8I.jpg)

## 空客 A350-1000 · Airbus A350-1000

73.78 × 64.7502 × 17.26 米 · 4,100,177 个三角面 · 45.21 MiB · 27 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/airbus-a350-1000) · [参数与参考](../../scripts/aviation/airbus-a350-1000.json) · [建模脚本](../../scripts/aviation/airbus-a350-1000.py)

第二架 A350-1000 试飞机 F-WLXV 身披碳纤维主题涂装。巨大的「1000」围着后舱窗，交织的深色条带从机身延伸到垂尾。迎面看可以辨认黑色风挡边框、向上弯曲的翼尖，以及两台 Trent XWB-97 发动机各自的 22 片风扇叶。

F-WLXV 尾部的碳纤维图案按印刷涂装处理，交错条带共享清漆层。机鼻黑色眼罩、前风挡与加热侧窗分开调光，Trent XWB-97 进气道、叶片和尾部隔热罩保留各自的质感。

按空客公布的机长 73.78 米、翼展 64.75 米、机身宽 5.94 米建模。采用机场规划手册中最大停机重量、重心靠前时的机高 17.26 米和翼尖高度 9.45 米。每侧主起落架有三排双轮，中间一排的轮距稍宽。 以 F-WLXV 的五个拍摄角度对照机身、垂尾、弧形翼尖、短舱和翼下注册号。左翼下方的注册号按局部后掠角投到翼面上。

依据空客三视图、机场规划手册和 F-WLXV 照片重建外观。翼身过渡、发动机内部、座舱、文字与编织图案为估绘。采用地面姿态，未模拟空中机翼变形或起落架收放，未建客舱内部。风扇及操纵面运动用于展示。

[空客 · A350-1000 尺寸](https://www.aircraft.airbus.com/en/aircraft/a350/a350-1000) · [空客 · A350 机场规划手册，PDF 第 52–53、65、112、171–173、187、476 页](https://mediaassets.airbus.com/pm_38_916_916746-gxtwm2qvq4.pdf?fileName=a350-aircraft-characteristics-airport-and-maintenance-planning.pdf) · [空客 · A350-1000 机场规划三视图](https://www.aircraft.airbus.com/en/customer-care/fleet-wide-care/airport-operations-and-aircraft-characteristics/autocad-3-view-aircraft-drawings) · [空客 · MSN 065 的碳纤维涂装](https://www.airbus.com/en/newsroom/news/2016-09-a-carbon-copy-the-no-2-a350-1000-rolls-out-sporting-the-a350-xwb-familys) · [罗尔斯·罗伊斯 · Trent XWB 风扇参数与剖面](https://www.rolls-royce.com/~/media/Files/R/Rolls-Royce/documents/civil-aerospace-downloads/High-Res-posters/High-Res-poster_Trent-XWB.pdf#page=1) · [Wikimedia Commons · F-WLXV 的地面及飞行照片](https://commons.wikimedia.org/wiki/Category:F-WLXV_%28aircraft%29)

## 协和式客机 · Concorde 102

62.1 × 25.56 × 11.4 米 · 3,916,965 个三角面 · 51.59 MiB · 31 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/concorde) · [参数与参考](../../scripts/aviation/concorde.json) · [建模脚本](../../scripts/aviation/concorde.py)

采用英航 G-BOAG 退役时的红白蓝涂装。从上方能看到双曲线三角翼的弧形前缘，四台奥林巴斯 593 发动机分两组挂在翼下。切到「下垂机鼻」播放动作，遮风罩先滑入机鼻，随后机鼻下垂到 5°，短暂停留后继续降至 12.5°。从「驾驶舱」可以看到并排的四列发动机仪表和油门杆。

G-BOAG 的活动遮风罩、驾驶舱固定玻璃和舷窗使用不同强度的反射。机背白漆与三角翼前缘分开处理，驾驶舱仪表的边圈、旋钮和坐垫，以及四台发动机的尾部金属都保留独立材质。

机长 62.10 米，含机头探针。按 Heritage Concorde 的尺寸图取翼展 25.56 米、地面机高 11.40 米。英航概览列出的翼展为 25.5 米、机高为 11.3 米。机身最宽约 2.88 米，主轮架中心相距 7.72 米，前后轮架相距 18.19 米。

外形和涂装参考尺寸图与 G-BOAG 的照片。起落架的管路、轮罩与支柱参考 G-BOAA 等同型机的近照估形。沿用地面姿态，起落架固定放下，翼身曲面、舵面缝隙、喷口内部和部分标识按照片估形。驾驶舱只复原前部与中央操纵台，玻璃以着色表面表现，仪表读数为静态示意。机鼻、风挡、舵面与喷口动作展示各自机构，未模拟实际联动及液压速度。

[英国航空 · 协和机队与主要尺寸](https://www.britishairways.com/content/information/about-ba/history-and-heritage/celebrating-concorde) · [西雅图飞行博物馆 · G-BOAG](https://www.museumofflight.org/Exhibits-and-Events/Aircraft/concorde) · [Heritage Concorde · 机身、机翼与起落架尺寸](https://www.heritageconcorde.com/airframe-dimensions) · [BEA · 协和三视图，附录一，第 188 页](https://www.baaa-acro.com/sites/default/files/2021-02/F-BTSC.pdf#page=188) · [Heritage Concorde · 机鼻与遮风罩动作次序](https://www.heritageconcorde.com/nose-and-visor-operations) · [Heritage Concorde · 升降副翼与分段方向舵](https://www.heritageconcorde.com/concorde-elevons-and-rudder) · [Heritage Concorde · 可变喷口](https://www.heritageconcorde.com/variable-exhaust-nozzles) · [Heritage Concorde · 主起落架](https://www.heritageconcorde.com/mainlandinggear) · [Heritage Concorde · 前轮与转向](https://www.heritageconcorde.com/nose-landing-gear-steering) · [Wikimedia Commons · G-BOAG 历年外观](https://commons.wikimedia.org/wiki/Category:G-BOAG_%28aircraft%29) · [Wikimedia Commons · 西雅图馆藏机细节](https://commons.wikimedia.org/wiki/Category:Concorde_at_Museum_of_Flight,_Seattle) · [Wikimedia Commons · G-BOAG 驾驶舱实拍](https://commons.wikimedia.org/wiki/File:Cockpit._Concorde_G-BOAG._Museum_of_Flight._%286663908967%29_%282%29.jpg) · [Wikimedia Commons · G-BOAA 前轮支柱与转向机构](https://commons.wikimedia.org/wiki/File:Museum_of_Flight_Concorde_13.jpg) · [Wikimedia Commons · 右主起落架照片](https://commons.wikimedia.org/wiki/File:Concorde_right_main_landing_gear.jpg)

## F-14D 雄猫 · Grumman F-14D Tomcat

19.1008 × 19.5326 × 4.8768 米 · 2,028,998 个三角面 · 34.36 MiB · 20 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/grumman-f-14d) · [参数与参考](../../scripts/aviation/grumman-f-14d.json) · [建模脚本](../../scripts/aviation/grumman-f-14d.py)

这架 213 号雄猫采用 VF-213 黑狮中队在 2005 年使用的蓝金复古涂装。金星斜带从串列座舱延伸到机腹，两片外倾垂尾饰有金边黑狮。演示中，翼根的褶皱封条随主翼后掠收拢，翼展从 19.53 米减至约 10.14 米。

VF-213 蓝金图案保留鲜亮漆面，浅灰机身与机腹保留原有的褪色。绿色前风挡与烟色舱盖分别镀膜，活动翼根封条保留柔和高光，双喷口区分镍合金外片和陶瓷内衬。

采用美国海军航空博物馆公布的展翼翼展 64 英尺 1 英寸、机长 62 英尺 8 英寸、机高 16 英尺，分别换算为 19.5326、19.1008、4.8768 米。机长从机鼻探针量至平尾后缘，机高从轮胎接地点量至垂尾顶端。轮胎外径参考米其林 F-14A/B 的名义尺寸，按照片估计地面受压变形。 主翼后掠演示相对展翼姿态转动 55°。以模型两侧主翼的横向极值测量，转动 27.5° 时翼展约 15.394 米，停放位置约 10.137 米。

按公开照片和三视图重建停机外观，以 164602 号的涂装为主，辅以其他 F-14D 的角度和早期型号的起落架细节。翼面曲率、轮舱内部、仪表、细小铭文与旧化均为估绘。座舱两侧用岗位替代人名。演示主翼后掠至停放位置时，翼根密封结构由固定软垫和随翼滑转的褶片近似呈现。座舱盖、方向舵和平尾可动。起落架固定放下，省略外挂及发动机内部。

[美国海军航空博物馆 · F-14D 展翼尺寸和机高](https://www.history.navy.mil/content/history/museums/nnam/explore/collections/aircraft/f/f-14d-tomcat.html) · [米其林 · 航空轮胎尺寸表，第 69 页的 F-14A/B](https://www.jupitor.co.jp/pdf/michelin_aircraft.pdf#page=35) · [维基共享资源 · 164602 号机相册](https://commons.wikimedia.org/wiki/Category:164602_%28aircraft%29) · [维基共享资源 · F-14D 三视图](https://commons.wikimedia.org/wiki/File:F-14D.jpg) · [维基共享资源 · VF-213 复古涂装侧视](https://commons.wikimedia.org/wiki/File:US_Navy_051010-N-5088T-001_A_specially_painted_F-14D_Tomcat,_assigned_to_the_Blacklions_of_Fighter_Squadron_Two_One_Three_%28VF-213%29,_conducts_a_mission_over_the_Persian_Gulf.jpg) · [维基共享资源 · 213 号机的右前方、前起落架和座舱盖](https://commons.wikimedia.org/wiki/File:US_Navy_051216-N-8163B-001_An_F-14D_Tomcat_is_directed_into_position_for_launch_aboard_the_Nimitz-class_aircraft_carrier_USS_Theodore_Roosevelt_%28CVN_71%29.jpg) · [维基共享资源 · 蓝金涂装、翼下标记及后机身](https://commons.wikimedia.org/wiki/File:US_Navy_051126-N-5088T-001_An_F-14D_Tomcat_banks_in_preparation_for_landing_aboard_the_Nimitz-class_aircraft_carrier_USS_Theodore_Roosevelt_%28CVN_71%29.jpg) · [维基共享资源 · 正前视与机鼻下整流罩](https://commons.wikimedia.org/wiki/File:US_Navy_060413-5328N-N-455_The_last_F-14_Tomcat_aircraft_to_fly_a_combat_mission_arrives_on_board_Sherman_Field_at_Naval_Air_Station_Pensacola,_Fla.jpg) · [维基共享资源 · 翼根、机背和喷口近照](https://commons.wikimedia.org/wiki/File:US_Navy_060126-N-0685C-004_A_flight_deck_director_guides_an_F-14D_Tomcat_into_launch_position_aboard_the_Nimitz-class_aircraft_carrier_USS_Theodore_Roosevelt_%28CVN_71%29.jpg) · [维基共享资源 · 后掠状态下的主翼与尾翼](https://commons.wikimedia.org/wiki/File:US_Navy_060619-N-7359L-003_An_F-14D_Tomcat_performs_a_fly_by_past_the_Nimitz-class_aircraft_carrier_USS_Dwight_D._Eisenhower_%28CVN_69%29.jpg) · [维基共享资源 · 座舱盖打开的地面姿态](https://commons.wikimedia.org/wiki/File:US_Navy_050916-N-0295M-015_Air_crewmen_wave_from_their_F-14D_Tomcat_as_they_taxi_at_the_conclusion_of_their_tactical_flight_demonstration.jpg) · [维基共享资源 · 展翼状态和翼面编号位置](https://commons.wikimedia.org/wiki/File:F-14_top_view_with_wings_forward.jpg) · [维基共享资源 · F-14D 串列座舱与两级仪表板](https://commons.wikimedia.org/wiki/File:F-14D_VF-2_Cockpit.JPG) · [维基共享资源 · F-14D(R) 座舱侧面](https://commons.wikimedia.org/wiki/File:Grumman_F-14D-R_Super_Tomcat_159619_cockpit_Rside_FLAirMuse_30Sep06_%2815139621079%29.jpg) · [维基共享资源 · F-14A 前轮舱近照](https://commons.wikimedia.org/wiki/File:F-14A_Tomcat_forward_landing_gear_bay.JPG) · [维基共享资源 · F-14A 主支柱及短舱接缝](https://commons.wikimedia.org/wiki/File:F-14A_Tomcat_rear_landing_gear_2.JPG) · [维基共享资源 · F110 喷口外瓣和金属色](https://commons.wikimedia.org/wiki/File:F110_Ugello.jpg)

## 运-20A 鲲鹏 · Xi'an Y-20A Kunpeng

47 × 50 × 15 米 · 2,940,859 个三角面 · 38.90 MiB · 22 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/xian-y-20) · [参数与参考](../../scripts/aviation/xian-y-20.json) · [建模脚本](../../scripts/aviation/xian-y-20.py)

按中国空军 11151 号机的彩色标志重建，采用上单翼、T 形尾翼和四台细长短舱。开启尾门时，中门向上收、两侧舱门向外翻，装卸平台降至货舱地板高度，露出滚道和系留环。

11151 号机的机鼻、机翼和整流罩保留不同深浅的灰色哑光漆，机徽留有柔和高光。尾门打开后可以对照防滑地板、底漆框架和金属滚道，短舱尾部增加受热色差。

机长取 47 米，停机高度取 15 米。早期首飞报道写翼展 45 米，后来的纪录片和南非航展报道写 50 米。用实机照片比对不同角度的翼尖和尾翼位置后，采用 50 米，尺寸仍属估算。

依据公开照片重建外观。以 D-30KP 系列窄短舱为参考，导叶和转子数量、货舱内衬、灯具、滚道和机轮附件均按外观估形。仅展示单层空舱。起落架固定在承重姿态，翼尖较进近照片低。襟翼前缘导流罩、收纳槽及铰链为推测造型，舵面、滑轨和尾门的联动仅用于展示，未还原驾驶舱内部。

[国家国防科技工业局 · 首飞报道中的机长、机高和早期翼展](https://www.sastind.gov.cn/n10086200/n10086331/c10335414/content.html) · [湖南省应急管理厅 · 《百炼成钢》第 26 集所述翼展](https://yjt.hunan.gov.cn/yjt/tszt/aqscdtjb/202102/t20210220_22459362.html) · [defenceWeb · 2024 年南非航展所述机长与翼展](https://defenceweb.co.za/aerospace/aerospace-aerospace/y-20-strategic-airlifter-makes-aad-2024-debut/) · [珠海航展 · 公开资料推算的货舱尺度](https://www.airshow.com.cn/Item/11683.aspx) · [山东航空学院 · 早期机型的动力配置](https://fly.sdua.edu.cn/_t1572/2021/1119/c19133a225051/page.htm) · [UEC Perm Motors · D-30KP 参考尺寸](https://www.perm-motors.ru/en/production/archive/gas_turbine/d30kp/) · [11151 · 北京进近正面](https://commons.wikimedia.org/wiki/File:11151%40PEK_%2820210207094250%29.jpg) · [11151 · 右前方发动机与襟翼](https://commons.wikimedia.org/wiki/File:11151%40PEK_%2820210207094253%29.jpg) · [11151 · 右舷涂装与尾翼](https://commons.wikimedia.org/wiki/File:11151%40PEK_%2820210207094256%29.jpg) · [11059 · 主轮舱与襟翼滑轨](https://commons.wikimedia.org/wiki/File:11059%40PEK_%2820220208110504%29.jpg) · [11157 · 机尾和双缝襟翼](https://commons.wikimedia.org/wiki/File:11157%40PEK_%2820211122165313%29.jpg) · [20047 · 埃及航展正面](https://commons.wikimedia.org/wiki/File:20047_Xi%27an_Y-20_Kunpeng_PLAAF_El_Alamein_5.9.24_%2854029572679%29.jpg) · [20047 · 右舷与主轮舱整流罩](https://commons.wikimedia.org/wiki/File:20047_Xi%27an_Y-20_Kunpeng_PLAAF_El_Alamein_5.9.24_%2854029694230%29.jpg) · [20047 · 左舷与起落架](https://commons.wikimedia.org/wiki/File:China_Air_Force_-_Xian_Y-20_-_20047_%2853788586905%29.png) · [20047 · 发动机进口和上单翼](https://commons.wikimedia.org/wiki/File:China_Air_Force_-_Xian_Y-20_-_20047_%2853788587445%29.png) · [长春航展 · 机鼻与前轮特写](https://commons.wikimedia.org/wiki/File:Y-20A_at_Changchun_Airshow_20250921.jpg) · [维拉莫尔空军基地 · 装卸平台侧视](https://commons.wikimedia.org/wiki/File:RODRIGUEZ_02282021-1.jpg) · [维拉莫尔空军基地 · 货舱门外廓](https://commons.wikimedia.org/wiki/File:RODRIGUEZ_02282021-5.jpg) · [维拉莫尔空军基地 · 货舱及滚道结构](https://commons.wikimedia.org/wiki/File:RODRIGUEZ_02282021-6.jpg) · [珠海传媒集团 · 2024 年航展尾门内侧、货舱地板和舱顶](https://www.hunantoday.cn/news/xhn/202411/21302502.html)

## 苏-57 · Sukhoi Su-57

19.7 × 14 × 4.5 米 · 1,849,840 个三角面 · 38.46 MiB · 20 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/sukhoi-su-57) · [参数与参考](../../scripts/aviation/sukhoi-su-57.json) · [建模脚本](../../scripts/aviation/sukhoi-su-57.py)

座舱两侧印有白边的 054 机号，左右机翼的蓝灰色像素迷彩各有不同。两台发动机之间伸出楔形尾锥。绕到机尾，可以看到喷口上层叠的调节片和金属蒙皮上的蓝褐色热斑。

蓝灰数码迷彩沿用原有的逐点颜色，机鼻、风挡压条和机翼各有不同光泽。发动机舱的钛板保留原始热斑，压圈、喷管内壁和舵机金属各自呈现不同的反光。

参考公开资料，机长约 19.7 米，翼展约 14 米。机长从机鼻量至尾锥尖端。资料中的通用机高为 4.8 米，根据 054 号机在太原的地面照片估算，轮胎接地面至垂尾顶部约 4.5 米，模型采用这一停放姿态。 取 7 张同机照片，按拟合机位核对 96 个可见轮廓点，在 1,200 像素宽的画面上，到模型轮廓的平均距离约为 1.63 像素。这项比对只衡量该组照片中的投影。两台喷口分别保留独立枢轴，演示中同步向下偏转 6°。

按 2024 年赴华参展的 T-50-4 原型机 054 号重建外观，机翼和机腹细节参考同机早期照片及其他原型机。未找到厂商公布的 054 号停机尺寸。约 4.5 米的高度来自照片拟合，资料所列 4.8 米的测量状态不详。座舱无人，起落架固定放下，省略外部挂架和地勤附件。座舱、轮舱、进气道、喷口、局部色块及磨损按照片估形，转轴与行程仅供展示。

[《论据与事实》· T-50 外廓尺寸估计](https://aif.ru/dontknows/file/chto_predstavlyaet_rossiyskiy_istrebitel_pak_fa_t-50) · [The Aviationist · 2024 年来华的 T-50-4 原型机](https://theaviationist.com/2024/11/04/prototypes-of-su-57-zhuhai-airshow/) · [维基共享资源 · 太原 · 054 号地面姿态、机号和起落架](https://commons.wikimedia.org/wiki/File:Su-57_054%40TYN_%2820241104112740%29.jpg) · [维基共享资源 · 太原 · 进气口、主轮舱门与前轮](https://commons.wikimedia.org/wiki/File:Su-57_054%40TYN_%2820241121145841%29.jpg) · [维基共享资源 · 太原 · 垂尾与后机身涂装](https://commons.wikimedia.org/wiki/File:Su-57_054%40TYN_%2820241121145845b%29.jpg) · [维基共享资源 · 太原 · 双喷口与尾锥轮廓](https://commons.wikimedia.org/wiki/File:Su-57_054%40TYN_%2820241121145848%29.jpg) · [维基共享资源 · 054 号 · 机背、翼面与像素迷彩](https://commons.wikimedia.org/wiki/File:Sukhoi_Design_Bureau%2C_054%2C_Sukhoi_Su-57_%2849580577193%29.jpg) · [维基共享资源 · 054 号 · 机腹、后缘与翼下整流罩](https://commons.wikimedia.org/wiki/File:Sukhoi_Design_Bureau%2C_054%2C_Sukhoi_Su-57_%2849581306132%29.jpg) · [维基共享资源 · 054 号 · 翼根、机背曲面与机翼轮廓](https://commons.wikimedia.org/wiki/File:Sukhoi_Design_Bureau%2C_054%2C_Sukhoi_Su-57_%2849581306507%29.jpg) · [维基共享资源 · 印度航展 · 舱盖开启姿态](https://commons.wikimedia.org/wiki/File:F-35_%26_Su-57_Aero_India_2025.jpg) · [维基共享资源 · T-50 · 风挡、舱框与座舱侧面](https://commons.wikimedia.org/wiki/File:Sukhoi_T-50_PAK_FA_canopy.jpg) · [维基共享资源 · T-50 · 进气口和轮舱](https://commons.wikimedia.org/wiki/File:Sukhoi_T-50%2C_Russia_-_Air_Force_AN2311351.jpg) · [维基共享资源 · T-50 · 喷口前金属蒙皮](https://commons.wikimedia.org/wiki/File:Sukhoi_T-50_in_2011_%284%29.jpg) · [维基共享资源 · T-50 · 正面轮廓与垂尾高度](https://commons.wikimedia.org/wiki/File:Sukhoi_T-50_in_2012_%281%29.jpg)

## AG600M 鲲龙 · AVIC AG600M Kunlong

38.9 × 38.8 × 11.7 米 · 2,109,729 个三角面 · 26.94 MiB · 21 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/avic-ag600) · [参数与参考](../../scripts/aviation/avic-ag600.json) · [建模脚本](../../scripts/aviation/avic-ag600.py)

按中航通航 B-130P 的涂装重建改进型灭火机。船形机腹中段有一道断阶，两侧机翼下各悬一只浮筒。演示中，主轮向后收进机身两侧的轮舱，襟翼放至 17°，随后四个水箱下方的八扇投水舱门同时打开。

白色机身、消防红亮漆和船底防护漆分别调光，保留水线和浮筒配色。桨叶、前缘保护层和排气管的纹理随部件运动，投水舱门打开时能看到与外漆不同的内衬。

按生产许可报道取机长 38.9 米、翼展 38.8 米、高 11.7 米。长度从雷达罩前端量到尾翼后缘，高度从接地面量到垂尾顶端。采用 AG600M 新构型的上单翼、T 形尾翼和悬臂式主起落架。

根据公开照片重建外观，机鼻、观察窗下方和垂尾的字样参照 B-130P。翼面编号位置、桨叶截面、短舱内部、轮舱及水箱结构按照片估形。桨叶等处小字只表现色彩和行距。起落架、襟翼和投水舱门的行程与时序仅为展示。未模拟水流、驾驶舱内饰和飞行载荷引起的形变。

[南方日报 · 生产许可证与三向外廓尺寸](https://pc.nfnews.com/85/11387176.html) · [极目新闻 · AG600M 新构型灭火机](https://www.ctdsb.net/c1716_202504/2426547.html) · [广州日报 · 量产与悬臂式主起落架](https://newspaper.gzdaily.cn/pc/html/2025-06/12/content_873_888790.htm) · [中国民航局 · SC-25-058 投水状态与襟翼角度](https://www.caac.gov.cn/XXGK/XXGK/BZGF/ZYTJHHM/202504/P020250415381988908895.pdf) · [南方日报 · 四个水箱与八扇投水舱门](https://static.nfnews.com/content/202612/08/c13061129.html) · [南方日报 · 两个机腹汲水斗](https://static.nfnews.com/content/202512/26/c12028875.html?enterColumnId=43983) · [航空工业 · B-130P 韶关驻防、主轮舱与短舱特写](https://thirdpage.thepaper.cn/h5/jrtt/33176700) · [JetPhotos · B-130P 右舷、机鼻、垂尾与机号](https://www.jetphotos.com/photo/12101533) · [JetPhotos · B-130P 左舷滑行与垂尾标志](https://www.jetphotos.com/photo/12122475) · [Flightradar24 · B-130P 型别与机身编号 1101](https://www.flightradar24.com/data/aircraft/B-130P) · [掌上梅州 · B-0CUS 正面、螺旋桨、主轮和浮筒特写](https://y.meizhou.cn/meizhou/p/231277.html) · [航空工业 · 广东驻防时的起飞、投水与尾部视角](https://m.thepaper.cn/newsDetail_forward_33085392) · [力报 · 量产机侧视](https://www.exmoo.com/article/249189.html)

## P-51D 野马 · North American P-51D Mustang

9.6942 × 11.2776 × 4.0767 米 · 1,628,324 个三角面 · 29.21 MiB · 22 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/north-american-p-51d) · [参数与参考](../../scripts/aviation/north-american-p-51d.json) · [建模脚本](../../scripts/aviation/north-american-p-51d.py)

这架银色野马采用 N451MG 在 2014 年展示的 Old Crow 涂装。红黄格纹绕过机鼻，黑白识别带从机翼下方延伸到襟翼。沿滑轨拉开座舱盖，可看到仪表、皮革头枕和空座椅上垂落的安全带。

Old Crow 的机身保留原有抛光板色差，机翼采用更柔和的银漆反射，机鼻棋盘格保留清漆高光。排气管、座椅皮革和帆布肩带分别处理。

美国空军国家博物馆列出的翼展为 37 英尺，全长为 32 英尺 3 英寸，折合 11.2776 米和 9.8298 米。模型按机身轴线定长，参照三视图和实机照片估算停机仰角约 12.8°，地面投影长约 9.694 米。高度采用 AirWingMedia 列出的尾轮着地且一片桨叶朝上时的 13 英尺 4½ 英寸，即 4.0767 米。转动螺旋桨会改变外廓高度。

根据公开三视图及多角度照片重建展示机外观。桨叶曲面、座舱内装、后舱置物台、轮舱、细小铭文及磨损为估绘。左舱侧的历史标记以几何图案简化。起落架保持放下，内舱门可从停机时的下垂位置收起。舱门连杆、着陆灯联动和各可动部件的行程仅供外观演示。省略发动机内部、武器和外挂。

[美国空军国家博物馆 · 标称机长、翼展和修复照片](https://www.nationalmuseum.af.mil/Visit/Museum-Exhibits/Fact-Sheets/Display/Article/196263/north-american-p-51d-mustang/) · [AirWingMedia · 尾轮着地、桨叶直立时的高度](https://airwingmedia.com/downloads/p51-mustang/) · [维基共享资源 · 三视图、轮距与螺旋桨直径](https://commons.wikimedia.org/wiki/File:North_American_P-51D_Mustang_3-view_line_drawing.png) · [维基共享资源 · 机翼平面与停放侧视](https://commons.wikimedia.org/wiki/File:North_American_P-51D_Mustang_line_drawing.png) · [维基共享资源 · N451MG 左侧机身、字样和红色方向舵](https://commons.wikimedia.org/wiki/File:North_American_P-51D-30-NA_Mustang_Old_Crow_N451MG_Taxi_Out_04_SNF_04April2014_%2814606426703%29.jpg) · [维基共享资源 · N451MG 斜后方与翼面标记](https://commons.wikimedia.org/wiki/File:North_American_P-51D-30-NA_Mustang_Old_Crow_N451MG_Taxi_Out_05_SNF_04April2014_%2814583005001%29.jpg) · [维基共享资源 · N451MG 左前方、机鼻格纹和起落架](https://commons.wikimedia.org/wiki/File:North_American_P-51D-30-NA_Mustang_Old_Crow_N451MG_LSideFront_SNF_04April2014_%2814399742959%29.jpg) · [维基共享资源 · N451MG 右前方、排气管与翼下条带](https://commons.wikimedia.org/wiki/File:Bud_Anderson_with_North_American_P-51D-30-NA_Mustang_Old_Crow_N451MG_RSideFront_SNF_04April2014_%2814585604572%29.jpg) · [维基共享资源 · N451MG 翼根、襟翼和星徽](https://commons.wikimedia.org/wiki/File:North_American_P-51D-30-NA_Mustang_Old_Crow_N451MG_BehindLWing_SNF_04April2014_%2814399743189%29.jpg) · [维基共享资源 · N451MG 滑行姿态与滑动式座舱盖](https://commons.wikimedia.org/wiki/File:North_American_P-51D-30-NA_Mustang_Old_Crow_N451MG_Taxi_Out_01_SNF_04April2014_%2814399721278%29.jpg) · [维基共享资源 · P-51D 主轮及减震支柱](https://commons.wikimedia.org/wiki/File:North_American_P-51D_Mustang_N6328T_OTT_2013_09.jpg) · [维基共享资源 · 主轮轮毂和内舱门](https://commons.wikimedia.org/wiki/File:P-51_Mustang_undercarriage_at_RAF_Museum_London_Flickr_4607707896.jpg) · [维基共享资源 · 前舱仪表和风挡](https://commons.wikimedia.org/wiki/File:North_American_P-51D_Mustang_cockpit.jpg) · [维基共享资源 · P-51D 座舱侧面](https://commons.wikimedia.org/wiki/File:North_American_P-51D-30-NT_Mustang_Cripes_A_Mighty_3rd_Cockpit_RSide_FOF_19Feb2010_%2814610694173%29.jpg) · [维基共享资源 · 另一架 Old Crow 的机腹与机翼轮廓](https://commons.wikimedia.org/wiki/File:P51_Mustang_Old_Crow_2_%283639120084%29.jpg)

## 歼-35A 云龙 · Shenyang J-35A Yunlong

17.3 × 12 × 4.55 米 · 1,676,735 个三角面 · 34.71 MiB · 20 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/shenyang-j-35a) · [参数与参考](../../scripts/aviation/shenyang-j-35a.json) · [建模脚本](../../scripts/aviation/shenyang-j-35a.py)

重建 2026 年珠海航展上的 64062 号机。沿机鼻折线向后能看到两侧隆起的进气口内壁和浅灰色中文警示标记。开启部件演示，外翼后缘先一起下垂，再向相反方向偏转。最后舱盖升起，平尾向下倾斜。

保留机身浅灰涂层与垂尾编号的逐点色差，降低雷达罩和进气口边缘的反射。座舱盖与平显分开镀膜，尾喷瓣片保留原有的暖色渐变。

机鼻至平尾后缘暂取媒体报道的约 17.3 米作为展示基准。依 20 张照片估算，翼展约 12 米，轮胎接地面至垂尾顶约 4.55 米。更换照片组合或放宽形状约束后，估算翼展为 11.86 至 12.11 米，高度为 4.45 至 4.67 米。照片只能核对比例，无法确定绝对尺度。

按陆基型歼-35A 重建外观。长约 17.3 米、翼展约 12 米、高约 4.55 米均为展示估计。常见的 17.3 × 11.5 × 4.8 米也见于早期 FC-31 资料，尚未查到厂方确认的歼-35A 尺寸。若改按 11.5 米翼展拟合，高度约为 4.37 米。机背与机腹参考其他批次，座舱、轮舱、喷口和小标记按照片估形。座舱无人，起落架固定放下，动作仅供观察。

[湖南省工业和信息化厅 · 陆基型歼-35A 与云龙代号](https://gxt.hunan.gov.cn/gxt/xxgk_71033/gzdt/rdjj/202612/t20261209_34121778.html) · [Starphotos · 2026 年珠海 · 64062 号机滑行、机号与机身标记](https://starphotos.com.cn/photos/1920) · [Tango Six · 2026 年珠海 · 64062 号机开舱与同型机尾部](https://tangosix.rs/en/2026/30/12/tango-six-at-airshow-china-chinas-j-35-up-close-in-zhuhai/) · [珠海传媒集团 · 2026 年珠海 · 地面轮廓和舱盖](https://pub-zhtb.hizh.cn/a/202612/07/AP6b16b32be4b033a8685a6ec9.html) · [南方+ · 钟志辉摄 · 64062 号机滑行姿态复核](https://static.nfnews.com/content/202612/07/c13060222.html) · [Army Recognition · 歼-35A 外廓尺寸的媒体估计](https://www.armyrecognition.com/military-products/air/fighter/j-35a) · [MiGFlug · 早期 FC-31 的公布数据与误用风险](https://migflug.com/aircraft/shenyang-fc-31/) · [PlaneSizes · 区分验证机数据与歼-35A 的照片估计](https://planesizes.com/aircraft/shenyang-j-35/) · [新京报 · 2024 年珠海 · 不同角度的机背与喷口](https://m.bjnews.com.cn/detail/1731035498129186.html) · [京报网 · 2024 年珠海 · 首次公开亮相前的地面姿态](https://xinwen.bjd.com.cn/content/s6729cf91e4b0a29cf60e4251.html) · [中关村在线 · 2024 年航展 · 机腹与侧面比例复核](https://dcdv.zol.com.cn/919/9199843.html) · [China Defense Blog · 2024 年珠海 · 翼面与尾锥实拍](https://china-defense.blogspot.com/2024/11/hi-res-photos-of-j-35a-inflight-at.html)

## 白鲸 XL · Airbus BelugaXL

63.12 × 60.3 × 18.95 米 · 2,322,805 个三角面 · 34.37 MiB · 21 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/airbus-belugaxl) · [参数与参考](../../scripts/aviation/airbus-belugaxl.json) · [建模脚本](../../scripts/aviation/airbus-belugaxl.py)

按第四架白鲸 XL 的 F-GXLJ 涂装重建。驾驶舱位于主货舱下方，给成对装运的 A350 机翼让出空间。播放时，机腹登机梯先放下，扶手随梯段伸出，左右两组折臂再将主货舱门上翻 60°，露出四列滚轮导轨。

白鲸的眼睛和微笑图案按涂漆处理，低位驾驶舱风挡和侧窗保留不同的反射。打开主货舱门后，能看到哑光底漆、铝制内衬、滚轮导轨和防滑踏板的区别。

按欧洲航空安全局 A330-743L 型号合格证数据表取机长 63.12 米、翼展 60.30 米、机高 18.95 米。机身主截面宽 8.80 米、高 10.49 米。按空客机场规划资料设置 22.19 米的前后轮轴距和 10.68 米主轮轮距。接地高度随载荷变化。

按实机照片重建外观，采用起落架承重、襟翼收起的地面构型。开门机构参考同型机装卸照片，折臂支点、作动筒行程、梯门时序、货舱内衬和轮舱管线按图估算。风扇转速仅作展示，未制作驾驶舱内饰、装载物和地面装卸设备。

[欧洲航空安全局 · A330-743L 外廓、机身截面及发动机型号](https://www.easa.europa.eu/en/downloads/7518/en#page=55) · [空客 · A330-700L 三视图、离地高度和货舱剖面](https://www.aircraft.airbus.com/sites/default/files/2025-12/AC_A330-700L_20251201.pdf#page=27) · [空客 · 主货舱门开启角和机组入口位置](https://www.aircraft.airbus.com/sites/default/files/2025-12/AC_A330-700L_20251201.pdf#page=45) · [空客 · 轮距、轴距和轮胎规格](https://www.aircraft.airbus.com/sites/default/files/2025-12/AC_A330-700L_20251201.pdf#page=207) · [罗尔斯·罗伊斯 · Trent 700 风扇直径与叶片数量](https://www.rolls-royce.com/~/media/Files/R/Rolls-Royce/documents/civil-aerospace-downloads/Trent-700-infographic-1.pdf#page=1) · [空客 · 白鲸 XL 投入运营和机翼装载方式](https://www.airbus.com/sites/g/files/jlcbta136/files/e26a91179e94ae7db2e694451b2ad9b6_EN-BelugaXL-EIS.pdf#page=1) · [空客 · 货舱装载系统与导轨](https://www.fzt.haw-hamburg.de/pers/Scholz/dglr/hh/text_2020_01_23_BelugaXL.pdf#page=10) · [FlyTeam · F-GXLJ、XL4 与出厂编号 1985](https://flyteam.jp/airline/airbus-transport-international/aircrafts/current?filtercode=a330-700&filtertype=model) · [F-GXLJ · 进近与前轮姿态](https://commons.wikimedia.org/wiki/File:Airbus_A330-743L_-_Beluga_XL_%28c-n_1985%2C_F-GXLJ%29_2026-03-30_Andre_Gerwing_Collection_ID_028110.jpg) · [F-GXLJ · 左舷字样与舱门轮廓](https://commons.wikimedia.org/wiki/File:Airbus_A330-743L_-_Beluga_XL_%28c-n_1985%2C_F-GXLJ%29_2026-03-30_Andre_Gerwing_Collection_ID_028112.jpg) · [F-GXLJ · 正面及起落架](https://commons.wikimedia.org/wiki/File:Airbus_A330-743L_-_Beluga_XL_%28c-n_1985%2C_F-GXLJ%29_2026-03-30_Andre_Gerwing_Collection_ID_028114.jpg) · [F-GXLJ · 右舷字样与发动机](https://commons.wikimedia.org/wiki/File:Airbus_A330-743L_-_Beluga_XL_%28c-n_1985%2C_F-GXLJ%29_2026-03-30_Andre_Gerwing_Collection_ID_028115.jpg) · [F-GXLJ · 平尾端板和尾部导流片](https://commons.wikimedia.org/wiki/File:Airbus_A330-743L_-_Beluga_XL_%28c-n_1985%2C_F-GXLJ%29_2026-03-30_Andre_Gerwing_Collection_ID_028116.jpg) · [F-GXLJ · 腹部涂装与左翼下方注册号](https://commons.wikimedia.org/wiki/File:Airbus_Transport_International%2C_F-GXLJ%2C_Airbus_A330-743L_Beluga_XL.jpg) · [图卢兹空客家庭日 · 前轮和登机梯侧面](https://commons.wikimedia.org/wiki/File:Beluga_XL_%28F-GXLJ_%29_-_Airbus_Family_Day_2024_Toulouse_09.jpg) · [图卢兹空客家庭日 · 机头与风挡](https://commons.wikimedia.org/wiki/File:Beluga_XL_%28F-GXLJ%29_-_Airbus_Family_Day_2024_Toulouse_07.jpg) · [图卢兹空客家庭日 · 梯门警示牌、扶手和踏板](https://commons.wikimedia.org/wiki/File:Beluga_XL_%28F-GXLJ%29_-_Airbus_Family_Day_2024_Toulouse_08.jpg) · [F-GXLJ · 垂尾与后机身](https://commons.wikimedia.org/wiki/File:Hamburg-Finkenwerder_Airport_Airbus_Transport_International_Airbus_A330-743L_Beluga_XL_F-GXLJ_%28DSC01435%29.jpg) · [F-GXLI · 同型机迎面视角](https://commons.wikimedia.org/wiki/File:Hamburg-Finkenwerder_Airport_Airbus_Transport_International_Airbus_A330-743L_Beluga_XL_F-GXLI_%28DSC03392%29.jpg) · [Transport & Logistics Middle East · 同型机上翻舱门及折臂](https://www.transportandlogisticsme.com/smart-air-freight/belugaxl-successfully-delivers-its-extra-large-cargo) · [慕尼黑机场 · 同型机装卸和举升装置](https://www.munich-airport.com/press-highlight-for-airport-fans-30021759)

## MV-22B 鱼鹰 · Bell Boeing MV-22B Osprey

17.47 × 25.8 × 6.7 米 · 2,125,800 个三角面 · 32.48 MiB · 20 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/bell-boeing-v-22) · [参数与参考](../../scripts/aviation/bell-boeing-v-22.json) · [建模脚本](../../scripts/aviation/bell-boeing-v-22.py)

这架鱼鹰参照 HMX-1 的 168339 号机重建。白色双线沿橄榄绿机身延伸到双垂尾前方，右舷舱门带一扇方窗。从固定侧视机位可以看到整机抬升、机轮收起和翼尖短舱前转，两组三叶旋翼始终反向转动。

按 HMX-1 168339 号机的橄榄绿高光漆面分别调整机体、翼尖短舱和整流罩。旋翼上下面保留石墨色差，叶根、前缘保护带和尾舱防滑地板各有不同表面纹理。

依波音公布的尺寸校准。机身长 17.47 米，模型从机头短探杆端量到尾翼后缘。单副旋翼直径 11.6 米，两副旋翼的旋转范围总宽 25.8 米。停放时左右各有一片桨叶朝外，短舱直立，机高 6.7 米，尾高约 5.5 米。静态模型外廓为长 17.47、宽 25.8、高 6.7 米。 固定侧视机位对准地面坐标，其余机位跟随机身或短舱上的观察点。按模型的旋翼扫掠范围计算，短舱水平时桨叶最低点离演示地面约 0.912 米。

依据公开照片重建外观。曲面、仪表和客舱布置、轮舱内部、坡道支撑及部分小字为估绘。整机抬高 2.73 米后短舱前转，为旋翼留出空间。起落架离地后的伸长量、收放轨迹、舱门时序和旋翼转速仅供展示，未模拟飞行。

[波音 · V-22 机身长度、双旋翼展开宽度、桨盘直径和尾高](https://www.boeing.com/defense/military-rotorcraft/v-22-osprey) · [168339 · 右侧涂装、标识与短舱](https://commons.wikimedia.org/wiki/File:Bell-Boeing_MV-22B_168339_HMX-1_FDK_MD1.jpg) · [168339 · 正面机头和轮距](https://commons.wikimedia.org/wiki/File:Bell-Boeing_MV-22B_168339_HMX-1_FDK_MD2.jpg) · [168339 · 左舷侧窗及机翼](https://commons.wikimedia.org/wiki/File:Bell-Boeing_MV-22B_168339_HMX-1_FDK_MD3.jpg) · [168339 · 尾翼与半开坡道](https://commons.wikimedia.org/wiki/File:Bell-Boeing_MV-22B_168339_HMX-1_FDK_MD4.jpg) · [168339 · 左侧空中外形](https://commons.wikimedia.org/wiki/File:Bell-Boeing_MV-22B_168339_HMX-1_FDK_MD5.jpg) · [HMX-1 · 机头近景和舷窗](https://commons.wikimedia.org/wiki/File:HMX-1_MV-22B.JPG) · [HMX-1 · 下视机腹和起落架舱](https://commons.wikimedia.org/wiki/File:MV-22B_of_HMX-1_MIA_04222015_JTPI_4x6_3817_%2817053602750%29.jpg) · [HMX-1 · 尾下与坡道开口](https://commons.wikimedia.org/wiki/File:MV-22B_of_HMX-1_MIA_04222015_JTPI_4x6_3833_%2817054934799%29.jpg) · [MV-22 · 驾驶舱仪表照片](https://commons.wikimedia.org/wiki/File:MV-22_Osprey_cockpit.jpg) · [VMX-22 · 短舱与桨毂侧面](https://commons.wikimedia.org/wiki/File:V-22_main_engine_closeup.jpg) · [帕图森特河海军航空博物馆 · 短舱正面](https://commons.wikimedia.org/wiki/File:Bell-Boeing_MV-22B_Osprey_164940_Patuxent_River_Naval_Air_Museum_MD2.jpg) · [VMMT-204 · 短舱前转与上翼面](https://commons.wikimedia.org/wiki/File:MV-22_from_VMMT-204.jpg) · [MV-22 · 外形线图辅助核对](https://commons.wikimedia.org/wiki/File:Bell_Boeing_MV-22_Osprey_line_drawing.svg)

## F-35B 闪电 II · Lockheed Martin F-35B Lightning II

15.6 × 10.7 × 4.36 米 · 1,998,067 个三角面 · 41.60 MiB · 20 个机位

[查看模型](https://3d-studio-hazel.vercel.app/#models/lockheed-f-35b) · [参数与参考](../../scripts/aviation/lockheed-f-35b.json) · [建模脚本](../../scripts/aviation/lockheed-f-35b.py)

按 2016 年费尔福德航展上的英国 ZM137 号机重建。开启部件演示，先看向前掀起的舱盖和单座驾驶舱。随后，机背的大盖板抬起，露出升力风扇。机腹下的两扇舱门向外翻开，尾部护罩分开，喷口向下转动。

保留原机灰色涂层、舱盖和下颌光学窗口的逐点着色，分别调整升力风扇叶片、舱门内漆和喷管隔热板。贴图随舱门、叶片及喷管一起运动。

采用英国皇家空军公布的 F-35B 外廓尺寸。机鼻至平尾后缘长 15.6 米，翼展 10.7 米，轮胎接地面至垂尾顶高 4.36 米。模型开舱时，座舱盖顶约高 4.52 米，升力风扇盖板完全展开时约高 4.73 米。

外观按公开照片重建。机号和早期灰色标记以 ZM137 为准，机背、机腹和开盖姿态也参考了其他英美 F-35B。座舱、轮舱、扇叶、喷口内衬、支臂及小字按照片估形。起落架固定在地面承重姿态，机上无人。动作方便从各角度观察，不模拟真实机械传动或飞行。

[英国皇家空军 · F-35B 机长、翼展与高度](https://www.raf.mod.uk/aircraft/current-aircraft/lightning-f35b/) · [洛克希德·马丁 · F-35B 产品卡第 2 页的机长与翼展](https://www.f35.com/content/dam/lockheed-martin/aero/f35/documents/FG19-00608_002%20Product%20Card%20F-35B%20media.pdf#page=2) · [英国皇家海军 · 2016 年抵达费尔福德](https://www.royalnavy.mod.uk/news/2016/june/30/160630-lightning-lands-in-the-uk) · [维基共享资源 · 英国 ZM137 号机照片集](https://commons.wikimedia.org/wiki/Category:ZM137_%28aircraft%29) · [费尔福德 · ZM137 左前方、色块和起落架](https://commons.wikimedia.org/wiki/File:Lockheed-Martin_Lightning_II_%E2%80%98ZM137%E2%80%99_%2835558725496%29.jpg) · [费尔福德 · ZM137 右侧机号和开舱姿态](https://commons.wikimedia.org/wiki/File:RIAT_2016_%2828636454355%29.jpg) · [费尔福德 · ZM137 正下方轮廓和机徽](https://commons.wikimedia.org/wiki/File:Lockheed-Martin_Lightning_II_%E2%80%98ZM137%E2%80%99_%2834809285393%29.jpg) · [英国 · 同型机俯视、机翼和平尾](https://commons.wikimedia.org/wiki/File:An_F-35B_Lightning_in_the_Scottish_Borders_-_geograph.org.uk_-_6526305.jpg) · [费尔福德 · ZM137 升力风扇盖板与尾喷口](https://commons.wikimedia.org/wiki/File:Lockheed-Martin_Lightning_II_%E2%80%98ZM137%E2%80%99_%2834809282473%29.jpg) · [费尔福德 · ZM137 侧面与机腹盖板](https://commons.wikimedia.org/wiki/File:Lockheed-Martin_Lightning_II_%E2%80%98ZM137%E2%80%99_%2835231490010%29.jpg) · [2016 年同型机 · 右下方格栅与机腹轮廓](https://commons.wikimedia.org/wiki/File:F-35B_Lightning_II_%28Royal_Air_Force%29_Fairford_2016_45160012.jpg) · [2016 年同型机 · 正后方的尾喷口与护罩](https://commons.wikimedia.org/wiki/File:F35B_%28b_for_Butt-ugly%29_-_RIAT_2016_%2832669425264%29.jpg) · [同型机 · 主轮舱口与正面轮廓](https://commons.wikimedia.org/wiki/File:F-35B_%2853880929599%29.jpg) · [同型机 · 前掀舱盖和机头近景](https://commons.wikimedia.org/wiki/File:British_Armed_Forces_attached_to_Marine_Fighter_Attack_Training_Squadron_501_recieve_a_new_F-35B_Lightning_II_160715-M-RZ485-041.jpg) · [同型机 · 机尾转动姿态复核](https://commons.wikimedia.org/wiki/File:RAF_F-35B_Lightning_II_hovers_at_RIAT_2025.jpg) · [英国 · 同型机后上方的轮廓复核](https://commons.wikimedia.org/wiki/File:F-35B_Lightning_13_%2853787360985%29.jpg)

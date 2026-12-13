# Model 3 焕新版：重新建模记录

[文档总览](../README.md) · [资产规范](../ASSETS.md)

更新于 2026-12-13。本轮以 Blender MCP 创建控制截面，配合脚本生成四边面曲面、装配与导出，已接入模型库。

## 为什么重新开始

旧版用过于简化的车体和座舱形状代替真实曲面，车头、肩线、玻璃轮廓、轮拱和离地间隙不能相互对应。增加灯具、轮毂或反光不能修正这些比例问题。

## 固定目标

第一款只做 **2024+ Model 3 焕新版（Highland），中国后轮驱动版，珍珠白，18 英寸光子轮毂**。以白色实车资料观察曲面。Performance 的保险杠、车高、轮组及运动套件不混入本款；2017–2023 年前脸也不作为参考。

本轮采用 Blender MCP 和辅助脚本，替代初期的纯界面手工方案。以可编辑的控制截面、GLB 解码和实际网页效果为验收依据。

## 尺寸基准

车高和外廓按 [Tesla 中国后轮驱动版](https://www.tesla.cn/model3) 核对。轴距、轮距、悬长参考 [Tesla Model 3 车主手册：Dimensions](https://www.tesla.com/ownersmanual/model3/en_us/GUID-56562137-FC31-4110-A13C-9A9FC6657BF0.html) 中 Rear-Wheel Drive / Long Range 一栏。官方说明尺寸为近似值，可能随配置变化。

| 项目 | 基准 |
| --- | ---: |
| 总长 | 4,720 mm |
| 车宽，不含后视镜 | 1,850 mm |
| 车宽，含后视镜 | 2,089 mm |
| 总高 | 1,442 mm |
| 轴距 | 2,875 mm |
| 前悬 / 后悬 | 868 / 977 mm |
| 离地间隙 | 138 mm |
| 前 / 后轮距，轮心测量 | 1,584 / 1,584 mm |

18 英寸轮组采用 [官方轮胎表](https://www.tesla.com/ownersmanual/model3/en_us/GUID-FDDB10EF-FFA9-46EB-B8CC-03614AE92B6B.html) 的 18 × 8.5J、235/45R18。由标称胎号计算的未承载外径为 668.7 mm，可用于初始轮廓圆；这不是实测滚动半径，接地形变需另外处理。

Blender 源工程采用米制、Z 向上，车头朝 −Y。以总长中心为 Y=0，地面为 Z=0，前后轴在 −1.492 m 和 +1.383 m。导出 GLB 后 +Z 为车头，+Y 向上。

## 重新收集的参考

下表保留 2026-09-08 的早期参考。原图仅用于本地建模观察，不作为网站模型预览发布。

| 本地参考文件 | 来源与用途 | 使用限制 |
| --- | --- | --- |
| `output/model-3-rebuild/references/tesla-official-dimensions.png` | [Tesla 官方尺寸图](https://www.tesla.com/ownersmanual/images/GUID-74750489-43B6-4603-8E76-B4F3F1B9D5F4-online-en-US.png)；正面、侧面和尺寸标线 | 760 × 235 的说明图，不是工程蓝图；尺寸表优先于像素测量 |
| `output/model-3-rebuild/references/highland-side-photo.webp` | [Motoelectro 的 Highland 图片资料](https://motoelectro.pl/artykul/nowa-tesla-model-3-highland-juz-jest-jakie-ceny-zmiany-zdjecia-nowego-modelu)；侧身、玻璃、门缝、轮拱与 Photon 轮盖 | 接近侧视的产品图片仍有透视，不能同时强拉长度和轴距使图片变形 |
| `output/model-3-rebuild/references/highland-front-photo.jpg` | [Automobile Propre 的 Highland 介绍](https://www.automobile-propre.com/articles/tesla-model-3-highland-2023-informations-fiche-technique-equipement-autonomie/)；前脸、机盖边界、头灯与进气口 | 实车照片有透视和镜头影响，不直接当作正交尺寸图 |
| `output/model-3-rebuild/references/highland-rear-photo.jpg` | [DubiCars 的 2024 Model 3 实车照片](https://www.dubicars.com/2024-tesla-model-3-969965.html)；尾灯、行李厢边界与后保险杠 | 仅核对外观，车辆刊登资料不替代官方尺寸依据 |

继续补充曲面和装配参考时使用 [Tesla 2024+ 服务手册](https://service.tesla.com/docs/Model3/ServiceManual/2024/en-us/index.html) 与实车多角度照片。产品图片、他人三维渲染、官方技术说明必须标明各自性质；不把另一份未知精度的三维模型当作实车测量资料。

## 制作与检查

通过 Blender MCP 保存 32 道横截面及轮胎、轮拱和前后包围引导线。按截面放样，车窗和门缝跟随同一曲面。车宽包括轮拱包边，轮距与镜壳单独定位。详见[制作流程](../ASSETS.md#tesla-外观重建)。

在同机位检查灰模与反射，核对正侧和首尾轮廓。调整了保险杠转角、风挡弧度、灯组回折和尾标方向。在 Chrome 检查 GLB 加载、下载入口与近景。可编辑工程为本地 `output/tesla/tesla-model-3.blend`。

### 珍珠白后驱版精修

2026-12-13 对照 [Tesla 中国配置器](https://www.tesla.cn/model3/design#overview) 的珍珠白、18 英寸光子轮毂、深色高级内饰组合，复核前侧、正侧、后侧、轮圈和座舱视图。本次车高按中国规格修正，较美版手册高 2 mm。配置器展示图用于观察外观，无法提供车身曲面公差。

- `highland_body.py` 用非等距三次样条连接截面，分别控制风挡、侧窗、后风挡与车顶。天窗及后侧三角窗以深色不透明材质表现。
- `highland_cabin.py` 制作从车外可见的座椅、方向盘、屏幕、仪表台和内饰板。未还原完整车内结构、交互或机械机构。
- `highland_trim.py` 按表面高度定位头灯和尾灯，制作轮盖开口、胎肩纹路、前翼子板摄像头和尾部铭牌。灯腔、光学效果、制动组件、标识、钣金间隙及底部均为外观近似。
- 通过 `npm run models:tesla -- --master tesla-model-3` 另存 `output/tesla/tesla-model-3-master.blend`。网页版本和母版的主要曲面采样倍率分别为 3 和 4，轮胎周向和座椅截面也随之加密。两个版本均使用同一组实车尺寸和照片推定的控制截面。加密改善近景边缘平滑度，无法提高参考资料的测量精度。

### 同机位检查与网页预算

从配置器取 4 张同款外观图和 2 张座舱图，从中国车型页取 14 张补充参考。外观检查以配置器的前侧、正侧、后侧、前轮为准。其他配置的尺寸图仅用于复核外廓。原图和对照页保存在本地 `output/calibration/`，不随站点发布。

- 以轮心、轮胎外径与车身极值拟合方位角、俯仰角、焦距和取景偏移。[预设机位](../../src/tesla/highland-views.ts)保留拟合结果。整车图以 1920 × 1080 画布的 (400, 306) 为左上角裁出 1120 × 480，前轮保留全图。未拉伸车身。
- 使用同一相机分别渲染上版 GLB、新版 GLB 和灰模，检查车顶过渡、前灯轮廓、门板反射、后包围和轮盖。后保险杠转角、灯腔内部、车窗透光和座舱为目视近似。机位拟合误差不能代表曲面的尺寸误差。
- 上版网页 GLB 解码后为 1,002,988 个三角面、56 个绘制批次，Draco 文件 1,701,264 字节。测试同时检查轮心投影、车身尺寸、车轮位置、玻璃和座椅。其他 Tesla 车型仍按原有面数预算检查。

### 车尾和侧面复查

根据接近正后的用户截图，在原有四个机位外增加正后、偏后和实车后视三个检查角度。网页预设增加「正后」。偏后机位按截图估算，实车后视采用上表的 DubiCars 参考照片，牌照和铭牌以中国版为准。本地 `output/calibration/rear/index.html` 可并排、滑动或叠图比较同光照下本轮前后的两份百万面 GLB。

通过 Blender MCP 更新了后半段车顶、侧窗和肩部的控制截面。重建后窗下沿及 C 柱，重新放样翼子板、后保险杠下缘和尾厢上沿。用尾部曲面定位灯组、尾门缝、字标、反光片和下包围。形状来自照片拟合，后侧窗尖角、灯腔和翼子板反射仍属近似。Draco 保留 16 位位置和 12 位法线量化，单独调整本款的编解码速度参数。

### 车尾和侧面重建

当前控制工程为 `output/tesla/tesla-model-3-guides.blend`，其中 `tesla-model-3-highland-v6` 由 Blender MCP 生成。32 道车身截面、尾部中心线、车门冲压截面与三条门缝控制线参与放样。分件位置和截面由外观参考估计。其余车轮及外廓引导线供观察。旧版控制工程需按[制作流程](../ASSETS.md#tesla-外观重建)重新生成后才可使用。

- 行李厢上盖与尾部立面采用同一排顶点坐标，折角保留不同法线。侧面与后保险杠沿相同高度采样并焊接。导出前检查两处边界，解码后按横向每 100 mm 分区检查尾沿的重合点。测试仅约束模型内部接缝。
- `highland_panels.py` 切开两侧门板的外表面，向内折出约 5 mm 的暗色边。门板没有独立开合机构。重做后侧窗边缘、灯组回折、后牌照和车门下缘反光带。后保险杠下缘、灯具光学结构、玻璃反射、轮圈和胎壁仍有近似。车头与座舱沿用既有结构。
- 新版 GLB 为 1,003,730 个三角面，56 个绘制批次，1,762,860 字节。Blender MCP 导回此 GLB 后保存本地 `output/tesla/tesla-model-3-inspection.blend`，含 7 个相机，默认后侧。各相机的 `frame_px` 记录取景尺寸。高密度四边面为主的编辑工程仍为 `output/tesla/tesla-model-3-master.blend`。
- 本地 `output/calibration/reform/index.html` 对照配置器后侧、正侧、前侧和轮圈图。正后和截图角度对照旧版，实车后视对照 DubiCars。包含灰模和反射条纹，保留原始比例。官网图片只作本地参照。


### 后翼子板修复

Blender MCP 控制工程新增 `Quarter crown`，用实际纵向位置控制后肩半宽和高度，避免横截面向前弯曲时提前收窄。车窗和轮拱开口仍按原引导线定位。后肩下方的曲面延伸到轮眉，并取消尾灯下方的局部内压。左右使用同一控制线。

按解码后的 GLB 测量，离地 840–935 mm、后轴前后 20 mm 范围内的最大半宽从约 909 mm 增至 921 mm，整车宽度保持 1,850 mm。该差值仅比较两版模型。测试检查后轴前后四个区域的收放和左右对称性。本地 `output/calibration/haunch/index.html` 可查看同机位局部对照和反射条纹，检查工程中的新版场景名为 `Model 3 • Rear shoulder v6`。

# Model 3 焕新版：重新建模记录

[文档总览](../README.md) · [资产规范](../ASSETS.md)

更新于 2026-12-13。本轮以 Blender MCP 创建控制截面，配合脚本生成四边面曲面、装配与导出，已接入模型库。

## 为什么重新开始

旧版用过于简化的车体和座舱形状代替真实曲面，车头、肩线、玻璃轮廓、轮拱和离地间隙不能相互对应。增加灯具、轮毂或反光不能修正这些比例问题。

旧的 12 款 Tesla GLB、预览、型号清单、生成脚本和网站接入已移除。原先的手工 Model 3 草稿也已弃用；重建不复用旧几何。其他品牌和原创赛车不属于这次重建范围。

## 固定目标

第一款只做 **2024+ Model 3 焕新版（Highland），普通后轮驱动 / 长续航外观，18 英寸轮组**。以白色实车资料观察曲面。Performance 的保险杠、车高、轮组及运动套件不混入本款；2017–2023 年前脸也不作为参考。

本轮采用 Blender MCP 和辅助脚本，替代初期的纯界面手工方案。以可编辑的控制截面、GLB 解码和实际网页效果为验收依据。

## 尺寸基准

依据 [Tesla Model 3 车主手册：Dimensions](https://www.tesla.com/ownersmanual/model3/en_us/GUID-56562137-FC31-4110-A13C-9A9FC6657BF0.html) 中 Rear-Wheel Drive / Long Range 一栏。官方说明尺寸为近似值，可能随配置变化。

| 项目 | 基准 |
| --- | ---: |
| 总长 | 4,720 mm |
| 车宽，不含后视镜 | 1,850 mm |
| 车宽，含后视镜 | 2,089 mm |
| 总高 | 1,440 mm |
| 轴距 | 2,875 mm |
| 前悬 / 后悬 | 868 / 977 mm |
| 离地间隙 | 138 mm |
| 前 / 后轮距，轮心测量 | 1,584 / 1,584 mm |

18 英寸轮组采用 [官方轮胎表](https://www.tesla.com/ownersmanual/model3/en_us/GUID-FDDB10EF-FFA9-46EB-B8CC-03614AE92B6B.html) 的 18 × 8.5J、235/45R18。由标称胎号计算的未承载外径为 668.7 mm，可用于初始轮廓圆；这不是实测滚动半径，接地形变需另外处理。

Blender 源工程采用米制、Z 向上，车头朝 −Y。以总长中心为 Y=0，地面为 Z=0，前后轴在 −1.492 m 和 +1.383 m。导出 GLB 后 +Z 为车头，+Y 向上。

## 重新收集的参考

资料核对日期：2026-09-08。原图仅用于本地建模观察，不作为网站模型预览发布。

| 本地参考文件 | 来源与用途 | 使用限制 |
| --- | --- | --- |
| `output/model-3-rebuild/references/tesla-official-dimensions.png` | [Tesla 官方尺寸图](https://www.tesla.com/ownersmanual/images/GUID-74750489-43B6-4603-8E76-B4F3F1B9D5F4-online-en-US.png)；正面、侧面和尺寸标线 | 760 × 235 的说明图，不是工程蓝图；尺寸表优先于像素测量 |
| `output/model-3-rebuild/references/highland-side-photo.webp` | [Motoelectro 的 Highland 图片资料](https://motoelectro.pl/artykul/nowa-tesla-model-3-highland-juz-jest-jakie-ceny-zmiany-zdjecia-nowego-modelu)；侧身、玻璃、门缝、轮拱与 Photon 轮盖 | 接近侧视的产品图片仍有透视，不能同时强拉长度和轴距使图片变形 |
| `output/model-3-rebuild/references/highland-front-photo.jpg` | [Automobile Propre 的 Highland 介绍](https://www.automobile-propre.com/articles/tesla-model-3-highland-2023-informations-fiche-technique-equipement-autonomie/)；前脸、机盖边界、头灯与进气口 | 实车照片有透视和镜头影响，不直接当作正交尺寸图 |
| `output/model-3-rebuild/references/highland-rear-photo.jpg` | [DubiCars 的 2024 Model 3 实车照片](https://www.dubicars.com/2024-tesla-model-3-969965.html)；尾灯、行李厢边界与后保险杠 | 仅核对外观，车辆刊登资料不替代官方尺寸依据 |

继续补充曲面和装配参考时使用 [Tesla 2024+ 服务手册](https://service.tesla.com/docs/Model3/ServiceManual/2024/en-us/index.html) 与实车多角度照片。产品图片、他人三维渲染、官方技术说明必须标明各自性质；不把另一份未知精度的三维模型当作实车测量资料。

## 制作与检查

通过 Blender MCP 保存 21 道横截面及轮胎、轮拱和前后包围引导线。按截面放样，车窗和门缝跟随同一曲面。车宽包括轮拱包边，轮距与镜壳单独定位。详见[制作流程](../ASSETS.md#tesla-外观重建)。

在同机位检查灰模与反射，核对正侧和首尾轮廓。调整了保险杠转角、风挡弧度、灯组回折和尾标方向。在 Chrome 检查 GLB 加载、下载入口与近景。可编辑工程为本地 `output/tesla/tesla-model-3.blend`。

本款作为静态外观展示。玻璃为深色不透明材质，灯具、侧摄像头、Photon 轮盖、接缝与底部结构依据照片近似复原。没有制作内饰或机械机构。

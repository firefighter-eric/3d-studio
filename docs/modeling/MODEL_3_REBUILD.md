# Model 3 焕新版：重新建模记录

[文档总览](../README.md) · [资产规范](../ASSETS.md)

更新：2026-09-08。状态：**旧版已从本地项目移除；新参考资料已整理；新车身尚未开始建模。** 当前变更尚未发布。

## 为什么重新开始

旧版用过于简化的车体和座舱形状代替真实曲面，车头、肩线、玻璃轮廓、轮拱和离地间隙不能相互对应。增加灯具、轮毂或反光不能修正这些比例问题。用户要求弃用此前全部 Tesla 相关成果，重新查资料，并使用电脑上的 Blender 手工建模。

旧的 12 款 Tesla GLB、预览、型号清单、生成脚本和网站接入已移除。原先的手工 Model 3 草稿也已弃用；重建不复用旧几何。其他品牌和原创赛车不属于这次重建范围。

## 固定目标

第一款只做 **2024+ Model 3 焕新版（Highland），普通后轮驱动 / 长续航外观，18 英寸轮组**。以白色实车资料观察曲面。Performance 的保险杠、车高、轮组及运动套件不混入本款；2017–2023 年前脸也不作为参考。

先保证车体比例和未着色的轮廓可信，再做面板与细节。几何在安装的 Blender 图形界面中编辑，不使用 Python、`bpy` 或程序化车身生成脚本。首轮只承诺可检查的外形研究，不把阶段稿标为精细成品或官方 CAD。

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

Blender 源工程采用米制、Z 向上，X 为车长、车头朝 −X，Y 为车宽。以总长中心为 X=0、地面为 Z=0：车头 −2.360 m，车尾 +2.360 m，前轴 −1.492 m，后轴 +1.383 m，轮心横向位置 ±0.792 m。未来 GLB 导出再按资产规范转换到 Y 向上。

## 重新收集的参考

资料核对日期：2026-09-08。原图仅用于本地建模观察，不作为网站模型预览发布。

| 本地参考文件 | 来源与用途 | 使用限制 |
| --- | --- | --- |
| `output/model-3-rebuild/references/tesla-official-dimensions.png` | [Tesla 官方尺寸图](https://www.tesla.com/ownersmanual/images/GUID-74750489-43B6-4603-8E76-B4F3F1B9D5F4-online-en-US.png)；正面、侧面和尺寸标线 | 760 × 235 的说明图，不是工程蓝图；尺寸表优先于像素测量 |
| `output/model-3-rebuild/references/highland-side-photo.webp` | [Motoelectro 的 Highland 图片资料](https://motoelectro.pl/artykul/nowa-tesla-model-3-highland-juz-jest-jakie-ceny-zmiany-zdjecia-nowego-modelu)；侧身、玻璃、门缝、轮拱与 Photon 轮盖 | 接近侧视的产品图片仍有透视，不能同时强拉长度和轴距使图片变形 |
| `output/model-3-rebuild/references/highland-front-photo.jpg` | [Automobile Propre 的 Highland 介绍](https://www.automobile-propre.com/articles/tesla-model-3-highland-2023-informations-fiche-technique-equipement-autonomie/)；前脸、机盖边界、头灯与进气口 | 实车照片有透视和镜头影响，不直接当作正交尺寸图 |
| `output/model-3-rebuild/references/highland-rear-photo.jpg` | [DubiCars 的 2024 Model 3 实车照片](https://www.dubicars.com/2024-tesla-model-3-969965.html)；尾灯、行李厢边界与后保险杠 | 仅核对外观，车辆刊登资料不替代官方尺寸依据 |

继续补充曲面和装配参考时使用 [Tesla 2024+ 服务手册](https://service.tesla.com/docs/Model3/ServiceManual/2024/en-us/index.html) 与实车多角度照片。产品图片、他人三维渲染、官方技术说明必须标明各自性质；不把另一份未知精度的三维模型当作实车测量资料。

## 制作与检查顺序

1. **参考设置**：创建新的 `.blend`，放置官方尺寸图和实车观察图。建立地面、中心面、前后轴以及长宽高基准。保存原图比例，记录图片的校准依据。
2. **轮廓研究**：在侧、顶、前视图分别建立轮轴、轮拱、车顶、肩线和前后悬的引导线。每个视图都检查；单张侧图吻合不等于立体外形正确。
3. **车身曲面**：从半侧连续四边面开始，使用镜像与细分。先建立机盖、翼子板、门板和尾部的曲率关系；避免独立圆角方块拼成车身。镜像中心和轮拱边缘保持可编辑。
4. **面板与玻璃**：车体成立后再分离机盖、门、行李厢、玻璃和保险杠；检查缝宽、曲面连续性与玻璃嵌入深度。
5. **识别细节**：制作焕新版狭长头灯、C 形尾灯、侧摄像头、隐藏门把手、后视镜和 Photon 轮组，补足可见内饰。
6. **交付检查**：先看灰模与反射条纹，再看材质。保存前、侧、后和两个四分之三视角；对照实车检查塌面、折痕、浮件和穿插。正式收录时再导出 GLB、制作实际模型预览并验证网页近看、下载和场景引用。

计划源文件位置为 `output/model-3-rebuild/model-3-highland.blend`，**目前尚未保存该文件**。开始制作后应把阶段、已完成检查和剩余问题更新在这里；`output/` 是本地工作目录，不能假定工程已被 Git 收录。

## 本次已验证与待办

- 已完成：旧 Tesla 家族及相关入口移除；四张新参考图保存并逐张查看；官方尺寸与 18 英寸胎号核对。
- 已通过：移除后的 `npm run build`；`npm test` 共 84 项通过。
- 代码已核对：失效的模型详情 ID 回退模型库；保存场景中的已移除资产会被过滤。
- 待验证：浏览器中的旧详情链接回退、模型库检索和其他品牌实际加载。
- 待开始：Blender 新参考工程和车身几何。旧场景已清空为新文档，但随后 Mac 锁屏，原生应用工具明确要求用户手动解锁。

上述检查只证明清理和资料准备状态，不证明新模型质量；本次变更尚未发布到 Production。

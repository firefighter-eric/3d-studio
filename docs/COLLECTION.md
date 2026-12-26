# 产品展示模型

[资产清单](ASSETS.md) · [参考规格](../src/collection/products.ts) · [交付文件尺寸与校验值](../src/collection/manifest.json)

每款产品单独建模、核对、发布。表内尺寸优先采用厂商的标注口径，展示姿态和估算值另行说明。文件使用米制，Y 向上，正面朝 +Z，包围盒包含后视镜等外伸部件。记录的三角面数来自解码后的网页 GLB。每款产品的详情页说明近似范围。外观重建仅供展示，不用于加工、装配或精密量测。

[五米圣诞树](modeling/CHRISTMAS_TREE.md) 是原创展品，采用米制建模和网格实例。它与产品共享交付清单，另有用于近景的高精度工程。

## 制作与复核

1. 在产品页和多角度参考里确定版本、实际尺寸和配色。用毫米编写 [Blender 几何脚本](../scripts/collection/models/)，各物件保留可编辑的部件、材质和标记。使用 [公共曲面工具](../scripts/collection/forms.py) 和 [Blender 工具库](../scripts/dji/workshop.py)。
2. 运行 `node scripts/collection/prepare.mjs <id>`，用 Blender MCP 执行 `output/collection/<id>/<id>.py`。它在独立场景中创建模型并导出米制 GLB。运行 `node scripts/collection/prepare.mjs <id> archive` 在干净的后台进程中用同一脚本保存可编辑的 .blend。
3. 运行 `npm run models:collection -- <id>`。检查原始场景、按材质合批、生成切线和 Draco 文件，重新解码测量并渲染透明缩略图。macOS 以外可用 `BLENDER_PATH` 指定 Blender。
4. 用 `blender -b --factory-startup --python-exit-code 1 -P scripts/collection/inspect.py -- <id> '[["front",0,0],["side",90,0],["clay",145,12,null,true],["angle",46,15]]'` 从网页文件检查光照、轮廓和接缝。每个机位依次填写文件名、方位角、仰角、可选的毫米裁切框 `[x,y,z,宽]`、灰模开关、可选的透视相机距离（毫米）、图宽（像素）、相机绕视轴的旋转角（度）和可选图高（默认图宽的 80%）。方位角从正面朝右递增，裁切坐标采用 Blender 的 Z 向上坐标。
5. 运行 `npm run check`、`npm test` 和 `npm run build`。在 Chrome 打开详情页检查交互和特写，发布后再核对生产域名上的 GLB 和缩略图哈希。本地参考照片、工作工程和对照渲染留在 Git 忽略的输出目录。

## 机身和镜头

在兼容机身的详情页选择「镜头试装」，可切换镜头，也可以点「仅机身」查看卡口。机身和镜头各有独立模型与下载链接。「加入发射基地」放置当前页面的单件产品。

[试装坐标](../src/collection/optics.ts) 使用交付模型坐标系和毫米单位。镜头标称长度从前端量至接合面，伸入机身的卡爪另计。相机和镜头共用一个缩放系数，视图根据组合后的外形重新取景。光学表面和光圈用于外观展示，内部配合尺寸按照片估算。

## 机器人

Optimus 采用 [Tesla 官网](https://www.tesla.com/SI) 白色 Gen 2 的轮廓。另核对了 Sikander Iqbal 的展厅照片（[正面](https://commons.wikimedia.org/wiki/File:Optimus_bot_at_Tesla_showroom_-_20251118_-_01.jpg)、[斜侧](https://commons.wikimedia.org/wiki/File:Optimus_bot_at_Tesla_showroom_-_20251118_-_02.jpg)，[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)）。[参考高度 173 cm](https://humanoid.guide/product/optimus-gen2/) 来自第三方资料。模型为静态展示姿态，背部和遮挡结构按可见外观估算。

## 宇树官方网格

使用 [Unitree ROS 固定版本](https://github.com/unitreerobotics/unitree_ros/tree/42af0795621533717003885bdcbe1c88266a1ce4) 中的可见网格和装配坐标。来源文件及 SHA-256 记录在 [输入清单](../scripts/collection/unitree-lock.json)。署名为 Copyright (c) 2016-2022 HangZhou YuShu TECHNOLOGY CO.,LTD. ("Unitree Robotics")。完整 [BSD-3-Clause 许可及免责声明](../public/models/collection/unitree-LICENSE.txt) 随站点、GLB 的 `asset.copyright` 和 Blender 场景的 `mesh_copyright` 属性保留。静态摆姿、材质、附加外观细节和网页压缩由本项目制作。

复现时将 `UNITREE_ROS_PATH` 指向上述提交的仓库根目录，默认读取 `output/collection/sources/unitree`。准备阶段使用 Python 3 标准库，校验许可证、装配文件和可见网格的原始字节，按米制转换坐标。无需运行 ROS。仅处理 `visual`，不包含控制器、碰撞或仿真功能。按前文步骤经 Blender MCP 制作、保存及导出。

- [G1 23 DOF Rev 1.0](https://github.com/unitreerobotics/unitree_ros/blob/42af0795621533717003885bdcbe1c88266a1ce4/robots/g1_description/g1_23dof_rev_1_0.urdf) 保留 27 个可见网格的原始形体、胸标及固定橡胶手。采用膝部微屈、双脚平放的站姿，约高 1,320、宽 451、厚 218 mm。官网不同版本的胸标、手腕和姿势有所差异，面罩透光、灯带、镜头、腰部护盖与接缝细节按照片近似。
- [Go2](https://github.com/unitreerobotics/unitree_ros/blob/42af0795621533717003885bdcbe1c88266a1ce4/robots/go2_description/urdf/go2_description.urdf) 以 7 个 COLLADA 文件装配，保留各自坐标变换与材质分区。站姿按商城正侧斜俯、前侧俯视和低机位参考拟合，外廓约长 654、宽 324、高 434 mm。小腿内的简化脚垫与独立足端重叠，工程中隐藏简化层，网页保留四个独立足端。另制作相机、灯杯、标牌、舱盖和可见紧固件。镜头周围的小字用弧形短线近似。

Go2 的整机和方形特写可用以下命令复查。相机根据商城图估算，使用项目灯光。

```sh
blender -b --factory-startup --python-exit-code 1 -P scripts/collection/inspect.py -- unitree-go2 '[
  ["angle",38,25.25,null,false,3255,1620,0.55],
  ["angle2",-26,-6.51,null,false,2115,1620,0.712],
  ["pose",88.14,24.8,null,false,1852,1660,0.438],
  ["muzzle",0,-9.848,[0.443,-245.418,359.208,309.756],false,670.8,1300,0,1300],
  ["lidar",29.627,-12.522,[5.254,-236.715,326.839,307.628],false,1344.7,1300,0.308,1300]
]'
```

## 已收录产品

| 产品 | 版本 | 规格 | 三角面 | 参考 |
| --- | --- | --- | ---: | --- |
| [Porsche 911 Carrera](https://3d-studio-hazel.vercel.app/#models/porsche-911-carrera) | 992.2 · Coupé | 4,542 × 1,852 × 1,302 mm | 1,013,597 | [规格](https://www.porsche.com/uk/models/911/carrera-models/911-carrera/) · [图片](https://configurator.porsche.com/en-GB/mode/model/9921B2) |
| [BMW M4 Competition M xDrive](https://3d-studio-hazel.vercel.app/#models/bmw-m4-competition) | G82 LCI · Coupé | 4,801 × 1,887 × 1,398 mm | 1,263,870 | [规格](https://www.bmw.co.uk/en_GB/all-models/m-series/m4-series/m4-series-coupe-2024-g82-technical-data.html/bmw-m4-competition-m-xdrive-coup%C3%A9.bmw) · [图片](https://www.bmw.co.uk/en/all-models/m-models/bmw-4-series-m-models/bmw-m4-coupe.html) |
| [Mercedes-Benz AMG G 63](https://3d-studio-hazel.vercel.app/#models/mercedes-amg-g63) | G-Class · 2027 美规 | 4,874 × 1,984 × 1,966 mm | 1,359,643 | [规格](https://www.mbusa.com/en/vehicles/model/g-class/suv/g63w4) · [图片](https://www.mbusa.com/en/vehicles/model/g-class/suv/g63w4) |
| [Tesla Cybertruck](https://3d-studio-hazel.vercel.app/#models/tesla-cybertruck) | Premium AWD · 中位空悬 | 5,682.9 × 2,031.6 × 1,793.8 mm | 1,225,210 | [规格](https://www.tesla.com/ownersmanual/cybertruck/en_us/GUID-12A976DD-EB60-431B-AFF1-5A37E95006DB.html) · [图片](https://www.tesla.com/ownersmanual/cybertruck/en_us/GUID-E051122B-2E44-444A-9E48-4F180882D05D.html) |
| [Sony α1 II](https://3d-studio-hazel.vercel.app/#models/sony-alpha-1-ii) | ILCE-1M2 · E 卡口 | 136.1 × 96.9 × 82.9 mm | 594,863 | [规格](https://www.sony.com/electronics/support/e-mount-body-ilce-1-series/ilce-1m2/specifications) · [图片](https://electronics.sony.com/imaging/interchangeable-lens-cameras/all-interchangeable-lens-cameras/p/ilce1m2b) |
| [Sony FE 50mm F1.4 GM](https://3d-studio-hazel.vercel.app/#models/sony-fe-50mm-gm) | SEL50F14GM · Sony E | 80.6 × 96 mm | 710,042 | [规格](https://www.sony.com/electronics/support/e-mount-lenses-full-frame-lenses/sel50f14gm/specifications) · [图片](https://electronics.sony.com/imaging/lenses/all-e-mount/p/sel50f14gm) |
| [Sony FE 24–70mm F2.8 GM II](https://3d-studio-hazel.vercel.app/#models/sony-fe-24-70mm-gm-ii) | SEL2470GM2 · Sony E | 87.8 × 119.9 mm | 804,743 | [规格](https://www.sony.com/electronics/support/lenses-e-mount-lenses/sel2470gm2/specifications) · [图片](https://electronics.sony.com/imaging/lenses/all-e-mount/p/sel2470gm2) |
| [Canon EOS R5 Mark II](https://3d-studio-hazel.vercel.app/#models/canon-eos-r5-ii) | 全画幅微单 · RF 卡口 | 138.5 × 101.2 × 93.5 mm | 637,344 | [规格](https://www.canon-europe.com/cameras/eos-r5-mark-ii/specifications/) · [图片](https://www.usa.canon.com/shop/p/eos-r5-mark-ii) |
| [Canon RF 50mm F1.2 L USM](https://3d-studio-hazel.vercel.app/#models/canon-rf-50mm-l) | Canon RF · L 系列定焦 | 89.8 × 108 mm | 666,056 | [规格](https://sg.canon/en/consumer/rf50mm-f-1-2l-usm/main/product) · [图片](https://shop.sg.canon/products/rf50mm-f-1-2l-usm) |
| [Canon RF 24–70mm F2.8 L IS USM](https://3d-studio-hazel.vercel.app/#models/canon-rf-24-70mm-l) | Canon RF · L 系列变焦 | 88.5 × 125.7 mm | 831,530 | [规格](https://sg.canon/en/consumer/rf24-70mm-f-2-8l-is-usm/main/specification) · [图片](https://www.usa.canon.com/shop/p/rf24-70mm-f2-8l-is-usm) |
| [Hasselblad X2D II 100C](https://3d-studio-hazel.vercel.app/#models/hasselblad-x2d-ii) | 中画幅无反 · X 系统 | 148.5 × 106 × 75 mm | 506,019 | [规格](https://cdn.hasselblad.com/f/77891/84af8a3484/x2d_ii_100c_datasheet_multi_202610.pdf) · [图片](https://store-na.hasselblad.com/products/x2d-ii-100c) |
| [Hasselblad XCD 2,5/55V](https://3d-studio-hazel.vercel.app/#models/hasselblad-xcd-55v) | 哈苏 X 系统 · V 系列定焦 | 76 × 72 mm | 894,142 | [规格](https://www.hasselblad.com/x-system/lenses/xcd-55v/) · [图片](https://store-na.hasselblad.com/products/xcd-55) |
| [Hasselblad XCD 2,8-4/35-100E](https://3d-studio-hazel.vercel.app/#models/hasselblad-xcd-35-100e) | 哈苏 X 系统 · E 系列变焦 | 90 × 138 mm | 1,361,152 | [规格](https://www.hasselblad.com/x-system/lenses/xcd-35-100e/) · [图片](https://store-na.hasselblad.com/products/xcd-2-8-4-35-100e) |
| [Nintendo Switch 2](https://3d-studio-hazel.vercel.app/#models/nintendo-switch-2) | 手持模式 · Joy-Con 2 已连接 | 272 × 116 × 30.7 mm | 498,434 | [规格](https://www.nintendo.com/en-gb/Hardware/Nintendo-Switch-2/Nintendo-Switch-2-Specifications-2785627.html) · [图片](https://www.nintendo.com/jp/hardware/switch2/specs/index.html) |
| [Valve Steam Deck OLED](https://3d-studio-hazel.vercel.app/#models/valve-steam-deck-oled) | 黑色 · 512 GB · 手持模式 | 298 × 117 × 49 mm | 740,060 | [规格](https://www.steamdeck.com/en/tech) · [图片](https://www.steamdeck.com/en/oled) |
| Ray-Ban Meta Wayfarer Gen 2 | RW4012 601/71 · 亮黑色 · G-15 绿色镜片 | 镜片 50 × 40.6 mm，鼻梁 22 mm，镜腿 150 mm | 219,643 | [规格与图片](https://www.ray-ban.com/usa/electronics/RW4012ray-ban%20meta%20gen%202%20wayfarer-black/8056262721339) |
| [Meta Quest 3](https://3d-studio-hazel.vercel.app/#models/meta-quest-3) | 白色 · 512 GB · 标准软头带 | 约 184 × 151 × 245 mm | 872,594 | [规格](https://www.meta.com/quest/quest-3/) · [图片](https://www.meta.com/jp/quest/quest-3/buy-now/) |
| [Apple AirPods Max 2](https://3d-studio-hazel.vercel.app/#models/apple-airpods-max) | 午夜色 · USB-C | 168.6 × 187.3 × 83.4 mm | 1,100,544 | [规格](https://www.apple.com/airpods-max/specs/) · [图片](https://www.apple.com/airpods-max/) |
| [Tesla Optimus](https://3d-studio-hazel.vercel.app/#models/tesla-optimus) | Gen 2 · 白色展示原型 | 约 1,730 mm | 1,619,064 | [规格](https://www.tesla.com/SI) · [图片](https://commons.wikimedia.org/wiki/File:Optimus_bot_at_Tesla_showroom_-_20251118_-_02.jpg) |
| [Unitree G1](https://3d-studio-hazel.vercel.app/#models/unitree-g1) | 23 自由度 · Rev 1.0 · 固定橡胶手 | 1,320 × 450 × 200 mm | 769,622 | [规格](https://www.unitree.com/g1) · [图片](https://shop.unitree.com/products/unitree-g1) |
| [Unitree Go2](https://3d-studio-hazel.vercel.app/#models/unitree-go2) | 四足标准机身 · 银灰色 · 站姿 | 700 × 310 × 400 mm | 664,928 | [规格](https://www.unitree.com/go2) · [图片](https://shop.unitree.com/products/unitree-go2) |
| [圣诞树 · 5 米](https://3d-studio-hazel.vercel.app/#models/christmas-tree-5m) | 原创 · 诺德曼冷杉 | 高 5.00 m，宽 2.86 m，深 2.77 m | 18,458,504 | [枝叶](https://landscapeplants.oregonstate.edu/plants/abies-nordmanniana) · [比例](https://www.thepropzcompany.com/Festive-Themes/christmas-theme/village-christmas/5m-Fully-Decorated-Indoor-Outdoor-Classic-Red-and-Gold-Giant-Christmas-Tree-Rental) |

# 五米圣诞树

[在线查看](https://3d-studio-hazel.vercel.app/#models/christmas-tree-5m) · [单模型全屏](https://3d-studio-hazel.vercel.app/#models/christmas-tree-5m?solo=1) · [交付清单](../../src/collection/manifest.json)

从树裙落地处量至双面金星最高点为 5.000 m。网页 GLB 的外包尺寸为宽 2.8641 m、高 5.0000 m、深 2.7714 m。正面朝 +Z，Y 轴向上。模型进入发射基地后按展品的展示比例摆放。

## 造型

项目通过 Blender MCP 原创建模。[俄勒冈州立大学的冷杉图集](https://landscapeplants.oregonstate.edu/plants/abies-nordmanniana)用于核对扁平针叶、枝梢生长方向、深绿叶面及下面的两条浅色带。[五米商用红金树的规格与照片](https://www.thepropzcompany.com/Festive-Themes/christmas-theme/village-christmas/5m-Fully-Decorated-Indoor-Outdoor-Classic-Red-and-Gold-Giant-Christmas-Tree-Rental)提供冠幅和装饰密度的参考。树形、灯线、花样和底座独立设计。没有引入第三方网格或贴图。

* 20 层轮生枝、338 根主枝、3,235 簇带芽的枝梢，总计 2,160,337 根弯曲针叶。按枝长、位置与枝梢朝向改变针叶的长短、侧倾和明度。
* 213 枚彩球、23 枚垂饰、20 枚雪花、48 组松果和红果、7 个蝴蝶结，共 311 件。悬饰沿树冠周向分布。顶星、灯串和树裙另计。
* 1,714 个暖白灯泡沿导线排列。底部包括树干夹具、胡桃木围板、黄铜箍和绣金树裙。枝条变形、挂点与果饰均为展示造型，布线和支架未经工程校核。

## 两套几何

| 用途 | 三角面 | 保留的细节 |
| --- | ---: | --- |
| 本地 Blender 工程 | 339,638,258 | 带截面、叶背和封端的完整针叶，精细灯座、凸纹和封边 |
| 网页及下载 GLB | 18,458,504 | 每根针叶用三段双面弯曲网格，灯泡和装饰有真实几何 |

两行都按每个摆放位置累计，不包括摄影布景或网页的光晕和地面。工程以 50 份网格组成 5,288 个网格对象，重复形状保留链接。网页采用 Draco 和 `EXT_mesh_gpu_instancing`，22 批实例复用 5,260 次摆放。按材质计算为 85 次绘制，文件约 1.99 MiB。下载后请用兼容这两个扩展的查看器。直接将全部重复几何转成独立网格会显著增加内存需求。

[实时展台](../../src/collection/Fir.tsx)从灯珠实例提取灯光位置，灯晕由深度缓冲遮挡。玻璃表面的灯串倒影共用一个近景环境采样，属于实时近似。GLB 包含发光材质。展台的背景、接地阴影和光晕以及 Blender 的摄影房间均不写入 GLB。

## 复现与检查

1. Node 24 环境运行 `node scripts/collection/prepare.mjs christmas-tree-5m web`，用 Blender MCP 执行 `output/collection/christmas-tree-5m/christmas-tree-5m.py`。脚本在独立场景构建米制原始 GLB。把参数换为 `detail` 可生成用于高精度 GLB 的 `christmas-tree-5m-detail.py`。
2. 运行 `node scripts/collection/prepare.mjs christmas-tree-5m archive`。后台 Blender 在同一输出目录生成 `christmas-tree-5m.blend`，F12 可直接渲染。仅灯光、地板和护墙板在建模视口中隐藏。选中链接重复件后可先将其网格设为单用户，再单独编辑。
3. 运行 `npm run models:collection -- christmas-tree-5m` 生成网页文件与透明缩略图。核对单独解码、展开实例后的包围盒、挂件和灯泡计数。检查针叶时按连接关系找出每根八顶点叶片，排除同材质的枝梗和芽。
4. 使用 Blender 5.2 LTS 和 [studio.py](../../scripts/collection/fir/studio.py) 复查压缩后的文件。相机目标采用 Blender 坐标，以米为单位。示例在同机位渲染材质和灰模。
5. 运行 `npm run check`、`npm test` 和 `npm run build`。在 Chrome 核对默认夜景、日光、背面和六个微距机位，检查 320 与 390 像素宽度下星尖及树裙的留白。

```sh
base=output/collection/christmas-tree-5m/christmas-tree-5m
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  -P scripts/collection/fir/studio.py -- review "$base" public/models/collection/christmas-tree-5m.glb \
  '[["front",-2,2.1,[0.01285,-0.04802,2.43],12.685,5.82,768,1024,0,24],["clay-front",-2,2.1,[0.01285,-0.04802,2.43],12.685,5.82,768,1024,0,24]]'
```

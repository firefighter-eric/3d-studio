# 米制建筑地标

[进入专题](https://3d-studio-hazel.vercel.app/#models?type=building) · [如何在楼前观看](../USER_GUIDE.md#建筑地标)

## 口径与复现

建筑均通过 Blender MCP 制作，属于外观重建。优先采用设计方、业主、主管部门公开的标注和建成影像。只有部分尺寸可核验时，按已知尺寸标定其余轮廓。文件中的米制坐标、三角面数和外廓可复查，实际建筑与模型之间的误差需结合各项说明判断。请勿将这些外观模型用于施工、测绘或结构计算。

- 原始编辑参数在 `scripts/architecture/<id>.py`。同名 JSON 记录来源、估算范围、检查维度、楼前站位和相机。坐标为 X 向右、−Y 正面、Z 向上。导出的 glTF 采用 Y 向上。层级中的 `part` 字段保留构件名称。
- 运行 `node scripts/architecture/prepare.mjs <id>`，用 Blender MCP 执行 `output/architecture/<id>/<id>.py`，在独立场景中生成米制 GLB。用 `node scripts/architecture/prepare.mjs <id> archive` 可单独保存可编辑工程。可用 `BLENDER_PATH` 指定本机 Blender 路径。
- 运行 `node scripts/architecture/package.mjs <id> prepare`，再用 `blender -b --factory-startup --python-exit-code 1 -P scripts/architecture/review.py -- <id>` 检查发布文件的灰模、反射与各机位细部。参考照片留在本地校核目录，未嵌入模型或发布资源。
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

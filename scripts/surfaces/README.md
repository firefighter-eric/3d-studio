# 可复现的表面精修

材质是依据各模型原有出处和实景图作的外观重建。金属度、粗糙度、涂层和纹理尺度均为视觉估计。没有使用厂商实测的光学参数，也没有将参考照片贴在模型上。

- 按模型在 `recipes/<id>.json` 列出材质名与表面类型。省略 Blender 自动添加的编号和建筑的 `Arc.` 前缀。每个名称仅出现一次。用 `tune` 记录单件例外，用 `smooth` 标记只需要常量响应的零件。
- `finishes.json` 记录 Principled BSDF 参数。原有同类板件的金属度和粗糙度差异会部分保留。`gain` 是线性 RGB 倍率，`pitch` 是重复周期，单位为米。`bump` 控制切线空间法线强度。
- `tiles.mjs` 创建周期性高度场、法线、粗糙度及可选的色调纹理。粗糙度存入绿色通道，金属度通道保持白色。每份 GLB 内相同图像只存一次。已有贴图、透明度、顶点色、发光、活动轴和原始二进制数据保留。
- 无 UV 的零件按连通区域补充浮点坐标。选择投影面时兼顾主面和侧边。既有 UV 和切线优先，不焊接或拆分顶点。连续曲面在局部会有投影拉伸，尤其应检查圆角和狭长的回折面。
- 建筑的新增法线贴图由查看器根据表面和 UV 导数计算切线。DJI（配方的 `files` 位于 `dji/`）要求法线贴图带预计算切线。为保留已压缩网格，DJI 的 Draco 零件补投影时只加粗糙度和可选的颜色纹理，保留原有法线贴图及切线。
- `cylindricalPrints` 指定圆柱上的印字网格。`printProfiles` 按网格名指定舱体母线，使用原 Blender 模型从下到上的 `[半径, 高度]` 米制截面。这两种选择仅调整字面的着色法线。猎鹰印字还会分离原先共用的碳纤维材质。

- Mavic 4 Pro 的 `armPrint` 使用原字面三角形，只把曲面遮挡的笔画补印到右前机臂。第二套 UV 用于局部颜色，其他零件指向中性色。展开和收纳分别计算。原字面、模具纹理和法线仍可独立编辑。

## 导出与复核

[标准导出流程](../../docs/ASSETS.md#无损归档与网站压缩)的打包阶段调用 `packFinished`。以未经精修的 Blender MCP 导出物为输入。既有 Draco 模型在完成原有步骤后追加表面数据，不对既有流再编码。若直接使用网站旧版 GLB，先用 `unpackGlb` 恢复无损包，勿将精修结果再次作为原件。

中间文件另存于 `output/surfaces/<id>/<variant>.glb`。自动归档、重读、打包、解包，逐字节比对。渲染复查使用从压缩包还原的 GLB 和与旧版相同的机位。在浏览器复查反射、缩放、可动部件和性能后更新预览与发布记录。

可用独立 Blender 后台进程生成工作副本。传入原编辑工程、还原后的 GLB、材质分配和未占用的新路径。脚本为原始多边形按主轴添加编辑用 UV，保留原始层和修改器，将新增图片打包进副本。多边形与发布网格三角化方式不同，纹路相位可能有偏差，最终核对以交付的 GLB 为准。

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  -P scripts/surfaces/editable.py -- \
  output/architecture/apple-park/apple-park.blend \
  output/unpacked/architecture/apple-park.glb \
  scripts/surfaces/recipes/apple-park.json \
  output/surfaces/apple-park/editable.blend
```

用 `readIntermediate` 从归档取出上例所需的未压缩文件。旧 Draco 包可以直接读取。运行 `npm run verify` 检查材质绑定、贴图、尺寸和交互回归。

# 游戏主机模型

[文档总览](../../docs/README.md) · [设计理念](../../docs/design/overview.md) · [统一资产规范](../../docs/ASSETS.md) · [制作工具配置](../../docs/DEVELOPMENT.md)

四款独立模型：Microsoft Xbox Series X（Carbon Black 光驱版）、Xbox Series S（Robot White 数字版）、Sony PS5 轻薄光驱版与 PS5 Pro 数字版。均为 3D Studio 依据官方产品页面和技术资料制作的外观重建，非官方 CAD。造型与商标归各自权利人；没有导入第三方模型后改标为原创。

`products.ts` 保存品牌、版本、中文和英文搜索别名及官方来源，每款的参考核对日期见 `manifest.json`。主体尺寸以官方资料为参照：Series X 151 × 301 × 151 mm、Series S 竖放 65 × 275 × 151 mm、PS5 Slim 竖放 96 × 358 × 216 mm、PS5 Pro 竖放 89 × 388 × 216 mm。接口、曲面、光驱、风道与灯带为近似重建。PS5 下载模型包含展示用底座，不表示底座随官方产品附送；包围盒不能用于机箱、展柜装配验证。

Xbox 顶部 / 圆形散热孔是几何孔洞，PS5 四片外壳是有厚度的曲面，PS5 Pro 保留三道散热开缝。前后连接区域、显示与供电接口、光驱开口均使用三维几何。贴图仅为本项目绘制的小型标记，全部内嵌；未把产品照片贴成模型。

两款 Xbox 由同一份 [Blender 脚本](../../scripts/build-xbox.py) 生成。Series X 参考 [微软 Carbon Black 光驱版](https://www.xbox.com/en-US/consoles/xbox-series-x)，重建内凹孔阵列、绿色孔壁、光驱、前后接口和底座。[Series S](https://www.xbox.com/en-US/consoles/xbox-series-s) 的白色端盖、侧面进气带和黑色圆形风窗均为贯穿孔，使用约束三角剖分连接内外表面。风扇叶片、开孔位置和丝印按可见外观近似。两套脚本复用 [几何构建和导出函数](../../scripts/console_geometry.py)。

两款 PS5 均由 [Blender 脚本](../../scripts/build-ps5.py) 和各自的 [Slim 标记](../../scripts/ps5-slim-io.svg) / [Pro 标记](../../scripts/ps5-pro-io.svg) 生成。轻薄光驱版按[官方发布图](https://blog.playstation.com/2023/10/10/new-look-for-ps5-console-this-holiday-season/)重做光驱侧盖、吸入口和分体外壳。Pro 参考 [PlayStation 官方产品图](https://www.playstation.com/en-us/ps5/ps5-pro/) 的前脸、侧板与腰线，并对照 [TechRadar 背面照片](https://www.techradar.com/gaming/ps5-pro-review) 和 [GamesRadar 接口近照](https://www.gamesradar.com/hardware/ps5-pro-review/) 核对端口顺序。鳍片、插座内部和支架采用外观近似，不适用于装配。未使用第三方网格。

运行 `npm run models:consoles -- sony-ps5-pro` 可单独重建，再用 `npm run models:consoles:previews -- sony-ps5-pro` 更新预览。需本地 Blender（已验证 5.2.1），可通过 `BLENDER_PATH` 指定可执行程序。每次重建都会覆盖 `output/consoles/` 中的同名中间文件，包括带可编辑倒角与布尔修改器的 `<型号 ID>.blend`。请另存手动修改的版本。发布时只使用压缩 GLB 和 WebP。

GLB 采用米、Y 向上、前控制面朝 +Z、X/Z 居中、底部 Y=0。网页与共享场景按最长边归一化展示。几何按材质合并，具名部件保留在 GLB 中，Draco 解码器沿用本地 `public/vendor/draco/`。每个模型上限 2 MiB、40 个 draw calls、15 万三角面。

```sh
npm run models:consoles
npm run models:consoles:previews
npm run test:consoles
```

预览图由 Blender Cycles 直接渲染最终 GLB，尺寸为 900 × 600。`manifest.json` 记录最终 GLB 的 SHA-256、字节数、解码后的三角面、材质数量和包围盒。重新建模后应重新导出、渲染预览并验证。

模型库通过 `brand=microsoft` / `brand=sony` 与 `type=console` 组合筛选，搜索 Xbox、微软、PS5、索尼或完整型号均可找到相应主机。详情支持环绕查看、缩放、下载和加入共享场景，不提供主机模拟器。

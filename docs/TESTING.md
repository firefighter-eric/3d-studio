# 测试与交付验证

[文档总览](README.md) · [开发指南](DEVELOPMENT.md) · [发布指南](RELEASE.md)

测试覆盖源码、模型文件、实时动画、浏览器交互与部署。自动校验与网页实测分别记录。

## 根据变更选择检查

| 变更范围 | 自动检查 | 需要实际观察 / 操作 |
| --- | --- | --- |
| 文档 | 路径、链接、命令与源码一致；`git diff --check` | 必要时阅读渲染后的 Markdown，不要求重跑全部游戏 |
| 文案、布局、搜索 / 筛选 | TypeScript；相关模型库测试；构建 | 桌面 / 窄屏、焦点、空结果、返回列表上下文 |
| GLB、预览、型号或来源 | 对应资产测试、模型库测试、构建 | 实际解码、近看、构型、下载、加入场景与刷新 |
| 动画轨迹、关节、镜头 | 动画与相关模型测试，按需更新远景资源 | 关键阶段、所有镜头、暂停、回退、接触与结束 |
| 游戏模拟或输入 | 玩法测试、相关完整平衡模拟、构建 | 普通输入、暂停 / 恢复、多指操作、完整受影响流程 |
| 共享渲染 / 依赖 | `npm test`、构建 | 模型、场景、两种动画及两款游戏的受影响流程 |
| 准备发布 | `npm run verify`，确认交付文件齐全 | 合并前检查预览，合并后检查正式域名 |

常规命令：

```sh
npm run verify
git diff --check
```

`npm run verify` 依次执行 `npm test` 和 `npm run build`。构建包含 TypeScript 检查。测试按 [package.json](../package.json) 的文件名规则自动发现。

合入飞机汇总分支的 PR 用 `npm run verify:aircraft`。它运行 `src/` 和 `scripts/` 下 `aviation`、`assets`、`data`、`scale` 目录中的测试，再执行同样的构建。合入 `main` 前运行全套检查。

## 自动测试覆盖地图

| 文件 / 命令 | 主要覆盖 |
| --- | --- |
| [game/simulation.test.ts](../src/game/simulation.test.ts) | 输入、移动、武器 / 拾取、伤害与保护、母舰、暂停、胜负及对象池 |
| [racing/race.test.ts](../src/racing/race.test.ts) | 驾驶、方向、圈数与检查点、漂移 / 氮气 / 道具、碰撞与实际赛车 GLB |
| [spacecraft/spacecraft.test.ts](../src/spacecraft/spacecraft.test.ts) | 实际 GLB、层级、发动机、尺寸、资源及实例化后几何完整性 |
| [animation/mission.test.ts](../src/animation/mission.test.ts) | 星舰热分级、上面级独立飞行、抛环、发动机、塔架捕获与连续性 |
| [flight16/assets.test.ts](../src/animation/flight16/assets.test.ts) | 检查 900 帧姿态、轨迹分离、网格与纹理、合成音效和六个模型的指纹 |
| [falcon-heavy/mission.test.ts](../src/animation/falcon-heavy/mission.test.ts) | 双侧分离、腿脚接地、独立触地时刻、回放与双芯镜头取景 |
| [animation/assets.test.ts](../src/animation/assets.test.ts) | 检查交互动画路由、封面和静态资源，阻止视频文件进入网站 |
| [apple/apple.test.ts](../src/apple/apple.test.ts) | 九款 GLB 解码、纹理、尺寸与原点、预览、本地解码器及场景保存 |
| [dji/dji.test.ts](../src/dji/dji.test.ts) | 产品 / 构型清单、实际 Draco 解码、指纹、来源与场景兼容 |
| [nvidia/nvidia.test.ts](../src/nvidia/nvidia.test.ts) | 型号区别、结构、指纹、解码、包围盒和文件预算 |
| [consoles/consoles.test.ts](../src/consoles/consoles.test.ts) | Xbox / PS5 品牌与版本、GLB / 预览、内嵌资源与尺寸 |
| [data/model-library.test.ts](../src/data/model-library.test.ts) | ID 唯一、中文 / 英文别名、交叉筛选、型号区分、排序和地址往返 |
| [data/triangles.test.ts](../src/data/triangles.test.ts) | 逐个 GLB 默认场景和 DJI 构型核对三角面，挂载实时生成的几何并统计实例，核对面数排序 |
| [components/model-viewer.test.ts](../src/components/model-viewer.test.ts) | 单模型链接和构型校验、画布尺寸改变时的视角保持、模拟头部姿态与控制器输入、退出后的视图恢复 |

品牌专用命令为 `npm run test:dji`、`test:nvidia`、`test:consoles`。Apple / SpaceX 可直接运行 `node_modules/.bin/tsx --test` 加对应文件路径。

完整玩法模拟单独运行：

```sh
npm run test:race
node_modules/.bin/tsx scripts/check-combat-balance.ts
```

平衡脚本使用普通控制输入验证可完成流程，不应通过改生命、跳时间或强制检查点制造通过。模拟通过不表示浏览器里已经实际通关；两者分别报告。

## 浏览器验证

先按 [开发指南](DEVELOPMENT.md) 确认端口属于本 checkout，连接本机已登录的 Chrome。浏览器交互需要单独验证并记录结果。[GitHub Actions](../.github/workflows/ci.yml) 负责自动测试与构建。

桌面可采用 1440 × 1000，窄屏至少检查 390 × 844 和 320 × 844。等待画布就绪、字体和必要资源后截图，同时收集 `pageerror`、控制台错误及失败请求。实际 GPU 渲染结果应可见，不能用无 WebGL 的 DOM 截图代替。

### 模型库、详情与场景

1. 默认库数量正确；试搜「电脑」「NV72」「1080Ti」「5090」「Xbox Series X」「PS5」「重型猎鹰」，核对命中而非只核对结果非空。
2. 组合品牌 / 类型 / 来源与排序；无结果可清除；刷新共享地址保持筛选。
3. 滚到下方卡片，打开详情再返回，检查筛选、滚动和键盘焦点；跨品牌选择不因筛选丢失。
4. 等待 `.canvas-shell[data-rendered="true"]` 或家族对应就绪状态；观察完整轮廓、材质、玻璃、贴图和底部位置。实际旋转 / 缩放使画面改变。
5. 航天分级、上面级与发动机镜头完整；DJI 切换全部受影响构型，下载对应实际文件。
6. 加入场景、刷新、撤销、清空新增和满额处理正确。下载文件与磁盘 / manifest 一致，不能只见到下载按钮。
7. 窄屏长型号名不溢出，操作可触达；离屏预览重新滚入仍能加载。必要时模拟加载失败并检查恢复。
8. 网格、列表和场景素材选择器中的每款模型都有三角面数。按面数排序后刷新，切换不同面数的 DJI 构型，再为相机试装和卸下镜头，核对详情数值。
9. 旋转并放大后进入全屏，检查画布是否铺满视口，工具收起后能否唤回。分别用按钮和 Esc 退出，核对视角与滚动位置。重新打开单模型链接，核对构型和镜头。分别记录浏览器系统全屏和网页全屏的结果。
10. 在支持 WebXR 的头显通过 HTTPS 打开同一链接，验证双眼成像、移动视点、摇杆旋转和缩放、扳机重新居中、拒绝权限与系统退出。无头显时单独注明模拟验证范围。

### 飞机

- `npm test` 逐架解包网站 GLB，比对 Blender MCP 源指纹、部件数量、轴向尺寸、活动节点和预览。嵌套转轴另测父子变换、姿态复位和实例隔离。
- 在航空分类打开详情和独立链接。切换全景、俯视和局部机位，检查翼尖与机头可见，近看外壳、标记和轮毂。播放部件演示，暂停后旋转，检查轴心和运动间隙，再复位。核对真实比例场景测得的长宽高。
- 开发服务使用 `/?stats#models/comac-c919` 等详情地址，在自动旋转或部件演示中查看帧率与绘制调用。统计仅供当前设备和视口参考。

### 回收动画

动画工作区提供 `data-animation`、`data-time`、`data-phase`、`data-playing`、`data-rendered` 等状态；它们方便等待与断言，不能代替对相机与接触面的检查。

星舰逐段检查起飞、热分级、抛环、下降、13 → 3 台发动机着陆点火、塔臂承接；确认上面级独立飞行，结束 `data-caught` 为真且助推器关机。Falcon Heavy 检查两枚侧芯分别接地：49 秒第一枚为真、第二枚为假，49.65 秒后两枚为真，腿脚与平台对齐。

上述两部演示都要测试暂停冻结、反向跳转、结束后重播、后台暂停、速率、全部镜头、阶段按钮和全屏；窄屏上画布与字幕不能裁掉关键对象。修改相机后检查中段与过渡，不只检查开始 / 结束。

第 16 飞逐一选择升空、一级回收和二级回收，回到全部航迹后对照同帧。检查第 900 帧循环、首末帧按钮、开关合成音轨、四分之一速和全屏返回。窄屏需同时看全三条航迹、海岸与播放栏。

### 游戏

从菜单正常开始，等待赛车 `data-ready="true"` 等实际就绪条件。测试连续输入和很短的按键、触屏拖动、多指组合、释放后不粘滞、失焦暂停和重开。赛车从多个方向检查屏幕左右转向、护栏和检查点；射击检查武器变化、子弹可辨、母舰预警、失败与通关。

涉及平衡或流程结束判定的改动，应在普通控制下完成受影响的完整比赛 / 战斗。若仅验证到中途，记录到达状态，不写“完整通关”。已有历史完整通关证据在 [QA 索引](README.md)，不自动覆盖后续代码。

## 无损打包检查

- [归档测试](../scripts/assets/archive.test.mjs) 在隔离目录中验证归档、还原、冲突保护和损坏处理。对本地已有归档另运行 `npm run models:archive -- --verify`。
- [模型打包测试](../scripts/assets/meshopt.test.mjs) 遍历网站 GLB，解码 Meshopt 数据并重建原文件，核对 SHA-256。抽测带贴图、关节与共享网格的模型再次打包的结果。
- 在已登录的 Chrome 打开模型，检查近景细节、材质、活动部件、场景放置与下载。检查三部动画能够回放和跳转，网页不加载视频。

## 记录结果

记录日期、checkout 或工作树范围、环境、视口、操作、预期与实际、错误、截图和剩余问题。将技术检查与外观、动作和准确度的人工审阅分开记录。

文档修改使用 [本次文档核对记录](qa/documentation-audit.md)；游戏历史证据保留原文件。当前已知 `THREE.Clock` 弃用提示需与阻断错误分开，不能为了得到空日志忽略全部警告。代码改变后只有相关的新验证能支持交付结论。

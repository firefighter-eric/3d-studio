# SpaceX 建模待办

截至 2026 年 12 月 26 日，[正式模型库](https://3d-studio-hazel.vercel.app/#models?brand=spacex) 已收录 **127 款**。其中 TT20 和 S26 让目录从 101 款增至 103 款，此后又新增 24 款第 16 飞相关模型。其他已发布型号见 [建模记录](SPACEX.md)。

## 已发布并核验

- [x] [TT20 液氧着陆罐试验件](https://3d-studio-hazel.vercel.app/#models/super-heavy-landing-tank) · [PR #183](https://github.com/firefighter-eric/3d-studio/pull/183) · `1a1ed8ec`。已解决文档冲突、调整全貌与手机取景、核验拆架、加载臂、内框、夹具和阀组。508,903 个三角面，7.65 MiB。
- [x] [星舰 S26 无翼试车舰](https://3d-studio-hazel.vercel.app/#models/starship-s26) · [PR #188](https://github.com/firefighter-eric/3d-studio/pull/188) · `8168cd59`。已保存工程和三个机位对照图，验证整船与 [S26.1 尾段试验罐](https://3d-studio-hazel.vercel.app/#models/starship-s26-1) 独立检索、六角孔、侧舱口、管线、霜层、六台发动机、场景放置和手机显示。1,411,636 个三角面，10.49 MiB。
- [x] 两款均已通过 CI、合并、生产部署和本机 Chrome 验收。正式站 GLB 与 WebP 的 SHA-256 及文件内容均与合并版本一致。参考影像与估算范围见 [SpaceX 建模记录](SPACEX.md)。
- [x] [第 16 飞模型](https://3d-studio-hazel.vercel.app/#models?q=IFT-16) 已发布至[星基地猛禽展厅 PR #217](https://github.com/firefighter-eric/3d-studio/pull/217)。镜头、装配位置与近似范围见[第 16 飞建模记录](STARSHIP_FLIGHT_16.md)。
- [x] [星舰双回收 · 第 16 飞](https://3d-studio-hazel.vercel.app/#animations/starship-flight-16) 已上线。升空、一级和二级返回共用同一画面，复用轨迹、模型和远景资源见[实时模型动画](../ANIMATIONS.md)。

## 待查证的候选型号

先对照已有模型核实资料和外形差异。下面是研究线索，不计入已确定的建模数量。

- [ ] **运载火箭与试验箭**。核对 [F9R Dev2](https://www.elonx.net/cancelled-spacex-projects-f9r-dev2-and-spaceport-america/) 的实物身份与公开图，查证十飞助推器 B16、S27 和星舰后续版本能否与现有条目区分。
- [ ] **历史方案**。比对 2016 年 ITS 加注船、HLS 配套加注船和轨道储存器，复查早期 Falcon 1、Falcon 9 和重型方案是否还有独立构型。
- [ ] **龙飞船**。查找 DragonLab 的独立外形资料，与一代货运龙飞船核对。
- [ ] **星链**。核对早期 MicroSat-1a/1b 申请图、V2 Mini 优化版和 V3 试验载荷，区分实物、历史设计和已收录版本。
- [ ] **已发布模型复核**。按当次飞行照片分别核查 S25/B9、S30/B12 热分离环的开孔排列和 B12 尾裙整流罩。地面试验件和回收后的照片仅作辅助。

## 续做资料

本地 `output/spacecraft/` 已被 Git 忽略，以下文件只保存在制作机上。

| 位置 | 内容 |
| --- | --- |
| `published.json` | 已上线模型的 PR、合并提交、部署和资源校验记录 |
| `super-heavy-landing-tank/` | TT20 的 Blender 工程、三组同机位对照图及浏览器验收截图 |
| `starship-s26/` | S26 的可编辑 Blender 工程、三组照片对照图、灰模和局部细节。原始机位参数在 `draft/reference.json`，正式源代码在 `scripts/spacecraft/` |
| `references/s26-*` | S26 的照片与视频参考帧 |

继续时按[项目建模流程](SPACEX.md#制作与复核)逐款验收，完成一款就单独开 PR、合并并按[发布流程](../RELEASE.md)核对正式站。外观估值和未证实的细节在各型号说明里标明。

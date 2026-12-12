# NVIDIA 硬件模型

[文档总览](../../docs/README.md) · [设计理念](../../docs/design/overview.md) · [统一资产规范](../../docs/ASSETS.md) · [制作工具配置](../../docs/DEVELOPMENT.md)

11 款独立 GLB：GB200 NVL72、GB300 NVL72、DGX B300、B300 SXM GPU、DGX Spark、DGX Station，以及 GTX 1080 Ti、RTX 2080 Ti、RTX 3090、RTX 4090、RTX 5090。全部为本项目依公开资料制作的外观重建，非 NVIDIA 官方 CAD。产品造型和商标属于 NVIDIA；不存在下载第三方模型后重新声明为原创的情况。

`products.ts` 保存型号、官方产品/技术来源与尺寸精度说明，每款资料核对日期见 `manifest.json`。NVL72 的拓扑参考官方用户指南；DGX B300 采用 10U、482.6 × 442 × 904.2 mm 外廓；Spark 采用 150 × 50.5 × 150 mm 外廓。接口、孔位、线缆及小型结构近似。B300 GPU 为封装结构示意。DGX Station 参考官网 X 形前脸展示图，非特定 OEM 机箱，尺寸为估算。

六款 GPU 使用 [Blender 建模脚本](../../scripts/build-gpu.py)，DGX Spark、DGX Station、DGX B300 与两款 NVL72 使用 [系统建模脚本](../../scripts/build-systems.py)。导出时按材质合并静态细节，同时保留机柜框架、托盘、冷却管线和前后面板等具名层级。下载文件采用米、Y 向上、正面朝 +Z、X/Z 居中、底部 Y=0。网页和场景按最长边归一化展示。动态 PBR 光照；未提供碰撞体或工程仿真。

五代 GeForce 使用 Founders Edition 公版造型。保留 1080 Ti 的涡轮与棱面外壳、2080 Ti 的同面双 13 叶风扇、3090 / 4090 的正反贯穿式散热，以及 5090 的双槽同面双风扇。鳍片、背板、PCIe 金手指、供电和显示接口均为三维结构，内部 PCB 与细节为示意。标称长宽见 `products.ts`，下载包围盒包含固定耳和接口，不能用于机箱装配验证。

GTX 1080 Ti 参考 [NVIDIA 发布图](https://www.nvidia.com/en-us/geforce/news/nvidia-geforce-gtx-1080-ti/) 和 HotHardware 正视图，重建银色切面、烟灰色透明窗、水平鳍片、离心涡轮和三角孔挡板。叶片曲率、螺钉位置、背板槽纹及不可见内部采用外观近似。

RTX 2080 Ti 参照 [NVIDIA 公版设计说明](https://www.nvidia.com/en-us/geforce/news/geforce-rtx-founders-graphics-card-breakdown/) 和 TechPowerUp 正反面照片。两组 13 叶轴流扇使用变桨距曲面，银色弧面端盖、黑色中段与背板分件制作。槽纹深度、扇叶弧度和散热器内部为近似。

RTX 3090 按 [NVIDIA 公版](https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3090-3090ti/) 和实物照片重建香槟色双环、正反两枚风扇、斜鳍阵列、桥接触点和三槽挡板。叶片型面、鳍片节距和短 PCB 轮廓为近似。

RTX 4090 参照 [NVIDIA Ada 公版](https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4090/) 与 ServeTheHome 的正面和挡板照片，重建七叶连环扇、分段排风窗、加宽钛色边框和带四个信号触点的供电座。风道与灯条为外观近似。

RTX 5090 参照 [NVIDIA Blackwell 公版](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5090/) 和 TechPowerUp 多角度拆解照片。双槽框架内分别制作两个同面进风口、弯曲贯通鳍片、三段板件和内倾供电插座。板件边缘、倾角与鳍片曲率为近似。

B300 SXM 参照 NVIDIA 技术博客《Inside NVIDIA Blackwell Ultra》的芯片与封装图和 GPU Hardware Supply 的 SXM 载板斜视图。采用裸芯展示，表现双芯粒、两侧共八组 HBM3e、镀金固定框与供电阵列。载板按 140 × 150 mm、总高约 15 mm 估算。接插件、通孔、元件数量、布线及芯粒纹样为说明性重建，不能用于装配或制造。

DGX Spark 参考 [NVIDIA 系统规格](https://docs.nvidia.com/dgx/dgx-spark/system-overview.html) 和 ServeTheHome 的正面、背面与底部照片。以不规则立体孔隙重建金属泡沫，分别制作镜面嵌件、底部脚垫、竖向 USB-C 与双高速端口。微孔形态、接口内部和局部圆角为外观近似。

DGX Station 依 [NVIDIA 展示版](https://www.nvidia.com/en-us/products/workstations/dgx-station/) 的宽高比例将机宽估为 160 mm。重建圆角包边、两段渐变宽度的横向百叶、圆弧交叉腰线和斜向型号字。背面参考塔式机箱常见布局，电源、扩展挡板和接口位置均为示意。

DGX B300 使用 [NVIDIA 用户指南](https://docs.nvidia.com/dgx/dgxb300-user-guide/introduction-to-dgxb300.html) 中的交流供电版。保留 10U 外廓、双排电源、20 个风扇模块、八个 OSFP 接口与八个 E1.S 抽屉。滤网使用程序生成的孔隙颜色和法线贴图，冲压深度、扇叶和端口内部为近似。

GB200 NVL72 按 [NVIDIA 机柜用户指南](https://docs.nvidia.com/dgx/dgxgb200-user-guide/hardware.html) 的正面图和背部拆解图搭建。十层计算、九层交换、八层计算托盘自上而下排列。上下各四层电源，顶部两台管理交换机。背部敞开展示液冷分支和铜缆盒，柜体尺寸、紧固件及管线弯曲半径为估算。

GB300 NVL72 依同一手册的 DGX GB300 选项卡重建。与 GB200 共用机架、托盘层距和供电框架，分别建模左侧通风区、光滑交换托盘盖板与底部 FD83 接头。接头为未接软管的展示状态，直径、锁套和背部线缆走向为近似。

Blender 脚本以毫米建模，在 `output/nvidia/<型号 ID>.blend` 保留可编辑部件和布尔切削工具。再次导出会覆盖同名文件，手工修改请另存。可用 `BLENDER_PATH` 指定可执行程序，已用 Blender 5.2.1 验证。

```sh
npm run models:nvidia
npm run test:nvidia
npm run models:nvidia:previews
# 可只重建指定型号，保留其他型号的文件和 manifest 记录：
npm run models:nvidia -- nvidia-rtx-5090
npm run models:nvidia:previews -- nvidia-rtx-5090
```

`manifest.json` 记录最终字节数、SHA-256、解码后的几何数量和实际包围盒。贴图是本项目生成的文字与金属纹理，内嵌于 GLB。Draco 解码器随项目保存在 `public/vendor/draco/`，不依赖外部 CDN。每个文件预算 2 MiB、40 个 draw calls、30 万三角面。

缩略图由 Blender Cycles 渲染，输出为 `public/models/nvidia/*.webp`，与查看器使用同一份 GLB。模型变更后需重新导出、测试并渲染缩略图。

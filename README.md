# 罗田县第一中学 · 凤山老校区三维数字校园（~2024 外观）

基于公开卫星影像、航拍画面与校园实拍参考，使用 **Python + Blender 5.2 (`bpy`)** 程序化构建的 **湖北省黄冈市罗田县第一中学（凤山老校区）** 高辨识度三维数字校园工程，包含：

- **可自由行走的 WebGL 第一人称三维漫游网页**（支持鸟瞰、17 个预设机位、`WASD` 自由漫游、日间/夕阳切换与飘落树叶花瓣）
- **可编辑 Blender 工程（`Luotian_v4.blend`）**（按建筑、操场、庭院、树木、地形分组，内置 10 条 30fps 宣传片相机轨迹与目标点 `Empty`）
- **通用 glTF 2.0 三维模型（`Luotian_v4.glb`）**（可直接导入 Blender / Three.js / Unity / Unreal Engine）
- **4K 30fps 宣传片动态光影渲染管线（`work/film/`）**（ModernGL + GLSL：线框建模显现、晴雨/夕阳动态太阳与 16 采样柔化阴影、实时流云地面投影、平面湿面反光、体积丁达尔光柱）

> **在线体验三维漫游（GitHub Pages）**：[https://ych001electr.github.io/luotian-no1-high-school-3d/](https://ych001electr.github.io/luotian-no1-high-school-3d/)  
> （页面内嵌离线模型约 14.9 MB，首次打开需等待数秒解压加载；推荐使用桌面版 Chrome / Edge。）

---

## 实景建模预览

| 全校鸟瞰（Cycles 光追） | 老校门与双侧上坡 |
| :---: | :---: |
| ![全校鸟瞰](outputs/Overview.jpg) | ![老校门](outputs/Gate.jpg) |

| 街拍同视角 · 浅灰二层斜坡与科技楼 | 科技楼北楼二层平台、六层高巨树与车位 |
| :---: | :---: |
| ![浅灰斜坡与科技楼](outputs/Street_ramp.jpg) | ![北楼平台巨树](outputs/North_platform_tree.jpg) |

| 东北单排树同心弯道与水庭俯视 | 报告厅平台远眺操场与夕阳塔山 |
| :---: | :---: |
| ![东北弯道俯视](outputs/NE_curve_top.jpg) | ![夕阳塔山](outputs/Sunset_Tashan.jpg) |

### 宣传片动态光影与首镜建模显现效果（OpenGL 4K 渲染截帧）

| 首镜 · 线框轮廓 | 首镜 · 晴朗日光 | 首镜 · 落日夕阳 |
| :---: | :---: | :---: |
| ![线框轮廓](outputs/Promo/preview/01_Yifu_sunlight_23.jpg) | ![晴朗日光](outputs/Promo/preview/01_Yifu_sunlight_246.jpg) | ![金色夕阳](outputs/Promo/preview/01_Yifu_sunlight_700.jpg) |

| 林荫弯道 · 湿面反射与路灯微光 | 远眺塔山 · 体积光柱与夕阳 | 曲折木桥 · 水面实时倒影与玉石留止 |
| :---: | :---: | :---: |
| ![林荫弯道夕阳](outputs/Promo/preview/04_Avenue_sunset.jpg) | ![夕阳塔山截帧](outputs/Promo/preview/07_Tashan_sunset.jpg) | ![木桥倒影](outputs/Promo/preview/10_Bridge_sunset.jpg) |

---

## 交付文件说明

为控制仓库体积，**4K 视频成片（约 3 GB）与本地便携运行库未上传至 Git**，但全部源码、着色器与最新 v4 三维资产均完整收录：

| 路径 | 体积 | 说明 |
| --- | --- | --- |
| [`outputs/Luotian_FPS_v4.html`](outputs/Luotian_FPS_v4.html) | 14.9 MB | 离线单文件 WebGL 交互校园漫游页（双击即开，含 17 机位与步行导航网格） |
| [`outputs/Luotian_v4.blend`](outputs/Luotian_v4.blend) | 20.0 MB | Blender 5.2 可编辑工程（657 个对象，含集合 `21 ｜ 宣传片十镜运镜`） |
| [`outputs/Luotian_v4.glb`](outputs/Luotian_v4.glb) | 25.9 MB | 通用 glTF 2.0 三维模型（含顶点色渐变 360° 地形与实例化全精模乔木） |
| [`outputs/*.jpg`](outputs/) | ~10.8 MB | 22 张 Blender Cycles 高清多视角核验渲染图 |
| [`work/`](work/) | ~0.8 MB | 模块化 Blender 建模脚本、导航网格烘焙器与网页打包工具 |
| [`work/film/`](work/film/) | ~0.1 MB | 10 镜运镜定义、GLSL 动态光影着色器、Blender 相机烘焙与动画校验脚本 |

---

## 目录结构

```text
.
├── index.html                  # GitHub Pages 入口，自动跳转至 Luotian_FPS_v4.html
├── outputs/
│   ├── Luotian_FPS_v4.html     # 最新离线交互漫游网页
│   ├── Luotian_v4.blend        # 最新可编辑 Blender 工程（含 10 条 30fps 相机轨迹）
│   ├── Luotian_v4.glb          # 最新 glTF 2.0 模型
│   ├── *.jpg                   # Cycles 多视角渲染预览图
│   └── Promo/preview/*.jpg     # 宣传片动态光影关键帧预览
└── work/
    ├── campus.py               # 总构建入口：依次调用 16 个场景模块生成 .blend 与 .glb
    ├── site.py / field.py / buildings.py / garden.py / extra.py
    ├── details.py / polish.py / gate3.py / hall.py / terrace.py
    ├── perimeter.py / east.py / cliff.py / horizon.py / forest.py
    ├── surface.py / finish.py / glb.py
    ├── bake.py                 # 由 GLB 烘焙 0.1m 精度可行走高度图 nav.bin
    ├── checkwalk.py            # 自动化全路线通行性校验
    ├── pack.py / walk.html     # 打包离线单文件 Three.js 漫游网页
    ├── render2.py              # Blender Cycles OptiX 多机位静帧渲染
    └── film/
        ├── shots.py            # 10 条宣传片贝塞尔相机轨迹、焦距与太阳/天气参数
        ├── render.py           # ModernGL 4K 30fps 离线视频渲染器（NVENC 输出）
        ├── common.glsl / scene.vert / scene.frag / post.frag / wind.vert / wind.frag
        ├── bake_blender_cams.py# 将 10 条运镜写入 Luotian_v4.blend 并做逐帧动画校验
        ├── check.py            # 1080p 预览生成、关键帧抽图与零停帧核验
        ├── build_gallery.py    # 生成离线双版本同屏选片页
        ├── score.py            # 60 秒原创钢琴/弦乐/雨声立体声配乐合成脚本
        └── motion_inspection.json # 全部 10 镜共 3,000 帧 Blender 动画状态校验报告
```

---

## 本地复现与二次编辑

### 1. 环境依赖（Python 3.11–3.13）

```bash
pip install bpy numpy scipy pillow opencv-python numba moderngl imageio-ffmpeg
```

> 建模文字牌匾调用 Windows 系统字体（`simhei.ttf`、`simkai.ttf`、`STLITI.TTF`）；在非 Windows 系统构建时请在 `work/campus.py` 中替换为对应中文字体路径。

### 2. 重新生成三维模型与漫游网页

```bash
python work/campus.py                    # 生成 outputs/Luotian_v4.blend 与 outputs/Luotian_v4.glb
python work/bake.py                      # 烘焙可行走高度图 work/nav.bin
python work/checkwalk.py                 # 校验全校坡道、台阶、木桥通行性
python work/pack.py                      # 打包 outputs/Luotian_FPS_v4.html
python work/film/bake_blender_cams.py    # 写入 10 条 30fps 相机轨迹并校验 3,000 帧精度
```

### 3. 本地重新渲染 4K 宣传片（需支持 OpenGL 4.3 + NVIDIA NVENC）

```bash
python work/film/render.py sunlight 1    # 首镜 24s 无雨无雾·日光转夕阳 4K
python work/film/render.py both          # 批量渲染 01 晴雨版 + 02~10 日光/夕阳双版共 19 条 4K
python work/film/check.py                # 生成 1080p 轻量预览与零停帧检测
python work/film/build_gallery.py        # 生成 outputs/Promo/选片对照.html
```

---

## 建模范围与精度说明

- **时间基准**：约 2024 年前后的罗田一中凤山老校区外观。
- **还原范围**：仅建室外建筑立面、运动场、水庭景观、地形高差与远景塔山/罗田县城天际线，暂不包含室内空间。
- **尺寸与高差**：足球场白线约 `50 × 69.5 m`（据高分卫星图校准）；各台地标高（街道 `-2.40 m`、操场 `±0.00 m`、北侧停车平台与水庭 `+1.50 m`、科技楼地坪 `+3.85 m`、逸夫楼 `+4.40 m`、二层平台 `+4.76 m`、报告厅 `+6.13 m`、北楼二层平台 `+7.35 m`）为结合多角度照片推估的视觉还原比例，未达到测绘级精度。

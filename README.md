# ftk的大肥鱼 · Neuro-sama Fan Model v1.0 · Rig v6

> **非官方 · 非商业同人作品 / Unofficial, non-commercial fan work**
>
> **Neuro-sama © Vedal987.** 原角色设计署名 Anny（@annytf）。本仓库与 Vedal、Neuro-sama 官方团队及 Anny 没有关联，也未获其背书。这是粉丝自建的独立 Blender 同人模型，不是官方模型、官方 Live2D 或官方授权的商用素材。

**当前推荐主模型：[`models/Neuro-sama_Fan_Rig_v6.blend`](models/Neuro-sama_Fan_Rig_v6.blend)** — 发布名 **Neuro-sama Fan Model v1.0**，内部版本 **v6 / R62**，由用户提供的独立分享副本验证后发布。早先的 R45 系列保留为 legacy。

## v1.0 / Rig v6 模型

| 项目 | 已实测数值 |
|---|---:|
| 文件大小 | 40,859,355 字节（约 40.86 MB） |
| SHA-256 | `798a850f6be6369472c980f5f554cdcb707031a2a22901789431db1192ee0e35` |
| 骨架 | 1 套，**687 根骨骼** |
| 形态键点（含各 basis） | **1,513**，分布在 210 个 Shape Key 数据块 |
| 材质 | **69** |
| 预设动作 | **7**：Rest、Hello、Joy、Focus、Listen、Quiet、Surprise |
| 相机 | 6 台正交棚拍相机 |
| 网格 | 600 个 Mesh 数据块；对象合计 1,163（851 Mesh / 305 Empty / 1 Armature / 6 Camera） |
| 集合 | 27 |
| 保存环境 | Blender 5.4 Alpha · Cycles · Standard |
| 数据保留策略 | 原始 v6 分享副本逐字节复制，未修改 `.blend` |

**v6 相比 R45 的价值：**这是目前最完整的独立角色模型。它保留已定稿的脸型、下颌、三渲二材质和表情接口，并加入更完整的水下角色绑定：足部 IK 控制、膝极向、裙褶随抬腿补偿、腕/前臂扭转、胸腰髋细控制、发束与衣料骨架。内置 **`RIPTIDE · 绑定说明`** 与 **`NEURO GUIDE · 使用说明`** 两个文本块，打开后可直接阅读。大幅动作、长发、衣摆、袖口仍需手动检查；没有自动布料、碰撞或口型同步。

### 公开前独立验收

使用 Blender 5.4.0 Alpha 在 `--factory-startup --disable-autoexec` 只读模式重新打开分享副本，实际读到：

- 1 个 armature，687 bones；210 个 Shape Key 数据块，共 1513 个键点（包括每个 basis）；69 materials；7 actions；6 cameras。
- `bpy.data.images == []`、fonts 空、sounds 空、movieclips 空、libraries 空：**没有打包或外部图像/音频/字体/链接库**。
- 两个嵌入文本只读说明，`use_module=false`；75 条 driver 表达式是角色变形数学，不是可执行 Python 模块。
- 原生二进制扫描未发现个人路径、API Key、GitHub Token 或 URL；模型已由原生 `.blend` 自包含。
- v6 分享副本的 SHA-256 为上方 `798a…0e35`；GitHub 最终文件由仓库 Actions 拼接分片后按该摘要校验，应该逐字节相同。

验收工具：[`tools/validate_v6.py`](tools/validate_v6.py)。它只读打开工程并核对上面的 v6 数值和资源清洁状态。

### v6 快速使用

1. 下载或 `git clone` 仓库，用 Blender 5.4 兼容版本打开 [`models/Neuro-sama_Fan_Rig_v6.blend`](models/Neuro-sama_Fan_Rig_v6.blend)。
2. 默认是静置角色，按 **F12** 可从正面棚拍机位渲染。材质预览首次会编译着色器，最终色彩以 Cycles 为准。
3. 表情：选 `NEURO • Pose & expression`，在对象属性 → 自定义属性里调 Blink、Look、Smile、Pensive、Joy、Parted、Cuff；双向衣料/头发属性范围 −1 到 1。数值可插关键帧。
4. 七个姿态在摄影表的动作编辑器里选择：`00 Rest`、`01 Hello`、`02 Joy`、`03 Focus`、`04 Listen`、`05 Quiet`、`06 Surprise`。修改前请另存。
5. 使用新骨架时先读内置 `RIPTIDE · 绑定说明`：足部 `Follow` 从0到1，`Pleats`控制裙褶补偿，腕/手局部Y轴扭转，发束/衣料控制与 Flow 骨保留；保留骨架原始缩放。

## Legacy：R45 系列

R45 是 2026-12-22 定稿的独立角色基础版，继续保留用于对照与旧场景复现。不要把它当成最新绑定。

| 文件 | 内容 | 动作数 |
|---|---|---:|
| [`models/Neuro_Sculta_Profile.blend`](models/Neuro_Sculta_Profile.blend) | R45 静置母版；580 网格、59 骨、66 材质、6 相机 | 7 |
| [`models/Neuro_Sculta_Profile_Turntable.blend`](models/Neuro_Sculta_Profile_Turntable.blend) | R45 全周转台，第 1–360 帧 | 8 |
| [`models/Neuro_Sculta_Profile_Motion.blend`](models/Neuro_Sculta_Profile_Motion.blend) | R45 表情/视线/发束演示，第 1–120 帧 | 9 |

R45 公开副本制作时删除了原私有工程内打包的第三方原画参考图、三个参考 Empty 和空的参考集合，原私有工程没有覆盖。R45 的三份公开 `.blend` 无图片、字体、音频、外链库。

**预览说明：** `previews/` 下现有的肖像、三视图、表情、灰模、转台和动作视频是 **R45 历史版的模型自渲染**，不是 v6 的新渲染；v6 本次发布只有经核验的原生 `.blend` 与文档，没有把旧图冒充新绑定实拍。

| 肖像（R45） | 全身三视图（R45） |
|---|---|
| [![R45 肖像](previews/Portrait.png)](previews/Portrait.png) | [![R45 全身三视图](previews/Character.png)](previews/Character.png) |

## 公开发布物与安全清理

- **v6：**用户提供独立分享副本，声明已移除内嵌参考原画。本仓库发布前独立重开得到 `images=[]`，文件内嵌指南写明“非官方同人模型，已移除原始参考图”“水下舞台、音乐和原画不在本文件中”。发布流程按 SHA-256 核验发布的二进制。
- **R45：**原始工程确实包含官方参考原画；公开发布前已从三份副本中删除，并对模型、动画和资源进行重开验证。
- 本仓库不包含：官方插画、原画参考、音乐、歌词、MV 成片、第三方字体、水印或私人工程路径。
- 共享副本的哈希：v6 `798a850f…0e35`；R45 清理版见 [`SHA256SUMS.txt`](SHA256SUMS.txt)。
- 发布过程中由 GitHub Actions 在 Ubuntu 上按顺序拼接分片、校验 SHA-256、清理临时分片并提交最终二进制；校验文件覆盖最终发布的常规文件。

## 许可、署名与使用边界

除非文件另有说明，本仓库中由贡献者原创的模型表达、预览、文档与脚本采用 **[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)**（`CC BY-NC-SA 4.0`，见 [`LICENSE`](LICENSE)）。

你可以复制、分享、改编，但必须：

1. **署名**：保留项目名称/链接、贡献者和第三方署名，并说明修改；
2. **非商业**：不得用于商业营利、付费素材包、付费生成服务或商业广告；
3. **相同方式共享**：改编贡献以同一许可发布；
4. **不得暗示官方背书**：不能称它为官方模型或声称 Vedal / Neuro-sama 团队 / 原角色设计者批准了你的用途。

建议署名：

> “Neuro-sama Fan Model v1.0 · Rig v6” — unofficial non-commercial fan model by the repository contributors. Neuro-sama © Vedal987; original character design by Anny (@annytf). Licensed CC BY-NC-SA 4.0. Public v6 copy was independently checked for removed third-party reference artwork; R45 predecessor is retained separately.

**关于角色设计授权范围：** 本仓库只许可贡献者对自己原创表达所拥有的权利，**没有、也不能替代** Neuro-sama 角色、名称、标志、官方形象、原插画、音乐或配音等第三方权利的授权。我们在发布前没有获得或声称存在 Vedal/Anny 的明示许可；项目按非官方、非商业同人作品发布。不同法域对角色形象同人创作的规则不同；商业使用、规模分发、冒用官方或参赛/品牌宣传前，请自行取得权利人的授权。任何权利人如认为某内容不妥，请通过 issue 联系以尽快更正或下架。

详见 [`NOTICE.md`](NOTICE.md)、[`RELEASE_V1.0.md`](RELEASE_V1.0.md) 与 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

## 校验与参与

```powershell
# 1) 校验发布文件精确字节（SHA-256）
python tools/check_hashes.py

# 2) 只读检查 v6 主模型（Blender 5.4）
blender --background --factory-startup --disable-autoexec models/Neuro-sama_Fan_Rig_v6.blend --python tools/validate_v6.py

# 3) 可选：只读检查 R45 legacy 三件
blender --background --factory-startup --disable-autoexec models/Neuro_Sculta_Profile.blend --python tools/validate_blend.py
```

欢迎 issue 与改进，但不要上传官方原画、其他作者的插画、受版权保护的音频/字体、私人数据或未经授权的模型，不要声称本仓库是官方。提交贡献即表示你同意以 `CC BY-NC-SA 4.0` 贡献并确认你有权贡献该内容。

## English summary

This is an **unofficial, non-commercial Neuro-sama fan 3D model**. **Version 1.0 uses internal Rig v6 (R62)**: a 40.86 MB self-contained Blender 5.4 `.blend` with **687 bones, 1,513 shape-key points including bases, 69 materials, seven preset poses and six cameras**. Independent pre-release inspection found no images, sounds, fonts, movie clips or linked libraries. The user-supplied v6 copy was byte-verified and copied unchanged; its SHA-256 is `798a850f6be6369472c980f5f554cdcb707031a2a22901789431db1192ee0e35`. R45 is retained as the legacy predecessor.

Contributions are licensed **CC BY-NC-SA 4.0**, subject to third-party rights. Neuro-sama © Vedal987; original character design credit Anny (@annytf). This is not official, not endorsed, and no authorization from the rights holders is claimed. No commercial use; no rights to the underlying character or third-party material are granted. See [`NOTICE.md`](NOTICE.md), [`RELEASE_V1.0.md`](RELEASE_V1.0.md) and [`LICENSE`](LICENSE). Blender is a trademark of the Blender Foundation and is not bundled. No warranty; use at your own risk.

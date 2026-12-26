# Neuro-sama Fan 3D Model · R45

> **非官方 · 非商业同人作品 / Unofficial, non-commercial fan work**
>
> **Neuro-sama © Vedal987.** 角色设计署名 Anny（@annytf）。本仓库与 Vedal、Neuro-sama 官方团队及 Anny 没有关联，也未获其背书。这是一个由粉丝从零制作的独立 Blender 角色模型，不是官方模型或 Live2D 素材。

[![角色肖像](previews/Portrait.png)](previews/Portrait.png)

## 这个仓库是什么

R45 是一个可直接用 Blender 打开、编辑和渲染的 Neuro-sama 同人三维角色模型。它把三渲二材质、骨骼、表情控制和七个姿态预设保存在工程内，不依赖外部贴图或脚本来显示。

本仓库是 **2026-12-22 定稿的独立角色模型**，不包含后续整段 MV 动画工程、原曲、歌词、视频片段、官方原画或第三方素材。

### 模型概览

| 项目 | 数值 |
|---|---:|
| 公开副本对象数 | 589 |
| 网格数据块 | 580 |
| 骨架 | 1 套，59 根骨骼 |
| 材质 | 66 |
| 相机 | 6 台 |
| 表情/服饰滑块 | 10 个 |
| 姿态预设 | 7 个单帧动作 |
| 测试环境 | Blender 5.4.0 Alpha · Cycles · Standard |

材质以程序化节点和顶点色为主。公开版不包含任何图像贴图、字体、音频片段或外部链接库。它使用 Blender 5.4 系列保存；其它 Blender 版本未经测试。

## 下载与打开

1. 点击仓库绿色 **Code → Download ZIP**，或 `git clone` 本仓库。
2. 用 **Blender 5.4 或更新的兼容版本**打开 [`models/Neuro_Sculta_Profile.blend`](models/Neuro_Sculta_Profile.blend)。
3. 打开后默认是正面定稿机位；按 **F12** 可重新渲染透明的正面角色图。首次切到材质预览需要编译着色器。

三个工程：

| 文件 | 内容 | 动作数 |
|---|---|---:|
| [`models/Neuro_Sculta_Profile.blend`](models/Neuro_Sculta_Profile.blend) | 静置母版；默认正面机位，适合编辑、摆姿和渲染 | 7 |
| [`models/Neuro_Sculta_Profile_Turntable.blend`](models/Neuro_Sculta_Profile_Turntable.blend) | 全周转台；第 1–360 帧相机每帧转 1° | 8 |
| [`models/Neuro_Sculta_Profile_Motion.blend`](models/Neuro_Sculta_Profile_Motion.blend) | 转头、视线、开口、眨眼、微笑和发束跟随演示；第 1–120 帧 | 9 |

每个 `.blend` 内还有名为 `NEURO GUIDE · 公开版说明` 的内嵌文本。

## 预览

| 肖像 | 全身三视图 |
|---|---|
| [![肖像](previews/Portrait.png)](previews/Portrait.png) | [![全身三视图](previews/Character.png)](previews/Character.png) |

| 表情与姿态预设 | 侧面轮廓 |
|---|---|
| [![表情预设](previews/Expressions.png)](previews/Expressions.png) | [![侧面](previews/Profile.png)](previews/Profile.png) |

其它文件：

- [灰模](previews/Clay.png)
- [无声转台视频](previews/Neuro_Sculta_Profile_Turntable.mp4)（1440×1440，60 fps）
- [无声表情演示](previews/Neuro_Sculta_Profile_Motion.mp4)（1200×1200，60 fps）

所有预览都是这个自建同人模型的渲染图；预览中的角色形象权利仍属于原权利人。

## 编辑角色

### 集合与移动

在 **NEURO-SAMA** 主集合里按造型部位组织：眼睛、头发、头饰、制服、裙褶、开衫、长袜、鞋、袖子、蝴蝶结、徽章、手和描线等。要整体移动角色，使用 `Neuro | MODEL` 根对象，不建议逐个移动零件。

### 表情与服饰控制

选中对象 **`NEURO • Pose & expression`**，在 **对象属性 → 自定义属性** 中调整。默认值全部为 0；`Look.X / Look.Y` 范围为 −1 到 1，正值分别朝画面右侧和上方。

| 属性 | 作用 |
|---|---|
| `Blink.L` / `Blink.R` | 角色自身左眼 / 右眼闭合 |
| `Look.X` / `Look.Y` | 左右、上下视线；闭眼时视线自动收束 |
| `Smile` | 微笑 |
| `Pensive` | 皱眉/思考 |
| `Joy` | 笑眼并张嘴 |
| `Parted` | 自然张口 |
| `Cuff.L` / `Cuff.R` | 提起对应袖口，便于检查手部 |

这些属性可以插关键帧。眼睛各层是曲面，开合由形态键驱动；手指与掌心为连续网格；发丝、针脚和配饰为独立细件。可在部件的 Ink 修改器中调线宽。

### 姿态、骨架与动作

选中骨架并切到姿态模式，在视口右上角开启叠加层显示骨骼。三个工程默认不一定正在播放某个动作；要选择预设，切到 **Dope Sheet → Action Editor**，或者用摄影表设置。七个单帧动作为：

1. `00 · Rest / 默认站姿`
2. `01 · Hello / 抬手眨眼`
3. `02 · Joy / 开口笑`
4. `03 · Focus / 认真`
5. `04 · Listen / 侧眸`
6. `05 · Quiet / 垂睫`
7. `06 · Surprise / 抬眼`

要恢复自由摆姿，先应用 `00 · Rest`，再解除 Action 关联；原动作数据仍保留。动作同时存有骨骼和对象自定义属性的关键帧。修改前请另存。

### 材质与渲染

色彩、线稿和局部空气感阴影在材质节点与顶点色里。可在材质节点中调色阶、Tint 和 Air。侧唇线使用头骨局部坐标和观察方向；若大幅改嘴或缩放头部，需要复核 `Lip line` 相关节点。Cycles 的最终渲染最能代表三渲二效果；实体模式与材质预览的观感可能不同。

## 已知范围与限制

- 躯干、四肢、十指、呆毛与发束采用手动 FK；不是游戏级 IK 绑定，也没有面捕或即时口型同步。
- 大幅动作时，长发、衣摆、袖口和手部可能需要逐镜手动调整；**没有自动布料、碰撞或自动纠正**。
- 模型面向 Blender 工程与渲染，不是已优化的游戏引擎资产；没有提供 FBX/USD/带完整绑定的 glTF 导出，也没有 Unity/Unreal 验证。
- 「正面与下颌定稿」「七个姿态可用」和「静置渲染」经过制作时的检查；未承诺任意极端姿势、实时性能、所有 Blender 版本或所有导出器兼容。
- 这不是可商用的官方角色授权，详见下方许可。

## 公开版清理说明 / Provenance

开发时的原始 R45 `.blend` 内打包了一张 3808×1632 的官方原画参考图，以及三个用来显示该参考图的 Empty 对象和 `03 • ORIGINAL DESIGN` 集合。**这些第三方参考素材没有包含在本仓库中。**

公开副本的清理只涉及参考素材：

- 删除三个参考显示 Empty 和空的 `ORIGINAL DESIGN` 集合（592 → 589 objects）；
- 删除打包的参考图，更新内嵌说明；
- 重新保存并用 Blender 重新打开核验：图像、字体、声音、影片片段、外链库均为空；
- 模型、材质、骨骼、形态键、动作、相机与自建预览均未重做。

原始私有工程没有被覆盖。公开副本的 `.blend` 文件哈希与私有工程不同，文件级 SHA‑256 见 [`SHA256SUMS.txt`](SHA256SUMS.txt)。

本仓库只开源**自建模型文件与相关文档**；没有附带程序化建模、Sculta 头模制作或整段 MV 的生成管线。

## 许可与署名

除另有说明外，本仓库中由作者原创的模型表达、预览、文档与脚本采用 **[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)**（`CC BY-NC-SA 4.0`，见 [`LICENSE`](LICENSE)）。

这表示你可以复制、分享和改编，但必须：

1. **署名**：保留本项目的名称/链接、原作者与以下第三方署名，并说明是否修改；
2. **非商业**：不得直接用于商业营利，包括售卖模型、付费素材包、商业广告或商业产品；
3. **相同方式共享**：改编后的模型须以同一许可发布，不得附加限制他人权利的条款；
4. **不得暗示官方背书**：不得把本模型称为官方素材，不得声称 Vedal、Neuro-sama 官方团队或原画师批准了你的用途。

建议的署名：

> “Neuro-sama Fan 3D Model · R45” — an unofficial fan model by the repository contributors. Neuro-sama © Vedal987; original character design by Anny (@annytf). Licensed CC BY-NC-SA 4.0. Changes: third-party reference art was removed from the public Blender files; a derivative must state its own changes.

**许可边界：** 上述许可只适用于作者对自己原创表达所拥有的权利。它**不授予** Neuro-sama 角色、名称、标志、官方原画、已授权配音或其它第三方权利，也不代替权利人的许可。官方原画和第三方插画没有随仓库再分发。若你想商用或超出同人规范使用，需要另行取得的相应许可不由本仓库作出。

完整署名与限制见 [`NOTICE.md`](NOTICE.md)。如果你再分发或改编，请保留该文件。

## 校验与参与

```powershell
# 1) 文件完整性（任选 Python 3；不需要安装依赖）
python tools/check_hashes.py

# 2) 在 Blender 中检查公开工程（Blender 5.4）
blender --background --factory-startup --disable-autoexec models/Neuro_Sculta_Profile.blend --python tools/validate_blend.py
```

欢迎提交问题和改进，但请不要上传官方原画、其他作者的插画、受版权保护的音频/字体，或声称本仓库是官方发布。提交贡献即表示你同意以 `CC BY-NC-SA 4.0` 贡献并确认你有权贡献该内容。详见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

## English summary

This is an **unofficial, non-commercial fan-made Neuro-sama 3D fan model (R45)** for Blender. The repository includes three editable `.blend` projects: a resting master, a 360-frame turntable and a 120-frame motion demo. It includes self-rendered previews, documentation and integrity tools. The public files were sanitized: a packed third-party reference illustration and its display empties were removed. The model opens without external scripts or image textures.

Original model/author contributions here are licensed under **CC BY-NC-SA 4.0**. Neuro-sama is © Vedal987; original character design credit: Anny (@annytf). This project is not affiliated with or endorsed by them. The license grants no rights to the underlying character or third-party material. Do not commercialize, claim official status, or redistribute without attribution, the same license and an indication of changes.

See [`NOTICE.md`](NOTICE.md), [`LICENSE`](LICENSE) and [`CONTRIBUTING.md`](CONTRIBUTING.md). Blender is a trademark of the Blender Foundation; it is not bundled here. No warranty; use at your own risk.

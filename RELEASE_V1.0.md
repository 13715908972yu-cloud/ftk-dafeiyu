# Neuro-sama Fan Model v1.0 — Rig v6 (R62)

发布名：**Neuro-sama Fan Model v1.0**

内部模型版本：**v6 / R62 · 水下造型独立绑定版**

状态：**非官方、非商业同人模型；公开源文件/模型**。不是 Vedal、Neuro-sama 团队或 Anny 的官方发布，也没有声称已取得权利人的明示授权。

## 主发布物

`models/Neuro-sama_Fan_Rig_v6.blend`

| 项 | 实测值 |
|---|---:|
| 字节数 | 40,859,355 |
| SHA-256 | `798a850f6be6369472c980f5f554cdcb707031a2a22901789431db1192ee0e35` |
| Blender | 5.4.0 Alpha（用户验证可独立打开；本仓库再次只读验收） |
| 对象 | 1163（851 Mesh / 305 Empty / 1 Armature / 6 Camera） |
| 网格数据块 | 600 |
| 骨骼 | 687，1 个 armature |
| 形态键点 | 1513（含 210 个各 Shape Key 数据块的 basis） |
| 材质 | 69 |
| 动作 | 7 个预设姿态：Rest / Hello / Joy / Focus / Listen / Quiet / Surprise |
| 相机 | 6 台 |
| 集合 | 27 |
| 图片 / 字体 / 声音 / 影片 | 0 / 0 / 0 / 0 |
| 外部库 | 0 |
| 内嵌文档 | `NEURO GUIDE · 使用说明`、`RIPTIDE · 绑定说明` |
| Driver 表达式 | 75 条，均为角色变形数学 |

## 相对 R45 的变化

- 保留 R45 已经认可的脸、颈长、五官和三渲二方向，以更完整的水下 Rig v6 取代 R45 的简化绑定。
- 绑定数由 59 骨提升到 **687 骨**，由单一基础角色扩展到含足部 IK、膝极向、衣料/裙褶补偿、腕/前臂扭转及更多 Flow 发束控制。
- 保留七个预设姿态及表情/衣着的对象自定义属性；使用前请读内置 **RIPTIDE · 绑定说明**。
- 仍不是游戏级万能绑定：无自动布料、自动碰撞或口型匹配；大动作需检查接触和穿插，保留原始骨架缩放。
- v1.0 为内部 v6 的公开命名；原来 R62 是动画制作修订号，不是另外的公开版本号。

## 来源、清理与验收

用户提供了已整理的水下角色独立副本。它在制作时已移除原始内嵌参考原画；本次发布前另行在 Blender `--factory-startup --disable-autoexec` 下只读重开并独立验收：

1. 检查所有数据块，实际数值与上表相符。
2. 图片、字体、声音、影片、外部库均为空，无外部下载依赖。
3. 两个内嵌文本都是文档，不是可执行注册模块。
4. 指南明确写明“此为非官方同人模型，已移除原始参考图”“本文件只包含独立角色和检查用的棚拍环境……水下舞台、音乐和原画不在本文件中”。
5. 检查二进制中未发现个人路径、API Key、GitHub Token 或链接。
6. 上传时将原始文件逐字节拆分；Actions 重组后以 SHA-256 对照原分享副本摘要，只有完全一致才提交。

R45 三件旧版继续保留于 `models/Neuro_Sculta_Profile*.blend`，作为早期独立模型对照。`previews/` 是 R45 的自渲染历史预览，不当作 Rig v6 的新渲染。

## 复验

```powershell
python tools/check_hashes.py
blender --background --factory-startup --disable-autoexec models/Neuro-sama_Fan_Rig_v6.blend --python tools/validate_v6.py
```

## 许可与角色设计授权范围

贡献者的原创内容继续采用 **CC BY-NC-SA 4.0**：署名、非商业、相同方式共享。该许可只覆盖贡献者有权许可的原创表达，不包含 Neuro-sama 角色、形象、名称、官方原画、音乐、配音等第三方权利。

Neuro-sama © Vedal987；角色设计署名 Anny（@annytf）。本项目未声称获得官方或原设计者的特别授权，不暗示背书。公开可读的源代码/模型不等于商业使用授权；如需商业利用、官方冒充、规模化分发或受委托制作，请先向相应权利人取得许可。权利人如认为发布不妥，可通过仓库 issue 联系更正或下架。

完整条款：[README.md](README.md)、[NOTICE.md](NOTICE.md)、[LICENSE](LICENSE)。

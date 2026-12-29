# VTuberTailor｜從一張立繪到可動角色

給想把角色帶進 **Live2D Cubism Editor** 和 **VTube Studio** 的創作者。這套 Codex Skill 整理了拆件、補畫、綁定與實機驗收的做法，並提供疊圖、網格檢查和打包工具。可從單張立繪開始，也能接手既有工程。

| 全身原圖 | 臉部設計 | 早期模型的離線渲染 |
| --- | --- | --- |
| <img src="assets/examples/source-reference-transparent.png" alt="角色全身" height="250"> | <img src="assets/examples/approved-portrait.png" alt="五官與髮型基準" height="250"> | <img src="assets/examples/finished-r32.png" alt="早期模型 r32 的 Core 與圖集渲染" height="250"> |

## 從哪裡開始

- [安裝與指令](references/getting-started.md) · [Skill 工作流程](SKILL.md) · [VTube Studio 交付](references/migration-and-vts.md)
- [大角度轉頭的踩坑筆記](references/large-angle-turns.md) · [表情、全身與衣物物理](references/cubism-rigging.md) · [逐幀檢查工具](references/garment-check.md)

我們參考過幾套開源流程，套到這個角色時，轉到三分之四側臉還是會拉長脖子、露出浮髮。後來固定頸根，讓臉緣和五官各走不同的弧線，再逐幀檢查連快要透明的補片，才讓她能自然轉回正面。踩坑筆記記下了定位問題的方法。

引擎改自 PuppetLoom，採 [AGPL-3.0-or-later](LICENSE)。[三張示例](assets/examples/README.md)與第三方 SDK 另有[使用條件](NOTICE.md)。角色工程與個人設定留在本機。

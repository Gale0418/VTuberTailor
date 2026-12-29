# VTuberTailor｜用 Cubism 做出自然的三分之四側臉

這套 Codex Skill 記錄我們替白羽調整大角度轉頭的方法。從分層立繪或現有的 `.cmo3` 開始，在 **Live2D Cubism Editor** 裡調整臉型、五官、肩頸和髮束，再用固定鏡位逐幀疊圖，檢查轉動和回正。

[在 Editor 裡一步步調變形器](references/cubism-deformers.md)　·　[大角度轉頭](references/large-angle-turns.md)　·　[安裝 Skill 與選用工具](references/getting-started.md)　·　[操作指南](SKILL.md)

| 全身原畫參考 | 五官與髮型基準 |
| --- | --- |
| <img src="assets/examples/source-reference-transparent.png" alt="白羽全身原畫參考" height="252"> | <img src="assets/examples/approved-portrait.png" alt="白羽五官與髮型參考" height="252"> |

白羽早期調了幾週，臉還是一轉就歪。後來直接在官方 Editor 裡調整，一輪就做出了想要的側臉。現在我們會先驗一側的**正面、半途、側臉、回正**，確定轉動時還像同一個角色，再往下做全身。

## 做到哪一步了？

- **剛拿到立繪**　[拆件與補畫](references/source-art-and-parts.md)會帶你確認轉頭後才露出的耳廓、臉緣和後髮。
- **端點好看，轉到一半卻穿幫**　[逐幀檢查](references/production-and-qa.md)說明怎麼找出頸根漂移、重影和突然冒出的前髮。
- **準備讓角色動起來**　接著看[眨眼、母音、換重心與尾巴](references/cubism-rigging.md)、[衣物物理量測](references/garment-check.md)和 [VTube Studio 交付](references/migration-and-vts.md)。

你可以只讀指南。附帶的工具可檢查 PNG、比較疊圖、量測衣物座標，以及把 Editor 匯出檔整理成 VTS 測試套件。**角色的分件、綁定與模型匯出仍需在 Editor 完成。** 本倉庫不提供自動建模引擎或白羽的可用模型。

[程式授權](LICENSE) · [示例圖片](assets/examples/README.md) · [來源與使用範圍](NOTICE.md)

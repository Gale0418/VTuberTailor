# 2026-12-29 相依套件複驗

[修補提交](https://github.com/Gale0418/VTuberTailor/commit/ebd5e88cd128fd3d0eea6a1a764ca49f1be4036f) · [建置與功能驗收](smoke-tests.md) · [後續任務](tasks.md)

| 檢查對象 | 更新前 | 更新後 |
| --- | --- | --- |
| npm 完整相依樹，含桌面打包工具 | 8 個套件受影響 | 0 |
| npm 略過開發依賴 | 0 | 0 |
| GitHub Dependabot | 44 則 Pillow 公告 | 43 已修復、1 則中風險尚無修補版 |

## MC-015 · Electron 打包工具

在 `vendor/puppetloom` 以同一份專案的前後鎖檔核對。npm 對每個受影響套件列一項，包含引用它的上游。三個套件合計涉及 25 則公告，其餘五個套件由相依關係列入。更新範圍限於 `app-builder-lib` 使用的版本，保留其他消費者需要的 minimatch 3、5 和 semver 5、6。

| 套件 | 原級別 | 核對結果與處理 |
| --- | --- | --- |
| tar | 高 | 7.5.24 更新至 8.2.3，@electron/rebuild 下的 node-gyp 同步由 12.4.0 更新至 13.2.0，驗證實際解壓 Node 標頭。 |
| minimatch | 中 | 9.0.9 和 10.2.6 更新至 11.0.30。 |
| semver | 中 | 打包器原本用 7.7.4，更新至 7.8.6。 |
| @electron/universal | 中 | 確認改用新版 minimatch。 |
| app-builder-lib | 中 | 檢查 minimatch、semver 與下列打包器的間接引用。 |
| dmg-builder | 中 | 經 app-builder-lib 引入，重建相依樹後複驗。 |
| electron-builder-squirrel-windows | 中 | 經 app-builder-lib 引入，重建相依樹後複驗。 |
| electron-builder | 中 | 保留 26.18.1。打包設定由 Electron 42.10.0 調到與相依宣告及鎖檔一致的 42.11.18。 |

<details>
<summary>展開 npm 原始公告索引</summary>

- tar（22）[GHSA-25mm-r35j-6hgm](https://github.com/advisories/GHSA-25mm-r35j-6hgm)、[GHSA-mhqm-9wj8-w7r4](https://github.com/advisories/GHSA-mhqm-9wj8-w7r4)、[GHSA-jmj2-9c5q-vw73](https://github.com/advisories/GHSA-jmj2-9c5q-vw73)、[GHSA-hqgx-p3r3-2cfg](https://github.com/advisories/GHSA-hqgx-p3r3-2cfg)、[GHSA-gvrf-jx37-rjv5](https://github.com/advisories/GHSA-gvrf-jx37-rjv5)、[GHSA-6wwr-g865-f46r](https://github.com/advisories/GHSA-6wwr-g865-f46r)、[GHSA-4pf9-5fpx-xmr6](https://github.com/advisories/GHSA-4pf9-5fpx-xmr6)、[GHSA-3wwj-8j6r-q339](https://github.com/advisories/GHSA-3wwj-8j6r-q339)、[GHSA-98v3-7xjr-fg83](https://github.com/advisories/GHSA-98v3-7xjr-fg83)、[GHSA-wpwg-r92p-fjjh](https://github.com/advisories/GHSA-wpwg-r92p-fjjh)、[GHSA-rgjp-p5j7-w36x](https://github.com/advisories/GHSA-rgjp-p5j7-w36x)、[GHSA-qv2w-fc3h-pm27](https://github.com/advisories/GHSA-qv2w-fc3h-pm27)、[GHSA-p96f-8xj2-g85p](https://github.com/advisories/GHSA-p96f-8xj2-g85p)、[GHSA-mpg7-vg3p-wc3m](https://github.com/advisories/GHSA-mpg7-vg3p-wc3m)、[GHSA-ffhw-4r4q-5cwv](https://github.com/advisories/GHSA-ffhw-4r4q-5cwv)、[GHSA-7c32-79xj-j3jp](https://github.com/advisories/GHSA-7c32-79xj-j3jp)、[GHSA-72fp-85cc-g945](https://github.com/advisories/GHSA-72fp-85cc-g945)、[GHSA-xm6h-2993-3ch9](https://github.com/advisories/GHSA-xm6h-2993-3ch9)、[GHSA-9hmx-4f52-v64x](https://github.com/advisories/GHSA-9hmx-4f52-v64x)、[GHSA-5qxq-cgm8-6j7r](https://github.com/advisories/GHSA-5qxq-cgm8-6j7r)、[GHSA-343g-5v7x-x325](https://github.com/advisories/GHSA-343g-5v7x-x325)、[GHSA-9239-v992-p74f](https://github.com/advisories/GHSA-9239-v992-p74f)。
- minimatch（2）[GHSA-g3hv-75wg-m249](https://github.com/advisories/GHSA-g3hv-75wg-m249)、[GHSA-c859-jr93-m5j4](https://github.com/advisories/GHSA-c859-jr93-m5j4)。
- semver（1）[GHSA-rfgr-cjwv-66j6](https://github.com/advisories/GHSA-rfgr-cjwv-66j6)。

</details>

## GitHub · Pillow

逐筆比對推送前後的 Dependabot 警示編號、GHSA、套件、清單路徑及狀態。44 則全部指向 `requirements-lock.txt` 的 Pillow 12.3.0。改用 [Pillow 13.0.0](https://github.com/python-pillow/Pillow/releases/tag/13.0.0)，同步更新未鎖定安裝範圍及選用的 PSD 分層工具。GitHub 在台北時間 10:35:34 前將 5 則嚴重、24 則高風險及 14 則中風險標記為已修復。未略過或關閉任何警示。

**MC-016 · [#44 的上游公告](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9)** 涵蓋 13.0.0。ImageMath 整數除法及取餘數可能使程序異常終止。公開程式及此次安裝的 psd-tools 未發現直接使用此模組。新測試以獨立 Python 程序執行 PNG 檢查和疊圖，確認不會載入 `PIL.ImageMath`。這只能證明測到的流程，套件風險仍在。待上游提供修補版，更新兩份主相依檔與 PSD 分層鎖定版本，重跑影像及分層測試，核對 #44 已由 GitHub 自動標記修復。

| 編號 | 公告 | 級別 | 受影響版本 | 首個修補版 | GitHub 狀態 |
| --- | --- | --- | --- | --- | --- |
| [#1](https://github.com/Gale0418/VTuberTailor/security/dependabot/1) | [GHSA-8g5g-8vmr-9782](https://github.com/advisories/GHSA-8g5g-8vmr-9782) | 嚴重 | `<= 12.3.0` | 13.0.0 | fixed |
| [#2](https://github.com/Gale0418/VTuberTailor/security/dependabot/2) | [GHSA-c6hw-5grf-ff96](https://github.com/advisories/GHSA-c6hw-5grf-ff96) | 高 | `>= 8.1.0, < 13.0.0` | 13.0.0 | fixed |
| [#3](https://github.com/Gale0418/VTuberTailor/security/dependabot/3) | [GHSA-462x-pgg6-55fp](https://github.com/advisories/GHSA-462x-pgg6-55fp) | 中 | `>= 8.2.0, < 13.0.0` | 13.0.0 | fixed |
| [#4](https://github.com/Gale0418/VTuberTailor/security/dependabot/4) | [GHSA-p4wg-p73j-c528](https://github.com/advisories/GHSA-p4wg-p73j-c528) | 高 | `>= 5.1.0, < 13.0.0` | 13.0.0 | fixed |
| [#5](https://github.com/Gale0418/VTuberTailor/security/dependabot/5) | [GHSA-pchr-8j38-3x4p](https://github.com/advisories/GHSA-pchr-8j38-3x4p) | 高 | `<= 12.3.0` | 13.0.0 | fixed |
| [#6](https://github.com/Gale0418/VTuberTailor/security/dependabot/6) | [GHSA-q45j-58j2-45rg](https://github.com/advisories/GHSA-q45j-58j2-45rg) | 高 | `>= 5.3.0, < 13.0.0` | 13.0.0 | fixed |
| [#7](https://github.com/Gale0418/VTuberTailor/security/dependabot/7) | [GHSA-vx6w-vv9f-6gvg](https://github.com/advisories/GHSA-vx6w-vv9f-6gvg) | 中 | `>= 2.3.0, <= 12.3.0` | 13.0.0 | fixed |
| [#8](https://github.com/Gale0418/VTuberTailor/security/dependabot/8) | [GHSA-65qm-jvmh-6pqg](https://github.com/advisories/GHSA-65qm-jvmh-6pqg) | 高 | `>= 9.2.0, < 13.0.0` | 13.0.0 | fixed |
| [#9](https://github.com/Gale0418/VTuberTailor/security/dependabot/9) | [GHSA-58r4-6rv3-gfh8](https://github.com/advisories/GHSA-58r4-6rv3-gfh8) | 高 | `<= 12.3.0` | 13.0.0 | fixed |
| [#10](https://github.com/Gale0418/VTuberTailor/security/dependabot/10) | [GHSA-w889-685w-c8fh](https://github.com/advisories/GHSA-w889-685w-c8fh) | 嚴重 | `>= 2.6.0, < 13.0.0` | 13.0.0 | fixed |
| [#11](https://github.com/Gale0418/VTuberTailor/security/dependabot/11) | [GHSA-4558-3h8r-v8xp](https://github.com/advisories/GHSA-4558-3h8r-v8xp) | 中 | `<= 12.3.0` | 13.0.0 | fixed |
| [#12](https://github.com/Gale0418/VTuberTailor/security/dependabot/12) | [GHSA-7mwm-ghpf-9vrm](https://github.com/advisories/GHSA-7mwm-ghpf-9vrm) | 高 | `<= 12.3.0` | 13.0.0 | fixed |
| [#13](https://github.com/Gale0418/VTuberTailor/security/dependabot/13) | [GHSA-j4m9-6w36-pw47](https://github.com/advisories/GHSA-j4m9-6w36-pw47) | 高 | `>= 10.0.0, < 13.0.0` | 13.0.0 | fixed |
| [#14](https://github.com/Gale0418/VTuberTailor/security/dependabot/14) | [GHSA-cp9v-662q-vvx9](https://github.com/advisories/GHSA-cp9v-662q-vvx9) | 高 | `>= 12.0.0, < 13.0.0` | 13.0.0 | fixed |
| [#15](https://github.com/Gale0418/VTuberTailor/security/dependabot/15) | [GHSA-27h8-gf7j-v5hc](https://github.com/advisories/GHSA-27h8-gf7j-v5hc) | 高 | `<= 12.3.0` | 13.0.0 | fixed |
| [#16](https://github.com/Gale0418/VTuberTailor/security/dependabot/16) | [GHSA-fc9g-5qg7-mf45](https://github.com/advisories/GHSA-fc9g-5qg7-mf45) | 中 | `>= 9.2.0, < 13.0.0` | 13.0.0 | fixed |
| [#17](https://github.com/Gale0418/VTuberTailor/security/dependabot/17) | [GHSA-22hg-r758-rrw9](https://github.com/advisories/GHSA-22hg-r758-rrw9) | 高 | `>= 7.2.0, < 13.0.0` | 13.0.0 | fixed |
| [#18](https://github.com/Gale0418/VTuberTailor/security/dependabot/18) | [GHSA-74r2-7ff9-mjj2](https://github.com/advisories/GHSA-74r2-7ff9-mjj2) | 中 | `>= 5.4.0, < 13.0.0` | 13.0.0 | fixed |
| [#19](https://github.com/Gale0418/VTuberTailor/security/dependabot/19) | [GHSA-rfgq-q3w2-pmv2](https://github.com/advisories/GHSA-rfgq-q3w2-pmv2) | 中 | `>= 9.1.0, < 13.0.0` | 13.0.0 | fixed |
| [#20](https://github.com/Gale0418/VTuberTailor/security/dependabot/20) | [GHSA-xgh8-jp6q-p5x8](https://github.com/advisories/GHSA-xgh8-jp6q-p5x8) | 中 | `<= 12.3.0` | 13.0.0 | fixed |
| [#21](https://github.com/Gale0418/VTuberTailor/security/dependabot/21) | [GHSA-254f-3936-288h](https://github.com/advisories/GHSA-254f-3936-288h) | 中 | `>= 5.1.0, < 13.0.0` | 13.0.0 | fixed |
| [#22](https://github.com/Gale0418/VTuberTailor/security/dependabot/22) | [GHSA-jg86-v3jv-hrpm](https://github.com/advisories/GHSA-jg86-v3jv-hrpm) | 高 | `>= 5.1.0, < 13.0.0` | 13.0.0 | fixed |
| [#23](https://github.com/Gale0418/VTuberTailor/security/dependabot/23) | [GHSA-gg2r-wvfm-q9rx](https://github.com/advisories/GHSA-gg2r-wvfm-q9rx) | 高 | `>= 4.1.0, < 13.0.0` | 13.0.0 | fixed |
| [#24](https://github.com/Gale0418/VTuberTailor/security/dependabot/24) | [GHSA-5xm2-6676-qcp9](https://github.com/advisories/GHSA-5xm2-6676-qcp9) | 高 | `>= 8.1.0, < 13.0.0` | 13.0.0 | fixed |
| [#25](https://github.com/Gale0418/VTuberTailor/security/dependabot/25) | [GHSA-f2g6-542v-9j58](https://github.com/advisories/GHSA-f2g6-542v-9j58) | 高 | `>= 5.1.0, < 13.0.0` | 13.0.0 | fixed |
| [#26](https://github.com/Gale0418/VTuberTailor/security/dependabot/26) | [GHSA-4rr5-89j8-mwwm](https://github.com/advisories/GHSA-4rr5-89j8-mwwm) | 中 | `>= 11.3.0, < 13.0.0` | 13.0.0 | fixed |
| [#27](https://github.com/Gale0418/VTuberTailor/security/dependabot/27) | [GHSA-332p-7hrc-92wf](https://github.com/advisories/GHSA-332p-7hrc-92wf) | 嚴重 | `>= 2.0.0, < 13.0.0` | 13.0.0 | fixed |
| [#28](https://github.com/Gale0418/VTuberTailor/security/dependabot/28) | [GHSA-p8hx-v2p6-rp84](https://github.com/advisories/GHSA-p8hx-v2p6-rp84) | 中 | `< 13.0.0` | 13.0.0 | fixed |
| [#29](https://github.com/Gale0418/VTuberTailor/security/dependabot/29) | [GHSA-g842-9rc4-69pw](https://github.com/advisories/GHSA-g842-9rc4-69pw) | 高 | `< 13.0.0` | 13.0.0 | fixed |
| [#30](https://github.com/Gale0418/VTuberTailor/security/dependabot/30) | [GHSA-24rc-8hj2-v98c](https://github.com/advisories/GHSA-24rc-8hj2-v98c) | 中 | `>= 9.1.0, < 13.0.0` | 13.0.0 | fixed |
| [#31](https://github.com/Gale0418/VTuberTailor/security/dependabot/31) | [GHSA-v9pv-5gc8-w2m6](https://github.com/advisories/GHSA-v9pv-5gc8-w2m6) | 嚴重 | `>= 11.0.0, < 13.0.0` | 13.0.0 | fixed |
| [#32](https://github.com/Gale0418/VTuberTailor/security/dependabot/32) | [GHSA-mrfp-p49p-3hf2](https://github.com/advisories/GHSA-mrfp-p49p-3hf2) | 高 | `>= 5.1.0, < 13.0.0` | 13.0.0 | fixed |
| [#33](https://github.com/Gale0418/VTuberTailor/security/dependabot/33) | [GHSA-4rm8-3hmm-39fg](https://github.com/advisories/GHSA-4rm8-3hmm-39fg) | 中 | `< 13.0.0` | 13.0.0 | fixed |
| [#34](https://github.com/Gale0418/VTuberTailor/security/dependabot/34) | [GHSA-3j72-p6qg-6xp7](https://github.com/advisories/GHSA-3j72-p6qg-6xp7) | 高 | `< 13.0.0` | 13.0.0 | fixed |
| [#35](https://github.com/Gale0418/VTuberTailor/security/dependabot/35) | [GHSA-g4qv-2jxx-769h](https://github.com/advisories/GHSA-g4qv-2jxx-769h) | 高 | `>= 11.0.0, < 13.0.0` | 13.0.0 | fixed |
| [#36](https://github.com/Gale0418/VTuberTailor/security/dependabot/36) | [GHSA-9v9v-9qvf-h2hj](https://github.com/advisories/GHSA-9v9v-9qvf-h2hj) | 高 | `< 13.0.0` | 13.0.0 | fixed |
| [#37](https://github.com/Gale0418/VTuberTailor/security/dependabot/37) | [GHSA-g7cr-3p24-7wf7](https://github.com/advisories/GHSA-g7cr-3p24-7wf7) | 高 | `>= 9.4.0, < 13.0.0` | 13.0.0 | fixed |
| [#38](https://github.com/Gale0418/VTuberTailor/security/dependabot/38) | [GHSA-78g4-xqwv-q3g8](https://github.com/advisories/GHSA-78g4-xqwv-q3g8) | 高 | `>= 11.1.0, < 13.0.0` | 13.0.0 | fixed |
| [#39](https://github.com/Gale0418/VTuberTailor/security/dependabot/39) | [GHSA-654x-cwwv-5j9c](https://github.com/advisories/GHSA-654x-cwwv-5j9c) | 中 | `>= 11.2.1, < 13.0.0` | 13.0.0 | fixed |
| [#40](https://github.com/Gale0418/VTuberTailor/security/dependabot/40) | [GHSA-5x8w-8jj5-q52h](https://github.com/advisories/GHSA-5x8w-8jj5-q52h) | 嚴重 | `<= 12.3.0` | 13.0.0 | fixed |
| [#41](https://github.com/Gale0418/VTuberTailor/security/dependabot/41) | [GHSA-xvh5-g6gv-559v](https://github.com/advisories/GHSA-xvh5-g6gv-559v) | 高 | `>= 5.4.0, <= 12.3.0` | 13.0.0 | fixed |
| [#42](https://github.com/Gale0418/VTuberTailor/security/dependabot/42) | [GHSA-xcvg-w56q-r89m](https://github.com/advisories/GHSA-xcvg-w56q-r89m) | 高 | `<= 12.3.0` | 13.0.0 | fixed |
| [#43](https://github.com/Gale0418/VTuberTailor/security/dependabot/43) | [GHSA-wqgw-9xfh-qf2g](https://github.com/advisories/GHSA-wqgw-9xfh-qf2g) | 中 | `<= 12.3.0` | 13.0.0 | fixed |
| [#44](https://github.com/Gale0418/VTuberTailor/security/dependabot/44) | [GHSA-rr9w-vmjp-9cg9](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9) | 中 | `<= 13.0.0` | 尚無 | open |

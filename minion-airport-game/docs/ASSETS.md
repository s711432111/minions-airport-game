# 素材來源與使用範圍

本專案為「生成式 AI：文字與圖像生成的原理與實務」課程期末作業，屬**非官方、非營利的粉絲作品**，與下列權利人沒有任何合作或授權關係。

## 使用範圍

- 僅供課堂展示與評分使用，不作任何商業用途。
- 角色圖片與標題背景請勿轉載、重新散布，也不要單獨下載再利用。
- 公開放在 GitHub 時保留本說明；權利人如有疑慮，將立即移除相關圖片。
- 遊戲標題畫面的「素材來源」按鈕與出境手冊結尾，也有同樣的聲明。

## 角色圖片（`assets/characters/`）

版權皆屬 **Illumination Entertainment／Universal Pictures**（《神偷奶爸》《小小兵》系列）。

| 檔案 | 角色 | 遊戲中的用途 | 下載來源 | 處理方式 |
|---|---|---|---|---|
| `gru.png` | Gru | 玩家可選角色 | [Pinterest](<https://www.pinterest.com/pin/413627547013560861/>) | 程式去白底 |
| `agnes.png` | Agnes | 玩家可選角色 | [Fandom Wiki](<https://despicableme.fandom.com/wiki/Agnes_Gru>) | 程式去白底 |
| `edith.png` | Edith | 玩家可選角色 | [Fandom Wiki](<https://conflicting-evil.fandom.com/wiki/Edith_Gru>) | 程式去白底 |
| `margo.png` | Margo | 玩家可選角色 | [Fandom Wiki](<https://despicableme.fandom.com/wiki/Margo_Gru>) | 程式去白底 |
| `bob.png` | Bob | ① 旅遊諮詢員 | [Pinterest](<https://www.pinterest.com/pin/479070479091798479/>) | 程式去白底 |
| `dave.png` | Dave | ② 報到櫃檯人員 | [Pinterest](<https://es.pinterest.com/pin/333125703687519195/>) | 程式去白底 |
| `carl.png` | Carl | ③ 行李地勤員 | [Pinterest](<https://www.pinterest.com/pin/722335227782255440/>) | 程式去白底 |
| `mel.png` | Mel | ④ 安檢員 | [DeviantArt](<https://www.deviantart.com/tryfonasgogos/art/Des%5Bicable-Me-3-Prisoner-Mel-The-Minion-1071710290>) | 程式去白底 |
| `tim.png` | Tim | ⑤ 移民官 | [Pinterest](<https://www.pinterest.com/pin/560838959823934652/>) | 程式去白底 |
| `stuart.png` | Stuart | ⑥ 免稅店店員 | [Pinterest](<https://es.pinterest.com/pin/3588874682641849/>) | 程式去白底 |
| `kevin.png` | Kevin | ⑦ 登機門地勤 | [DeviantArt](<https://www.deviantart.com/sophialay/art/Minion-Kevin-PNG-395885651>) | 程式去白底 |
| `phil.png` | Phil | ⑧ 空服員 | [Pinterest](<https://es.pinterest.com/pin/3588874696371647/>) | 程式去白底 |

- 下載來源說明：上表網址是作者實際下載圖片的頁面（Pinterest、DeviantArt、Fandom Wiki 等轉貼或粉絲網站），**不是**版權方的官方發布處；圖片著作權仍屬 Illumination／Universal，下載來源不代表取得授權。
- `mel.png`、`kevin.png` 取自 DeviantArt 創作者頁面（tryfonasgogos、sophialay），可能經過該創作者的去背或編修，因此也一併標註創作者帳號。
- 處理方式：以 Python 連通區域演算法去除白色背景（第一次誤刪護目鏡，調整門檻後重做），沒有修改角色造型。
- 這些圖片**不是**由 AI 生成。

## 標題背景（`assets/bg/title.jpg`）

| 檔案 | 內容 | 權利人 | 下載來源 |
|---|---|---|---|
| `title.jpg` | J-AIR 小小兵彩繪機宣傳照 | JAL（日本航空）集團／Illumination／Universal | [LINE TODAY 報導](<https://today.line.me/tw/v3/article/RJP8gW>) |

- 下載來源說明：圖片取自 LINE TODAY 的新聞報導，原始宣傳照版權屬 JAL 集團與相關權利人。

## 字型（`assets/fonts/`）

| 檔案 | 字型 | 授權 | 下載來源 |
|---|---|---|---|
| `Huninn.woff2` | 粉圓體 Huninn（justfont） | SIL Open Font License 1.1（授權全文見 `assets/fonts/OFL.txt`），可免費使用與再散布 | [Google Fonts](<https://fonts.google.com/specimen/Huninn>) |

- 為了讓遊戲雙擊就能離線使用，字型檔直接放在專案裡；原始 TTF 轉成 WOFF2 格式以縮小檔案，字形內容沒有修改。

## 原創內容

| 內容 | 製作方式 |
|---|---|
| 機場地圖與 8 個關卡布景（航班看板、報到櫃檯、行李輸送帶、安檢門、e-Gate、免稅店貨架與霓虹招牌、停機坪窗景與飛機、機艙座位與窗戶）、路人、行李推車 | `index.html` 內以 HTML5 Canvas 程式繪製 |
| 概念圖（`docs/images/*.png`） | `docs/make_diagrams.py` 程式產生 |
| 題庫文字、小小兵台詞 | Claude 依官方與權威來源生成，經人工審閱（來源見 `SOURCES.md`） |

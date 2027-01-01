# Changelog

所有重要的變更都會記錄在此檔案中。

格式基於 [Keep a Changelog](https://keepachangelog.com/zh-TW/1.1.0/)，版本號遵循 `{PZ版本}-{Mod主版本}.{次版本}.{修訂}` 格式。

## [42.23.0-1.118.0] - 2027-01-02

### Added

- **新收錄 Before The Fall [B42 NPC] 的繁簡中文（15,184 項）。**
  - 鎮民與隊友的對話、身世故事和街頭閒聊，從日常生活一路到淪陷之後。
  - 各種工作與活動：救護、消防、巡邏、修車廠、計程車、記者、音樂節、賽車場、棒球場與撞球。
  - 介面、提示、成就、日記與 296 項沙盒設定，以及 136 則電台與電視快報、50 件物品和路易斯維爾出生點的說明。
  - 仍是英文的部分：人聲錄音、模組寫死在程式裡的少數名稱，以及用打字聊天時能辨識的關鍵字。
  > 技術要點：MOD 助手卡 #841。繁簡由 Claude Opus 5.6 與 Gemini 4 Neon 各擬一份，意思不同的由 GPT-6.3 Astra 對照英文裁定。上游授權不准散布它的文字，所以原始碼庫只放我方譯文、鍵名與雜湊，不放英文原文，也不自動追蹤這個模組的更新。

## [42.23.0-1.117.0] - 2027-01-01

### Added

- **19 個已支援的模組更新後，新增的文字補上繁簡中文（1,042 項）。**
  - 實用棧板（305 項）：74 種新物品在建材棧板與軍用棧板上的容量設定，以及「放入指定數量」「取出指定數量」選單。
  - Radio Trader 電臺商人（228 項）：鐵壁的地下「鬥毆俱樂部」，包含規矩、對手介紹、沙盒設定和獎品名稱。
  - 長期保存擴充（168 項，與 Secret Edition 共用 46 項）：整箱的玻璃罐頭，以及搭配貓狗模組的貓肉、狗肉罐頭。
  - Survivor PDA 海克斯附魔（74 項）：詞綴圖鑑與戰績統計。MFS 社群修正檔（44 項）：新瞄準鏡、改裝配方與病毒偵測器說明。
  - World Item Removal List 物品移除清單（42 項）與 WANTED 尋物雷達（38 項）：改版後的新視窗。
  - Last Ones Standing 強化擴充（33 項）、Dan's OP Weapons（30 項）、沉浸式降雪的燈串與聖誕樹（29 項）、New Music（22 項）。
  - 其餘 7 個模組各 2～10 項，例如 Dear, Safehouse 的露營車整理、口袋電子牛的新外型。
  > 技術要點：追蹤器 #1973–#1995，steamcmd 重抓都對上 tracker state。繁簡由 Claude Opus 5.6 與 Gemini 4 Neon 各擬一份，不同的逐條對照英文、程式與既有用語裁定。

### Changed

- 12 個模組的作者改了英文，130 項舊譯跟著更新。
  - WANTED 尋物雷達（49 項）：整個功能的名稱與視窗統一叫「尋物雷達」。
  - MFS 社群修正檔（35 項）、口袋電子牛（14 項）、Survivor PDA 海克斯附魔（10 項）、惡靈古堡生化武器 NPC（7 項）。
  - Dan's OP Weapons（5 項）、物品移除清單（4 項）、New Music（2 項），其餘 4 個模組各 1 項。
- MFS 社群修正檔和 Escape from Kentucky 共用的 29 個瞄準鏡與配方名稱，改成依你啟用的那個模組顯示。
- 刪掉 Radio Trader、New Music、Mustang 特質擴充與 Last Ones Standing 強化擴充已經拿掉的 39 項文字。

### Fixed

- W900 半掛卡車的黑色平板半掛拖車不再顯示英文代號，改叫「低平板拖車」。
  > 技術要點：#1972。上游英文檔沒有 `IGUI_VehicleNameSemiTrailerLowBed`，只有舊格式的法、俄、巴西葡文檔有。

## [42.23.0-1.116.0] - 2027-01-01

### Added

- **新收錄 2 個 NPC 模組的繁簡中文。**
  - Knox Event Expanded 諾克斯事件擴充 NPC（1,224 項）：介面、任務、背景故事與台詞。
  - NPC Crew（6,665 項）：信標與基地視窗、隊員工作、農牧、生產、砲塔與沙盒說明。其中 1,033 項先前已隨 True Companions 等模組出過。
  - NPC Crew 內建的語言選單如果強制指定語言，它會改讀自己的檔案，那時看不到本包的中文。
- **Last Ones Standing（1993 倖存者）補齊繁簡中文（12,038 項）**，包含介面、遊戲內指南、沙盒選項和隊員說的話。先前本包只有它的附加模組有中文。
  - 用聊天視窗打字下命令時，模組只認得英文，所以指南保留英文指令，後面附上中文意思。
  - 少數句子寫死在程式裡，會維持英文。
  > 技術要點：MOD 助手卡 #841。三個模組的繁簡都對照英文直寫，Claude Opus 5.6 與 Gemini 4 Neon 各擬一份，意思不同的由 GPT-6.3 Astra 裁定。
  > 技術要點：LOS 的英文只在 Lua，追蹤器新增抽取，上游改台詞會通知；上游收進翻譯檔的 96 個內部識別字登記 `untranslatable_keys.json`。

### Fixed

- 只裝 Last Ones Standing、沒裝 Project Crossed 附加包時，1,537 句台詞會顯示成附加包改寫過的版本。現在顯示原句，裝了附加包才換成它的句子。
- NPC Crew 與 True Companions 共用的 69 個名稱與說明，改成依你啟用的那個模組顯示。

### Changed

- Last Ones Standing: Enhanced 的 35 項用詞改成和本體按鈕一致（儲物處、掠奪者等），並補上「製造動靜」「守住這裡」兩個選項的中文。

## [42.23.0-1.115.0] - 2026-12-31

### Added

- **新收錄 115 個模組的繁簡中文（41,570 項）**，都是如一漢化組「統一模組漢化」v3.16.0 這次新支援的模組。
  - 它簡中還沒翻到的部分由本包補上，所以大多數是整個模組都有中文。
  - 影音與劇情：BADLANDS 影音媒體（7,366 項）、Kalyndra Vale 魔法戰役（1,757 項）、最後的醫院（1,506 項）、殭屍大改：生前往事（330 項）。
  - 倖存者與殭屍：Last Ones Standing 的 Project Crossed 附加包（4,274 項）與 Better Chores 子模組（94 項）。
  - 倖存者與殭屍（續）：Living Hordes 活屍潮（1,462 項）、Project Real Limbs 物理布娃娃（1,139 項）、Cordyceps 感染者（299 項）、殭屍漂流（165 項）。
  - 交易與建造：ZAMAZON 網購交易（3,548 項）、生存建造模式（1,328 項）、裁縫工作臺（1,235 項）、遊牧民蒙古包（1,028 項）。
  - 健康與技能：健康系統全面重製（1,669 項）、驗屍官（860 項）、Fallout 4 天賦樹（682 項）、Vital Signs 隨身筆記本（496 項）、Project RPG（101 項）。
  - 服飾與護甲：GOTHLOLA（1,100 項）、Brita 護甲包 B42 版（709 項）、Basic Bitch（500 項）、PinkiePie（336 項）、考古衣櫃（309 項）。
  - 武器與爆裂物：炸彈與無人機（1,001 項）、FTZ 爆破裝置（301 項）、Advanced Trajectory 寫實大改 v2（270 項）、RadArchery Restrung 弓箭（268 項）。
  - 武器與爆裂物（續）：廢料槍械配件（251 項）、通用槍械維修（174 項）、Guns of Yor（169 項）、簡易弓與十字弓（112 項）。
  - 車輛：統一推車（637 項）、[RKC] HMMWV 悍馬系列（576 項）、1973 Winnebago 露營車（284 項）、看得見的拖車繩（262 項）、93 年機車（176 項）。
  - 飲食：Alcohol+ 世界名酒（762 項）、汽水罐與整箱飲料（379 項）、更多咖啡（98 項）、更多花草茶（35 項）。
  - 其餘 70 多個模組各 1～254 項，完整清單見支援清單。
  - 有些模組把文字寫死在程式裡或做成圖片，那些會維持英文，例如 ZAMAZON 商品頁的圖、可操控殭屍與 Delta 動力裝甲的部分介面。
  > 技術要點：追蹤器 #1956。split 重釘 v3.16.0，名冊補登 120 個 wid（另 5 個沒有新鍵：3815980431 併入條件譯文、3824837419 無可譯鍵、3830310103 兩側不出貨、3830796987／3843427037 抓不到）。繁中逐鍵由 Claude Opus 5.6 與 Gemini 4 Neon 各擬一份，意見不同的由 GPT-6.3 Astra 裁定；As1 新簡中的錯譯 308 項登記 `cn_overrides`。
- **17 個已支援的模組更新後，新增的文字補上繁簡中文（1,053 項）。**
  - Mustang 特質擴充（355 項）、KR FriOS Redux 行動冰箱（285 項）、長期保存擴充兩個版本（177 項）、The Only Cure+（90 項）。
  - 動態交易的沙盒設定（61 項）、居家寢具與精簡版（37 項）、簡易大修 SOTO 的特質說明（9 項）、Dear, Safehouse（9 項）。
  - Last Ones Standing: Enhanced（8 項）、Knox Packs（7 項）、Marriage Companion（5 項）、Survivor PDA 海克斯附魔（5 項），其他 3 個模組各 1～2 項。
  > 技術要點：追蹤器 #1953–#1955、#1957–#1970，steamcmd 重抓都對上 tracker state。
- 如一漢化組替已支援的模組補翻的 182 項，補上繁中：Size Matters 體型自訂（122 項）、Living NPC（31 項）、Radio Trader 與防毒面具（各 12 項）等。

### Changed

- **簡中改用如一漢化組 v3.16.0 的新版譯文（約 6,370 項）。** 繁中不受影響。
  - 這些文字原本由本包自己翻，它收錄後簡中改照它的，共 40 個模組。
  - 最多的是 Girlfriend Mod（1,800 項）、Living NPC（935 項）、Junkyard Sentinel（691 項）、Escape From Zomboid 槍械（443 項）、Live Wire（434 項）。
  - 它譯錯的 193 項保留本包原譯。
- 7 個模組的作者改了英文，70 項舊譯跟著更新。
  - 長期保存擴充（26 項）、Mustang 特質擴充（18 項）、簡易大修 SOTO（14 項）、KR FriOS（6 項）。
  - Knox Inventory、The Only Cure+、Last Ones Standing: Enhanced（各 2 項）。
- 多個模組共用同一個名稱、但內容不同時，會照你啟用的那個模組顯示（新增 440 項）。
  - 例：兩個技能書模組的書名副標不同，Brita 護甲包的兩個版本對同一件裝備取了不同名字。
- Last Ones Standing: Enhanced [NPC] 指南裡講 24 小時作息表的那一段恢復中文：作者改寫英文後，那段變回了英文。
  - 補上新的鍛鍊時段與晨練班範本說明。
- 「右鍵選單清理」（Context Menu Cleanup）設定頁 10 句過時或寫不清楚的說明改好，照著字就找得到選單上的選項。
  - 總開關改叫「啟用這個模組」，關掉後移動和改名也會一起停用。
  - 不再提已經拿掉的「移至子選單」選項；搬運屍體的選項和移動清單的範例，改用選單上的名稱「搬運屍體」「取走」。
  - 每個清單都寫明要用半形分號「;」隔開；隱藏清單的範例換成中文選單比對得到的項目。
- 刪掉 KR FriOS 與 Marriage Companion 已經拿掉的 77 項文字。

## [42.23.0-1.114.0] - 2026-12-30

### Added

- **新收錄 Survivor PDA，整個掌上電腦都有繁簡中文**（20,925 項）。
  - 八位商人的信件、對話與委託，倖存者來信與分支劇情，A-Life 人物的委託。
  - 技能樹、銀行、股市、賭場小遊戲、鍛造所、當鋪、市集、公會與危險度。
  - 沙盒設定、管理員工具、物品名稱與說明、配方名稱。
  - 作者寫在程式裡的少數文字（強化視窗、部分角色頭上的提示）會維持英文。
- **新收錄 Umbrella PDA 能翻的部分**（78 項）：物品名稱、物品說明、沙盒設定。
  - 它的桌面與各個程式多半把英文寫死，會維持英文；裝了它以後，PDA 內文會改用它自己附的簡體中文。
- **新收錄 9 個 Survivor PDA 的附加模組**（2,242 項）。
  - 聯合搜打撤（594 項）、Knox NPC 與疫苗聯動（413 項）、Rival Colonies 整合（274 項）、行動網路與無線電中繼（265 項）。
  - 海克斯附魔（261 項）、Extraction Mode 整合（217 項）、PZLinux 轉帳（36 項）、橙子社區經濟（7 項）。
  - 事件導演（Orchestrator）只有沙盒設定（175 項），它的分頁作者沒有開放中文，會維持英文。
  - 作者自己寫中文的四個，簡中照作者原文，只補繁中。
- **新收錄 Last Ones Standing: Enhanced [NPC]，介面和遊戲內指南都有繁簡中文**（970 項）。
  - 右鍵選單、隨從追蹤器、優先順序、作息表、崗哨、物品欄、自訂開局、設定，以及兩個相容子模組。
  - 遊戲內指南與部分隨從台詞作者沒有開放翻譯檔，原本中文玩家也只看得到英文，這次補上 171 項。
  - 簡中用詞改成跟 Last Ones Standing 本體一致，取代作者附的簡中。
  - 作者寫在程式裡的約 300 句（隨從檔案內頁、部分按鈕與提示）會維持英文；要先裝 Last Ones Standing 本體。
- **補上 Radio Trader 4.0 的新內容**（104 項）。
  - 新的無線電視窗、PWR-01 能量步槍、武裝外星人、分好類的管理員選單、更新說明。
  - 針線手下的跑腿改叫「女郎」，可以請她們跳舞。
- 補上 Knox Inventory 的新提示（21 項）：準星旁的物件名稱與動作、試穿衣物預覽、儲存失敗的訊息。
- 補上 Upgradeable Storage 的新設定（20 項）：升級加成、材料消耗、最大容量、技能需求與失敗原因。
- 補上 Vehicle Fluid Logistics Library 的丙烷設定（16 項）：丙烷罐與噴燈各能焊幾次、把噴燈裡的丙烷倒回去。
- 補上 Dead Magic 的家園與標記視窗（13 項）、Project Zomboid Optimiser 的效能分析器新功能（13 項）。
- 補上 Johnson's Motorcycles 的手動換檔與騎車時的武器提示（10 項）。

### Changed

- 舊的兩個 RPG 技能樹模組和 Survivor PDA 共用一批文字，名稱跟著統一（約 100 項）。
  - 「智慧項鍊」改「記憶項鍊」、「遠征項鍊」改「力量項鍊」、「不開心恢復」改「憂鬱緩解」，體力改稱耐力。
  - 同一格文字在不同模組代表不同效果時，會照你啟用的那個模組顯示。
- 10 個模組的作者改了英文，74 項舊譯跟著更新。
  - Radio Trader 的管理員選單拿掉「[除錯]」字樣，共 55 項。
  - Second Back Slot 的快捷欄欄位改叫「背部 (額外)」。
  - El Hombre Paja 說明要停手滿 1 個遊戲日，成癮度才會開始下降。
  - Knox Inventory 的準星選單改成捲動滾輪開啟網格。
- 刪掉 Radio Trader 與 Johnson's Motorcycles 已經拿掉的 3 項文字。

## [42.23.0-1.113.0] - 2026-12-30

### Added

- **新支援居家寢具（Homely Bedding）與它的精簡版：毯子、枕頭、床墊、右鍵選單、配方與電熱毯面板共 334 項繁簡中文。**
  - 放在地上的床墊，右鍵選單上的名稱也是中文。

## [42.23.0-1.112.0] - 2026-12-29

### Added

- **補上 Bunker Gate 的新建築與大門新功能**（28 項）：附門或附射擊孔的裝甲牆、替大門取名、兩座大門組成氣閘（一次只開一座）。
- 補上 Bicycle! 的新操作與設定（19 項）：手煞車、翹孤輪、像開車一樣的操控方式、搬運時的重量。
- 補上 Immersive Snow 的堆雪人（15 項）：右鍵選單、裝扮雪人的視窗、沙盒開關。
- 補上 Better Building Plus 的新提示（8 項）：規劃裡有沒人能建造的構件、翻修和現況對不上、玻璃牆分類。
- 補上 Better Item Info 的新資訊（8 項）：食材與調味料能用在哪些料理、看過的書還要多久才能再讀。
- 補上 Vehicle Fluid Logistics Library 的儲槽提示與沙盒設定（5 項）、Dear, Safehouse 的專屬區域提示（3 項）、技能恢復日記的製作分類（1 項）。

### Changed

- 5 個模組的作者改了英文，5 項舊譯跟著更新。
  - 技能恢復日記的自訂資料說明加上「相加」與「合併」兩種寫法，換行處也不再多出反斜線。
  - Vehicle Fluid Logistics Library 說明儲槽解除鎖定後，裝錯混合液會失效，要排空並清洗才能再用。
- 安瑞斯鎮的 M60 機槍與彈鏈盒換了物品編號，中文名稱跟著移過去（2 項）。

### Fixed

- 技能恢復日記的簡中選項名把「ModData」漏寫成「ModDat」。

## [42.23.0-1.111.0] - 2026-12-28

### Added

- **補上安瑞斯鎮（Anruisi Town）這次大改版的全部新文字**（2,073 項）。
  - 電腦：新聞、傳單、錄影帶、電視節目與留言，還有網路商城的商品與說明。
  - 電腦小遊戲：Sans 對戰、太空射擊、貪食蛇、踩地雷、撲克牌、問答的規則與按鈕。
  - 沙盒選項、地圖上的地名、新武器與彈藥、直升機操作說明。
  - 電鋸的右鍵選單會維持英文，作者把這些文字放在遊戲不會讀的位置。
- 補上 SenatorMartialArtsCore 的新招式名稱（44 項）：前踢、側踢、手刀、頂肘、膝擊與連段。
- 補上 DynamicGearRattling 的聲音設定頁（24 項）：背包與裝備晃動聲、音量變化、播放間隔。
- 補上 HDs Food Recipes 的草莓巧克力蛋糕與食譜書的釣魚說明（16 項）、TrapManager 的陷阱距離說明（7 項）。

### Changed

- 4 個模組的作者改了英文，13 項舊譯跟著更新。
  - SenatorMartialArtsCore 的「堂島之龍」改名「鬥毆: 龍」。
  - 安瑞斯鎮的直升機教學改成新的操作方式，自動駕駛要離地超過 10 公尺才能啟動。
- 安瑞斯鎮軍用背包的「背包槍位」改叫「背包武器欄位」，近戰武器也能掛。
- KR SolarOS 的「攜帶式發電機」改叫「可攜式發電機」，和其他模組的用詞一致。
- 安瑞斯鎮也有 M60，只裝它時會顯示「M60重型機槍」。

## [42.23.0-1.110.0] - 2026-12-27

### Added

- **補上 Under the Hood 的機油保養工作台**（682 項）：親手換機油、換濾芯、看機油尺，還有用壓力錶量油壓、判讀故障的整套說明與按鈕。
- **補上 Resident Evil B.O.W. NPCs 的怪物細部設定**（420 項）：20 種怪物各自的生命值、傷害、速度、視距、冷卻時間、生成地點，還有追逐時的快慢變化。
- **補上 KR SolarOS 的新武器與新選單**（346 項）：電擊槍、ARC 電擊模組、刀片刺網、電纜配線模式、裝置圖鑑與更新消息頁。
- 補上 The Only Cure+ 的假肢裝飾與接頭（41 項）：在假肢上寫字、貼貼紙、內建手錶、更換工具接頭，以及「老舊木製假肢」特質。
- 補上 Bunker Gate 的門禁密碼（39 項）：密碼面板、輸入錯誤會響警報、大門為車輛開啟的距離、關門壓死殭屍。
- 補上 Dear, Safehouse 的依房間自動標記容器（9 項）、Here Goes the Sun 的夜間模糊與夜間黑暗（6 項）、Clean HotBar 的備用彈藥顯示（5 項）。
- 補上 SOTO 的昔日酒鬼／菸鬼復發警告（4 項）、TNFP 的 3 把槍（4 項）、Wallpapers 的著色劑與木地板（5 項）、Mustang's Traits 的舊噁心復原（3 項）。

### Changed

- 10 個模組的作者改了英文，102 項舊譯跟著更新。
  - SOTO 的 17 個職業附帶特質加註「此職業已包含」，清潔加快改成 30%，加油與抽油的時間縮短 30%，「習慣屍體」現在也不受難聞氣味影響、睡得著。
  - KR SolarOS 的「太陽能充電器」改名「太陽能板」，套件、手榴彈和地雷的名稱不再加 KR。
  - Under the Hood 可親手操作的工作台改叫「沉浸式實作」，和原本的按鈕式「實作」分開。
  - The Only Cure+ 的截去整條手臂特質不再寫「無法安裝假肢」。
- 刪除 10 項模組作者已拿掉的文字，包含 Here Goes the Sun 的暴風雨去飽和度預設選單。

## [42.23.0-1.109.0] - 2026-12-26

### Added

- **新增六個模組的繁簡中文**（玩家許願，共 4,607 項）。
  - Mustang's Traits（3,728 項）：特質、職業、技能、筆記、養蜂、罐藏、釀酒、義肢、釣具，以及全部沙盒說明。
  - Tomb Stockings 2K Collection（507 項）：300 款絲襪的名稱、製作配方與分類，Easy 與 Hard 兩版都適用。
  - Bunker Gate（196 項）：大門、瞭望塔、碉堡、裝甲牆的建造名稱、右鍵選單、門禁卡與沙盒設定。
  - Resident Evil B.O.W. NPCs（125 項）：整頁沙盒設定，怪物用台灣與大陸各自熟悉的譯名。
  - Simple Transmog（43 項）：幻化視窗、選單與沙盒設定。
  - Project RunwayZ（8 項）：手鏡、製作配方與沙盒設定。更衣間視窗的文字寫死在程式裡，會維持英文。
- **補上 Dear, Safehouse 的整理面板**（43 項）：基地容器與背包清單、每個容器的設定視窗、依房間建議分類，還有「整理時保留在物品欄」。
- **補上 Long Term Preservation Extended 的香料粉**（30 項）：8 種香草、大蒜與洋蔥的粉末名稱，以及磨粉、補充調味罐的配方。
- 補上 The Only Cure+ 的 10 項新文字：電鋸假肢與仿生假肢的沙盒開關、貼紙位置、穿鞋時顯示假肢的腳或鞋子。
- 補上 Real Room Heat 2.0 的可攜式瓦斯暖爐（3 項）。右鍵選單和剩餘丙烷量寫死在程式裡，會維持英文。
- 補上 Knox Inventory 的髒水提示（1 項）。

## [42.23.0-1.108.0] - 2026-12-25

### Added

- **補上 The MRE Chronicles 的新口糧文字**（231 項）：生態城、下城區、白漫城等新口糧，連同物品說明、加熱後的名稱和沙盒設定頁都有中文。
- **補上 Long Term Preservation Extended 的肉乾新內容**（94 項）：各種生肉乾、準備配方、沙盒分類標題，還有自己做的果汁瓶名稱。
- **補上 SOTO（特質與職業大修）新版的特質**（29 項）：「例行護理」「手法嫻熟」「暗影潛行」「改進清潔」「縫補能手」「體質脆弱」，以及鼾聲與音量選項。
- 補上 Radio Trader 的直升機空投（9 項）：抵達倒數、降落點距離、空投噪音設定。
- 補上 Burd's Survival Journals 的 Job Fair 相容設定與日記特質等級（8 項）。
- 補上 AreaTasks 的「澆灌並補水」、區域搬屍體與負重上限設定（6 項）。
- 補上 Auto Move Corpses 的路線規劃、福特野馬的 3 款改裝引擎罩（各 3 項）、PSR 的無開關提示（2 項）與 ContainerSpace 的工種提示（1 項）。

### Changed

- 五個模組的作者改了英文，17 項舊譯跟著更新。
  - SOTO 有 8 個特質的數值或效果改了，例如轉移物品慢 50% 改成慢 100%，「樂觀主義」壓住不快樂的時間由 48 小時改成 32 小時。
  - Radio Trader 的空投改成落在附近，不再寫「就在你腳邊」。
  - QoL Modpack 的近戰裝填說明整段重寫，Faster Actions 的說明補上槍枝裝填和撬門。
  - The MRE Chronicles 有 3 款口糧的說明換成新的介紹。
- Long Term Preservation Extended 的 19 個沙盒選項改用作者的新名稱；裝 SE 版的玩家看到的寫法不變。

### Fixed

- **Thief Expansion 的 5 本潛行書寫對了**：原本標成「偷竊技能」，和偷竊書同名，分不出是哪一本（繁簡都改）。
- **My So-Called Snack 的動物餅乾**：簡中的馬、浣熊、公雞原本寫成「盒马」「渡鸦」「攻击」；斯皮福與斯皮福餐廳兩款繁簡都改，繁中「考拉」改成「無尾熊」。
- Dry That Food 的「洋薊」改成「薊草」，和本體翻譯包一致（繁中的 2 個物品與 1 個配方）。
- Knox Chronicles 簡中的 Martin Webb 與 Calvin Dorsey 介紹原本只有一行職稱，補回整段。

## [42.23.0-1.107.0] - 2026-12-24

### Added

- **新增 Johnson's Motorcycles（約翰遜摩托車）的繁簡中文**（#1873，711 項）：車名、零件、貨架與側箱、配方、沙盒設定、右鍵選單、物品說明和藏車地圖都有中文。
  - 選國旗的視窗照英文字母分頁，所以國名前面留一個英文字母，例如「J 日本」「G 德國」。

### Fixed

- 簡中有 5 條沙盒說明太長，右邊超出畫面、看不到句尾，現在會換行：Night Sprinters、Slow Burn，還有柳溪鎮特效的 3 條。

## [42.23.0-1.106.0] - 2026-12-24

### Added

- 補上 New Music 大改版的新文字（355 項）：自己架電台、用 CD 光碟機燒 CD-R、用昂科牌迷你音響錄混音帶、播放清單，以及一整頁新的沙盒設定。
- 補上 Unseasonal Weather 的天氣事件開關：四季每一種天氣的名稱，例如「秋日暴風雨」「煉獄日爆」（135 項）。
- 補上 My So-Called Toy 的 P4 模組卡：42 張卡的名稱、標題和背面介紹（130 項）。
- 補上 Knox Packs 的聖誕背包，以及可以自己改每種背包能裝幾個升級套件的編輯視窗（77 項）。
- 補上 Lifestyle: Hobbies 的踢侏儒志向，還有桌球、跳舞和機器人的心情提示（49 項）。
- 補上 Bicycle! 的鏈條蓋、花鼓發電機、新車色與「被殭屍撞下車的風險」設定（14 項）。
- 補上 GarageWorks 的引擎架與 Theodore 的咬傷處理設定（各 6 項）、Vehicle Skin Changer 的兩款妖狐塗裝，以及 Guns of Tien 的 P50 導軌（共 3 項）。

### Changed

- 四個模組的作者改了英文，40 項舊譯跟著更新。
  - New Music 的說明改寫 28 項，例如生成量說明寫出 0 到 4 的範圍和預設值。
  - Bicycle! 改成「高速撞上殭屍也可能摔車」，Radio Trader 的夜間事件寫出實際時段（例如下午 5 點到早上 6 點）。
- New Music 沙盒的四個選項原本只寫「音箱」「隨身聽」，看不出在調什麼，改成「手提音響生成率」這種寫法。
- 移除 New Music 作者已經刪掉的 126 項舊文字。
- **Companion Dogs 的舊譯跟上作者現在的英文**：作者改寫過不少說明，185 項舊譯重新對過（繁中 182、簡中 177），例如犬種介紹、訓練技能、照料牲畜和沙盒說明。
  - 作者把「狗狗」改寫成「同伴」「寵物」「動物」的地方跟著改，例如「我的狗狗」改成「我的同伴」。
  - 「解散」改成「取消選取」，「選擇」改成「選取」：按下去狗還是你的，只是暫時不跟著你走。

### Fixed

- **Companion Dogs 的錯譯**：不能生育的狗原本標成「無菌」，改成「不育」；狗的「耐久度」改成「健康狀況」；「背包」改成「物品欄」。
- **車尾的叫法和本體翻譯包一致**：繁中的「後備箱」「行李箱」改成「後車廂」，蓋子叫「後車廂蓋」，例如行李廂蓋配方、Dan's Shop、FriOS、F350 皮卡和車輛老化的沙盒設定。
- **皮卡和軍車的尾門配方寫對了**：86 款雪佛蘭軍車原本寫成「後車蓋」，改成跟成品一樣的「尾門」；M1010 救護車是「後車門」（繁簡都改）。福特 F 系列與 M923 軍用卡車的配方同樣對齊成品名稱。
- **「諾克斯郡」改成「諾克斯縣」**：繁中 7 處、簡中 21 處，和其他地方的叫法一致，例如 Radio Trader、The Grate Escape 與 Burd's Survival Journals。
- **地名和本體翻譯包一致**（繁簡都改）：Riverside 是「河畔鎮」、Muldraugh 是「馬爾德勞」、West Point 是「西點鎮」、Salt River 是「鹹水河」，原本有「里弗賽德」「馬爾德拉夫」「鹽河」等寫法。
- **物品和海報名稱跟著本體翻譯包改**：「木炭爐」「炭窯」統一叫「木炭燃燒桶」，CyberKiller 海報叫「賽博殺手」，棒球衫是「河畔遊騎兵」。
- **DWAP 據點選單的名字寫對了**：簡中的馬爾德勞、河畔鎮和勞里公寓三個選項，原本寫成別的據點，會選錯地方（繁中的勞里公寓同步改字）。
- **Knox Chronicles 供水任務寫清楚要帶什麼**：補上「大力膠帶」「丙烷噴燈」，「金屬管」改成物品名「鐵管」（簡中同步）。
- **Burd's Survival Journals 的日誌段落重譯**：6 段原本意思譯錯或讀不通，例如詛咒日誌與聖誕節的幾段（繁簡都改）。

## [42.23.0-1.105.0] - 2026-12-23

### Added

- 補上 Knox Inventory Beta 主選單酒吧場景的文字：暴風雪夜的對話、屋內物件描述、冬日酒吧的畫面設定與 DLSS 安裝說明（133 項）。
- 補上 Companion Dogs 的隊伍功能：同時帶多隻同伴、品種增益、隊伍面板與沙盒設定（65 項）。
- 補上 The Only Cure+ 的假肢簽名、貼紙與食用斷肢（36 項）。
- 補上 Vanilla Firearms Rework 的測試用槍枝名稱（18 項）。
- 補上 Blackout Predators Extended 的夜魔曬太陽會燃燒的設定，以及 8 張新感染區地圖的名稱（12 項）。
- 補上 Guns of Tien 的 SP101 左輪、10/22 步槍、彈匣與快速裝彈器（11 項）。
- 補上 Burning Vehicles 的滅火方式與槍擊起火設定、Real Room Heat 的時鐘縮放（各 9 項）。
- 補上 Size Matter、KI5 Engine Sounds、Easy Drop'n'Loot、CleanUI 與 Central Heating Boilers 的新選項（19 項）。

### Changed

- 五個模組的作者改了英文，34 項舊譯跟著更新：Bandits 的女強盜台詞重寫，Radio Trader 有 7 個沙盒說明改成「預設開啟」。
- Size Matter 的 NPC 體型設定註明適用 Project A-Life、Last Ones Standing 與 Project Remnants；Central Heating Boilers 的電力相容說明也更新。

## [42.23.0-1.104.0] - 2026-12-22

### Added

- 補上 Custom Backpack System 的左右肩掛配件（醫療包、工具架、雙槽、擴音喇叭、警笛、氧氣罐）與 2,142 種組合背包的名稱，共 2,404 項。
- 補上 Lifestyle: Hobbies 的 S3RV0-tron 機器人：對話、升級零件、塗裝和帽子（365 項）。
- 補上 PZLinux 的玩家交易市場、匯率與訂單追蹤（176 項），以及 Project Zomboid Optimiser 的新版設定頁（142 項）。
- 補上 Vehicle Skin Changer 的車色、車型和塗裝文書（126 項）。
- 補上 Project A-Life - Jeem Extension 的測試步驟（95 項）與 Stay With Me 的同伴語音設定（87 項）。
- 補上 Airdrop 的麥可傑克森事件（52 項）、Black Division Combat Gear 的掛包與 N-2B 派克大衣（30 項）。
- 補上 The Only Cure+ 的假肢復健與拐杖（28 項）、Bandits 的投降對白（27 項）。
- 補上 Totally's Long (Fire)Arm of the Law、Mod Manager、Radio Trader 與 Guns of Tien 的新文字（20 項）。

### Changed

- 八個模組的作者改了英文，39 項舊譯跟著更新，例如 Vehicle Skin Changer 的塗裝選單與 Project Zomboid Optimiser 的記憶體提示。

### Fixed

- **同一個模組裡，同一件東西不再有兩種叫法**：再統一 28 個模組、142 項。
  - Jeeve's PC 的文件磁碟、Global Storage SiK 的軟碟機磁碟、Junkyard Sentinel 簡中的传感器桩都跟物品名一致。
  - 二戰槍械模組裡沒翻的 Mauser 改為毛瑟。
- Industrial Distillery 的舊版提示寫錯模組名稱、點火工具誤寫成引火物，已更正。
- Project A-Life - Jeem Extension 簡中的「仓库」統一成「储备点」，測試按鈕名稱和實際按鈕相同（84 項）。
- Custom Backpack System 繁中的組合背包改用同一種寫法（148 項）。

## [42.23.0-1.103.1] - 2026-12-22

### Fixed

- **同一個模組裡，同一件東西不再有兩種叫法**：沙盒選項、說明和容器名稱改成跟物品名一致，共 23 個模組、328 項。
- Liel's Drinks 的飲料容器跟內容物用同一個品名，繁中不再混用「易拉罐」「易開罐」「飲料罐」，統一寫成「可口可樂罐」這種形式（184 項）。
  - BadWolf 改為能量飲料、Lokal 改為啤酒、LaFruit 改為果汁，12 款啤酒瓶改寫玻璃瓶，Corote 系列改為酒。
- Bundle Up! 的整捆物品與沙盒說明（38 項）、Functional Pager 的尋呼機與尋呼機塔（28 項）統一名稱。
- School's Out 的領帶與領結（18 項）、Knox Packs 的背包（10 項）與 Real Firearms 的彈藥和槍枝設定（9 項）對齊物品名。
- Junkyard Sentinel、Tomb's Wardrobe - Alternative、Chainsaw B42、Global Storage SiK 等 16 個模組的設定或物品名稱也改成一致（41 項）。
- Simple Silencers 的消音器在啟用該模組時顯示「自製消音器」，和它的沙盒選項、右鍵選單相同。

## [42.23.0-1.103.0] - 2026-12-22

### Added

- 新增 Neru Plush 與 BUTCHER VANITY Yi Xi Plush 兩款絨毛玩偶的繁簡中文：亞北音留、奕夕玩偶的物品名與坐姿、站姿切換配方（9 項），以及共用娃娃函式庫的選單與類別文字（2 項）。
- 補上 Project Zomboid Optimiser 的自訂工作區介面與降速檢查（172 項），以及 Surplus & Thrift: The 1993 Wardrobe 的新衣物（151 項）。
- 補上 Gunsmith 的口徑零件裝箱與 x100 彈藥配方（66 項）、Guns of Tien 的新槍與一體式導軌槍托（53 項）。
- 補上 Better Vanilla Firearms、MFS Community Fix、Blackout Predators Extended 與 MFS 的新物品和設定（47 項）。
- 補上 Lantern Fix 的手電筒與蠟燭光源設定（47 項）、Bunnies 的兔子遷徙設定（25 項）、Dear, Safehouse 的整理紀錄（23 項）。
- 補上 Mod Manager Extension 的資料夾選項（16 項），以及 Project Crossed 與 Clip Space 的新設定和提示（24 項）。
- 補上 CleanHotBar、Night Sprinters、Senators Martial Arts 等 10 個模組的新設定和介面文字（42 項）。

### Fixed

- CleanHotBar 的設定改成「手中物品」「武器耐久下降警告」，只在啟用 CleanHotBar 時套用，RE Hotbar 等共用代號的模組維持原譯。
- Better Vanilla Firearms 的 GS-2355／GS-2450 跟著上游改名為 SG-2355／SG-2450。
- Container Space 與 Project Crossed 移除上游已拿掉的設定，並更新 9 則說明。
- Lantern Fix、Real Room Heat 2.0、Project Zomboid Optimiser 等 8 個模組跟著上游更新說明（13 項）。
- Gunworks-gang 的 12 號鹿彈簡中補上漏掉的「号」。
- RaccoonCityB42 的生化背包在物品欄與沙盒設定不再寫成「生化危機背包」，背帶不再寫成「吊帶」，和物品名一致；兩者的減重設定改叫「減重率」。
- RaccoonCityB42 的消音器、武士之刃、大保健、車頂架設定名稱對齊物品名，密碼門的「清潔」鈕改為「清除」，拼圖視窗已開啟的提示不再誤寫成窗戶。
- RaccoonCityB42 的繁中把 Resident Evil 統一寫成「惡靈古堡」，歌名「猛独が襲う」改回日文原名。

## [42.23.0-1.102.0] - 2026-12-18

### Added

- 補上 Smart Animal Waste 的「只收集」「丟棄多餘的堆肥」設定與麻袋用完提示（51 項），以及 Smart Crop Care 的丟棄收成、自動脫粒與工作台乾燥（34 項）。
- 補上 Companion Dogs: Squad 的陣營成員照料寵物與單隻狗編隊（17 項），以及 Smart Animal Care 的自動撫摸與親密度（15 項）。
- 補上 Cheval de Frise 的刺穿殭屍功能（11 項）、TheShortcut 的建造失敗提示（8 項）與 Real Room Heat 2.0 的晾曬架進度提示（6 項）。
- 補上 Common Sense、Aegis Panel、Better Item Info 與 ApocalipseBR Regioes 的新設定和介面文字（13 項）。

### Fixed

- Anthro Traits 的飲食特質說明改成能在更遠處、更快發現食物，並註明不影響搜尋到的物品。
- Guns of Tien 的 20 個子彈、彈盒與配方名稱跟著上游改成 7.62x54mm。
- Companion Dogs: Squad 的 Treat 從「照料」改回「治療」，照料選單裡不再出現兩個同名項目。
- Smart Animal Waste、Smart Crop Care 與 Smart Animal Care 更新斷電提示、狀態排序說明和還原回收箱的詢問。

## [42.23.0-1.101.0] - 2026-12-17

### Added

- 補上 Aegis Panel 的聊天、角色權限、安全屋成員、藍圖匯入與 A-Life 設定等繁簡中文（497 項）。
- 補上 Stay With Me 的同伴互動、加油任務與語言模型設定（228 項）。
- 補上 Companion Dogs: Squad 的崗哨指南與休息任務（29 項），以及 Dear, Safehouse 的地圖標示與基地整理提示（6 項）。

### Fixed

- Aegis Panel 的「記住」和「認領」提示分別顯示伺服器設定的車輛上限，不再固定寫成 5 輛。頭頂標籤的提示也不再要求先啟用管理員能力。
- Stay With Me 更新視窗大小、親密互動與自動處理傷口等設定名稱。Companion Dogs: Squad 說明了崗哨補給方式，以及派遣寵物後的預設任務是「休息」。
- 職業與特質詳細描述更新鐵匠、焊工、石工與烹飪清單，並補上竊賊撬開門窗的加成。

## [42.23.0-1.100.0] - 2026-12-17

### Added

- 補上 HDs Food Recipes 的聖誕甜點、韓式料理與風乾食譜（127 項），以及 Guns of Tien 的物品名稱、製作選單和提示（135 項）。
- 補上 Companion Dogs: Squad 的崗哨、掩護撤退、寵物狀態與搭車提示（42 項），以及 Bianca Boxes 的水壺生成倍率設定（2 項）。

### Fixed

- Companion Dogs: Squad 的「開闢路徑」改以秒數說明持續時間，並更新技能提示和車位不足時的搭乘方式。
- 更新 Dead Man's Dossier 與 Chopper Drop 的自訂獎勵和物資設定檔位置，分別標出遊戲 42.23 前後的路徑。
- Faster Actions 補上多人模式使用噴燈建造所需的 Synapse API；The Only Cure+ 的工作台按鈕也標明能安裝義腿。
- HDs Food Recipes 更新新鮮義大利麵的風乾方式與感冒恢復效果說明，不再標示固定的風乾天數。

## [42.23.0-1.99.0] - 2026-12-16

### Added

- 跟進 21 個模組的繁簡中文翻譯，補上實用油桶的液體轉移與管線設定、安全屋的容器分類與整理、汐汐的家具家電、More Builds 的門窗與壁紙配方，以及模組管理器的收藏集、匯入與儲存提示。

### Fixed

- 依啟用的模組區分單人版與多人版油桶的操作說明，以及不同模組的空投設定，避免看到另一個模組的規則。
- 更新柳溪堡壘的技能提示、The Mission 的伏擊與市集訊息、GarageWorks 的貨架容量，以及 Faster Actions 的多人需求與速度例外。
- 修正安全屋範圍提示缺少實際格數、料理選單重複顯示「製作」、部分糖果與箱裝品名稱不一致的問題。

## [42.23.0-1.98.0] - 2026-12-15

### Added

- Clip Space 和前置模組 Container Space 新增 271 項繁簡中文，包含背包掛載、收納減重、物品、配方與沙盒設定。
- Vanilla Expanded: Gas Masks 新增 19 項繁簡中文，包含四款防毒面具有無濾芯的名稱與生成設定。
- BoatCore SP Gold 新增 79 項繁簡中文，包含船艇、拖車、零件、物品與沙盒設定。上下船、部分環形選單與空調面板仍為英文。
- Visible Door Damage 補上沙盒分頁、測試選單開關和說明的繁簡中文。畫質設定、右鍵選單與通知仍為外文。
- 電臺商人補上地堡任務、賞金與交付提示，Project A-Life 補上俘虜面板等介面文字。生活方式、屍潮之夜、斯安威斯坦和像素打擊指示也補上新選項與提示。
- Real Room Heat 補上自動冷暖氣、體溫除錯及多人檢視室溫的設定，TheShortcut 補上快捷面板的按鍵設定。
- 補上槍匠、彈藥轉換器與 Guns of Tien 的物品、配方和提示，以及 Project Zomboid Optimiser 的畫面與效能選項。

### Fixed

- Common Sense 會依啟用的版本顯示採集與撬門說明，不再把舊版的難度範圍套到新版。彈藥轉換器也會依啟用的擴充模組顯示對應的配方名稱。
- 像素打擊指示的 29 項沙盒設定說明已更新，簡體中文不再顯示舊版提示。
- 修正 Guns of Tien 的「舊版」和「預設」選項順序，更新 42.23 的暴擊與最低傷害說明。同步更新鑰匙辨識、屍潮之夜、區域提示和掉落機率說明。

## [42.23.0-1.97.1] - 2026-12-14

### Added

- Better Containers 新的物品分類與選項補上 48 項繁簡中文，包含飲品、露營、液體、醫療與各類工具的細分類，以及物品來源醒目提示。
- [B42] Mod Manager 的收藏集檢查、存檔模組清單與同步載入補上 25 項繁簡中文。
- Tsar's Common Library、Detailed Skill Tooltips、Better Trapping 與 Better Character Info 補上新增的 7 項文字。

### Changed

- 支援 PZ 42.23.0：依新版遊戲的版本資料夾規則判斷各 MOD 實際讀取的文字，31 個 MOD 改用 42.23 版的內容，Fluffy's Key Blank 的簡易版與寫實版也改讀各自的資料夾。
- Better Containers 與 Better Sorting、Lifestyle 等同時啟用時，28 個物品分類依實際啟用的 MOD 顯示各自的分類名。
- Moodle Effects Explained 的恐慌與不適說明補上新的一行：恐慌值 30 以上時，不適值目標不超過 19。
- KillCount 匯出檔與 WANTED 清單檔的說明路徑改為 Zomboid/mod_storage；Better Trapping 的陷阱距離提示改為大多數陷阱至少 80 格。
- Fluffy's Key Blank 的簡易版與寫實版分別顯示各自的鑰匙胚材料。

## [42.22.2-1.97.0] - 2026-12-14

### Added

- Knox Inventory 的「物品欄貪吃蛇」補上 28 項繁簡中文，包含模式說明、操作提示、獎勵與計分。
- CleanUI 補上控制器導覽、調整欄寬與容器按鈕大小選項；Take A Bath And Shower 補上泡泡浴、清洗瓶子與使用肥皂的選項和提示。
- 3DPrinter 補上列印失敗風險、回收所需原料與空線盤數量、電源和產量提示。
- FR 認證二手車補上車輛紋理尺寸警告，以及軍用車輛與飛馳·冥蛇免鑰匙的設定說明。
- The MRE Chronicles 補上北方林地、凍原沼澤、熱帶海岸和 SimLife 口糧的物品名與說明，以及拆封、調味和加熱配方。河蟹、燻鴨與河鰻加熱或加辣後也會顯示中文菜名。

### Changed

- Knox Inventory 的口袋容量明細將「雙手與腰間」改為「初始格數」，方便區分角色原有的格數與衣物提供的格數。
- Dynamic Evolution Z 補上領袖屍群遷移、進化月數與擊殺降低進化門檻的選項，並更新擊殺係數範例和預設說明。
- Dead Magic 的火焰箭說明改為有機會點燃目標，並補上可能引燃地面的條件。
- The MRE Chronicles 更新荒野口糧清單與綜合莓果即食燕麥的說明。

### Fixed

- 雛菊郡的修理清單不再顯示配方代碼，繁中改為「使用大人的卡片修理」，並補上「大人的卡片」物品名。
- SSR: Quest System 修正交易單價與剩餘隱藏成就數的顯示。

## [42.22.2-1.96.0] - 2026-12-14

### Added

- **新支援 Kentucky Hottie Z：4 期雜誌、人物日誌、收藏品、閱讀與戒斷狀態、特質說明和沙盒設定，共 482 項繁簡中文。** 雜誌圖片與閱讀器內寫死的英文仍維持原文。
- **8 個 MOD 更新後新增的文字補上繁簡中文（1,210 項）。**
  - 聯邦遊騎兵：Chimera 的服裝與裝備款式（1,111 項），以及在頭盔和斗篷之間切換偽裝網的配方（16 項）。
  - Guns of Tien 的物品、配件名稱和共用生成清單設定（31 項）、organizedCategories 的物品分類（3 項）。
  - 智慧牲畜照料的存放空間不足處理方式與丟棄紀錄（20 項）、黑暗捕食者擴充的夜魔斷肢設定與物品名（6 項）。
  - DMM 的模組設定、相依性提示與公告（17 項）、ApocalipseBR 的區域詳情（4 項）、HomeQuartermaster 視窗快捷鍵（2 項）。

- **7 個 MOD 更新後新增的文字補上繁簡中文（491 項）。**
  - Knox Inventory 的首次啟動設定精靈、設定頁各項說明與錄影工具（268 項）。
  - Project A-Life 的審問與囚犯上下車、無線電提示，以及多人伺服器規模相關沙盒選項（112 項）。
  - Project Zomboid Optimiser 的新設定、效能視窗與存檔修復（72 項）。
  - 現代槍械系統社群修正版（MFS_community_fix）的新物品、配方與槍燈提示（25 項）。
  - Vanilla Firearms Rework 的新彈匣、彈匣模型與 PSO-1 瞄準鏡（13 項）。
  - Dynamic Outposts 的「伺服器將檢查補給箱電力」狀態（1 項）。
  > 技術要點：追蹤器 2026-12-11 #1707–#1713，steamcmd 重抓 7 個，VFR 與 Optimiser 在追蹤器之後又更新，照現行 Workshop 版翻。
  > agy（gemini-4-neon-xhigh）5 路翻譯＋GPT-6.3 Astra 5 路複核；缺口以 prep 為準（491 鍵、469 條字串）。

### Changed

- **Chimera 的 83 件既有裝備補上配色與款式標記**，同款不同外觀不再只顯示相同的名稱。
- 智慧牲畜照料更新 7 則奶油存放與擠奶提示。QoL Compendium 的營養師雜誌說明補上版本差異：從 42.23 起不再生成，已取得的雜誌仍可使用。
- **上游改寫英文的 27 項重新翻譯**：Knox Inventory 的模組名稱與說明（20 項）、A-Life 沙盒說明（4 項）、PH's Self Care 冷卻提示改成顯示剩餘分鐘、MFS 5.7 彈匣與 Dynamic Outposts 的狀態（各 1 項）。
- **Dynamic Outposts 改用「電源」（市電、發電機或相容電源都算），相關 5 句的共用譯文改成電源用語；只裝 Claimable Outposts 時仍顯示「發電機」。**
  > 技術要點：#1714 與兩個 MOD 共用鍵，中性 JSON 譯文對兩邊都成立，各自的確切說法走條件譯文；FN Five-seveN 生成機率的中性譯文拿掉口徑（9mm／5.7mm 兩邊不同）。
- **MFS 社群修正版新定義了 21 個 Escape from Kentucky 已有的物品名與生成選項，兩邊各自顯示自己的名稱（條件譯文）。**

### Removed

- DMM 已撤下的 5 則舊版公告文字。
- A-Life 上游刪掉的 2 句無線電提示（新句只多了「或別在腰帶上」，已改用新句）。

## [42.22.2-1.95.0] - 2026-12-12

### Added

- **新支援基礎設施修復（Infrastructure Restoration）：修理變電站與淨水廠的右鍵選單、各階段說明、狀態提示與沙盒選項共 73 項繁簡中文。**
  > 技術要點：#1706 翻譯申請，own lane（As1 未收錄）；作者只附英文與俄文，CH 與 CN 都對照 EN 直譯，GPT 複核。
- **新支援樂透計畫（[B42]Project Lottery）：抽獎機、抽獎與結果視窗、兌換配方與沙盒選項共 148 項繁體中文，簡體中文沿用作者自己的翻譯。**
  > 技術要點：#1706，作者以簡中原生撰寫，CN 照抄上游（`cn_source: upstream`），只翻 CH；B41 舊鍵形 3 鍵 B42 不讀，不收（配方那鍵登記 `untranslatable_keys.json`）。

## [42.22.2-1.94.0] - 2026-12-11

### Added

- **新支援 Loose Ends（劇本編輯器、遊戲主持與故事框架）：委託、任務步驟、日誌、劇本編輯器、主持面板、教學與沙盒選項共 1978 項繁簡中文。**
  > 技術要點：#1705 翻譯申請，own lane（As1 未收錄），8 路翻譯（agy gemini-4-neon-xhigh）＋8 路 GPT 複核，改 360 鍵（長句加斷點、教學引用對齊實際選單名）；CH 與 CN 都對照 EN 直譯。
  > 同申請的 Loose Ends: The Hale Feud 沒有翻譯檔（劇情寫在 Lua 資料表），內建 Knox 故事包的標題與內文也寫死英文，都不在本包範圍。
- **3 個 MOD 更新後新增的文字補上繁簡中文（78 項）。**
  - 現代槍械系統（Escape from Kentucky）的新空投系統與沙盒選項、交易 PDA 分頁、絆線詭雷、M18A1 闊劍地雷、槍盾、A10 空襲標記，以及新槍與槍械塗裝（72 項）。
  - '93 雪佛蘭 Suburban／Silverado 的新車款 Silverado PW 與 3 個零件、'79 雪佛蘭 Camaro 的 Apocalypse 版輪胎與尾翼（6 項）。
  > 技術要點：追蹤器 2026-12-10 #1700–#1704（5 張），steamcmd 重抓 4 個全部對上 tracker state，缺口以 prep 為準（78 鍵、77 條字串）；agy（gemini-4-neon-xhigh）翻譯＋Claude 複核。
  > #1701 Better Containers 只改 `42.23/` 版本夾（現行穩定版不載入），不用改。

### Changed

- **現代槍械系統改名或新增的 6 個共用名稱，同時裝了其他槍械 MOD 時各自顯示正確名稱。**
  - 5.7x28mm 子彈、盒裝子彈、P90 彈匣（和 Brita 系列共用），嗎啡注射器、交易「需要對講機」「下次商人更新」（和 MFS 社群修正版共用）。
  > 技術要點：EFK 改英文後和其他 owner 不同，6 鍵登記 `owner_conflict_decisions.json`（中性譯名維持現值）並補 `owner_variants.json` 逐 owner 譯文（#1704）。

### Fixed

- **現代槍械系統的 4 個按鍵設定與說明、6 項武器提示（最小／最大視距、重量增減、低光源加成、暴擊率、已安裝配件）、槍燈電量原本顯示鍵名或英文，補上繁簡中文（15 項）。**
  > 技術要點：EFK 作者只在 CN 定義或完全沒定義這 15 鍵（Lua 有讀），收進 `own_translations.json`；`IGUI_ISTigerCrewLevel_Equip` 只用來量寬度、不顯示，不收。

## [42.22.2-1.93.0] - 2026-12-10

### Added

- **2 個 MOD 更新後新增的文字補上繁簡中文（208 項）。**
  - The MRE Chronicles 的 66 種新口糧與食品：物品名、物品說明、暖暖包沙盒選項（138 項）。
  - Project Zomboid Optimiser 的模組提醒（Workshop 更新通知）、存檔修復與新設定項說明（70 項）。
  > 技術要點：追蹤器 2026-12-10 #1695–#1699（5 張），steamcmd 重抓 5 個全部對上 tracker state，缺口以 prep 為準（208 鍵、193 條字串）；2 路翻譯（agy）＋Claude 複核，改 3 條（提醒視窗的 Dismiss 改「關閉」、一條說明語句不通、Nuka-Carbon 說明）。
  > #1695 Better Character Info、#1696 Dude Where Is My Car 只改 `42.23/` 版本夾（現行穩定版不載入）；#1697 Dead Magic 的新鍵包內已有譯文，三張都不用改。

### Changed

- **The MRE Chronicles 改了英文的 4 條物品說明跟著改：** 低溫艙改名「低溫休眠套艙」，其餘是上游修錯字與斷行。
- **Project Zomboid Optimiser 6 條帶參數的介面字串跟上上游寫法（`%d`／`%s` 改 `%%d`／`%%s`），主控台不再每次記一行 `Missing arguments`。**
  > 技術要點：這 6 鍵由 `string.format(getText(鍵), n)` 消費（`MPOptim_UI_SettingsV2.lua:620`、`MPOptim_SettingsRegistry.lua:69`），無參 `getText` 先把 `%%` 還原成 `%`。

### Fixed

- **75 個 MOD 的背包「類別」欄、右鍵穿法選項與物品說明原本顯示鍵名，補上繁簡中文（283 項）。**
  - 物品說明 188 項、右鍵穿法 58 項、背包類別 36 項、介面 1 項（Dead Magic 的「顯示法術瞄準路徑」）。
  - 雛菊郡、蕁麻鎮、末日鎮屍錄這類作者以簡中撰寫的 MOD，簡中照作者原文，繁中另外翻。
  > 技術要點：追蹤器 schema 12 新增 `script_key` 後首掃的缺口，84 個 MOD 290 鍵；4 路翻譯（agy）＋GPT 複核，採納修正 37 鍵。
  > 7 鍵玩家看不到（隱藏物品的類別、開發用分類哨兵、不會顯示的食用選項），登記 `untranslatable_keys.json` 不翻。
- **台北路與雛菊郡 314 個物品名原本顯示英文拼字或拼音代號（如「TheLegendoftheFlyingSwordman2」「guanlie1」），改成中文名稱。**
  - 台北路：128 本小說與七龍珠各集、60 本古籍（魯班經、本草綱目、齊民要術等），以及香菸、汽水零食、武漢小吃、燒烤、料理包、白酒、傳說武器與樂器、背包、聖衣翅膀，共 308 項；雛菊郡：彈匣與手錶 6 項。
  - 名稱照作者的中文名；繁中用台灣通行寫法（射鵰、神鵰、料理包），七龍珠用台灣譯名（比克、達爾、貓仙人等）。作者沒給中文名的「雅典娜權杖」「射手座聖衣翅膀 (展開)」依物品自譯；香菸「1916」本來就是品牌名，不動。
  > 技術要點：台北路的中文名寫在 B42 不載入的 `Items_CN.txt`（`Translator.java:247` 只讀 `.json`）；其中 175 個 DisplayName 等於 item id（含 12 道漏尾逗號的預製菜），prep 規則不列缺口，使用者 2026-12-10 核准照作者中文名補。雛菊郡照抄作者的 `CN/ItemName.json`。兩個 MOD 都是原創翻譯，新鍵落 `sources/mods/<wid>/CN/ItemName.json`＋`sources/ch/ItemName.json`。
- **Federal Rangers Chimera 的「吉利服 (下身)」改成「吉利服 (兜帽放下)」：這件是放下兜帽的上衣款，不是下身。**
  > 技術要點：`FR_Operator_Main.txt` 的 `Ghillie_Down` 是 Jacket 部位、切換選項 `AshlandUp`；簡中偏離 As1「吉利服 [下装]」，登記 `cn_overrides.json`。
- **The MRE Chronicles 的 Nuka-Carbon 汽水說明，繁中補上漏譯的「烤焦的」焦糖，「棱紋」改台灣用字「稜紋」。**
- **Project Zomboid Optimiser 11 條設定說明的繁中用詞統一：「幀率」「掉幀」改「影格率」「影格率下降」，「紋理」改「材質」，「繫結」改「綁定」，和設定面板其他說明一致。**
  > 技術要點：10 條在後備鍵 `Tooltip_MPOptim_*`（MOD 先查 `UI_MPOptim_Tooltip_*`，查不到才用它），英文相同就照 `UI_MPOptim_Tooltip_*` 的繁中；另 1 條是 `UI_MPOptim_Tooltip_JVM_BytecodeBloodCap` 的「繫結」（術語表裁定介面用「綁定」）。`SmartCap_Held` 的「鎖定幀率」是引用原版設定名，不改。

## [42.22.2-1.92.0] - 2026-12-10

### Added

- **新支援 Smart Crop Care 與 Smart Animal Care（作物箱、牲畜箱自動照料）：介面、通知、日誌、沙盒選項共 3812 項繁簡中文。**
  - 作物箱：澆水、施肥、病蟲害防治、收成存放、晾曬、播種與外出預估（1613 項）。
  - 牲畜箱：餵食、供水、雞舍、收蛋擠奶、繁殖淘汰、宰殺屠宰與外出預估（2199 項）。
  > 技術要點：#1694 翻譯申請，own lane（As1 未收錄），CH 與 CN 都對照 EN 直譯，不沿用作者附的簡中（約四成夾繁體字）。
  > 13 路翻譯（Claude）＋13 路 GPT 複核，修 795 鍵；兩個 MOD 與同作者 Smart Animal Waste 用同一套譯名。Mod.json 不收。

### Fixed

- **Frockin Splendor! Vol.1、Vol.4 的背包「類別」欄原本顯示鍵名，改成「華麗洋裝」「華麗蕾絲服飾」（2 項）。**
  > 技術要點：上游只在 LEGACY 與根目錄 media 的 `IG_UI_EN.txt` 定義這兩個 `IGUI_ItemCat_*`，42.22.2 只讀 `.json`；補進 own_translations。

## [42.22.2-1.91.0] - 2026-12-10

### Added

- **5 個 MOD 更新後新增的文字補上繁簡中文（62 項）。**
  - The Mission 玩家市集的求購單（掛單收購、向求購單出售、領取）與物品資訊（耐久、剩餘、新鮮、腐爛、破洞、補丁等）（43 項）。
  - Radio Trader B42 的中繼站名稱與距離、時間標籤（10 項）；PhunSprinters 的「光亮免疫跑屍」設定（4 項）；Growing Up 的檢查點生命數與重生等待（4 項）；that DAMN Library 的 70 款奧茲莫比爾 442 輪胎（1 項）。
  > 技術要點：追蹤器 2026-12-09 #1688–#1693（6 張），steamcmd 重抓 6 個全部對上 tracker state，缺口以 prep 為準（62 鍵）；2 路翻譯（agy）＋Claude 複核，提 1 條（簡中多寫「范围」）採納。
  > The Mission 的 `Market_OrderFilled` 英文是「%2 x%3」，但 Lua 傳入（賣家, 數量, 物品名），譯文照實際參數寫成「物品名 x數量」。

### Changed

- **The Mission 市集改了英文的 7 項跟著重譯：** 「我的上架」改成「我的掛單」（同時列上架商品與求購單），價格改成單價，手續費、空白提示與伏擊說明補上新內容。

### Fixed

- **PhunSprinters 的跑屍速度說明，簡中補上漏譯的兩句**（這是跑屍的最高速度、PhunZones 區域可以覆寫）。
- **The Mission 的「你有 %1 件可上架」改成「你有 %1 件」：** 這句現在也顯示在求購單分頁，那裡是出售不是上架。
- **Alice's Duffel Bag 的下背軍用行李袋，條件譯文從「行李袋」改成「軍用行李袋」，** 和原版背部版本同名，掛到後腰不再換名字。

## [42.22.2-1.90.0] - 2026-12-09

### Added

- **新支援 Project Crossed（感染者大改版）：難度與開局選單、死因視窗、拆除選單與沙盒選項共 206 項繁簡中文。**
  - 啟用這個 MOD 時，「殭屍化」情緒圖示改顯示 MOD 自己的「轉化」與說明。
  - MOD 改寫的廣播與電視台詞（1018 項）不翻：這些台詞和原版共用，翻了會連沒裝這個 MOD 的玩家聽到的原版廣播都被換掉。
  > 技術要點：#1687 翻譯申請，own lane（As1 未收錄），CH 與 CN 都對照 EN 直譯；GPT 複核提 16 條全數採納（2 條調整措辭）。
  > Moodles 2 鍵條件譯文經 GPT-6.2 Astra＋Claude 雙模型審核核准；RadioData 不在注入器 `VARIANT_FILES`，多人連線客戶端也不載入廣播腳本。

## [42.22.2-1.89.0] - 2026-12-09

### Added

- **16 個 MOD 更新後新增的文字補上繁簡中文（1037 項）。**
  - Radio Trader B42 的中繼站、可攜式天線、新任務、外勤日誌與戰績頁（408 項）。
  - Project Zomboid Optimiser 的效能分析器（F9）、卡頓記錄器與新設定（314 項）。
  - Wounds Overhaul 的手指腳趾壞死與截除、3D 縫合（97 項）；Blackout Predators Extended 的巢穴地圖與城鎮（52 項）。
  - Better Building Plus 的屋頂助手與工作清單（42 項）；The MRE Chronicles 的新口糧（34 項）。
  - Senators Martial Arts Core 的招式練習（26 項）；Guns of Tien 的新槍與彈匣（15 項）；Division Gadgets 的堡壘護盾與沙盒選項（14 項）。
  - Better Bodies 的體型設定（10 項）、Stay With Me 的門與彈匣選單（9 項）、EFZ 的按鍵修復（6 項），其餘 4 個 MOD 共 10 項。
  > 技術要點：追蹤器 2026-12-09 #1663–#1686（23 張），steamcmd 重抓 21 個全部對上 tracker state，缺口以 prep 為準（1037 鍵）。
  > 7 路翻譯（agy）＋GPT 複核 4 組，提 73 條：採納 70 條（6 條調整措辭），駁回 3 條。
  > Division Gadgets 的 Bulwark Shield 照 Ubisoft 繁中官方譯名「堡壘護盾」；MRE 的 CRAM 照 Fallout 中文維基「飽飽牌」。

### Changed

- **7 個 MOD 改了英文的 9 項跟著重譯。**
  - Senators Martial Arts Core 的練習說明改成新的操作方式；Better Building Plus 屋頂助手的兩條提示改寫（2 項）。
  - My So-Called Toy 的傳單換了店名（TOYZ TOYZ TOYZ）；Radio Trader 的 2 條沙盒說明，其餘 3 個 MOD 各 1 項。

### Fixed

- **Medieval Z 右手的厚皮革決鬥護臂少了「厚」，和一般版同名分不出來，改成「厚皮革決鬥護臂 (右)」（簡中「厚皮革决斗护臂 (右)」）。**
- **修正 3 個 MOD 已出貨譯文（10 項）。**
  - Radio Trader 的懸賞上游已拿掉「(WIP)」，譯文刪掉殘留的「(開發中)」（2 項）；簡中「通讯员选项」改成「操作员选项」。
  - Senators Martial Arts Core 簡中的等級／精通進度把百分比說反，改成「等级 %2 进度」；3 個連段名補上漏譯的招式。
  - The MRE Chronicles 兩條核子飲料說明的名稱對齊物品名（簡中「努卡」改「核子」）。
  > 技術要點：Alice's Duffel Bag 拿掉 `aliceSvanillaDuffelBag` 子 MOD（#1686），23 個多 owner 鍵依剩下的 owner 重新背書，譯文不變。
  > Slow Gas Mask Filters（#1669）已下架，名冊維持 active 監看；11 筆上游已刪的 own 鍵一併移除。

## [42.22.2-1.88.1] - 2026-12-06

### Fixed

- **Distillery & Biofuel Framework 的 2 條提示把隨身酒壺寫成「燒瓶」，改成「酒壺」（簡中「酒壶」），和本體翻譯包的物品名一致。**

## [42.22.2-1.88.0] - 2026-12-06

### Added

- **9 個 MOD 更新後新增的文字補上繁簡中文（303 項）。**
  - Mattnetic's Exotic Dancer Profession 的聖誕節服裝、新舞步與換裝選項（81 項）。
  - The MRE Chronicles 的配件包 B、C、新口糧與零食、技能書沙盒選項（76 項）；兩條燕麥說明補上物品實際讀取的鍵（2 項）。
  - Guns of Tien 的 ASh-12、AN-94 與 12.7x55mm 彈藥（57 項）；Escape From Zomboid Firearms 的空彈殼與材質選項（49 項）。
  - Stay With Me 同伴 NPC 的設定分頁、外觀編輯的體型級距與打破窗戶（35 項）；其餘 2 個 MOD 共 3 項。
  > 技術要點：追蹤器 2026-12-05 #1651–#1662「可能過時」（9 個 MOD），steamcmd 重抓 9 個，8 個對上 tracker state；Guns of Tien 在追蹤器之後又更新，重抽英文基準、照現行版翻（多 77 鍵、刪 2 鍵）。缺口以 prep 為準（301 鍵）。4 路翻譯（agy）＋GPT 複核 4 組，提了 19 條、全數採納。MRE 上游翻譯檔把兩條燕麥說明的鍵拼成 `Tooltip_MGsMRE_IntantOatsBerry`、`…IstantOatsMixedBerry`，script 宣告的是 `…InstantOatsBerry`、`…InstantOatsMixedBerry`，補上正確鍵。

### Changed

- **8 個 MOD 改了英文的 48 項跟著重譯。**
  - The MRE Chronicles 口糧內容物的說明改成完整描述（24 項）；Stay With Me 的設定選項改成不分男女的短標籤（14 項）。
  - Advanced Health System 的剩餘次數提示跟上新版格式，數字才會正確代入（2 項）；電擊器、縫合器的「剩餘電量」改成「剩餘次數」。
  - TheShortcut 的「透明度」改成「不透明度」（2 項），其餘 4 個 MOD 共 6 項。
- **修正 4 個 MOD 已出貨譯文的用詞（8 項）。**
  - Exotic Dancer 的舞蹈說明把肌肉疲勞誤寫成拉傷；簡中「体质」改成原版的「体格」，觀眾範圍單位改成「格」。
  - Stay With Me 缺撬棍的提示改成不分男女；IDBFS 建造壓榨機的配方名改成和物品同名；EFZ 簡中準星亮度改「分划亮度」。
  > 技術要點：AHS 上游把 `%d/%d` 改成 `%s/%s`，Lua 以帶參 `getTextOrNull(key, remaining, maxUses)` 取值。Charges 用在皮膚縫合器、霧化器、電擊器，不是電量。Need_Crowbar 不在 `BridgeData.GENDERED_KEYS`、沒有 Male 版，男性同伴也讀這句。

## [42.22.2-1.87.0] - 2026-12-04

### Added

- **21 個 MOD 更新後新增的文字補上繁簡中文（1,599 項）。**
  - Stay With Me 同伴 NPC 的讀書與收禮反應、家務與看家工作、翻牆與車內台詞、除錯面板與沙盒設定（566 項）。
  - Living World 的交談視窗、話題與回答、心願委託、關係階段與新說明頁（438 項）；Smart Animal Waste 的回收箱地圖標記、儲物容器取用與堆肥紀錄（43 項）。
  - Burd's Survival Journals 的除錯面板、日記匯出匯入與基準資料訊息（143 項）。
  - Senator 武術核心的手動出招提示與連段（101 項）、Airdrop 的 PVP 區域設定（65 項）、My So-Called Toy 的車輛與特質收藏卡（54 項）。
  - Guns of 93（41 項）、Manual Save & Slot Manager（38 項）、Spare Engine Parts Crafting（28 項）、Knox Packs（24 項）。
  - Guns of Tien（14 項）、倖存者簡報（11 項）、'69 Chevrolet Camaro（10 項）、詳細技能提示（9 項），其餘 6 個 MOD 各 1–5 項。
  > 技術要點：追蹤器 2026-12-04 #1616–#1649「可能過時」（33 個 MOD），steamcmd 重抓 33 個都對上 tracker state。缺口以 prep 為準（1,598 鍵）：Stay With Me 的 issue 只列最新一輪 +2，前一輪新增的約 540 鍵在更早的 tracker commit。7 路翻譯（agy）＋GPT 對抗複核 7 組，提了 159 條、全數採納；Living World 說明頁引用的交談視窗標籤，跟著複核後的標籤定稿改。'69 Camaro 的尖刺防撞犁配方，上游翻譯檔把鍵拼成 `69camaroMakeFrontSpoikedPlow`、script 宣告的是 `…SpikedPlow`，補上正確鍵。8 個 MOD 只動了 42.23 Pre-Release 版本夾，Wandering Hordes 只是子 MOD 資料夾改名，有效分支的鍵與英文都沒變，不用改譯文。
- **As1「統一模組漢化」v3.15.0 新收、本包原本沒翻的 188 項補上繁中。**
  - Sandevistan（66 項）、Vietnam War Rations（47 項）、Better Building Plus（17 項）、Radio Trader（9 項）、Wingsmith 飛機零件（7 項）等。
  > 技術要點：追蹤器 #1632。Knox Inventory 測試台 531 鍵照 2026-10-22 裁定登記 unshipped 第六類，不出貨。Better Building Plus 的藍圖與 Wingsmith 的 7 個飛機零件，As1 只給 B42 不讀的 `ItemName_` 前綴鍵（Wingsmith 上游自己的翻譯檔也是），補上裸鍵（verify [15]）。

### Changed

- **簡中改用 As1 v3.15.0 的新版譯文（約 16,400 項）。** 繁中不受影響。
  - 這些文字原本由本包自行翻譯，As1 收錄後簡中照 As1（共 21,818 項，其中約 5,400 項和本包原譯相同），共 49 個 MOD。
  - 最多的是 Living NPC（5,124 項）、Casualties Undead（1,982 項）、Lost Province（1,756 項）、Senator 武術核心（1,579 項）。
  - 其次是 Definitive Descriptions（1,548 項）、Real Room Heat 2.0（1,501 項）、Sandevistan（1,126 項）、Better Building Plus（1,012 項）。
  - As1 譯錯的 487 項保留本包原譯，例：照舊版英文翻的沙盒預設值與按鍵、G4 Operator 譯成「执政官」、Kerenzikov 譯成「黑蕾丝」。
  - 多個 MOD 共用的 Brita 彈匣名只照其中一個 MOD 寫型號、電台雜訊 `<bzzt>` 也被翻掉，這些也保留原譯。
  > 技術要點：追蹤器 #1632。`as1-list` 2,075 項、名冊補登 0；`snapshot.json` 重釘 v3.15.0（time_updated 1796297170；As1 拿掉 `42.22/`，`source_tree` 改 `42`；90 檔、唯一鍵 236,612、歸屬 231,674、覆蓋 96.2%）。split 帶 `--allow-low-evidence`，接受 632 條 owner edge 消失（上游改版移除，EN 鏡像都在）。worklist 23,116 鍵：22,308 鍵原在 own 層，繁中移進 `sources/ch` 並刪 own 條目；81 鍵是 As1 收了上游已刪的鍵，從 git 歷史取回舊譯；188 鍵由本包補繁中、531 鍵 Knox 測試台、8 鍵空白值。`judge` 初篩 844 鍵＋機械掃描 222 鍵，3 路代理裁決，`cn_overrides` 491 鍵（保留原譯 487、另寫新譯 3、空白 1）；裁決時順帶修正繁中 5 鍵（例：生命徵象面板的 `MIN-1` 是每分鐘次數，原譯「最低-1」）。3 個 owner 裁決錨點改用 As1 值（AN-94、城市迷彩 ALICE 背包、WD-40）。
- **MOD 改了英文的已出貨文字跟著改（62 項）。**
  - Manual Save & Slot Manager 與 Smart Animal Waste（各 10 項）、Spare Engine Parts Crafting 與 Living World（各 6 項）。
  - Burd's Survival Journals（5 項）、Stay With Me、Knox Packs、Plysken Solar Revolution（各 4 項），其他 7 個 MOD 各 1–3 項。
  > 技術要點：As1 衍生層改 `sources/ch`＋`cn_overrides`，own 層經 `apply_translations` 更新，Living World 與 Smart Animal Waste 走 own 目錄。上游刪掉的 7 個鍵移除本包譯文。

### Fixed

- **複核時找出的舊譯錯誤（50 項）。**
  - Burd's Survival Journals 把書寫用的筆寫成「鋼筆」（原版的普通筆叫「原子筆」），改成「原子筆、鉛筆等書寫工具」（5 項）。
  - Stay With Me 的座位視窗寫死「她」，男性同伴也會看到，改成「同伴」；漂白劑與清潔液照原版流體名（2 項）。
  - My So-Called Toy 的珂賽特模型簡中照官方車名「珂赛特」（8 項）；Airdrop 的「啟用軍方空投」其實是允不允許軍用物資，改成「允許軍用物資」（1 項）。
  - Senator 武術核心 4 個連段的簡中（例：「八臂连击终结」改「八肢连招」）。
  - '69 Chevrolet Camaro 的配方名與車名繁中統一寫「雪佛蘭Camaro」，和物品名一致；車頂架的「容量」改「儲物空間」、車名多出的「製作」拿掉（27 項）。Spare Engine Parts Crafting 的配方名照原版物品名「引擎零件」（3 項）。
  > 技術要點：As1 層以 `sources/ch`＋`cn_overrides` 修，own 層經 `apply_translations`。另一個 MOD 的 '79 Camaro 物品名也寫「科邁羅」，整個 MOD 一致，不動。

## [42.22.2-1.86.0] - 2026-12-03

### Added

- **12 個 MOD 更新後新增的文字補上繁簡中文（1,110 項）。**
  - Long Term Preservation Extended 的乾燥與烘烤蔬果、霍馬斯零食、茶包、烤盤料理、鹽漬肉、熬油與罐裝食品（553 項）。
  - The MRE Chronicles 的 S.T.A.L.K.E.R.、三角洲行動、逃離塔科夫、異塵餘生聯動口糧、不融冰塊與生成設定（435 項）；另補 3 道加熱料理的熱食名稱（6 項）。
  - Guns of Marz Extension: Guns of Tien 的槍口安裝裝置、消音器、喉縮與存檔遷移選項（51 項）、Project Zomboid Optimiser 的新最佳化設定（38 項）。
  - Water Pipes（12 項）、PH's Self Care 的伸展與深呼吸設定（10 項）、Snake's ModPack 的光頭殭屍紀錄與彩蛋（4 項）。
  - Smart Animal Waste（3 項）、Blackout Predators Extended 的奇美拉（2 項）、that DAMN Library 與 More Car Features + Spawn Zones Expansion（各 1 項）。
  > 技術要點：追蹤器 2026-12-03 #1583–#1614「可能過時」（32 個 MOD），steamcmd 重抓 31 個對上 tracker state；Snake's ModPack 排程後又更新，重抽英文（多 1 項）。7 路翻譯（agy）＋GPT 對抗複核 5 組，提了 108 條、採納 100 條；不採納的是點名原版物品要照官方簡中（「孢子甘蓝」）、本體 Bacon Strip＝培根片、同英文已出貨的配方名。MRE 的 6 個加熱名稱鍵上游 Translate 沒有、Lua 用英文 fallback，走 own 層。17 個 MOD 只是先加了 42.23 Pre-Release 版本夾，有效分支沒變，不用改譯文。

### Changed

- **MOD 改了英文的已出貨文字跟著改（44 項）。**
  - Long Term Preservation Extended 的罐裝果汁與醃製食品配方、熬油配方（22 項）。
  - The MRE Chronicles（7 項）、Guns of Tien（5 項）、PH's Self Care 拿掉按摩後的說明（4 項）、Smart Animal Waste（4 項）、Snake's ModPack（2 項）。
  > 技術要點：As1 衍生層改 `sources/ch`＋`cn_overrides`，own 層經 `apply_translations` 更新，Smart Animal Waste 自帶 CN 走 own 目錄。Guns of Tien 拿掉的 2 個存檔沙盒選項 Lua 已不使用，從 own 層刪除。

### Fixed

- **Guns of Marz 拿掉舊版子 MOD 後，條件譯文與裁決跟著更新（#1615，142 條）。**
  - Guns of Marz 的「步槍與霰彈槍」物品名恢復出貨，戰術換彈的沙盒說明改回現行英文的譯法。
  - Long Term Preservation Extended 8 種烤板棒狀食品的簡中維持「X (整托)」，和同 MOD 的鹹餅乾一致。
- Long Term Preservation Extended 奶油南瓜汁的簡中原本寫成「西葫芦汁」，和櫛瓜汁同名，改成「笋瓜汁」（4 項）。
  > 技術要點：條件譯文依 owner 帶回舊組重簽 78 組、退役 10 組、`Recipes|DryFish` 多 2 個 LTPE owner；`MakeJar`／`OpenJarOfFood` 英文只修拼字（Vegtables→Vegetables），GPT-6.2 Astra（max）與 Claude 確認沿用核准。裁決重簽 46 條、刪 10 條，unship 3 個 STANAG 換簽名、FakeItem 解除。

## [42.22.2-1.85.0] - 2026-12-01

### Added

- **9 個 MOD 更新後新增的文字補上繁簡中文（170 項）。**
  - The Mission 的玩家市集與同時進行多個全服任務（62 項）、Senators Martial Arts Core 的斷肢物品與血跡設定（39 項）。
  - Farming Expansion 的可可樹、咖啡樹與巧克力、咖啡加工配方（46 項）。
  - Radio Trader 的跑腿據點搬移指令與 Project Remnants 選項（8 項）、TNFP 的槍械店生成選項與原型槍（5 項）。
  - Better Item Info 的鑰匙收集紀錄（4 項）、Live Wire（3 項）、Better Containers 的多選物品（2 項）、PZTrainer（1 項）。
  > 技術要點：追蹤器 2026-11-30 #1572–#1582「可能過時」（11 個 MOD），steamcmd 重抓 10 個對上 tracker state；Radio Trader 排程後又更新，`backfill-en --force` 重抽（多 1 項）。4 路翻譯（agy）＋GPT 對抗複核 3 組，提了 24 條、全部採納，另採 1 條範圍外的 PZTrainer 舊譯修正。Simple Belt Flashlight 新版本資料夾的 3 項英文與已出貨相同，不用改。

### Changed

- **MOD 改了英文的已出貨文字跟著改（49 項）。**
  - Till Death Do Us Part - Marriage Companion 的無線電招募設定（28 項）。
  - The Mission 的伏擊上限、全服任務結束與定期重置（9 項）；PZTrainer 的功能說明改成需要以 -debug 啟動（9 項），創意模式的「車輛機件」一併改成「車輛維修作弊」。
  - Better Containers、Radio Trader、Senators Martial Arts Core 各 1 項。
  > 技術要點：PZTrainer 把 MOD 資料夾從 `PZTrainer B42.20` 改名成 `PZTrainer`，tracker 只列成對的刪除＋新增（修改 0 項），逐鍵比新舊英文才找出 9 項改動。As1 衍生層 5 項改 `sources/ch`＋`cn_overrides`，own 層 44 項經 `apply_translations` 更新。TNFP 上游拿掉的 2 項沙盒文字在 As1 衍生層，照 split 不變式保留。

## [42.22.2-1.84.0] - 2026-11-30

### Added

- **6 個 MOD 更新後新增的文字補上繁簡中文（1,917 項）。**
  - Wess Admin Tools 新版管理面板（725 項）與 Wess Admin Tools: Server 的伺服器管理介面（590 項）。
  - Wess Quartermaster 的基地倉儲與補給（309 項）、Wess Animal Companions 的夥伴與畜群（240 項）。
  - Willowbrook Bastion! 的音效音量設定與戰術棒球帽縫製配方（51 項）、Area Tasks 的拆解數量選項（2 項）。
  > 技術要點：追蹤器 2026-11-29 #1564–#1571「可能過時」（8 個 MOD），steamcmd 重抓全部對上 tracker state。10 路翻譯（agy）＋GPT 對抗複核 5 組，提了 153 條、採納 150 條（不採的 3 條只改參數順序）。同一個 MOD 拆成幾路平行翻譯時，複核前先定好共用譯名（例：Wess Admin Tools 的 Travel 頁＝傳送、Vitals＝生理狀態），複核逐條對齊。Willowbrook 沙盒檔新增的 20 個帶點號音量鍵（`Sandbox_WillowbrookEffects.FXVol*`）沒有程式讀取，登記 `untranslatable_keys.json`；Willowbrook 的簡中照抄作者附的簡中。

### Changed

- **MOD 改了英文的已出貨文字跟著改（63 項）。**
  - Wess Admin Tools: Server 27 項，Wess Admin Tools、Wess Animal Companions 各 7 項，Wess Quartermaster 5 項。
  - Willowbrook Bastion! 的消音器名稱與沙盒生成機率說明（7 項）、Under the Hood: Summer Car 的煞車油作業（6 項）、Area Tasks（3 項）、Hardship: Brawling（1 項）。
  > 技術要點：As1 衍生層改 `sources/ch`＋`cn_overrides`，own 層經 `apply_translations` 更新，own 目錄（Willowbrook、Hardship）改 `sources/mods/<wid>/CN` 與 `sources/ch`。另 2 項英文只差 `%%` 跳脫，譯文不動。

### Fixed

- **Wess 系列、Area Tasks 與 Willowbrook Bastion! 的 29 項舊譯修正。**
  - Wess Admin Tools：「為發電機供電」改成「啟動發電機」，長距離「跳躍」改成「傳送」。
  - Wess Admin Tools: Server：加經驗值的簡中提示改成英文技能名（指令只收英文）。
  - Wess Animal Companions：「解除以生效」改成「放開滑鼠以套用」，「不長毛」改成「不產羊毛」。
  - Wess Quartermaster：「此配方不需要任何材料」改成「材料與工具都備齊了」。
  - Area Tasks 的拆解上限提示；Willowbrook 傳奇武器總開關說明裡的彩蛋選項編號改成 1.4。
  > 技術要點：GPT 對抗複核附 Lua 出處指出、主代理逐條核對後修正（As1 層 27 項走 `cn_overrides`／`sources/ch`，own 層 1 項，own 目錄 1 項只改繁中，簡中照抄作者原文）。

### Removed

- **上游拿掉的 4 項文字不再出貨。** Wess Admin Tools 1 項、Wess Quartermaster 3 項。

## [42.22.2-1.83.0] - 2026-11-29

### Added

- **7 個 MOD 更新後新增的文字補上繁簡中文（214 項）。**
  - Junkyard Sentinel 的電力系統：電池櫃、逆變器、太陽能板與風力發電機（121 項）。
  - Snake's ModPack 的鮪魚、樹枝堆配方、紀念碑與兩張傳單（27 項），Project Zomboid Optimiser 的新設定（27 項）。
  - Guns of Tien 的 Bizon 與 Vityaz（19 項）、Radio Trader B42 的直升機屍群選項（10 項）、Last Cup Coffee（6 項）、Better Vanilla Firearms（4 項）。
  > 技術要點：追蹤器 2026-11-28 #1554–#1562「可能過時」（9 個 MOD），steamcmd 重抓全部對上 tracker state。2 路翻譯＋GPT 對抗複核採納 16 條。Surplus & Thrift 新增的 20 個物品都是 `hidden = true` 的替身、沒有名稱，不用翻。Snake's ModPack 傳單的 `Print_Media_*_info` 版面值照抄英文。

### Changed

- **MOD 改了英文的已出貨文字跟著改（8 項）。** Radio Trader 的對講機發光說明（4 項）、Snake's ModPack 的長木棍堆改成 24 根（2 項）、Senators Martial Arts 的閃避與格擋按鍵名（2 項）。
  > 技術要點：As1 衍生層 4 項改 `sources/ch`＋`cn_overrides`，own 層 4 項經 `apply_translations` 更新。
- **關掉「有新的 MOD 文字衝突時提醒我」選項的玩家，進遊戲時不再先檢查翻譯衝突。** 開著的玩家照舊。
  > 技術要點：`CatModLang.maybeNotify` 先看選項再讀衝突資料；`openList` 呼叫 `open` 時補傳第三個參數 `nil`（家族 `verify_mod.py` 第 1c 項，`kahlua_args_baseline.txt` 清空）。

## [42.22.2-1.82.1] - 2026-11-28

### Fixed

- **4 個 MOD 的介面數字顯示成「%d」、「%2$s」或每幀報錯的問題修正（12 項）。** 這些介面開著時不再每幀往 console 寫錯誤。
  - Extensive Health Rework Evolved 的疾病階段與嚴重程度（2 項）。
  - Functional Pager 的訊號塔編號與傳呼人數（8 項）。
  - Hybrid Gun Repair 的武器整體狀況、Take A Bath And Shower 的浴缸更新時間（各 1 項）。
  > 技術要點：2026-11-28 查證 Workshop 玩家「TICK 占用高」時全掃出貨值對上游 EN 的佔位寫法。這幾處照 As1 原版同步的簡中，佔位寫法和上游 MOD 現在的寫法對不上：MOD 帶參 `getText`（數字先轉字串）遇到 `%d`／`%.1f` 拋 `IllegalFormatConversionException`，每次呼叫記 WARN、畫面顯示字面；EHR 疾病列與 PagerMod 訊號列在繪製函式裡取值，每幀一次。TABAS 寫 `%2`、MOD 只傳一個參數。HGR v2 改成 render 裡 `string.format(getTextOrNull(key), avg)`，本包 `%1%%` 經 formatFixer 變 `%1$s`，Kahlua `string.format` 每幀報錯、狀況值畫不出來。另把 Plysken Solar Revolution `IGUI_PSRComputerPanel_MoreDevices` 改回上游的 `%%d`（無參取值不記 WARN；本機版本找不到呼叫處）。全部照上游 EN 的寫法改 `sources/ch`＋`cn_overrides`＋`ch_review_state`。

## [42.22.2-1.82.0] - 2026-11-28

### Added

- **新增支援 Pond Keeper - Fischzucht & Kaviar (Fish Farming & Caviar)（養魚池與魚子醬）的繁簡中文（102 項）。**
  > 技術要點：#1545 翻譯申請（Steam 討論串，Patzzzz），使用者 2026-11-27 核准 own lane 收錄 3827721851。上游 1.0 只附英文與德文；`Translate/EN` 6 檔 102 鍵、零本體鍵碰撞。CH 與 CN 都對照英文直寫，GPT 對抗複核採納 12 條（例：水太髒時暫停的是繁殖，飢餓死亡倒數照走；同種魚提示的 `%1` 是每池上限，不是現有魚數；注水只看主物品欄）。名冊、`gen-watchlist`、`backfill-en` 建基準。
- **7 個 MOD 更新後新增的文字補上繁簡中文（110 項）。**
  - Radio Trader B42 的面對面交易跑腿、據點與包裹委託（71 項）。
  - Loot Tracker 的群組分享（14 項）、Black Powder Gunsmithing 的新槍（8 項）、'79 Chevrolet Camaro 的 Apocalypse 版零件（7 項）、MFS Community Fix（7 項）等。
  > 技術要點：追蹤器 2026-11-27 #1540–#1544、#1546–#1552「可能過時」（12 個 MOD），另含已關的 #1535 在 11-26 收到、沒處理到的一輪（Arcadia RV Interiors 3773972040）。steamcmd 重抓 13 個 MOD 全部對上 tracker state。2 路翻譯（Living World 2 項由主代理直寫），每路 GPT 對抗複核，採納 18 條（例：Radio Trader 包裹提示的 `%1` 已展開成「某商人 的跑腿」；「Trader voice lines」要取消勾選才靜音；Camaro 車頂架照安裝欄位寫「車頂行李架」）。Wandering Hordes 新增的 `Old_*` 子 MOD 594 鍵、Forged by Combat 的 `42.22` 夾 15 鍵英文都和已出貨的相同，不用改；ETW 3 個翻譯統計鍵照第五類不出貨。

### Changed

- **MOD 改了英文的已出貨文字跟著改（9 項）。** Radio Trader 的懸賞與借款討債，需要的 NPC 模組從只有 Bandits 改成四選一（4 項）、ApocalipseBR Regioes 的區域設定說明（4 項）、Vanilla Fishing Fix 的魚群說明（1 項）。
  > 技術要點：As1 衍生層改 `sources/ch`＋`cn_overrides`，own 層經 `apply_translations` 更新。Arcadia RV Interiors 上游修了 14 個 own 鍵英文的亂碼，只更新 `own_translations` 的 `en` 錨點，譯文不變。
- **Viewpoint - 3D RVs 的 GridRV 子 MOD 被上游拿掉，房車備份提醒與裝甲手冊說明改成直接出 Dead Works Nomad RV 的譯文（3 項）。**
  > 技術要點：#1553（裁決過時）。owner 衝突消失：2 筆 unship 與 1 筆 translate 裁決、3 組條件譯文、2 筆 `unshipped_keys` 退役，DeadWorksNomadRV 組的譯文寫進 `sources/ch`＋`cn_overrides`。MFS Community Fix 新增 .357 彈藥 3 鍵的 owner：散裝併入 GaelGunStore 組、盒裝加進 `skip_owners`、整箱新增不核准組（只把 Rounds 換成 Ammo，照本體譯文），重新簽名。

## [42.22.2-1.81.1] - 2026-11-27

### Fixed

- **翻譯衝突提醒與清單的排序改得更穩，避免少數情況下排序出錯、提醒跳不出來。**
  > 技術要點：`CatModLang.sortSafe(list, comp)` 有 2 處呼叫不傳 `comp`；Kahlua 對少傳的固定參數不保證補 nil，`comp` 可能讀到堆疊殘值（家族 `pitfalls.md`「選用參數用 `...` 接」）。改成 `sortSafe(list, ...)`、`local comp = ... or less`。家族 `verify_mod.py` 換新模板（第 1c 項）後抓到。E2E `conflict-notice-sp`（9950X3D `mlv-notice-ch-1c1127`）25 項全 ok。

## [42.22.2-1.81.0] - 2026-11-26

### Added

- **27 個 MOD 更新後新增的文字補上繁簡中文（2,165 項）。**
  - Aegis 管理面板的規則手冊、自動化排程、設定包與玩家面板（783 項）。
  - Vanilla Foods Expanded 的新料理與食材（437 項）；Under the Hood Summer Car 的架車、焊接與車輛故障（277 項）。
  - Guns of Tien（273 項）、Complete Vanilla Firearms Expansion（112 項）、Beyond Ten（65 項）等。
  > 技術要點：追蹤器 2026-11-25 #1510–#1519、#1523–#1539「可能過時」（27 個 MOD）。steamcmd 重抓核對 corpus_hash；Guns of Tien（3820183693）、Guns of 93（3183820077）在排程之後又更新，以 `backfill-en` 重抽後照現行版翻。11 路翻譯、每路 GPT 對抗複核，採納 313 條（例：Aegis 規則手冊開關啟用時拒絕接受會斷線，譯「必須接受規則手冊」；Under the Hood 動作選單的參數是車頭／車尾；Beyond Ten 的 above 10 從 11 級起算，譯「超過 10 級後」）。上游刪除且現行 Workshop 已無引用的 own 鍵 9 個自 `own_translations` 與 `ch_review_state` 刪除。#1520–#1522 三個 MOD 已下架，已保留的翻譯照舊出貨。

### Changed

- **MOD 改了英文的已出貨文字跟著改（451 項）。** Bundle Up! 的打包設定說明（252 項）、Escape From Zomboid 槍械的彈藥包（132 項）、Guns of Tien（31 項）、Beyond Ten（14 項）等。
  > 技術要點：As1 衍生層改 `sources/ch`＋`cn_overrides`，own 層經 `apply_translations` 更新；本體鍵與已有 owner 衝突裁決的鍵不落地（中性值由裁決定）。
- **Guns of Tien 新版改了 39 個 Guns of Marz 物品的英文名稱（多半拿掉廠牌），啟用它時顯示照新英文翻的名稱。**
  - 例：M1911手槍、870型霰彈槍；沒裝 Guns of Tien 時照舊顯示原名（柯爾特M1911手槍、雷明頓870霰彈槍）。
  > 技術要點：追蹤器 #1509（裁決過時）。39 筆 translate 裁決重新簽名、JSON 中性值不變，`owner_variants.json` 補 Guns of Tien 組；英文的 `Model N` 一律寫「N型」（沿用 corpus 的 1875型、666型）。Thompson .45 ACP 100 發彈鼓的衝突已消失（MFS 移除該物品），裁決與條件譯文退役，譯文不變。
- **M&P、Shh9 消音器與手槍槍口安裝裝置的共用名稱改成兩個 MOD 都說得通的寫法。** 消音器寫「(9mm)」，槍口安裝裝置寫「9mm系列」；啟用個別 MOD 時照舊顯示它自己的寫法。
- **幾個 MOD 的舊譯名稱與句型統一（507 項）。** Vanilla Foods Expanded 的碗、鍋料理照本體譯名，Bundle Up! 設定說明、Guns of Marz 槍名與零件等。
  > 技術要點：#1510–#1539 複核回報的舊譯不一致。VFE 128 項（碗、蒸煮鍋、粗製鍋具、烘焙盤、烘烤板）、Bundle Up! 337 項（說明句型、滑桿標題、中型手柄、鐵管）、Guns of Marz 與格洛克彈匣 17 項、EFZ 簡中 inventory 19 項、Aegis 玩家面板 6 項。FAL 維持「自動步槍」（中文通稱，corpus 22 鍵同寫法）。Guns of Marz 的 4 個衝突鍵連同 `owner_conflict_decisions`、`owner_variants` 一起改。

### Fixed

- **沒裝中文字型 MOD 的玩家，原本看不到的標點補回來。** 原版中文字型畫不出 … — “” – → 等字，以前顯示成空白（例：「15–30°」變「1530°」），現在換成畫得出的字（......、「」、－、～、￫）。
  - 繁中 6,149 項、簡中 7,355 項；已裝 MinidoracatLangFor42 字型的玩家也會看到換過的字。
  > 技術要點：`sources/glyph_fold.json`＋`build_mod.fold_glyphs`（出貨字元代換），verify_dist 增 [21]；`ch_review_state` 對出貨值重錨 4,476 條（truth-model.md #19）。`scripts/verify_mod.py` 換成家族最新模板。
- **繁中幾個簡體與日文字形改正（28 項）。** 闻→聞、榅→榲、鲃→䰾、暁→曉、隠→隱；傑克羅素㹴犬、斯塔福郡鬥牛㹴的「㹴」原版字型畫不出，改寫成「梗」（16 項）。
- **Guns of Marz 的 5.56x45mm 100 發 STANAG 彈匣恢復顯示中文。** 以前顯示英文，現在顯示「5.56x45mm 100發STANAG彈匣」。

## [42.22.2-1.80.0] - 2026-11-23

### Added

- **49 個 MOD 更新後新增的文字補上繁簡中文（5,868 項）。** Knox Buildworks 建造選單的商店招牌、Vanilla Expanded 家具、海報與招牌（1,857 項）；Escape From Zomboid 槍械的新槍、配件與改裝欄位（1,288 項）；Radio Trader 的夜間商人匿名者、銀行搶案、存款箱、吃角子老虎機與委託重製（446 項）；Stay With Me 的牧場與農務工作、同伴台詞（286 項）；Guns of Tien 的彈藥部件裝箱、槍械出現範圍與刺刀設定（280 項）；Companion Dogs: Squad 的崗哨與駐守（215 項）；Guns of 93 的新彈種與彈藥說明（184 項）；Aegis 管理面板的建造規劃器、藍圖與建築修復（178 項）；HDs Food Recipes 的食譜書（157 項）；My So-Called Toy 的 CARDDAM 卡片機（140 項）；The Mission（95 項）；Senators Martial Arts Core（80 項）；Pinoy Survival Foods（76 項）；農耕擴充（73 項）；DMM 模組管理器（60 項）；AnruisiTown 的直升機操作說明（29 項）；Roadworthy 的儀表板與保養設定（22 項）；其餘 32 個 MOD 合計 402 項。
  > 技術要點：追蹤器 2026-11-22 #1445–#1508「可能過時」（62 個 MOD）。steamcmd 重抓 62 個 MOD：59 個 corpus_hash 相符；Companion Dogs: Squad（3797252771）、NATO 槍械包（3243805556）、DMM（3821006088）在排程之後又更新，照 tracker.md 在本機以 `_persist_state`＋`refresh_manifest` 套用現行版，照現行版翻。14 路翻譯、每路 GPT 對抗複核，採納 352 條（例：EFZ 的 front trunnion 是「前節套」、短名同步改；Guns of 93 的 total hit count 是單次射擊可命中的目標數上限；Radio Trader 匿名者要每位玩家親自接聽才會解鎖；Companion Dogs 的 Treat 是治傷，不是一般照料）。own 目錄 4 個 MOD（AnruisiTown、Roadworthy、CleanUI、Vehicle Kit Library）寫 own 目錄 CN＋`sources/ch`，`cn_source: upstream` 的簡中照抄作者。Daisy County 新增的 5 個物品名照 2026-10-04 裁定（只收地圖選單）不收。
- **新增 Living World [NPC] [B42] 整包繁簡中文（2,218 項）。** NPC 的對話與心情、管理視窗（總覽、工作、裝備、基地、紀事）、隊伍人物卡、NPC 建立器、敘事者、倖存者廣播與隊伍無線電、右鍵選單、沙盒選項與內建說明頁都有中文。
  > 技術要點：#1463 翻譯申請，使用者 2026-11-23 核准 own lane 收錄（3837614147）。作者附的簡中約三分之一的值夾繁體字，不照抄；CH 與 CN 都對照上游 1.8.0 的 EN 逐鍵直寫。8 路翻譯（對話 2、旁白與廣播 1、介面 2、說明頁 2、1.8.0 新增 34 鍵與 3 鍵重譯 1），每路 GPT 對抗複核，採納 251 條（例：土匪要的是物資不是現金、陣營識別物是布巾不是整套衣服、區域工具的「封閉區域」其實是「完成標記」）。own 目錄 `sources/mods/3837614147/CN`（IG_UI 1,972、ContextMenu 152、Sandbox 75、UI 18、ItemName 1）＋`sources/ch`＋`ch_review_state`；零 vanilla 碰撞。Lua 寫死的英文人名 Theodore、咬傷日誌查不存在的 `IGUI_LW_Diary_Ask_nil` 等上游問題屬 JSON-only 邊界外，整理給提交者轉告作者。

### Changed

- **上游改了英文的已出貨文字跟著改（408 項）。** Escape From Zomboid 槍械（129 項）、Guns of 93 的彈種名（114 項，例：10mm Auto、.22 LR、.30-06 春田）、Radio Trader 的沙盒說明補上「需要開啟進階交易」（37 項）、農耕擴充（34 項）、Whose Key Is This（15 項）、The Mission（12 項）等。
  > 技術要點：As1 衍生層 330 鍵改 `sources/ch`＋`cn_overrides`，own 層 62 鍵經 `apply_translations` 更新；另 16 鍵只改英文寫法（Arcadia 的亂碼 `â€“`、DMM 的 `->`），只更新 own `en` 錨點。40 個重譯鍵不落地：24 個是本體鍵（JSON 不出貨），16 個已有 owner 衝突裁決（中性值由裁決定）。上游刪除的 20 個 own 鍵（現行 Workshop 已無引用）自 `own_translations` 與 `ch_review_state` 刪除；As1 衍生層的刪除鍵照 split 不變式保留。
- **多個槍械 MOD 共用的 Shellholder／Shotgun Shell Holder（`Base.ShellHolder`）通用譯名改成「霰彈托架」。** 舊譯「彈殼托」把霰彈誤作彈殼；所有加入這個物品的 MOD 都顯示新譯名。
  > 技術要點：translate 裁決改 ch／cn 並補 reason，As1 層 `sources/ch`＋`cn_overrides` 同改（open-issues.md 2026-11-23 第 (1) 項）。
- **5 個新出現的同鍵衝突改成對每個 MOD 都成立的譯名，各 MOD 專屬的寫法改由條件譯文顯示。** ALICE 黑色揹帶（NATO 槍械包 American Prototypes 與 Better Vanilla ALICE Suspenders）統一為「愛麗絲揹帶 (黑色)」，簡中一併修掉「皮带和吊袜带」的誤譯（同 MOD 的護林綠、城市迷彩、冬季迷彩一起改）；車輛零件「微波爐」在 Whennyago Initiative 啟用時寫「房車微波爐」；EFK 的輕型槍背帶在 MFS 社群修正版啟用時寫「槍背帶 (輕型)」，提示各自顯示「重量 -0.5」與「雙手槍械, 重量低於 4」；Common Sense 撬開門窗的沙盒說明改成三版都成立的「開啟或關閉本模組的撬開門窗機制.」，新版另寫「取代原版撬開門窗的機制, 也可以撬開車門.」。
  > 技術要點：open-issues.md 2026-11-23 第 (2) 項。`owner_conflict_decisions.json` 新增 4 筆 translate（`Base.Bag_ALICE_BeltSus_Black`、`IGUI_VehiclePartmicrowave`、`Gunpart.Sling_cat`、`Sandbox_CommonSense_PryingMechanic_tooltip`）與 1 筆 unship（`Tooltip_Sling_cat`，`unshipped_keys.json` 同步），`owner_variants.json` 補對應條件譯文；`--owner-report` 重生 OWNER_CONFLICTS.md。
- **簡中修正幾個明顯的錯譯。** Escape From Zomboid 槍械約 90 個開彈藥盒配方由「弹匣拆盒」改成「打开盒子」（開的是彈藥盒，不是彈匣）；Saiga-9 卡賓槍的簡中名稱改用拉丁字母；Propane Refuelling 的「Take Propane」由「拆下丙烷」改成「取出丙烷」；Stay With Me 男性同伴的「你坐下時跟著坐下」不再寫成「她」。
  > 技術要點：As1 衍生層改 `cn_overrides`；開盒配方對齊同 MOD 既有的繁中「開啟盒子 (N 發)」與 7 個簡中「打开盒子 (N 发)」。
- **其他順手修正。** Radio Trader 接下懸賞的訊息補上漏譯的「已標示在你的地圖上」；Knox Buildworks 的 Dr. Oids 海報統一用原版譯名「奧茲博士」；Ammo Maker 的鹿彈彈丸與它的整盒、模具、製作與回收配方補上英文寫明的「00號」規格（7 項），和這批 Guns of Tien 的整箱、整件同名。
  > 技術要點：Dr. Oids 一般海報屬 As1 衍生層（`sources/ch`＋`cn_overrides`），大幅／寬幅海報與畫作屬 own 層；Ammo Maker 6 鍵屬 As1 衍生層、`ProduceBalls00` 屬 own 層。

## [42.22.2-1.79.0] - 2026-11-23

### Changed

- **Guns of 93 改了彈藥與槍名的英文，啟用它時顯示的專屬譯名跟著改。** .308、.30-30 彈藥加上「溫徹斯特」，9mm 改稱「9mm 帕拉貝倫子彈」，.30-06 加上「春田」，10mm 整箱寫成「10mm Auto」，Cobray M10 衝鋒槍與彈匣、7.62x39mm 橋夾、.308／.223 彈鏈都照新英文改。.357、.38、.44 只拿掉 Round 字樣，照舊顯示本體翻譯包的譯名。Guns of 93 新加的消音器說明也有專屬譯文（武器配件、無需工具）。
  > 技術要點：追蹤器 #1425（owner 衝突裁決過時 66 條）。11-17～11-20 Guns of 93（3183820077）改彈藥英文、NATO 槍械包 American Prototypes 附加包與 Better Vanilla Firearms 進 census、Exhaustive Power Rework 改沙盒說明。19 條 translate 裁決與 2 條 unship 裁決（`Base.308Belt`、`Base.556Belt`，`unshipped_keys.json` 的 `owner_signature` 同步）重新簽名，JSON 中性譯名都不變。45 條條件譯文照 `_stale_variants` 重分組：衝突鍵的 Guns of 93 組照新英文重譯；本體鍵新組送 GPT-6.2 Astra max＋Claude 雙模型審核，15 組核准（.30-30、.308、.223、9mm Parabellum 單發／盒裝／箱裝各 3 組，.45 Auto 盒裝與箱裝 2 組，加上彈藥帶），.357／.38／.44 的 9 組只差 Round 判無須覆寫、不出貨。`Bullets45` 的 Guns of 93 改成 `.45 Auto` 後併入 GaelGunStore_Legacy 已核准的同英文組，核准沿用。Guns of 93 拿掉 `Recipes|OpenBoxOfBullets100` 後只剩 Better Vanilla Firearms 一個 owner，條件譯文與裁決退役，出貨的「彈藥拆盒 (100發)」不變。
- **Better Vanilla Firearms 把原版彈藥帶改名 Shotgun Shell Holder，啟用它時顯示「霰彈托架」。** 和其他 MOD 的 `Base.ShellHolder` 同名物品譯名一致。
- **Exhaustive Power Rework 的「工具會損壞」沙盒說明補上「噴燈也會消耗丙烷」。** 只在啟用這個版本時顯示；另外兩個 EPR 版本照舊。
  > 技術要點：JSON 中性譯名維持三版共通的「工具用於維修時會損失耐久度. 預設: 開啟」；steamcmd 重抓 3786970737，`sandbox-options.txt` 的 `EPR.ToolsConsumed` 預設仍是 true。
- **Knox Drugs 的右鍵「注射」併入同英文的條件譯文組。** 顯示的字和之前一樣。
  > 技術要點：追蹤器 #1509（11-22 排程）：3674663295/KnoxDrugs 進 census，`ContextMenu|ContextMenu_Inject` 英文是裸 `Inject`，裁決「注射」照舊成立、重新簽名，條件譯文併入 Inject 組。

## [42.22.2-1.78.0] - 2026-11-16

### Added

- **Bandits NPC Tweaks 新增的 CB 無線電廣播補上繁簡中文（531 項）。** 六位播報員（迪克、露比、卡爾、汪達、桑尼、海斯）各有口吻的開場、目擊、移動回報與收尾台詞，地點與人數用語，無線電設定頁、廣播紀錄、匪徒管理器介面，以及「匪徒 NPC 調整 CB 無線電」分頁與兩個新沙盒選項。
  > 技術要點：追蹤器 2026-11-16 #1433「可能過時」。steamcmd 重抓 3796757031，corpus_hash 相符。廣播由 `BNT_Radio.lua` 以佔位（`{here}`、`{there}`、`{n}`、`{place}`）與上色標記（`{h:…}`、`{f:…}`、`{p:…}`）拼接：地點與人數用語先定好再分 3 路翻譯，每路 GPT 對抗複核，採納 33 條（例：Cal、Ruby 的「一群／幾個」改「一夥／一些」，避免代入「共兩人」「共二十人」時不通；barricaded 是設障固守、不是路障；四個按鈕開的是收音機操作面板）。城鎮名與目的地由 Lua 填英文，譯文照實保留英文。MOD 自帶 CH／CN 只當參考（全形標點、用語不同）。
- **16 個 MOD 更新後新增的文字補上繁簡中文（1,641 項）。** The Mission 的每週任務、劇情章節、職業任務線與管理員建立任務的引導畫面（306 項）；Project A-Life - Jeem 擴充的基地區域、居民、同伴與發布前檢查步驟（299 項）；Junkyard Sentinel 的無人機塔、特斯拉塔、彈簧板與廢料迫擊砲（280 項）；Bandits Improved AI & Radio Expansion 的對講機語音、招募伐木工與營地台詞（229 項）；Knox Inventory 的傷口處置面板與用藥提示（216 項）；Radio Trader 的匯入匯出設定檔、車場與新對話（166 項）；Bodily Functions 的內急發作與沖馬桶（54 項）；Arcadia RV Interiors 的房車認領與電源（30 項）；Snake's ModPack 的剪報、邪教雕像與 Le Gourmet Ultimate 介紹（27 項）；Project A-Life（11 項）；Project Zomboid Optimiser（8 項）；AHS（6 項）；Theodore（4 項）；Unseasonal Weather、Hardship: Inertia（各 2 項）；Xanny Arms（1 項）。
  > 技術要點：追蹤器 2026-11-16 #1426–#1444「可能過時」。steamcmd 重抓 18 個 MOD，corpus_hash 全數相符。6 路翻譯、每路 GPT 對抗複核，採納 36 條（例：The Mission 的伏擊摘要是「遭到」殭屍伏擊；Knox 的 `Take it` 同時用於菸品，寫「使用」；Snake's ModPack 的 caña 是甘蔗牆；A-Life Jeem 測試步驟引用的按鈕照簡中「准备环境」）。Knox Inventory 新增的 93 個 `IGUI_KnoxTB_*` 測試台鍵照 2026-10-22 裁定登記 `untranslatable_keys.json`、不翻。Jeem 另寫的原版車名鍵 `IGUI_VehicleNameSportsCar_ez` 歸本體翻譯包，登記 `unshipped_keys.json` 第三類、不出貨。Hardship: Inertia 是 own 目錄，2 鍵寫 own 目錄 CN＋`sources/ch`。Bandits Improved AI 的 Bandit 照同 MOD 已出貨譯文寫繁中「暴徒」、簡中「匪徒」。上游 EN 檔裡的 4 條西班牙文（Snake's ModPack）照原意翻成中文。

### Changed

- **Bandits NPC Tweaks 改寫的 25 個沙盒說明跟著改。** 說明文字拿掉最小、最大、預設數值，改寫 CB 無線電頻率、廣播模式、同伴與襲擊間隔等說明；兩個沒有作用的選項說明改成「在目前版本的匪徒模組中沒有作用」，啟用 Bandits NPC Tweaks 時選項名稱標示「(未生效)」。
  > 技術要點：追蹤器 #1433。As1 衍生層 25 鍵改 `sources/ch`＋`cn_overrides`。追蹤器 #1425：Tweaks 把 `Sandbox_Bandits.CorpseSwapper`、`.DensityScore` 的 `[DOES NOTHING]` 改成 `(not active)`、`.OriginalBandits` 的 this mod 改成 the Bandits mod，3 鍵的裁決與條件譯文重新簽名；Tweaks 組的條件譯文改成「(未生效)」，重查 Bandits 42.22 原始碼三個選項的行為未變，JSON 中性譯名不動。
- **10 個 MOD 改了英文的已出貨文字跟著改（55 項）。** Bodily Functions 的膀胱、腸道容量改以毫升設定，大小膀胱與腸道特質說明改寫（12 項）；Project A-Life - Jeem 擴充的基地上限隨居民增加、跟隨同伴的步調（12 項）；Snake's ModPack 的彩蛋獎勵訊息換成新的標題圖（10 項）；The Mission 的任務重置改成只重置每週任務，sequence 改稱任務線（7 項）；Radio Trader 的自訂物品說明與商人台詞（5 項）；Unseasonal Weather 的極端溫度說明（4 項）；Bandits Improved AI 的對講機音效音量、Project A-Life 的聲望門檻說明（各 2 項）；Project Zomboid Optimiser（1 項）。
  > 技術要點：追蹤器 #1426–#1444。As1 衍生層改 `sources/ch`＋`cn_overrides`，own 層經 `apply_translations` 更新 `en` 錨點。They Knew Too Much 的 28 鍵只把 `%` 改成 `%%`，譯文原本就是 `%%`，只更新錨點。Bodily Functions 刪掉的 own 鍵 `IGUI_BF_CleanWasteFailed` 在現行 Lua 已無引用，自 `own_translations` 與 `ch_review_state` 刪除；另 9 個刪除鍵屬 As1 衍生層，照 split 不變式保留。
- **三個 Cheat Menu 共用的管理員權限訊息改成不帶 MOD 名。** Rax 重生版把訊息改成 You can now use Rax's Cheat Menu，和 CheatMenuPX、Cheat Menu Reloaded 的英文不同，譯文改成「您現在可以使用作弊選單了」，三個版本都適用。
  > 技術要點：追蹤器 #1439。`UI|UI_CMRB_Message_AdminGrant` 新增 translate 裁決（signature `9a076d64914e2feb`），As1 層 `UI`、`UI_CMRB` 兩檔同改 `sources/ch`＋`cn_overrides`。

## [42.22.2-1.77.0] - 2026-11-15

### Added

- **11 個 MOD 更新後新增的文字補上繁簡中文（90 項）。** Long Term Preservation Extended 的削皮系統：骨製、石製削皮器、去皮蔬果、果皮與菜皮（45 項）；Hybrid Gun Repair 的槍身與機匣升級名稱、升級提示（11 項）；PhunLewt 的區域戰利品上限與穿戴物品保護（10 項）；Exact Minute Clock 的體重單位選項、Radio Trader 的更新說明與 Last Ones Standing 1993 選項、Survivor Briefing 的兩種新簡報外觀（各 4 項）；Railroader 的柴油消耗設定、Project Zomboid Optimiser 的效能分析畫面（各 3 項）；Definitive Descriptions、Live Wire、SSAULAVI（各 2 項）。
  > 技術要點：追蹤器 2026-11-15 #1412–#1424「可能過時」。steamcmd 重抓 13 個 MOD，corpus_hash 全數相符。2 路翻譯、每路 GPT 對抗複核，採納 1 條（Exact Minute Clock 的 weight 是 `getNutrition():getWeight()` 的角色體重，標題寫「體重單位」）。Hybrid Gun Repair 新增的 10 鍵英文只寫在上游死檔 `IG_UI_EN.txt`，Lua 以 `getText`／`getTextOrNull` 讀，照英文補；另一鍵 `IGUI_HGR_Upg_Receiver_PolishedSeer` 是 Lua 實際查的鍵名（上游翻譯檔拼成 `PolishedSear`），以 Lua 的 `displayName` 當英文補進 own 層。#1413 Pallontras Crossbows 把 `42.20` 夾的內容搬回 `42.0`，有效分支的文字、物品與配方不變；#1412 SSAULAVI 新增的 4 個刀鞘物品只當身上外觀、不進物品欄，沒有名稱。LTPE 的 `LTPE.VegetablePeeler`、`LTPE.OrganicAnimalFeedBag` 只在上游 `ItemName.json`、現行 script 沒有定義，照樣補譯。

### Changed

- **上游改了英文的已出貨文字跟著改（35 項）。** Legendary Katana Wakizashi 的刀鞘配方由「製作」改成「上色」（20 項）；Long Term Preservation Extended 的採集時間與岩鹽比例選項（12 項，其中 11 項只是英文寫法改變、譯文不變）；Radio Trader 的 NPC 模組選項說明加上 Last Ones Standing 1993、Survivor Briefing 的簡報外觀數量改成 25 種、Railroader 的贊助者名單（各 1 項）。
  > 技術要點：own 層 34 鍵經 `apply_translations` 更新 `en` 錨點，As1 衍生層 1 鍵改 `sources/ch`＋`cn_overrides`。LTPE 的 `EnableSaltRockFromBoulders_tooltip` 英文把 `%` 改寫成 perventage（上游錯字），繁簡中文拿掉 `(%%)`。
- **Long Term Preservation Extended 的果汁名稱改用原版蔬果名（14 項，只改繁中）。** 水蜜桃汁改桃子汁、梨子汁改梨汁、地瓜汁改紅薯汁、白花椰菜汁改花椰菜汁，和這次新增的去皮蔬果、原版物品同名。
  > 技術要點：As1 衍生層 14 鍵（物品名 12、液體名 2）改 `sources/ch`，簡中原本就照官方名、不動；依 2026-10-24 使用者裁定（MOD 物品以原版物品為組成時照 LangFor42 名稱）。
- **Hybrid Gun Repair 新舊兩版共用的 33 個介面文字改由同一份譯文顯示。** 啟用新版時不再另外套用新版專用的寫法，例如零件更換選單顯示「更換為此零件: 零件名」。
  > 技術要點：追蹤器 #1425。新版 `HybridGunRepair_v2` 把舊版的 `IG_UI_EN.txt` 複製進自己的 `42/`，census 同分支取死檔值後兩個 owner 英文相同、衝突消失，33 組條件譯文報過時；執行期新版仍讀 `IG_UI.json`。照 variants.md「上游移除一方 owner」退役：刪 `owner_variants.json` 33 鍵 66 組與 `owner_conflict_decisions.json` 33 筆 translate 裁決，JSON 中性譯名原本就對兩版成立、不變。

## [42.22.2-1.76.0] - 2026-11-14

### Added

- **16 個 MOD 更新後新增的文字補上繁簡中文（1,358 項）。** Under the Hood Summer Car 的排氣系統（觸媒轉換器、排氣管、吊耳、背壓檢查）、漏液汙漬與儀表震動設定（480 項）；柳溪堡壘新增的武學系統「天地人我行」與武器詞條（373 項）；Stay With Me 的同伴親密互動、字幕與語音設定（203 項）；Aegis 管理面板的建造規劃器與藍圖（81 項）；Radio Trader 的尋寶委託、密封箱與金屬探測器（75 項）；Modern Firearms System 社群修正版的穿甲彈、40mm 榴彈與配方（42 項）；Live to Fight Another Day 的場景設定（28 項）；Project Zomboid Optimiser（25 項）；Guns of Tien 的 SR-25、TMP、Groza 等槍械（23 項）；Mailbox Stories 信件收藏夾（11 項）；另有 Flesh & Blood、IDBFS、Book Tracker、Project Dirtroad、Sun Is Gone、Cry of Fear 怪物 NPC（各 2–6 項）。
  > 技術要點：追蹤器 2026-11-12 #1371–#1389「可能過時」。steamcmd 重抓 19 個本批 MOD，18 個 corpus_hash 相符；Project Zomboid Optimiser 在排程之後又更新（新增 755 鍵），以 `backfill-en --force` 重抽後在本機套用 state 與鏡像，照現行版翻。6 路翻譯、每路 Codex 對抗複核，採納 23 條（例：Radio Trader 的挖掘加成是百分點、Aegis 的 Stick fence 照原版「粗糙木圍欄」、Project Dirtroad 的 powered railcars 是動力軌道車）。柳溪堡壘是 own 目錄、`cn_source: upstream`：簡中 374 鍵逐字取作者 `Translate/CN`（機械比對零差異），繁中以作者簡中為主直寫；Workshop 項目新增第三個子模組 `TianDiRenWoXing`，補進 metadata 的 `mod_ids`。
- **'93 Ford F-Series 新增的 F-350 平板貨車與 F-450 系列補上繁簡中文（54 項）。** 玩家回報 F-350 雙排座平板貨車的車名、行李箱與左右側儲物箱顯示英文；F-450 拖吊車、救護車、廂式貨車、傾卸車的車名、零件與製作配方一併補上。
  > 技術要點：追蹤器 #1390。車名 7、零件欄位 16、零件物品名 16、配方 16（含 `Dismantle Tires`）；零件欄位照原版 `IGUI_VehiclePart*` 寫法（`Trunk Storage` 照 `IGUI_VehiclePartTruckBed`「行李箱」）。未實機截圖，依 prep 缺口歸零判定。
- **另外 7 個 MOD 更新後新增的文字補上繁簡中文（348 項）。** Project A-Life 的手機與桌上電話、無線電來電、任務方位提示、日誌按鈕位置、直升機音樂與 Companion Dogs 相容等沙盒選項（244 項）；Guns of Tien 的 HK416 系列與 .22 彈藥配方（53 項）；Build Your Own Kayak 的多種顏色獨木舟、皮革蒙皮與重新上漆配方（28 項）；Fists of Survival 的傷害、爆擊與連擊彈出視窗選項（8 項）；Grab and Drop 的放置、放進行李箱與物品醒目提示（6 項）；Theodore（5 項）；Project Zomboid Optimiser（4 項）。
  > 技術要點：追蹤器 2026-11-14 #1402–#1411，另含同一輪排程在 #1381、#1389 追加的更新。steamcmd 重抓 12 個 MOD，11 個 corpus_hash 相符；Project Zomboid Optimiser 在排程之後又更新，這次照追蹤器當時的英文翻，留給下一輪排程。3 路翻譯、每路 GPT-6 Astra 對抗複核，採納 8 條（例：A-Life 的任務方位以城鎮為基準、距離以玩家為基準，拆開寫；接聽無線電要「已開機且有電」；Companion Dogs 的狀態照已出貨的「恐慌」「極度恐懼」；`HeliMusicNone_tooltip` 引用實際開關標籤「直升機音樂」）。#1409 Keep Them Out 新增 `42.22` 版本夾的 161 鍵與既有譯文同值、無缺口；#1407 Extraction Mode 新增的腳本物品沒有 DisplayName，無可出貨鍵。
- **另外 12 個 MOD 更新後新增的文字補上繁簡中文（1,493 項）。** Girlfriend Mod 女友同伴的雙人活動（跳舞、按摩、猜拳、睡前聊天）、送禮與工作陪伴台詞（878 項）；The Mission 的自訂任務、任務線與層級、金幣餘額與管理設定（272 項）；Live Wire 擴充的斷路器箱、斷路器、光控開關與市電（191 項）；Companion Dogs（56 項）；Long Term Preservation Extended 的蔬菜糊、餅乾與巨石採鹽設定（44 項）；Plysken Solar Revolution 的電池組群組（14 項）；柳溪堡壘重排的沙盒選項（14 項）；Jeeve's Claims 的管理員代領與選人視窗、Jeeve's Drops、Jeeve's Zones（共 16 項）；Modern Firearms System 社群修正版的 40mm 彈藥掉落設定（5 項）；Radio Trader 的車輛分級（3 項）。
  > 技術要點：追蹤器 2026-11-13 #1390–#1400，另含同一輪排程在 #1371、#1378、#1384 追加的更新。steamcmd 重抓 14 個 MOD，12 個 corpus_hash 相符；柳溪堡壘與 Jeeve's Claims 在排程之後又更新，以 `backfill-en --force` 重抽後在本機套用 state 與鏡像。6 路翻譯、每路 GPT-6 Astra 對抗複核，採納 76 條（例：Live Wire 新的 Breaker Board 簡中改「断路器箱」以免和既有 Electrical panel「配电箱」同名；The Mission 交付任務照指定物品寫「M9 手槍」「軍用對講機」；柳溪堡壘 13 條沙盒說明的預設值照 `sandbox-options.txt` 實際值寫，上游英文與簡中仍是舊值）。
- **新收錄「天地任我行」（柳溪堡壘作者把武學系統獨立成新的 Workshop 項目）。** 原本跟著柳溪堡壘翻好的武學、招式與秘笈說明搬到新項目名下，作者改過的 27 項說明跟著更新，並補上新增的音效音量設定（29 項）。
  > 技術要點：使用者 2026-11-14 核准 own lane 收錄 3839474970（`cn_source: upstream`）。`TianDiRenWoXing` 自 3479667649 移出：335 鍵由 `sources/mods/3479667649/` 搬到 `sources/mods/3839474970/`（307 鍵作者簡中未變、27 鍵重譯繁中並改取新簡中），新增 29 鍵；`IGUI_TDRWX_Node_SHXZ_S2` 上游已清空（`TDRWX_Def.lua:1958` 註明暫無效果），不出貨。名冊、watchlist 與 EN 基準一併建立。

### Changed

- **上游改了英文的已出貨文字跟著改（20 項）。** Stay With Me 的每日友誼與戀愛上限、同伴輪盤預設按鍵等沙盒說明（5 項）；Gunsmith 的 SWAT 車輛 AR-15 生成說明（3 項）；Better Vehicle Dynamics 的 ZombieBuddy 安裝提示（2 項）；Under the Hood 的漏液清理選項與漏點判斷（2 項）；Radio Trader 的服飾來源選項（2 項）；Modern Firearms System 社群修正版的彈藥掉落說明與誓約勝利之劍配方名（3 項）；柳溪堡壘灰燼使者的武器說明、Sun Is Gone、Guns of Tien 各 1 項。
  > 技術要點：own 層 13 鍵經 `apply_translations` 更新 `en` 錨點，As1 衍生層 6 鍵改 `sources/ch`＋`cn_overrides`，柳溪堡壘 1 鍵改 own 目錄。
- **上游改了英文的已出貨文字跟著改（90 項）。** 柳溪堡壘沙盒選項加上章節編號、槍聲音量拆成槍聲與消音器各四項、戰爭使者改名與武器說明（49 項）；Live Wire 產品名改成 LiveWire、嗡嗡聲音量說明（25 項）；The Mission 擊殺與步行任務的數量（11 項）；'93 Ford 的 F-350 輪胎與雙式車輪（4 項）；Modern Firearms System 社群修正版的彈藥掉落說明（1 項）。
  > 技術要點：own 層 29 鍵更新 `en` 錨點，As1 衍生層 12 鍵改 `sources/ch`＋`cn_overrides`，柳溪堡壘 49 鍵改 own 目錄（簡中逐字取作者 `Translate/CN`，只把「」改成 “”）。Real Room Heat 2.0（#1398）8 鍵英文只把 `%` 改成 `%%`，譯文不變、更新錨點。
- **The Mission 與 '93 Ford 的幾處舊譯修正（8 項）。** The Mission 追蹤器的「預備」改成「可領取」、「活的足夠久」錯字、擊殺任務量詞統一、「啟用初夜」改「啟用第一夜」、任務欄位已滿的提示照現行英文、距離單位改「公尺」；'93 Ford 舊車型的貨廂零件欄位「後車廂容量」改「行李箱」。
  > 技術要點：譯者與複核回報的範圍外項目，As1 衍生層 7 鍵走 `sources/ch`＋`cn_overrides`，own 層 1 鍵。
- **Long Term Preservation Extended 的 8 個烤板物品名與 Modern Firearms System 社群修正版的 M629 左輪登記共用鍵裁決，名稱不變。** 兩個版本同時存在時，各自啟用會顯示自己的名稱（例：M629 Stealth Hunter）。Modern Firearms System 社群修正版把原版兩把左輪改名為 M625 4 英吋與 6 英吋，啟用時跟著顯示。
  > 技術要點：追蹤器 #1391、#1378、#1401。`owner_conflict_decisions.json` 新登記 9 筆 translate，`owner_variants.json` 新增 9 鍵 18 組；`Base.Revolver`、`Base.Revolver_Long` 照 `_stale_variants` 重分組，MFS 兩組經 GPT-6 Astra xhigh 與 Claude 雙模型審核核准，Escape from Kentucky 兩組核准沿用。
- **Modern Firearms System 社群修正版新增的穿甲彈和 Gael Gun Store 共用物品鍵，9 個改成兩邊都成立的名稱，2 個不出貨。** 7.62mm、5.56mm、.45 穿甲彈與整盒名稱不再帶只有一方寫的口徑細節與發數；`.38 Special`／6.8mm 穿甲彈兩個 MOD 指的是不同口徑，改由各 MOD 啟用時顯示自己的名稱。
  > 技術要點：`owner_conflict_decisions.json` 新登記 11 筆（9 translate、2 unship），`owner_variants.json` 新增 11 鍵 22 組條件譯文；`unshipped_keys.json` 新增 `Base.Bullets38AP`、`Base.Bullets38APBox`。
- **上游改了英文的已出貨文字跟著改（15 項）。** Build Your Own Kayak 的錄影帶教學台詞、黃色獨木舟與雙頭船槳（7 項）；Project A-Life 的子彈穿透、對話視窗樣式與直升機頻率說明（4 項）；Exact Minute Clock 的鬧鐘保險選項（2 項）；Dark Presence、QoL Compendium 各 1 項。
  > 技術要點：own 層 9 鍵更新 `en` 錨點，As1 衍生層 6 鍵改 `sources/ch`＋`cn_overrides`（簡中只改英文有變的句子）。

### Fixed

- **Under the Hood Summer Car 手持診斷器的故障碼說明改回英文（39 項）。** 診斷器螢幕只有英文字模，中文會整行顯示成問號；這些文字原本也會出現在舊的診斷視窗，MOD 更新後只剩診斷器螢幕會顯示。
  > 技術要點：追蹤器 #1379。`RVM_ShowDiagnosticScannerWindow` 已無呼叫者（`RVM_ConnectDiagnosticReader.lua:100-108`、`RVM_ScanFromDriverSeat.lua:77-85` 都只開 `RVM_ScannerDevice`）；`UI_RVM_Scanner_E*`／`P*`／`Generic_*`／`Age*` 37 鍵自 own 層撤下並登記 `untranslatable_keys.json`，本批新增的 2 鍵直接登記不翻。未實機截圖，依原始碼判定。
- **Project Russia 的切爾諾澤姆斯克地圖在選單恢復顯示中文。** 作者把地圖資料夾改名後，選單標題與說明讀不到原本的譯文。
  > 技術要點：追蹤器 #1375。地圖資料夾 `Chernozemsk` 改名 `Chernozyomsk`，英文未變；沿用舊譯補進 own 層 `Chernozyomsk.json`。

### Removed

- **柳溪堡壘上游已刪除的 7 個武器詞條說明。** 舊存檔仍會讀到的「聖焰」「淨化」兩個詞條名稱保留。
  > 技術要點：追蹤器 #1371。7 鍵在現行 Lua 只剩註解或未使用的常數；`Tooltip_WB_Perk_HolyFlame`、`Tooltip_WB_Perk_Purify` 仍由 `WB_RHT.perkLabel` 拼鍵讀取（`WB_RingHiltTier_Def.lua:1947`），保留。
- **Live Wire 上游已刪除的 24 個介面文字，以及柳溪堡壘已刪除的 4 個沙盒選項。**
  > 技術要點：追蹤器 #1399、#1371。Live Wire 24 鍵在三個子 MOD 的 Lua 與 script 逐鍵搜尋（含拼接鍵名）無引用，自 own 層刪除；柳溪堡壘 `SuppressorVolume`、`VestDropChance` 與說明在現行版只剩註解。
- **Project A-Life 上游已刪除的 8 個介面文字（SHINTO 錄製器），以及 Build Your Own Kayak 已刪除的 1 個提示。**
  > 技術要點：追蹤器 #1408、#1410。9 鍵在現行 Workshop 內容的 Lua、script、JSON 逐鍵搜尋無引用，`sources/en` 全庫也無其他 owner，自 own 層刪除。As1 衍生層的 `UI_GrabAndDrop_options_show_icons`、`Sandbox_ALifeDriving` 依 split 不變式保留。

## [42.22.2-1.75.0] - 2026-11-12

### Added

- **As1「統一模組漢化」v3.14.0 新收的 29 個 MOD 同步提供繁中，As1 還沒翻到的文字由本包補上（11,373 項）。** Under the Hood Summer Car 的引擎、油液、電系、冷卻、煞車、點火、冷氣與各診斷工作台（6,395 項）；Girlfriend Mod 的同伴 Emily 對話、指令與設定（2,415 項）；Live Wire 的離網供電與電工技能（494 項）；直升機包（黑鷹、阿帕契、小鳥、EC135、奇歐瓦）（404 項）；They Knew Too Much 的試驗藥物與受試病患（283 項）；Ellie 的刺青店 V4（179 項）；Loot Tracker 搜刮追蹤（157 項）；Albion 的識字模組（130 項）；Size Matters 體型自訂、更好的原版 ALICE 背包（各 122 項）；可閱讀的 HottieZ 雜誌（95 項）、Real Water 真實水體（93 項）；另有 It's Quiet, Too quiet.、GarageWorks 車庫收納、自製獨木舟、Steel Sights 戰車砲手視角、豐田 Tacoma 越野皮卡、Viewpoint x A-LIFE、真實匍匐、Theodore 兒子同伴、M151A2 吉普車、即時刮刮樂、Operator Gear、'49 Ford 8N 曳引機、CD: 牲畜護衛犬、KI5 引擎聲、'85 Club Car 高爾夫球車、Ithaca 近戰動作、簡易腰掛手電筒+（各 3–61 項）。
  > 技術要點：追蹤器 #1362。`as1-list` 補登 29 個 MOD、`backfill-en` 29/29；`snapshot.json` 重釘 v3.14.0（time_updated 1794372911、source_tree 42.22；As1 89 檔、唯一鍵 213,505、歸屬 209,074、覆蓋 96.1%）。split 帶 `--allow-low-evidence`，接受 379 條 owner edge 消失（上游改版移除，EN 鏡像都在）。worklist 20,920 鍵全數處理：19,749 鍵原本在 own 層，繁中移進 `sources/ch` 並刪 own 條目；72 鍵從 git 歷史取回舊譯；As1 新收的 1,085 鍵由本包補繁中（12 條 `cn_fix`）；Knox 測試台 157 鍵登記 unshipped 第六類（2026-10-22 裁定）。prep 缺口 11,505 鍵分 17 路翻譯（M1–M6、G1–G3；Under the Hood 先建 500 詞術語表再分 U1–U8），每路對抗複核（Codex），採納 137 條（例：Under the Hood 的 Oil Used 是保養貼紙記的機油種類、不是耗油量；dead cylinder 是那一缸不作動、不是汽缸報廢；cranks fine 是啟動馬達能帶轉、不是已發動；towel 照原版物品名「浴巾」，grill brush 照「燒烤刷」）。Under the Hood 的 VDA-93 手持診斷器螢幕 104 鍵登記 `untranslatable_keys.json`、維持英文：LCD 只有拉丁字模（`RVM_ScannerDevice.lua:85-96` 的 `SD.GLYPHS`，`RVM_ScannerDevicePaint.lua:129-134` 把表外字元畫成「?」），中文會整行顯示問號；機身印字與按鍵用一般字型，照常翻譯。
- **30 個 MOD 更新後新增的文字補上繁簡中文（834 項）。** Arcadia RV Interiors 的房車設備（313 項）；Moodle Effects Explained（95 項）；DMM 模組管理器（69 項）；汐汐的靜謐小屋（56 項）；Knox Survivors（48 項）；SpawnPoint Overhaul 的出生點名稱與說明（42 項）；更多車輛功能＋生成區擴充（32 項）；挑戰特質（30 項）；Knox Inventory（26 項）；Snake 模組包（22 項）；車輛維修大修（20 項）；Aegis 管理面板（17 項）；其餘 Better Vanilla Firearms、SMB 爬梯、Guns of Tien 等各 1–11 項。
  > 技術要點：追蹤器 2026-11-11 #1340–#1370「可能過時」。steamcmd 重抓 30 個本批 MOD 與 29 個新收 MOD，corpus_hash 全數相符。
- **安瑞斯鎮（AnruisiTown）由只翻地圖選單擴大為整包翻譯（42 項）。** 軍用直升機的飛行儀表與操作說明、裝甲車與直升機車名、軍用儲物背包的說明與槍位、3 個配方與製作分類，以及 6 個物品名（軍用大砍刀、電鋸、軍用儲物背包、防暴棍等）。
  > 技術要點：追蹤器 #1363，使用者 2026-11-12 核准擴大收錄。own 目錄新增 `IG_UI`（30）、`Recipes`（3）、`RecipeGroups`（1）、`ItemName`（6）、`Fluids`（2）；簡中照抄作者 `Translate/CN`，繁中對照作者簡中與英文直寫。6 個物品名與 2 個液體容器名上游只有簡中（EN 已刪、script 沒有 DisplayName，英文玩家看到 fullType）。不收 `Streets.json`（引擎不載入這個檔名）、`ItemName.json` 裡沒有路由前綴的 `Anruisi_Saw_*`（Lua 顯示寫死的簡中）與本 MOD 沒有的 `Base.Mit_*`。
- **新支援 Project JoJo 附加包「天堂之門」（Heaven's Door），As1 沒翻的 125 項補上繁簡中文。** 書頁命令清單、延遲與方向選單、對殭屍下的工作命令、命令生效與結束的通知、改寫槽與不可用原因。
  > 技術要點：As1 包收了這個附加包的 `IGUI_JJS_HD_*`（217 鍵），As1 名單卻只列 Core，鍵一直落 `_unsorted`、沒有英文對照。查出來源是 Workshop 3817697288 後登記名冊、`backfill-en`（341 鍵）、重跑 split（216 鍵歸屬，1 鍵上游已刪留在 `_unsorted`）；125 鍵缺口由代理翻譯、Codex 複核採納 2 條（開關房子寫明是門窗）。
- **5 個地圖 MOD 自帶的物品、配方與互動文字補上繁簡中文（115 項），另補 4 個 MOD 的零星缺口（16 項）。** 夕湖鎮（Sunset Lake Town）劇情附加包的 12 張倖存者筆記、符咒配方與說明（51 項）；貓又嶺（Nekomata Ridge）的能量武器、彈藥、背包、疫苗、應援棒與 3 個音效名（37 項）；Yanghu Town 的霜之哀傷、雷霆之怒與兩種藥劑（11 項）；Iris Eyot 的吉他背包 4 階與升級配方（11 項）；Greenleaf 的背包與音樂互動（5 項）。IDBFS 的 6 本技能書與配方（10 項）、Knox Immersivity 的視角修正沙盒設定（3 項）、Proximity Inventory（2 項）、Knox Packs（1 項）。有英文可對照的文字，覆蓋率由 99.8% 升到 99.9%。
  > 技術要點：發版前 `coverage_survey.py` 缺口 552 鍵，prep 判定可補 120 鍵。地圖 MOD 原本只收地圖選單，使用者 2026-11-12 裁定已收錄 MOD 的可載入 JSON 鍵直接收；作者自附簡中，簡中照抄 `Translate/CN`、繁中以作者簡中為主直寫。Iris Eyot 10 鍵與貓又嶺 1 鍵上游只有簡中（英文放在引擎不載入的 `*_EN.txt` 或沒寫）。新出貨檔 `GameSound.json`。Codex 複核採納 1 條（雷霆之怒的台版全名）。補完後 `coverage_survey` 仍列 432 鍵，prep 重跑回 0 鍵可補（抽樣多是引擎不讀的 B41 前綴鍵 `ItemName_<fullType>`）。

### Changed

- **簡中改用 As1 v3.14.0 的新版譯文（約 12,400 項）。** 這些文字原本由本包自行翻譯，As1 收錄後簡中照 As1；As1 譯錯的 966 項保留本包原譯（例：magazine 譯成「杂志」、rounds 譯成「轮」、零件名照抄英文、彈藥包漏了數量）。繁中不受影響。
  > 技術要點：12,823 鍵 As1 值與本包不同，`judge` 初篩 1,320 鍵判錯，4 路代理裁決後登記 `cn_overrides`；另補登 As1 值多反斜線 123 鍵、EFZ 零件短名照抄英文 181 鍵、彈藥包漏 (pcs) 4 鍵、percent token 不對稱 2 鍵。ReloadAllAmmo（3774932027）的 own 目錄退役（As1 已收），11 鍵 As1 機翻走 `cn_overrides` 保留原譯、3 鍵遷進 own 層。
- **上游改了英文的已出貨文字跟著改（158 項）。** Knox Survivors 的跟隨隊形、倖存者上限等沙盒說明（75 項）；DMM（27 項）；Modern Firearms System 社群修正版的彈匣名（22 項）；發電機路燈恢復的燈光設定說明（14 項）；更多車輛功能（8 項）；Senator 武術核心（4 項）；其他 8 個 MOD 各 1–2 項。
  > 技術要點：own 層 129 鍵經 `apply_translations` 更新 `en` 錨點，As1 衍生層 29 鍵改 `sources/ch`＋`cn_overrides`。
- **Modern Firearms System 社群修正版的彈藥與彈匣名稱統一寫「X系列子彈」。** 上游把彈藥名改成「X Family Ammo」；彈匣後綴與彈藥品名一字不差，玩家照後綴就找得到能用的子彈。原版鍵的 21 組條件譯文一併更新（例：盒裝7.62系列子彈、步槍瞄準鏡 (2 倍)）。
  > 技術要點：追蹤器 #1339。`owner_conflict_decisions.json` 17 筆過時裁決重新簽名（3 筆 unship）、新登記 40 筆（35 translate、5 unship）；條件譯文重建 42 組、新增 36 組，MFS 77 組重譯；用詞經 GPT-6 Astra（xhigh）與 Claude 審核，「Family」三案選 C（全 MOD 統一「X系列子彈」），21 組本體鍵條件譯文雙方同意後寫 `approved`。own 層 MFS 彈匣後綴 38 個值同步。
- **修正舊譯與現行英文不符的地方（67 項）。** Guns of Marz 的槍名照現行英文（M14 戰鬥步槍、PSG-1 與 SVD 半自動步槍、M9 刺刀、雙聯彈匣、槍口安裝座）；Bandits NPC 的台詞（中槍改受傷、彈夾改彈匣）；經典弓箭的弩箭配方；Better Vanilla Firearms 的 10mm Auto 彈藥等。
  > 技術要點：受影響 MOD 的 As1 衍生層 1,615 鍵以 `judge_batch` 初篩，2 路代理裁決，改 67 鍵（87 鍵屬本批 owner 裁決已處理的鍵，跳過）。
- **繁中的車輛引擎蓋與消聲器用詞全包統一（196 項）。** 照原版的分法：物品名與配方名寫「引擎罩」，零件欄位、介面與說明寫「引擎蓋」；Muffler 一律寫「消聲器」（零件欄位單獨一個 Muffler 寫「排氣消聲器」），「消音器」只留給槍械。Pursuit Special 的 Muffler 原本譯成「排氣管」，一併改正。
  > 技術要點：使用者 2026-11-12 裁定。`sources/ch` 144 個值、own 層 46 個、條件譯文 6 組；只改繁中，簡中照 As1（Pursuit Special 那一鍵兩邊都改）。兩個 lint 豁免的錨點跟著更新。
- **239 個「多個 MOD 共用、英文各不相同」的鍵補完裁決，全庫不再有未裁決的衝突。** 其中 110 項的出貨文字改成對每個 MOD 都成立的寫法：Extensive Health Rework 新舊兩版的藥品說明只留共通內容（保存方式、療程、治療對象兩版不同）；Alice's 行李袋不再顯示 Skully's 附加包才有的變體名；MRE 餐包拿掉只有其中一版成立的「(冷食)」；Named skill VHS tapes 的技能標籤不再出現在沒裝它的玩家畫面；Buildable Pump 的說明不再寫成加油泵。裝了對應 MOD 時，畫面照舊顯示該 MOD 自己的完整譯文（條件譯文）。Extensive Health Rework Evolved 的 8 個介面文字改用它實際的參數寫法，原本的寫法會讓數字顯示不出來。
  > 技術要點：`owner_conflict_decisions.json` 新登記 239 筆（238 translate、1 unship），分 5 路代理裁決、Codex 對抗複核；條件譯文順手修正 31 組（Autotsar Motor Club 相依 tsarslib、英文顯示的是 tsarslib 的物品名，19 組改成同譯；census 取到死檔英文的 3 組改照執行期英文）。EHR 舊版（3638633196）英文只在 B42 不讀的 `*_EN.txt`，Lua 以 `string.format` 填值；Evolved（3726328119）以帶參 `getText` 填值，兩版都查的 5 鍵寫兩種呼叫都能代入的 `%s`。
- **As1 的譯文逐條對照英文審過後修正 8 項。** Project JoJo 天堂之門 3 項（放大疼痛的倍率 x100 改 x10、陽光命令補上「被陽光照到時」、AI 鎖定能力的提示）；Emergency TV Channel 的節目名統一（勝利菜園、活下去，4 項）；CT Brewery 釀造進度的百分號在簡中不見了。Rax Cheat Menu 的上次存檔時間在繁中顯示成字面「%02d:%02d」，改寫成「第 N 天 N 時 N 分」。
  > 技術要點：使用者 2026-11-12 裁定 As1 譯文不照單全收。JoJo 216 鍵由代理與 Codex 各審一輪。`IGUI_CTB_Ilerleme` 的 As1 值「%%%3」被 `normalize_over_escape` 當成過度逸出還原，登記 `cn_overrides`；`UI_RAKS_LastSaveFormat` 的 `%02d` 不在 sanitize 的安全 token，被逸出成字面，而該 MOD 以 `pcall(string.format, …)` 消費（`RaxCharacterSave.lua:263`）。

### Removed

- **上游刪除的 132 項原創翻譯一併移除。** Moodle Effects Explained 改名前的舊鍵 95 項、DMM 28 項、Knox Survivors 6 項、汐汐的靜謐小屋 3 項（兩種床與電視櫃）。
- **6 個同鍵撞到不同東西的文字改為不出貨。** `ContextMenu_Base` 與 Guns of Marz 的 4 個 STANAG 彈匣；車輛零件分類 `IGUI_VehiclePartCatarmor`（一個 MOD 當裝甲、另一個當配件）。裝了對應 MOD 時仍由條件譯文顯示中文。
  > 技術要點：裁決 unship，登記 `unshipped_keys.json`。

## [42.22.2-1.74.0] - 2026-11-10

### Added

- **16 個 MOD 更新後新增的文字補上繁簡中文（3,959 項）。** Project A-Life 1.5 的同伴指令、野外無線電任務、直升機撤離結局、聲望與小隊地圖、GM 小隊命令、NPC 編輯器與沙盒設定（3,070 項）；Project A-Life - Jeem Extension 的基地土地與伐木區、居民工作、交易視窗與測試清單（343 項）；Arcadia RV Interiors 的房車電力、電池艙與保險絲盒（306 項）；Radio Trader 的現場任務（變電站、中繼塔）與設定（100 項）；Till Death Do Us Part 的家庭控制與場景設定（40 項）；Whose Key Is This 的鑰匙方位與鑰匙環追蹤（36 項）；Hybrid Combat Overhaul 的武器右鍵選單（檢查彈藥、單發上膛、檢查零件、副武器、磨利）（20 項）；Gunsmith 的槍械保養技能、Surplus & Thrift 的帽子與防毒面具、Knox Inventory 的快速使用、GPS Route 的分享目的地，以及 Project Zomboid Optimiser、Senators Martial Arts Core、Zombie Visibility Fix、Auto All 的設定說明（各 1–9 項）；原創翻譯的 ReloadAllAmmo 輪盤裝填、Hardship: Brawling 的踢擊速度與門朝向提示（各 3 項）。
  > 技術要點：追蹤器 2026-11-09 #1321–#1337「可能過時」。steamcmd 重抓 17 個 MOD，corpus_hash 全數相符；prep 缺口 3,953 鍵（3,888 條相異字串）分 14 路翻譯、14 路對抗複核（Codex），採納 94 條（例：A-Life 的 disband 是解除 GM 命令、不是解散小隊；`In the weapon` 讀的是 `getCurrentAmmoCount()`，寫「武器內彈藥」；Jeem 測試清單的 watering can 照 LangFor42 物品名「灑水壺」，按鈕名照已出貨的「收回一個」「土地」「交談」分頁）。own 目錄 MOD（3774932027、3814487652）的 6 鍵另寫 `sources/mods/<wid>/CN`＋`sources/ch`（gap-fill.md #89）。A-Life 人名一律音譯，與同 MOD 既有 1,385 條「名字 - 職稱」一致（哈蘭、戴爾等沿用），新人名全名以「·」連接（妮爾·布蘭諾克、戴爾·惠特科姆）；聲望等級名同步進沙盒說明（頭號惡棍、傳奇）。Knox 測試台新增的 31 個 `IGUI_KnoxTB_*` 登記 `untranslatable_keys.json`（`KnoxTestBench.lua` 不在 Workshop 內容）。
- **Project A-Life 上游英文檔漏收、遊戲卻會查翻譯的 173 項也補上。** 同伴指令輪盤的按鈕、分類與每個指令的說明，聲望等級的名稱與說明（頭號惡棍、掠奪者、兇徒、法外之徒、禿鷹、幫手、守護者、警長、英雄、傳奇），直升機撤離結局的回答選項與任務欄標題，以及任務、快速生成與對話視窗的按鈕。
  > 技術要點：A-Life 以 `IGUI_ALifeUI_`＋英文雜湊查表，作者的 EN 檔沒收 `Client.text`／`M.text`／`Q.text`／`Talk2.text`／`Wheel.text` 包裝呼叫與資料表（`Client.LABELS`、`Wheel.DESC`、`ALifeRepLevels`、`ALifeEndingData`）的字串。逐條追顯示路徑後只收會查表的，鍵照 Lua `Text.hash` 算（300 個既有鍵驗證全符），寫進 own 層、`_note` 記 Lua 出處；對抗複核 1 路，採納 3 條。飛行員台詞、無線電問話、HaloText 提示與伺服器端先填好參數的任務摘要不經查表，沒有收（36 條，open-issues.md）。
- **遊戲 42.22.2 對版：Auto Tailoring 在 42.22 才載入的新功能補上繁簡中文（32 項）。** 「練習縫紉」的四種循環（碎布條頭巾、麻袋、編織、皮帶）的選單、提示、停止訊息與 8 個沙盒設定。
  > 技術要點：`tracker.GAME_VERSION_INT` 由 42021 改 42022（引擎只載入 `common/`＋不超過遊戲版本的最高版本夾），兩支測試的「未來分支」fixture 推到 `42.23`。追蹤器 state 裡 8 個 MOD 已帶 `42.22/`：Auto Tailoring 多 32 鍵，Moodle Effects Explained 主 MOD 5 個本體鍵改英文（見 Changed），其餘 6 個（AutoCook、TchernoLib、CleanUI、Aquatsar Yacht Club、Hi-Res Clock、Better Pause）勝出值與原有效分支相同。32 鍵 1 路翻譯，GPT-6 Astra 與 Claude 兩輪審核採納 9 條（皮帶、麻袋的動詞照原版配方名「切割皮帶」「拆解麻袋」；提示裡串在清單中的條件改寫成「已學會配方」「附近有製作平面」「拆解所需:」）。
- **遊戲 42.22.2 對版：7 個 MOD 自訂技能的說明在技能面板顯示中文（18 項）。** The Only Cure 與 The Only Cure Plus 的左側、右側截肢與義肢熟悉度，Lock Picking Skill 的撬鎖，Armor Wearing Skill 的穿戴護甲，Ammo Maker 的彈藥製作與 Le Gourmet 的狩獵，CT Brewery 的釀造（含 10 級各自的說明）。
  > 技術要點：42.22 的 `ISSkillProgressBar:updateTooltip` 改用 `perk:getId()` 拼 `IGUI_perks_<id>_Description`（42.21 以前用當前語言的技能顯示名，中文環境查不到、畫面顯示鍵名）。這 7 個 MOD 的英文檔只有以英文顯示名為鍵的說明（例 `IGUI_perks_Lock Picking_Description`），42.22 起任何語言都不再被查。逐一讀各 MOD `media/perks.txt` 的技能 id，以 id 鍵收進 own 層，英文與譯文照已出貨的舊鍵，`_note` 記出處；舊鍵照舊保留。全庫 33 個有技能說明鍵的 MOD 都對過（31 個讀到 perks.txt、共 53 個自訂技能；其餘的說明鍵本來就是 id 鍵）。

### Changed

- **上游改了英文的已出貨文字跟著改（28 項）。** Project A-Life 沙盒分頁改名「A-Life: 專家 - …」，警告機率、難度預設、殭屍數量停火（預設改 24）、前哨站上限等說明照新英文（19 項）；Radio Trader 的委託難度改成件數、聲望等級說明與報到台詞（7 項）；Jeem 的宿舍房間上限提示、Zombie Visibility Fix 的客戶端設定標題（各 1 項）。
  > 技術要點：own 層 22 鍵經 `apply_translations` 更新 `en` 錨點，As1 衍生層 6 鍵改 `sources/ch`＋`cn_overrides`。
- **修正 6 個 MOD 的舊譯與名稱不一致（143 項）。** Project A-Life 的角色職稱照所屬陣營改正（簡中州警誤作騎警、工兵誤作工程師、勞改隊逃犯誤作逃兵、跑腿誤作奔跑者，另有正式成員、頭目、打手、老闆、店員、急救員；同一個標籤兩個陣營共用的，改成兩邊都成立的「物資收集員」「醫護人員」），沙盒說明的門窗加固（原作路障）、全自動打光彈匣、脫離交戰與倍率；Whose Key Is This 的代表鑰匙與鑰匙環追蹤說明；Hybrid Combat Overhaul 的倍率設定（原作「增加」）、雙持連擊與開發中標示；Arcadia RV Interiors 統一稱「房車」；Auto All 的料理心情效果與碎布條；GPS Route 轉彎提示的動作與道路順序。
  > 技術要點：受影響 MOD 的 As1 衍生層 2,015 鍵（扣前幾批已稽核、本體鍵、unship 鍵與已裁決的 owner 衝突鍵）以 `judge_batch` 初篩，連同數字比對標出 899 鍵交 4 路代理（Codex）裁決，改 135 鍵，同類錯誤另補 8 鍵（As1 衍生層 142 鍵改 `sources/ch`＋`cn_overrides`，own 層 1 鍵）。A-Life 職稱以本機 Workshop 的 `common/alife_runtime/catalog/npc_profiles.alife` 查陣營（steamcmd 快照沒有 `.alife`）。WolfBond 2 鍵與 Knox 測試台 1 鍵是 unship 登記鍵，修正不採。
- **Knox Inventory 設定頁只剩 1.0 Beta 子 MOD 使用，相關文字改照 Beta 版。** 「搜刮與背包」分頁、Java 元件未載入與需要重開遊戲的提示原本不出貨，現在出貨；周邊欄範圍說明不再用兩版的中性譯名。Long Term Preservation Extended 的醃製食品配方名與調味罐說明、Till Death Do Us Part 的 7 個醫療用品說明也因衝突消失改照現行英文。Better Vanilla Firearms 與 Project A-Life 同鍵的 `Base.JS5_SMG` 改不出貨中性名，由條件譯文依啟用的 MOD 顯示「KH-5 衝鋒槍」或「JS-5 衝鋒槍」。
  > 技術要點：追蹤器 #1339。`owner_conflict_decisions.json` 退役 17 筆（衝突已消失：7 個 WBHM、Knox 6 鍵、`IGUI_CraftingCategories_Mechanics`、`UI_trait_metalwelder`、`MakeJar4`、`Tooltip_item_UseForRefill`），`owner_variants.json` 同步刪 12 筆；`IGUI_KnoxTB_A_Settings` 改登記 unshipped 第六類。WBHM 7 鍵的 own 層 `en` 錨點改為 TDDUPMarriageCompanion 現行英文（譯文原本就照它寫）。新衝突 `Base.JS5_SMG` 裁 unship（比照 #965 `Base.JS5_Clip`），兩組條件譯文；BVF 自帶簡中「KH-5 冲锋枪」，A-Life 只有英文。
- **遊戲 42.22.2 對版。** 翻譯載入方式沒有變，既有譯文照常生效。本體鍵基準重抽（新增 29、移除 16，出貨抑制鍵數不變）；條件譯文 `UI_trait_BurglarDesc` 的本體英文錨點跟著更新，兩組 MOD 英文與譯文都沒變、仍和本體不同，核准沿用。Moodle Effects Explained 主 MOD 在 42.22 改讀新版本夾，臭味 moodle 四個等級的說明多一句「除非鎮靜劑藥效足夠, 否則無法入睡」、風寒等級 1 的檢查版本範圍改成 42.15.3-42.22.0（5 組條件譯文）。
  > 技術要點：反編譯快照 42.21.0→42.22.2 有 490 個檔案不同，`Translator`／`Language`／`Languages`／`ScriptManager`／`CraftRecipe`／`PerkFactory`／`CustomPerks`／`UIFont`、特質與職業定義類別整檔相同；`ZomboidFileSystem` 的版本夾選擇、`ChooseGameInfo` 的 mod.info 解析沒變；本包兩支 Lua 用到的全域函式與曝露類別都還在。`PrintMedia.lua`／`ISReadABook.lua` 的 `_info` 解析契約不變，verify [17] 對 42.22.2 本體英文 `Print_Media.json` 校準只命中本體自己的 `shadow:true`。本體 Lua 以動態鍵查翻譯的寫法，和 42.20.2 相比只有技能說明改 id、容器標題多查 `getDisplayType()` 兩處會查到不同的鍵。Moodle 5 組：主 MOD 自成一組（新英文、新簽名），DTEM／Expanded Moodles 兩個附加包維持舊英文與原核准；新增句與版本範圍經 GPT-6 Astra（max）與 Claude 審核同意。`versionMin` 維持 42.20.4（沒用到 42.22 才有的 API；新補的 id 鍵在舊版只是不被查）。

### Removed

- **上游刪除的 60 項原創翻譯一併移除。** Till Death Do Us Part 醫療框架（WBHM）的 57 項、Project A-Life 舊的世界預設選項 1 項、Gunsmith 改名前的 2 個移動配方。
  > 技術要點：own 層刪鍵並同步移除 `ch_review_state`；Lua 唯一命中是 TDDUP 生育任務對已不存在物品 `OralRehydrationDrink` 的型別判斷。As1 衍生層的刪除鍵依 split 不變式保留（Knox 129、A-Life 7、WKT 2）。#1338 Matheba's Cheat Menu 下架查證屬實（登入開頁錯誤、API result 9），保留 230 項譯文，名冊維持 active 繼續監看。

## [42.21.0-1.73.0] - 2026-11-08

### Added

- **11 個 MOD 更新後新增的文字補上繁簡中文（987 項）。** Xanny Arms 新增的約 400 個物品（槍、彈匣、槍托、護木、握把、瞄具、消音器、彈藥）與雷射設定、說明（457 項）；Gunsmith 替 Guns of Marz、VFE、Post Soviet Armory 彈匣與配件新增的組裝配方、配件零件與武器分類（192 項）；Aegis Panel 的投票、玩家面板與車輛認領（124 項）；Dan's OP Weapons 新增的工具分頁與價格設定（77 項）；Project Zomboid Optimiser 的智慧 FPS 上限（39 項）；Senator's Martial Arts Core 的武術對決與 PvP 設定，以及 3 本原本只顯示物品代碼的武術書（37 項）；Sunshi's Cooler System 的肉罐頭、肉乾、鍛造保溫箱與配方（35 項）；Totally's NATO and Commonwealth Firearms 的配件、Immersive Snow 的無雪血腳印與 Viewpoint 附加模組提示、Plysken Attachments Reborn 的掛件槽位選單、My So-Called Fashion 的兔女郎服飾（共 26 項）。
  > 技術要點：追蹤器 2026-11-08 #1309–#1320「可能過時」。984 鍵走 `apply_wf_result`／`apply_translations` 進 `own_translations.json`，全數登記 `ch_review_state`；5 路翻譯、5 路對抗複核（Codex），採納 19 條、未採 1 條（例：Gunsmith 的 R788 彈匣配方照原版物品名「MSR788 彈匣」；Aegis 的 screen size 是遊戲畫面解析度；Dan's OP Weapons 的 ElectroGate 導覽照原版介面「製作 > 金屬加工」；Senators 的 armour 是受擊無效，不譯「霸體」；Xanny Arms 的 HK417 簡中對齊既有 HK416A5 寫法）。Gunsmith 171 個配方名先由 craftRecipe `outputs` 解出產物，對齊已出貨物品名；原版產物照 LangFor42 與官方簡中，B42 英文檔已刪的原版遺留鍵（`Base.IronSight`、`Base.308Clip` 等）照官方繁中。Senators 的 `SMA_BajiquanManual`、`SMA_WingChunManual`、`kickboxingMagazine` 上游只給 B41 前綴鍵、script 沒有 DisplayName，補 3 個裸鍵（`_note` 記原因）。

### Changed

- **上游改了英文的已出貨文字跟著改（212 項）。** Dan's OP Weapons 把商店商品說明整批改寫成短句（196 項）；Xanny Arms 的 MCX Spear 改用 6.8x51 口徑、彈匣適用槍型清單變長、AK 護蓋改成側掛瞄具座（10 項）；Aegis Panel 的車況說明與指派提示（3 項）；Immersive Snow 的雪地說明拿掉限速與車輛減速、Symbiosis 的血契說明拿掉警告、Project Zomboid Optimiser 的百分號寫法（各 1 項）。
  > 技術要點：As1 衍生層 210 鍵改 `sources/ch`＋`cn_overrides`，own 層 2 鍵經 `apply_translations` 更新 `en` 錨點。
- **修正 5 個 MOD 的舊譯與名稱不一致（136 項）。** Dan's OP Weapons 的油箱名稱與價格照現行英文（原本標準、性能型、大型三款對錯，價格也是舊值）、商店分頁 Survival 統一「生存」，商品名對齊原版物品名（汽車電池、消聲器、鋼板、鐵管、碎石袋、條裝香菸、捆裝鈔票等，簡中照官方）；Immersive Snow 的「使用這些設定取代沙盒」條件（繁中寫成覆寫後仍依沙盒，簡中多了「僅在單人模式生效」）與雪粉數量、腳印、引擎罩融雪的說明；Sunshi's Cooler System 兩個配方名少了「製作」且和產物不同名；Guns of Marz 的簡中彈匣名語序；Plysken Attachments Reborn 的 ALICE 背包多了「附袋」。另修 Knox Imersivity 1 個上游已改英文的沙盒說明。
  > 技術要點：受影響 MOD 的 As1 衍生層 1,411 鍵（扣前幾批已稽核、本體鍵、unship 鍵與已裁決的 owner 衝突鍵）以 `judge_batch` 初篩，連同數字比對標 62 鍵，代理裁決改 18 鍵；同類錯誤另補 5 個 Immersive Snow 說明（對照 `ISnow_Config.lua` 的 UseOwn 語意）。Dan's OP Weapons 另由一路代理對全部 1,065 鍵做名稱一致性掃描，改 149 鍵（38 鍵是本批重譯的說明）；Trunk Lid 照 LangFor42 物品名「後備箱蓋」。Knox Imersivity 的 `Sandbox_KnoxImersivity_realisticsit_tooltip` 上游 11-05 改英文、前批漏改，由 build `own_anchor_drift` 報出。

## [42.21.0-1.72.0] - 2026-11-08

### Added

- **新收錄 ModOrderPlus 模組管理與自動排序（Steam 許願，590 項）。** 主選單的模組管理器整個畫面都有繁簡中文：模組清單與篩選、資料夾、分類、收藏與備註、載入順序與地圖順序、一鍵自動排序的規則與檢查結果、預設、先前的模組清單與個人設定備份、匯出給伺服器、手把操作與說明頁。ModOrderPlus 在主選單運作，本翻譯包也要在主選單的模組清單啟用，管理畫面才會顯示中文。
  > 技術要點：使用者 2026-11-08 核准 own lane 收錄（Steam「支援清單＆翻譯許願」串），同日裁定併入 1.72.0；As1 名單沒有。建 own 目錄 `sources/mods/3819661138/`（CN）＋`sources/ch`，登記名冊、watchlist、`backfill-en` 基準與 `mod_names_zh`。上游只有 `common/.../Translate/EN/UI.json`（590 鍵，574 條不同英文；Lua 一律經 `Text.get` → `getText("UI_MOP_" .. key, ...)`），零 vanilla 碰撞。用詞對齊原版模組畫面（選擇模組、模組順序、預設、創意工坊）；1 路翻譯、1 路對抗複核（Codex），採納 13 條（說明文字引用的按鈕改寫完整標籤、「Copy missing links」是複製未安裝模組包的創意工坊網址、更新標記比的是前後兩次記錄的更新時間）。實機 E2E（9950X3D）：`load-sweep-sp` `mll-sweep-mop-1108x1` CH／CN 各 310,180 鍵 thrown／unloaded／mismatch 0；一次性主選單情境 `mll-menu-mop-1108x1`：本包在 `default.txt` 時，主選單階段 590 個 `UI_MOP_*` 鍵都已是本包的值（比對 506 鍵、0 不符）。
- **10 個 MOD 更新後新增的文字補上繁簡中文（755 項）。** The MRE Chronicles 的新口糧包與餐點、物品說明、加熱後名稱與沙盒清單（520 項，含 60 個加熱後菜名）；Map Mod Manager 改版後的預設組合、載入順序、檢查清單與說明面板（98 項）；Project Zomboid Optimiser 的 LuaJIT 排除清單與 JVM 精簡物件標頭設定（51 項）；IRON MAN MARK XI 的推進器、主控台分頁與瞄準模式（34 項）；Stay With Me 的夜視與對話字型、顯示時間沙盒選項（18 項）；organizedCategories 的 16 種口徑分類；以及 Real Room Heat、Live to Fight Another Day、Dynamic Outposts、Radio Trader 的零星新字串。
  > 技術要點：追蹤器 2026-11-07 #1298–#1308「可能過時」。695 鍵走 `apply_wf_result`／`apply_translations` 進 `own_translations.json`，全數登記 `ch_review_state`；3 路翻譯、2 路對抗複核，採納 3 條（例：Mark XI 的 CH 統一「戰甲」、說明面板「查看」改「檢視」、甜麵包捲說明對齊物品名）。The MRE Chronicles 加熱後名稱：Lua `mgsText(key, fallback)` 以 `getText` 查 `IGUI_MGsMRE_*Hot`／`*HotSauce`，上游 EN 只把其中 30 鍵放在 `Tooltip.json`、另 60 鍵（含 `IGUI_MGsMRE_GenericMRE`、`IGUI_MGsMRE_WithHotSauceSuffix`）根本沒有，本包以 Lua 的英文後備值當 `en` 補進 `IG_UI.json`，譯文取加熱後物品的 ItemName（`_note` 記出處）。Project Zomboid Optimiser 與 Radio Trader 在追蹤器那輪之後又更新，以 `backfill-en --force` 重抽現行版。Moodle Effects Explained（#1301）新增的 370 鍵只在 `42.22/`，現行 42.21 不載入，不翻。11 個 MOD 以 steamcmd 重抓現行版給譯者查 Lua。

### Changed

- **上游改了英文的已出貨文字跟著改（20 項）。** The MRE Chronicles 把「&」改寫成「and」、沙盒清單加進新口糧包（10 項）；Dynamic Outposts 的守衛與襲擊者數量說明加上「最小與最大都設 0 就停用」（6 項）；Radio Trader 的 NPC 來源選項擴大到懸賞、伏擊與外星人（3 項）；Map Mod Manager 整段改寫的說明面板（1 項）。
  > 技術要點：As1 衍生層 14 鍵改 `sources/ch`＋`cn_overrides`，own 層 6 鍵經 `apply_translations` 更新 `en` 錨點。
- **修正 5 個 MOD 的舊譯與名稱不一致（266 項）。** The MRE Chronicles 同一道菜、同一個口糧包在物品名、說明、加熱後名稱與沙盒清單之間的寫法統一（簡中 Umbrella 一律「保护伞」、Elk 一律「麋鹿」、Spiffo「斯皮福」、Vanilla 糖果包是「原版」不是「香草」），並修正簡中把 Diced 譯成「丁香」、shot 飲料譯成「注射剂」、永不結凍寫成會結凍等誤譯；Dynamic Outposts 簡中「暴徒」改成和繁中一致的「敌对NPC」；IRON MAN MARK XI 繁中「戰衣」統一「戰甲」，簡中「请先战甲」改「请先装备」。
  > 技術要點：受影響 MOD 的 As1 衍生層 2,012 鍵（扣前幾批已稽核、本體鍵、unship 鍵與已裁決的 owner 衝突鍵）以 `judge_batch` 初篩，連同數字比對共標 408 鍵，由 3 路代理裁決，改 114 鍵；The MRE Chronicles 另由一路代理對全部 2,666 鍵做名稱一致性掃描，改 161 鍵（As1 層 141、own 層 20）；加熱後名稱對齊 ItemName 12 鍵。`Tooltip_MGsMRE_IRPmenuOne` 的「菜單」是餐飲語境，登記 `lint_exemptions`。
- **Evolving Traits World 角色頁「翻譯狀態」的數字改用 ETW 自己提供的值。** 這 25 個數字是 ETW 每版重算的各語言翻譯完成度與總行數，本包不再出貨；繁簡中文玩家看到的數字跟著已安裝的 ETW 版本走，不會停在本包同步的那一版。同時訂閱 As1 原包的簡中玩家仍會看到 As1 收錄的舊數字。
  > 技術要點：`UI_ETW_TranslationStats_*` 25 鍵登記 `sources/unshipped_keys.json` 第五類（MOD 自己維護的資料值），還原 1.71.0 為同步數字加的 5 筆 `cn_overrides` 與 `sources/ch`、`ch_review_state` 對應值。上游中文語言檔這些鍵都留空，引擎先載 EN、空值不覆寫（`Translator.java:366`）。追蹤器照樣會為 ETW 改數字開「可能過時」issue，處理時不必同步數字。

### Removed

- **Knox Inventory 測試台的 338 個介面文字不再出貨。** 測試台不隨 Workshop 版發布，玩家看不到這些文字，遊戲內沒有變化。2026-10-22 已裁定移除（#996），10-26 同步 As1 時被帶回，1.62.0–1.71.0 都有出貨。
  > 技術要點：`IGUI_KnoxTB_*` 338 鍵登記 `sources/unshipped_keys.json` 第六類（讀鍵的程式不隨 Workshop 版發布），`as1_value` 取抑制前的有效 CN 值；這批鍵原本就登記在 `untranslatable_keys.json`，但那份清單只擋補譯，不擋 As1 層出貨。為了不再漏掉，build 新增閘門：登記不翻的鍵在出貨抑制後仍會出貨就失敗（`find_untranslatable_shipped`）；`verify_dist.py` 新增 [20]，獨立重驗 dist 裡沒有 unshipped 與不翻登記鍵（verify 改為 19 項）。`lint_ch.py` 的抑制集合也納入 unshipped 鍵，否則登記後 [C] 會把它們全部退回「待裁決」。

## [42.21.0-1.71.0] - 2026-11-07

### Added

- **新收錄 Hags' Firearm Maintenance 槍械保養（翻譯申請 #1219，101 項）。** 對任何槍械右鍵拆解、清潔、修理、重新組裝的選單與進度條、CLP 槍油與槍匠工具組等物品名、《美國槍匠》雜誌、零件提示，以及修理上限、經驗值、道具稀有度等沙盒設定，繁簡中文都有。
  > 技術要點：使用者 2026-11-04 核准 own lane 收錄；As1 名單標「不收录」。建 own 目錄 `sources/mods/3803480704/`（CN）＋`sources/ch`，登記名冊、watchlist、`backfill-en` 基準與 `mod_names_zh`。上游 `ItemName.json` 只給 B41 前綴鍵，改收 B42 實際查的 8 個裸鍵；Lua 以 `HFM.text(鍵, 英文後備)` 讀、EN 檔沒列的 3 個零件提示鍵（`Tooltip_HFM_Parts*`）一併收錄。零 vanilla 碰撞。
- **28 個 MOD 更新後新增的文字補上繁簡中文（2,777 項）。** Senator's Martial Arts Core 的八卦／劈掛、少林、街舞格鬥等新流派與武術成就、專長、稱號（589 項）；Living NPC 的隨行與遠征小隊、搬遷、醫療站與基地區域介面（556 項）；Junkyard Sentinel 的基地、圍籬、大門、瞭望塔、投光燈與管理員角色權限（551 項）；Aegis Panel 的工單系統與管理工具（312 項）；Radio Trader 的擊殺配額與獵殺委託、傳奇身分、死亡保留聲望（208 項）；Cheat Menu 2.0 的主頁、我的最愛與建造模式提示（203 項）；Project Zomboid Optimiser 改寫成白話的效能分析頁與設定測試（163 項）；Roadworthy 的檔位與變速箱說明（43 項）；Guns of Tien 的 P90 TR、MDRx 步槍、PMAG 與電木彈匣（36 項）；Knox Packs 的品質升級套件（28 項）；以及 Better Vehicle Dynamics、Improved Farming Info Window、Real Room Heat 等 18 個 MOD 的零星新字串。
  > 技術要點：追蹤器 2026-11-02、11-03 #1220–#1255「可能過時」。2,734 鍵走 `apply_wf_result`／`apply_translations` 進 `own_translations.json`、Roadworthy 43 鍵落 own 目錄，全數登記 `ch_review_state`；9 路翻譯、7 路對抗複核，採納 57 條（例：Junkyard Sentinel 的 Rectangle 被貼成別句、圍籬材料照原版物品名「鐵絲」「碎布條」「門鉸鏈」；Living NPC 的 workshop 沿用「工坊」、Crafting 同時當工作狀態與職務群組標題改「製作」；Aegis 工單 open 分頁含處理中工單改「未結」；Radio Trader 簡中傷勢詞照原版「刮伤」「深伤口」「忧郁」）。Improved Farming Info Window 把沙盒選項搬到 MOD 選項（`Sandbox_*`→`UI_options_*`），沿用舊譯。Guns of Tien、Better Vehicle Dynamics、Living NPC 在追蹤器那輪之後又更新，以 `backfill-en --force` 重抽現行版，照現行英文翻；Guns of Tien 11-05 再加 MDRx 與 PMAG 的 10 個物品名（#1252 第二輪），照同 MOD 的 SCAR-H 彈匣與整合導軌譯法補上。Senator 新增的 1,837 筆中 1,179 筆是同一批鍵同時放在 `common` 與 `42`，另有 652 筆是已出貨的鍵換了檔案位置。34 個 MOD 以 steamcmd 重抓現行版，corpus_hash 與 tracker state 逐一相符。
- **36 個 MOD 更新後新增的文字補上繁簡中文（2,274 項）。** Stay With Me 的同伴遭遇與戰鬥台詞、開局選單、儲物標記與沙盒按鍵選項（640 項）；Radio Trader 的銀行與提款機、側錄器、通訊員升級、異常現象與直升機、外星商人（517 項）；Hot Brass 的彈殼、坩堝與模具、Gunworks 與 Guns of Tien 子彈組裝拆解（246 項）；KR SolarOS 的電圍欄、地板陷阱、手榴彈與地雷（152 項）；PZLinux 的交易、合約、暗網與電腦設定（119 項）；Extreme Weather 的漩渦、強風與急凍（71 項）；Symbiosis 的骨爪、血刃與共生印記（54 項）；Project Zomboid Optimiser 的效能報告（52 項）；Hoarder's Delight 的整盒整箱（48 項）；Knox Inventory 的 R 鍵裝填選單與消息頁（43 項）；Central Heating Boilers（40 項）；Gunsmith 的俄系與二戰槍枝組裝配方（35 項）；Hardship: Brawling 的指虎、拳套與鐵鍊拳（35 項）；以及其他 23 個 MOD 的零星新字串。
  > 技術要點：追蹤器 2026-11-03～11-06 #1221、#1228、#1231、#1234、#1245、#1256–#1296「可能過時」。2,239 鍵走 `apply_wf_result`／`apply_translations` 進 `own_translations.json`、Hardship: Brawling 35 鍵落 own 目錄（新增 `ContextMenu.json`、`Tooltip.json`），全數登記 `ch_review_state`；6 路翻譯、6 路對抗複核，採納 23 條（例：Stay With Me 的 Close 在相遇距離選單是「近」、激戰後的 Too close 是「好險」，以 `key_overrides` 逐鍵分開；清除儲物標記不是刪除容器；Radio Trader 猜 PIN 的 elsewhere 是「數字正確但位置不對」；PZLinux 賣出是需求「減量」；Hot Brass 液體裝箱要「裝滿」原液體）。Radio Trader 沙盒分頁標題保留上游頁碼「(n/8)」。Blackout Predators Extended 在追蹤器那輪之後又更新，以 `backfill-en --force` 重抽現行版。46 個 MOD 以 steamcmd 重抓現行版給譯者查 Lua；AutoTailoring（#1256）新增鍵只在 `42.22/`，現行 42.21 不載入，不翻。
- **Knox Inventory 測試台的 353 個新鍵登記為不翻。** 讀這些鍵的 `KnoxTestBench.lua` 不隨 Workshop 版發布，玩家看不到（比照 2026-10-22 裁定，#996）。
  > 技術要點：登記 `sources/untranslatable_keys.json`；現行版 Lua 無任何 `IGUI_KnoxTB_` 引用。

### Changed

- **上游改了英文的已出貨文字跟著改（113 項）。** Project Zomboid Optimiser 的效能分析頁改成白話（23 項）；Junkyard Sentinel 的感應器分類改名「保全」、建造難度改成只加材料、砲塔權限改成依管理員角色（17 項）；Senator's Martial Arts Core 的堂島之龍改成精通度 5 進化、白眉派招式的耐力需求與反擊時間（18 項）；SSAULAVI 九個劍術特質的揮砍速度倍率（9 項）；Definitive Descriptions 的 PZTheMutants 嘔吐狀態改寫成影響格數與消退時間（8 項）；Radio Trader 的送件委託與更新公告；Aegis Panel 的溫度與旋轉角度改用「度」；Roadworthy 的變速箱說明與相容 MOD 說明等。
  > 技術要點：As1 衍生層 31 鍵改 `sources/ch`＋`cn_overrides`，own 層 68 鍵經 `apply_translations` 更新 `en` 錨點，Roadworthy own 目錄 6 鍵；Senator 8 鍵英文只把 `%` 改成 `%%`，譯文原本就是 `%%`，只更新錨點。Optimiser 6 鍵與 The Last of Us Infected 6 鍵的 `en` 錨點原本取自同分支死檔（`UI_EN.txt` 多了 `\"` 跳脫、`Sandbox_EN.txt` 只寫單一 `%`），改填執行期 json 值，譯文不變。
- **修正 16 個 MOD 的舊譯（172 項）。** SSAULAVI 特質說明的技能名改照原版（長刀、長矛、體格、靈活）、贄殿遮那與黑色日輪刀等刀名、Kensai 不再和 Kensei 同名；Aegis Panel 簡中把圈地寫成「声明」；VorpallySauced 的卷名、階段名、詞綴名對齊與「深化」；Guns of Tien 的莫辛-納甘零件、彈頭口徑、彈鏈節裝盒漏口徑；Complete VFE 的 MK12 是戰鬥步槍、M60 同槍兩名、槍盒、Trapper 是捕獸人；Cheat Menu 的作弊模式、版主、無敵模式；Locksmith 簡中滑桿標籤補上工具名；organizedCategories 跟上 7.62x51mm 與移除的分類等。
  > 技術要點：受影響 MOD 的 As1 衍生層 5,038 鍵（扣前幾批已稽核且值未變者、本體鍵、unship 鍵與已裁決的 owner 衝突鍵）以 `judge_batch` 初篩標 271 鍵，加低信心長英文 490 鍵共 761 鍵由 4 路代理裁決，改 132 鍵；代理回報的同類問題另補 40 鍵。As1 衍生層改 `sources/ch`＋`cn_overrides`（附 `as1_value`），own 層經 `apply_translations`。槍名前 As1 加註的廠牌（短劍、春田、赫斯塔爾）只在 CH 與 CN 不一致或同一把槍兩個名字時改，CH、CN 一致且同系列都加廠牌的不改。多 owner 共用的槍械配件說明（已有中性譯名裁決）不改。
- **Complete Vanilla Firearms Expansion 新增 AN-94、把雷射改名 Red Laser 後的 owner 衝突重新裁決。** `Base.AN94` 維持「AN-94 Abakan步槍」（四個 MOD 都是同一把槍），條件譯文補 Complete VFE 的「AN-94」組；`Base.LaserOn` 新增 translate 裁決維持「雷射瞄準器」，條件譯文給 Complete VFE「雷射瞄準器 (紅色)」，與同 MOD 的「雷射瞄準器 (綠色)」一致。
  > 技術要點：#1238 裁決過時。`owner_conflict_decisions.json` 改簽 `Base.AN94`、新增 `Base.LaserOn`，`owner_variants.json` 對應更新；`Base.Laser` 的 Complete VFE 組（未審核、不出貨）同步改成括號格式。
- **Modern Firearms System Community Fix 改了彈藥名稱後，啟用它時的原版彈藥譯名跟著改（9 項）。** 它把 7.62、.45、9mm 三類的散裝、盒裝、箱裝彈藥改成列出多種口徑，例如「盒裝7.62×51/7.62x39/7.62x54R/.300BLK子彈」「.45 ACP/.45-70子彈」「箱裝9x19mm/9x39mm子彈」；Escape from Kentucky 的譯名不變。
  > 技術要點：追蹤器 11-06 那輪 #1238「條件譯文過時」9 鍵、#1295。MFS_community_fix（3780151182）改英文後，原本和它同組的 Escape from Kentucky（3633421539）拆成獨立一組，沿用原譯文與原結論；MFS 9 組重譯。16 組送 GPT-6 Astra max 與 Claude 雙模型審核：13 組核准，EFK 的 .45 三組維持「無須覆寫」不出貨；`Bullets9mmCarton` EFK 組的 `_note` 改正（實際譯名是「帕拉貝倫」）。
- **上游改了英文的已出貨文字跟著改（129 項）。** Real Room Heat 改名 Real Room Temperature（RRT，44 項）；Bodily Functions 的意外尿褲等沙盒選項（24 項）；Live to Fight Another Day 的場景與聲響說明（14 項）；Eat Smart 的自訂飢餓、口渴目標（7 項）；Senator's Martial Arts Core（6 項）；Evolving Traits World 設定頁的各語言翻譯完成度（5 項）；Stay With Me 的同伴拔槍門檻改成 10 隻、Radio Trader 的刷卡付款也能用電臺商人金融卡、Knox Inventory 的支持頁、Symbiosis、DMM、PZLinux、Optimiser 等。
  > 技術要點：As1 衍生層 42 鍵改 `sources/ch`＋`cn_overrides`，own 層 81 鍵經 `apply_translations` 更新 `en` 錨點，Hardship: Brawling own 目錄 1 鍵。ETW 的 5 個 `UI_ETW_TranslationStats_*` 是數字（已登記 `untranslatable_keys.json`，但 As1 層照常出貨），照現行英文數字同步。
- **修正 23 個 MOD 的舊譯（411 項）。** Evolving Traits World 的特質名照原版（簡中垂钓者、园艺师、猎人、嗜烟如命等；繁中同一特質兩個名字統一；「飲鴆止渴」改「嗜血」）；Guns of Marz 沙盒「啟用某槍」補上年代與口徑、Compensator 是補償器、M4A1 槍托展開；Snake's ModPack 熔鉛用的平底煮鍋、MSR700／MSR788 同槍兩名、磁鐵打撈物品、飛鏢靶；PZLinux 金額多寫一個 `$` 會顯示成「$$」、Stock 是股價不是庫存、以革倫；Radio Trader 沙盒說明的預設值寫錯（例：應為 15 卻寫 2）與分頁標題；Zombie Virus Vaccine 道具說明只翻了第一句、日記頁；Railroader 的舊版上車訊息；Stay With Me 簡中台詞（省省吧、生火不是放火、暴風雨台詞與繁中意思相反）；Hoarder's Delight 繁中字間多空格、簡中拆包寫成打包；KR SolarOS 的晴朗被寫成「清除」等。
  > 技術要點：受影響 MOD 的 As1 衍生層 18,713 鍵以 `judge_batch` 初篩（US$0.48），標 wrong 1,073 鍵加低信心 839 鍵共 1,912 鍵由 5 路代理裁決；另以數字比對（英文的數字在譯文找不到）抓 113 鍵交 1 路代理。代理改 344 鍵、回報的同類問題另補 77 鍵、主代理補 13 鍵。20 鍵撞已有中性譯名的 owner 衝突裁決：19 鍵的修正只對其中一個 owner 成立（Zombie Virus Vaccine 與 zReVaccin、Home Inventory 兩版、ETW 與 Dynamic Traits、Guns of Marz 與 Brita Gunworks 等），維持中性譯名；`IGUI_ItemCat_Dye` 的另一個 owner 已不存在，裁決退役、改譯「天然染料」。MFS 的 Christine 繁中統一「克里斯汀」。
- **7 個鍵變成兩個 MOD 英文不同的衝突，重新裁決並補上條件譯文。** PZLinux 兩個發行版的初始銀行餘額上下限沿用現值；Escape from Kentucky 與 MFS 社群修正版的 `Base.45Clip20`（.45 ACP 彈匣與 .45-70 克里斯汀步槍彈匣）口徑不同、不出貨，Christine 生成機率拿掉括號裡的彈藥分類；CD: Rats 新增和花枝鼠互斥的戰鬥鼠，設定頁標題改中性「CD: 老鼠」；Knox Inventory BETA 改寫 ZombieBuddy 未載入時的處理步驟，兩則訊息不出貨。啟用哪個 MOD，就寫入它自己的譯文。
  > 技術要點：`owner_conflict_decisions.json` 新增 translate 4 鍵、unship 3 鍵（`unshipped_keys.json` 以 `owner_signature` 雙向背書），`owner_variants.json` 新增 7 鍵 14 組 `kind: conflict`。`Base.45Clip20` 比照 `Base.9mmDrum_cat`、`Base.762Bullets` 前例：兩方 GunType 不同（UMP45 與 Christine45），不用上位口徑「.45」遮掉差異；Knox 兩鍵比照 `IGUI_Knox_Page_game`。

### Removed

- **上游已拿掉的 59 項譯文。** Living NPC 舊的遠征成員視窗（`UI_LNPC_Party_*`，53 項，新的小隊介面已補譯）；Improved Farming Info Window 搬到 MOD 選項後的 4 個舊沙盒鍵；Junkyard Sentinel 的尖刺路障計數；Lost Province 的除錯海水瓶。
  > 技術要點：own 層 59 鍵在 `sources/en` 全庫與 tracker state 都已無 owner，steamcmd 重抓的現行版 Lua、script 也無引用（含 `'UI_LNPC_'..key` 這類動態組鍵），依 tracker.md 步驟 5-8 刪除並移除 `ch_review_state`；As1 衍生層的刪除鍵（Aegis Panel 8、Improved Farming Info Window 7、Bandits Radio Expansion 2、Gunsmith 2）依 split 不變式保留。
- **上游已拿掉的 2 項譯文。** Better Building Plus 的屋簷檢查警告、Knox Inventory 支持頁的「會在瀏覽器中開啟」。
  > 技術要點：own 層 2 鍵在 steamcmd 重抓的現行版 Lua 已無引用（含 `"IGUI_BBP_" ..`、`"IGUI_Knox_Pinned" ..` 這類動態組鍵），刪除並移除 `ch_review_state`；As1 衍生層的 61 個刪除鍵依 split 不變式保留。

## [42.21.0-1.70.0] - 2026-11-02

### Added

- **同步如一漢化組 v3.13.0：新增 524 項繁簡中文，名冊補登 As1 這版收錄的 21 個 MOD。** Guns of Tien（Guns of Marz 擴充的 1993 年實彈：亞音速、空尖、軟尖、鋼芯、高壓彈與 AS VAL 的 SP-6，393 項）、Project A-Life 與同伴犬相容補丁（53 項）、Share Map Notes 共享地圖備註（28 項）、BZQuickSlots 快捷欄擴充（27 項）、PZ Relationship 玩家互動（11 項）、Xanny Arms 槍械分類（6 項）、Second Back Slot 第二背部欄位（4 項）、TwisTonFire 小地圖（2 項）。
  > 技術要點：As1 v3.13.0（Change Notes `<p id>`=1793543746）新增 1,819 個 (檔,鍵)、無變更與移除，worklist 恆等式對帳相符。其中 1,233 鍵本包原本以 `own_translations` 自譯（見 Changed）；62 鍵是 Long Term Preservation Extended 1.69.0 已移除功能的舊鍵，As1 這版補收，依 split 不變式出貨（玩家看不到），繁中沿用刪除前的 own 譯文；其餘 524 鍵繁中由 2 路翻譯、2 路對抗複核逐鍵對照上游英文直寫（複核修正 1 條：Guns of Tien 的 Magnifier 照本包 EOTECH G33 寫「增倍鏡」）。全數登記 `ch_review_state`，worklist 清空。名冊依 `as1-list` 補登 21 個 MOD（網站共 1,992 項），`backfill-en` 21/21 成功，`snapshot.json` 重釘；split 以 `--allow-low-evidence` 接受 754 條因上游刪鍵消失的 owner edge（that DAMN Library 的 686 個 `HEADER_*`、Long Term Preservation Extended 兩版各 20 鍵等，現行 EN 鏡像都已無此鍵）。
- **補齊 As1 v3.13.0 新收 MOD 其餘未翻的繁簡中文：15 個 MOD 共 12,589 項。** Escape From Zomboid Firearms（《逃離塔科夫》149 把槍械與相容零件、各口徑彈藥、改槍介面與零件短名、伺服器彈道設定，8,500 項）、Real Room Heat 2.0（室內溫度、暖爐、漏風、熱泵與除錯面板，1,575 項）、DMM 模組管理器（928 項）、WINGSMITH 飛機框架（飛行、儀表、降落與事故，330 項）、Knox Packs 可升級背包（280 項）、Knox Claim 房產認領（252 項）、xPhone 智慧型手機（195 項）、The Last of Us Infected（追逐者、潛行者、循聲者、巨無霸，152 項）、Vietnam War Rations 越戰口糧（181 項）、Black Division 戰術裝備（109 項），以及 Rin Horde Rush、Zombies Subzero TWD、Fix NaN Stats、Guns of Tien、LV-93 商務噴射機。
  > 技術要點：使用者 2026-11-02 要求同步並補齊；比照 v3.12.0，As1 標「翻译中／校对中」的 MOD 也照名冊自己補鍵。`prep_mod_strings` 扣掉 As1 已收的鍵後缺口 12,589 鍵、8,950 條相異字串；19 路翻譯（EFZ 先建 380 詞零件術語表再分 10 路）、`judge_batch` 初篩、8 路對抗複核（採納 227 欄修正：Real Room Heat 兩級寒冷不再同句、時鐘背景「不透明度」方向、Knox Packs 背包名組字與後綴、DMM 按鈕名在說明句的引用、EFZ 跨 lane 的零件詞與短名「Med stock」是醫療槍托等），13 個多 MOD 共用但語意不同的鍵逐鍵拆譯（例：Real Room Heat 的衣物部位 `Back`＝背部、DMM 的 `Back`＝返回）。走 `apply_wf_result`／`apply_translations` 進 `own_translations.json` 並登記 `ch_review_state`；`mod_names_zh` 補 21 個中文名。14 個新出現的 owner 衝突（Guns of Tien 與 Guns of Marz／Gunworks 的 5.45x39mm、9x39mm 彈藥與 MP5、Five-seveN，Rain's Firearms 與 Xanny Arms 的配件提示，EFZ 加入的彈匣分類）現行譯名對各方都成立，`owner_conflict_decisions` 登記 translate、`owner_variants` 依各自英文分組；`Tooltip_weapon_Clip` 本體鍵條件譯文因 EFZ 加入重新簽名。

### Changed

- **如一漢化組 v3.13.0 收錄了本包原本自譯的 1,233 項，簡中改用 As1 譯文，繁中不變。** 涵蓋 Xanny Arms（451 項）、HydeCo. Knox Underground!（240 項）、Long Term Preservation Extended（171 項）、Military Ponchos: RELOADED、Vanilla Firearms Expansion、Realistic Temperature Mod、Viewpoint - 3D RVs、Burning Vehicles 等 24 個 MOD。
  > 技術要點：依 As1 同鍵優先，繁中沿用 own 譯文落 `sources/ch`、刪除 `own_translations` 條目，簡中改採 As1。955 鍵 As1 簡中與本包原譯不同，以 `judge_batch` 初篩後連同 78 個帶 `_note` 的鍵共 387 鍵由 2 路代理逐鍵裁決，362 鍵採 As1、25 鍵維持本包原譯（見下一條）。多 owner 裁決鍵 `Tooltip_weapon_LightRifle` 改用 As1 簡中「武器手电」，`owner_conflict_decisions` 錨點與條件譯文一併更新。
- **修正如一漢化組 v3.13.0 新收簡中的 39 處錯誤。** Goose／Peafowl 醃製與罐裝肉照鍵名譯成鵝胸、孔雀翅，和英文寫的鴨腿、鴨翅對不上（12 處）；Xanny Arms 的 M1 用 .30 Carbine，是 M1 卡賓槍，不是「春田M1半自动步枪」（4 處）；Guns of Tien 英文標示空尖的 SS197SR 被改寫成聚合物尖頭彈（4 處）、Magnifier 寫成「瞄准镜」；PZ Relationship 把 tiles 譯成「区块」、stats 譯成「统计」、愛心圖示譯成「心跳」（5 處）；BZQuickSlots 的 Opacity 譯成「透明度」，方向相反（2 處）；Trees Have Loot 把刀譯成長刀類武器（2 處）；以及氧化鋅軟膏用完「連罐子一起消失」（英文是留下罐子）、特大鹽袋漏了 XL、Long Term Preservation Extended 的待烹調備料多了「(烹饪中)」、配方「获得5块」漏了食物棒、空調需在室內多了「墙面」、Second Back Slot 漏了飢餓的最嚴重一級。
  > 技術要點：登記 `cn_overrides`（附 `as1_value`）並登記 `ch_review_state`。Trees Have Loot 的判斷依據是 `THL_Core.lua` 的 `isSharpTool` 只認 `SharpKnife` 標籤（2951270166 以 steamcmd 下載現行版確認）。
- **Vanilla Foods Expanded 照現行英文修正舊譯名（383 項）。** 這個 MOD 改過名的食品還照舊名翻：Space Cake（原「宇宙布朗尼」）改「太空蛋糕」、Pop Strudel「彈跳酥皮捲」、Twist Pop「扭扭棒棒糖」、Lucky Dip「幸運蘸糖」、Jazz Crackers「爵士餅乾」、Choco-Roos「巧克力袋鼠麥片」、Cheeps「啾啾棉花糖」、Koi Crackers「錦鯉餅乾」、Quagga Cakes「斑紋蛋糕」、Swirl Roll「漩渦捲」、Wheat Flakes「小麥片」。另修正錯譯：Tortellini 不再和 Ravioli 同名（義式餛飩／義大利餃）、Scalloped Potato Bake 不是「扇貝形」、Blue Raspberry 不是藍莓、Ranch 是田園沙拉醬、Moussaka 不是茄盒、簡中的四季豆和青豆同名、多根蠟燭的蛋糕和單根同名、Apple Butter 和蘋果醬同名；同一食物在物品、配方、料理名稱、右鍵選單統一譯名（義式馬鈴薯麵疙瘩、義式斜管麵、義式寬麵、比司吉、辣豆醬、簡中的蒸煮锅等）。
  > 技術要點：VFX（3577903007）3,304 個出貨鍵以 `judge_batch` 對照現行英文初篩，標出 420 鍵，加上鍵名與英文對不上的 115 鍵，共 514 鍵由 3 路代理逐條裁決，改 212 鍵；依定案譯名表掃其餘鍵再改 157 鍵；2 路對抗複核採納 8 條，代理回報的同類問題另補 14 鍵（容器辣豆醬、柳橙口味、泡泡糖捲、英文相同的配方），並把簡中「炖锅」照本體官方簡中 `Base.Pot` 改「蒸煮锅」、「希腊茄盒」改「希腊茄子千层派」（10 鍵，多數與上列重疊）。舊譯來自 As1 2026-07 照更舊的英文翻，追蹤器 2026-08-06 建的 EN 基準已是新名，所以沒有「可能過時」issue。CH 改 `sources/ch`，CN 偏離登記 `cn_overrides`（附 `as1_value`），皆登記 `ch_review_state`。Biscuit 繁中照 LangFor42 `Base.Biscuit` 寫比司吉；EvolvedRecipeName 照英文泛稱（Ravioli、Apple 等不再帶口味或「派餡」）。VFX 繁中的全形括號 121 鍵改半形。英文仍是舊名的 `Base.VFXCocoaPuffsBowlEvolved`、`Base.VFXWheatiesBowlEvolved`、`VFX.ZebraCake` 照英文不換。
- **Bundle Up 的食品箱跟著改名（219 項）。** 裝 Vanilla Foods Expanded 食品的箱子，品名對齊箱內物品（太空蛋糕、彈跳酥皮捲、扭扭棒棒糖、幸運蘸糖等），簡中的 Pop Strudel 箱不再留英文；冷凍水果箱補上「整袋」，柳橙口味與泡泡糖捲照台灣用字。
  > 技術要點：Bundle Up（3746632343）`BundleUp.VFX_*` 等 5,685 個出貨鍵依同一份改名表逐鍵比對英文後改，CH 與 CN 都對齊箱內 VFX 物品的定案名，包裝格式不動；`BundleUp.QuaggaCakes*` 裝的是原版 `Base.QuaggaCakes`，照 LangFor42 與官方簡中。
- **Bundle Up 簡中的「六罐装」改成「六连装」（143 項）。** 盒裝果汁、盒裝酒、紙盒牛奶也被寫成「罐」，和同一 MOD 設定說明的「六连装」不一致。
  > 技術要點：使用者 2026-11-02 裁定；As1 原文「六罐装」登記 `cn_overrides`（附 `as1_value`），繁中維持「六入裝」。
- **Bundle Up 的簡中箱名統一格式，品名和箱內物品一致（1,045 項）。** 舊寫法「箱装X／大箱装X／板条箱装X」改成 As1 的「X (纸箱／整箱／木箱)」；箱子的品名改用箱內 Vanilla Foods Expanded 物品的同一個詞（例：松饼→麦芬、汽水→苏打水、冰棒→冰棍、燕麦棒→格兰诺拉棒、春卷→蛋卷、树莓→覆盆子），同一物品的紙箱、整箱、木箱寫法一致。VFX 的「Box of 罐頭」原本是「(整箱)」，和 Bundle Up 裝它的整箱同名，拆箱前後分不出來，改成「(整盒)」；Jar of Squash 原本和南瓜同名，繁中照原版譯名改「罐裝奶油南瓜」，簡中改「罐装笋瓜」（官方簡中的西葫芦會和同 MOD 的 Jar of Zucchini 同名）；Jar of Zucchini 的繁中照原版改「罐裝櫛瓜」。另修正同名：繁中裝整盒湯塊和裝單塊湯塊的箱子同名（補「(整盒)」）、VFX 有 3 個銅製平底煮鍋漏了「銅製」，和一般平底煮鍋同名。
  > 技術要點：使用者 2026-11-02 同意。2,299 組「箱子→箱內物品」以 `judge_batch` 初篩品名是否同詞，其中 1,496 組物品名不在箱名裡，由 3 路代理逐列判斷：只差品牌移進括號、省略容器字的不改。CN 改 983 個 Bundle Up 鍵（只改格式 152、品名對齊 829 涵蓋 321 種物品（含運動飲料六連裝口味 2）、Squash 2）、59 個 VFX `*_Box` 與 3 個 VFX Squash 鍵，登記 `cn_overrides`（附 `as1_value`，既有條目追加理由）與 `ch_review_state`；繁中只改 Squash 5 鍵與 VFX Zucchini 3 鍵（`sources/ch`），其餘繁中維持「大箱裝X」寫法。改完以 dist 掃 VFX 與 Bundle Up 英文不同、譯名相同的物品，另修湯塊箱繁中 9 鍵與銅製平底煮鍋 4 鍵（CN 3、CH 3）；剩下的咖啡奶精 5 組是 VFX 封存的舊物品（`vfx_archive.txt`）與現行的 `_2` 物品，同一種東西，不改。

## [42.21.0-1.69.0] - 2026-11-01

### Added

- **20 個 MOD 更新後新增的文字補上繁簡中文（277 項）。** HDs Food Recipes 的韓式料理：部隊鍋、年糕湯、大醬湯與豬肉湯飯調理包、燒酒、生魚片與壽司、胡蘿蔔蛋糕、Zpam 午餐肉與飯糰（98 項）；Project Zomboid Optimiser 的效能分析器與 13 項 JVM 層修補設定（84 項）；Marriage Companion 的配偶隨手關門與休閒時的進食、收音機電視、洗澡洗衣選項（13 項）；Animal Crates 的貓狗計數與提示（12 項）；Abuelita Linda 的亡靈節食譜：尚普拉多、糖骷髏、南瓜蜜餞（10 項）；Project Cook 的介面與文字大小（10 項）；Palm Pilot 的行事曆提醒（9 項）；Blackout Predators Extended 的夜魔夜間追查噪音（8 項），以及直升機事件框架、The Only Cure+、Improved Farming Info Window、Long Term Preservation Extended、Neat Crafting、Dear Safehouse、Vanilla Fishing Fix、Bundle Up、Zero to Chad、Totally's NATO、Butchering Animals Plus、Break Big Rocks 的新選項、提示與物品。
  > 技術要點：追蹤器 2026-11-01 #1194–#1216「可能過時」。276 鍵走 `apply_wf_result`／`apply_translations` 進 `own_translations.json` 並登記 `ch_review_state`；3 路翻譯、3 路對抗複核，採納 4 條（Optimiser 遮擋網格、Blackout Predators 的 poor hearing 是殭屍聽覺沙盒設定「耳背」與夜魔身上的穿戴物、Animal Crates 大型運輸籠照物品名、Break Big Rocks 坩堝選單與進度條的「倒入」）。Marriage Companion 的 `Sandbox_EN.txt` 第 1001 行漏了換行，tracker 抽不到 `Sandbox_RelaxSelfFeedingEnabled`，另以鍵級 `apply_translations` 補上（英文取 `Sandbox.json` 少了前綴的同名值，`_note` 記原因）。23 個 MOD 以 steamcmd 重抓現行版，corpus_hash 與 tracker state 逐一相符；重跑 prep 後缺口 0。HDs Food Recipes 的 `_EN.txt` 與 Project Cook、Optimiser、Neat Crafting、HEF、Break Big Rocks、Marriage Companion 的 `*_EN.txt`／`*_EN.json` 是 PZ 不讀的檔；Bundle Up 刪除又新增的 28 筆是子 MOD 資料夾從 `BundleUpUI` 改名 `Vanilla`；Long Term Preservation Extended（SE 版）新增的 374 筆除 4 個配方外早已出貨，刪除的 20 筆屬 As1 衍生層，依 split 不變式保留。

### Changed

- **上游改了英文的已出貨文字跟著改（13 項）。** Better Vehicle Dynamics 的灌木減速說明；Dry & Cure 三個「風乾大塊禽肉」配方；Animal Crates 5 種運輸籠的容量改成依物種與休息動畫所需空間而定；HDs Food Recipes 的開罐配方改成多種罐頭與調理包共用的「開啟」；The Only Cure+ 三個左側截肢特質補上說明（原本是空白）。
  > 技術要點：As1 衍生層 8 鍵改 `sources/ch`＋`cn_overrides`（附 `as1_value`），own 層 5 鍵經 `apply_translations` 更新 `en` 錨點與譯文，皆登記 `ch_review_state`。截肢特質說明是 The Only Cure 原版（3580276809，英文留白）與 TOC+ 共用的鍵，As1 出貨一個空格；原版同樣不讓上臂截肢裝義肢（`ProsthesisHandler.CheckIfEquippable`），說明對兩個 MOD 都成立。
- **修正寫錯或照舊版英文翻的已出貨譯文（142 項）。** Bundle Up 的調味料粉箱（羅勒粉等 8 種）不再和乾燥香草箱同名、鋼板與銅礦石照原版譯名、推推樂糖果的簡中不再寫成冰棒、仙女棒箱，以及簡中的汽水糖、巧克力豆餅乾、陶瓷蒸煮鍋、瓶蓋糖、去邊三明治、蘋果醬、警察雜誌、家常司康、自製木炭與合併成中盒／整盒；HDs Food Recipes 的簡中把堅果醬、甜菜糖漿、南瓜濃湯、熔煉碗譯成別的東西，4 個巧克力配方漏了抹茶，已開封的優格罐、未發酵米醋原液、閃電泡芙殼、橘子果醬餅乾；Blackout Predators 的簡中把阿爾法夜魔寫成「精英」、地名 Chestown 拆字譯成「箱鎮」；Palm Pilot 的開啟失敗提示、Better Vehicle Dynamics 的越野抓地力說明、The Only Cure+ 的殭屍截肢機率仍照舊版英文；Project Cook 的「不透明度」原譯意思相反；Break Big Rocks 的鐵坯；Abuelita Linda 的香草玉米糊飲名稱統一。
  > 技術要點：本批 23 個 MOD 的 As1 衍生層 8,101 鍵（扣掉前幾批已稽核且值未變的 2,452 鍵）以 `judge_batch` 對照現行英文初篩，標出 444 鍵；加上英文較長、信心低於 0.8 的 821 鍵，共 1,265 鍵由 5 路代理逐條裁決，改譯 69 鍵；另依代理回報把同類錯誤一併改 73 鍵（Bundle Up 調味料粉箱 21、鋼板 18、推推樂 16、銅礦石 4、Abuelita Linda 玉米糊飲 3 等）。CH 改 `sources/ch`，CN 偏離登記 `cn_overrides`（附 `as1_value`），own 層 1 鍵經 `apply_translations`，皆登記 `ch_review_state`。Bundle Up 內容物照使用者裁定（2026-10-07）：繁中取 LangFor42、簡中取本體官方簡中；As1 簡中「內容物 (容器)」的寫法不算錯，只改內容物譯錯或同名的條目。
- **Abuelita Linda 與 Realistic Recipes 共用的配方名補上衝突裁決。** 兩個 MOD 的 `MakeDough` 都產出麵糰，「製作麵糰」對兩方都成立，維持不變；啟用單一 MOD 時依各自英文套用條件譯文。
  > 技術要點：`owner_conflict_decisions` 新增 `Recipes|MakeDough` 一筆 translate（`owner_variants` 原已有兩組），`OWNER_CONFLICTS.md` 重生。

### Removed

- **Long Term Preservation Extended 拿掉的功能，刪除 62 項失效譯文。** 上游移除「拾取附近物品／衣物／鑰匙／錢包／手錶」、剝下屍體衣物、拾取分類設定與 15 個開局城鎮選項。
  > 技術要點：#1200 刪除 82 鍵，其中 As1 衍生層 20 鍵依 split 不變式保留；own 層 62 鍵在 `sources/en` 全庫與 tracker state 都已無 owner，steamcmd 重抓的現行版 Lua、script、`sandbox-options.txt` 也無引用，依 tracker.md 步驟 5-8 自 `own_translations.json` 與 `ch_review_state` 刪除。

## [42.21.0-1.68.0] - 2026-10-31

### Added

- **新收錄三個 MOD 的繁簡中文（384 項）。** Roadworthy 寫實駕駛與保養（手排換檔與離合器、燃料種類、儀表板燈號、發動失敗原因、機油與冷卻液、火星塞等零件磨損、安全帶、沙盒設定，292 項）與它的必要相依 Vehicle Kit Library（儀表遠光燈提示與開發者面板，11 項），以及 PM2 全面維修重製（右鍵維修的成功、暴擊、部分修理與失敗機率、維護加成提示、維修結果浮字、沙盒設定，81 項）。
  > 技術要點：#1174、#1175 翻譯申請，使用者 2026-10-31 核准 own lane 收錄（PM2 只收主 MOD PreventativeMaintenanceTwo，不收作者的相容測試子 MOD RamenTestMod）。三個 MOD 都是 As1 未收錄、作者只附 EN（與西語），零 vanilla 碰撞、與 As1 CN 鍵集無交集。建 `sources/mods/<wid>/` own 目錄（CN）＋`sources/ch`，登記名冊、watchlist、tracker 基準（`backfill-en`）與 `mod_names_zh`；3 路翻譯、2 路對抗複核。PM2 的 `_testing` 佔位鍵 2 個與 RamenTestMod 的配方名登記 `untranslatable_keys`；PM2 上游把 PartialChanceScaling 的說明誤寫成 critical，兩個選項依鍵分開譯。PM2 維修提示框的 History 統計與除錯選單、VSK 儀表刻度字母寫死在 Lua，翻譯包補不了，已寫進支援清單的涵蓋範圍說明。
- **13 個 MOD 更新後新增的文字補上繁簡中文（482 項）。** Living NPC 的兒童健康與照護、流感與屍體病等四種疾病、外觀編輯器與服裝欄位、測試面板（181 項）；Snake's ModPack 的 Ammo Maker 遊戲內說明手冊 12 章、訊號干擾器介面、Numark 地下設施的屍檢報告與機密文件、防化服與毒氣區訊息（155 項）；Wounds Overhaul 對 A-Life NPC 抽血、問血型與輸血的互動和台詞（48 項）；Project Zomboid Optimiser 的新效能設定（23 項）；True Sewers 的下水道溺屍與深層坑道潛伏者（20 項）；Authentic Z 的螢光棒投擲與快捷列選項、背包升級介面（16 項）；Gunsmith 的 Beretta 21A／950 與 M249（14 項）；Ros's Radical Animal Remaster 的加拿大鵝與鵝蛋、鵝頭（15 項），以及 Better Building Plus、Survivor Briefing、Radio Trader、Working Gun Rack、KR SolarOS 的新選項與提示。
  > 技術要點：追蹤器 2026-10-31 #1176–#1192「可能過時」。476 鍵走 `apply_wf_result`／`apply_translations` 進 `own_translations.json`，Working Gun Rack（own 目錄）2 鍵寫 own 目錄 CN＋`sources/ch`，皆登記 `ch_review_state`；5 路翻譯、3 路對抗複核，採納 17 條（Noisy Cricket 被干擾器擋下是「沒有爆炸」而不是沒擊發、干擾器狀態欄改「已開啟／已關閉」以免和按鈕同字、獎勵彈窗句型、測試傷口名稱對齊健康面板、Gunsmith 槍械店的改裝機率是獨立設定等）。RRAR 的加拿大鵝蛋與 3 個鵝頭，上游 `ItemName.json` 只給 B41 前綴鍵 `ItemName_<fullType>`、script 區塊也沒有 DisplayName，B42 查不到裸 fullType 就直接顯示 `AMRBirds321.CanadaGooseEgg783` 這類字串（英文玩家同樣如此）；prep 不把前綴鍵列缺口，另以 `apply_translations` 補 4 個裸鍵（`_note` 記原因）。Snake's ModPack 手冊的 13 個分類圖示鍵值是材質路徑，登記 `untranslatable_keys`；Ammo Maker 改名的拆解槍械配方 `DismantleWeapons` 沿用舊鍵譯文。17 個 MOD 以 steamcmd 重抓現行版，corpus_hash 與 tracker state 逐一相符；重跑 prep 後 20 個 MOD 缺口 0。Surplus & Thrift 新增的 180 筆是 `hidden = true` 的 Off The Rack Bags 備用物品，沒有顯示名；Hi Res Clock 新增的 182 筆全在 `42.22/` 分支（PZ 42.21.0 不載入）；Super Bulldozer 刪除的 20 筆是不載入的 `_EN.txt` 死檔，本來就沒出貨。

### Changed

- **上游改了英文的已出貨文字跟著改（40 項）。** Living NPC 戰鬥效果說明的百分號改成全形「％」（18 項）；Extraction Mode 的 NPC 攻擊整合從只支援 Bandits 改成可選 Bandits 或 A-Life（選項名與 6 條說明），以及周邊防禦任務改成單手斧或老式單手斧都收（11 項）；Gunsmith 三個護木改名 Ridgeline QR-4 系列；Authentic Z 的正裝襯衫拿掉人名 Brad；Radio Trader 的物品不足提示補上「沒穿戴、未收藏、放在自己背包裡才算」與收訊強度說明；Snake's ModPack 的皺紙條筆記、技能游標說明；KR SolarOS 的連結說明補上最後一句。
  > 技術要點：As1 衍生層 10 鍵改 `sources/ch`＋`cn_overrides`（附 `as1_value`），own 層 30 鍵經 `apply_translations` 更新 `en` 錨點與譯文，皆登記 `ch_review_state`。Living NPC 上游把原本的 `%%` 也照字換成「％％」，英文玩家會看到兩個百分號，譯文只寫一個「％」（`_note` 記原因）。Authentic Z - Backpacks+ 的快捷列 Hotbar 9–20 改叫 Hotbar Slot N（#1193），12 個多 owner 鍵的中性譯名「快捷欄N」仍成立，`owner_conflict_decisions` 重新簽名、`owner_variants` 依新英文重新分組，譯文不變。
- **修正寫錯或照舊版英文翻的已出貨譯文（140 項）。** Authentic Z 的女僕與護士洋裝、長裙（簡中寫成短裙）、充氣泳圈、羊排鬍、黑白運動鞋，雨衣的簡中統一照本體寫「雨衣」、Buzzers 隊名不再譯成「蜂鳴器」；Snake's ModPack 的魚苗（原為「油炸」）、扇貝、晾晒架、拖車外觀（原為「剝皮」「噴漆」）、警戒線、泡淡的馬黛茶、甘蔗晾架、《彈藥復裝台》雜誌、整盒鉛塊、蜂后暈眩，以及簡中把整發霰彈寫成「霰彈彈殼」；Extraction Mode 簡中仍說「所有隊員都必須就緒」（現在隊友可選擇不參加）、醫療補給的抗感染數值、地圖收件不限肯塔基州；Project Zomboid Optimiser 的「存在過久的動物足跡」（原為「舊版」）與「一般」分頁；Radio Trader 簡中的通話噪音、聲望、出售頁；Surplus & Thrift 的破舊棒球帽與針織蒙面頭套；Hi Res Clock 的錶面顏色說明；Snake's ModPack 的 Numark 設施廂型車。
  > 技術要點：本批 12 個 MOD 的 As1 衍生層 9,536 鍵（扣掉前三批已稽核且值未變的 2,502 鍵）以 `judge_batch` 對照現行英文初篩，標出 343 鍵；扣掉本批重譯與衝突鍵，加上英文較長、信心低於 0.8 的 555 鍵，共 892 鍵由 4 路代理逐條裁決，改譯 64 鍵；另依代理回報把同類錯誤一併改 76 鍵（Authentic Z 雨衣簡中 44 鍵、Buzzers 15 鍵、Lite 版同類錯譯 3 鍵、Snake's ModPack 霰彈 5 鍵、Surplus & Thrift 帽子 5 鍵等）。CH 改 `sources/ch`，CN 偏離登記 `cn_overrides`（附 `as1_value`），own 層 4 鍵經 `apply_translations`，皆登記 `ch_review_state`。Snake's ModPack 的 4 個瞄準鏡（`Base.RedDot` 等）與 Gunsmith 的保險（`ContextMenu_FireMode_Safe`）分別是本體鍵與已裁決不出貨的衝突鍵，JSON 不出貨，未改。
- **三個多 MOD 共用鍵補上衝突裁決。** Authentic Z 與 ebfchainsaw 的電鋸「砍伐樹木」（只差大小寫）、「取回電鋸燃油」（Retrieve Fuel 與 Drain Chainsaw Fuel），以及 Snake's ModPack 兩個子 MOD 的特殊門提示，現行譯文對每個 MOD 都成立，維持不變；啟用單一 MOD 時依各自英文套用條件譯文。
  > 技術要點：`owner_conflict_decisions` 新增 3 筆 translate；`owner_variants` 新增 `Tooltip_UniqueSpecialDoor` 一條 2 組（電鋸兩鍵原已有條件譯文），`OWNER_CONFLICTS.md` 重生。

## [42.21.0-1.67.0] - 2026-10-31

### Added

- **9 個 MOD 更新後新增的文字補上繁簡中文（421 項）。** Roaming Survivors 的派系往事、檢查哨與邪教台詞、記憶事件與介面文字（207 項）；Ros's Radical Animal Remaster 新增的 6 種山羊（動物與群組名、毛色、頭與頭骨、山羊皮與鞣製配方、山羊肉與山羊奶、沙盒選項，173 項）；Wound Expansion 的各種治療小遊戲開關與戰利品數量（13 項）；Knox Inventory 的 Viewpoint 準星面板動作與說明（10 項）；Living NPC 醫療室的取出子彈與玻璃（7 項），以及 Survivor Briefing、Dear, Safehouse、Hot Brass、Outfit Control 的新選項與提示。
  > 技術要點：追蹤器 2026-10-30 #1159–#1171「可能過時」。413 鍵走 `apply_wf_result`／`apply_translations` 進 `own_translations.json` 並登記 `ch_review_state`；4 路翻譯、3 路對抗複核，採納 12 條（收過路費台詞「Nobody rides free」原譯意思相反、記憶句的地點掛錯對象、邪教稱呼死者用「他們」、山羊沙盒說明的時間修飾對象等）。RRAR 上游 `Recipes.json` 只有 B41 前綴鍵 `Recipe_RRAR*`，B42 以裸 craftRecipe 區塊名查配方名，另補 8 個裸鍵（沿用前綴鍵譯文）。Survivor Briefing 的側邊位移選項英文有字面 `%`，譯文寫 `%%`。13 個 MOD 以 steamcmd 重抓現行版，與 tracker record 逐筆相符；重跑 prep 後缺口 0。Aquatsar Yacht Club 與 TchernoLib 新增的 record 全在 `42.22/` 分支，PZ 42.21.0 不載入，且兩分支的 JSON 英文完全相同；82 Porsche 911 新增的 69 鍵早已出貨；Long Term Preservation Extended 刪除的 8 鍵是不出貨的地圖說明檔。
- **Knox Inventory 測試台的 149 個新鍵與 Roaming Survivors 的 24 個內部字串登記為不翻。** 前者由不隨 Workshop 版發布的 `KnoxTestBench.lua` 讀取（2026-10-22 裁定，#996）；後者是上游工具從 Lua 抽出的程式識別字（`type()` 比較、網路指令名、台詞表鍵名、主控台記錄），從不經 `RNPC.T` 顯示。
  > 技術要點：登記 `sources/untranslatable_keys.json`，理由附 Lua 出處。

### Changed

- **上游改了英文的已出貨文字跟著改（64 項）。** Ros's Radical Animal Remaster 的鴨、鵝、孔雀與雅各羊名稱從只寫「公鴨」「母鵝」改成帶品種（例：「鴨 - 綠頭公鴨」，60 項）；Wound Expansion 的小遊戲總開關說明加上接骨、預設組說明拿掉已移除的摔落門檻並補上「硬核」會在急救 8 級前隱藏內出血；Knox Inventory 的背包變大放不下提示；Outfit Control 的脫衣換裝說明。
  > 技術要點：64 鍵皆屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（附 `as1_value`）並登記 `ch_review_state`。Wound Expansion 上游刪除的 4 個摔落門檻鍵屬 As1 衍生層，依 split 不變式保留。
- **修正照舊版英文翻或寫錯的已出貨譯文（23 項）。** Dear, Safehouse 的「與現有的安全屋重疊」（原本是「重設目前的安全屋」）、整理完成提示補回物品數量、安全屋名稱欄位、沙盒的房間與地塊清單改成以分號分隔（照舊譯填逗號設定會失效）、成員安全屋上限與街道距離說明；Roaming Survivors 的簡中聊天框訊息、離線影響、手動劃定基地與管理選單說明；Knox Inventory 的簡中拖放穿上提示與收音機紙帶；Ros's Radical Animal Remaster 的白冠黑波蘭雞頭簡中；Long Term Preservation Extended 的簡中大豆汁（原本「豆汁」）。
  > 技術要點：本批 12 個 MOD 的 As1 衍生層 4,065 鍵以 `judge_batch` 對照現行英文（只取有效分支）初篩，標出 281 鍵；扣掉本批重譯的 44 鍵，加上英文較長、信心低於 0.8 的 255 鍵，由 2 路代理逐條裁決：改譯 19 鍵，另依代理回報補 4 鍵大豆汁。CH 改 `sources/ch`，CN 偏離登記 `cn_overrides`（附 `as1_value`），皆登記 `ch_review_state`。`IGUI_Breed_white` 是本體鍵、不出貨，簡中「白孔雀」不改。

### Removed

- **Roaming Survivors 上游已改寫的軍方派系介紹舊句不再出貨（1 項）。**
  > 技術要點：`IGUI_RNPC_6282ff8f`（Well armed soldiers…）的英文在 `RNPC_01_Factions.lua` 改成 What's left of the Kentucky National Guard…，新句已照新鍵補譯；舊鍵在 `sources/en` 全庫、tracker state 與現行版 Lua 都已無引用，連同 `ch_review_state` 刪除。

## [42.21.0-1.66.0] - 2026-10-30

### Added

- **Ammo Maker 與 Project Zomboid Optimiser 更新後新增的文字補上繁簡中文（473 項）。** Project Zomboid Optimiser 改版後的新設定介面（預設組、分區標題、選項名稱與說明、選項值與單位、資源影響標籤、提示訊息，384 項）；Ammo Maker 新增的電解製氯酸鉀、草木灰製鉀鹼、底火與底火杯、硝石床、礦物搜尋分類等物品、配方與沙盒選項（89 項）。
  > 技術要點：追蹤器 2026-10-30 #1156、#1158「可能過時」。473 鍵走 `apply_wf_result`／`apply_translations` 進 `own_translations.json` 並登記 `ch_review_state`；3 路翻譯、2 路對抗複核，採納 11 條（屍體自動清理說明的刪除對象、安全屋「认领」、「佔用」統一等）。Optimiser 的 V2 介面由 Lua 以 `tostring(v) .. " " .. unit` 把單位接在數字後，`UI_MPOptim_Unit_Percent` 寫全形「％」；CN 中英文之間不加空格，照同 MOD 既有簡中。Optimiser 的 2,316 筆新增 record 中，有效分支（`42/`）是 388 鍵、扣掉已出貨後缺 384 鍵，其餘是不載入的 `UI_EN.txt` 與 B41 路徑。3 個 MOD 以 steamcmd 重抓現行版，與 tracker record 逐筆相符；重跑 prep 後缺口 0。

### Changed

- **Ammo Maker 上游改了英文的說明跟著改（13 項）。** 硝石、硫磺、木炭粉改成「氧化劑」「可燃物」這類用途說明，濾紙、拋光劑、鳥糞溶液、火藥天平與彈殼保留時間的說明照新英文改寫。
  > 技術要點：#1156。另有 42 個 `_AM_*_comment_*` 段落註解鍵因上游重新編號跟著改（遊戲不顯示）。own 層 32 鍵經 `apply_translations` 更新 `en` 錨點與譯文；As1 衍生層 23 鍵改 `sources/ch`＋`cn_overrides`（附 `as1_value`）；皆登記 `ch_review_state`。
- **修正 Ammo Maker 寫錯或漏資訊的已出貨譯文（33 項）。** 20 種「Box of 25」盒裝彈頭、彈殼、鹿彈說明補上「(25個裝, 整盒)」；鳥糞溶解配方改成「溶解鳥糞」、說明拿掉英文沒有的步驟；提取硝石的「粗布」照本體改「碎布條」；Bird Feeder 統一寫「餵鳥器」；鳥糞罐裝物品補上括號前的空格；鹿彈與獨頭彈說明的「4- gauge」改「4-gauge」；子彈壓床重新噴漆說明補上「另一種顏色」；簡中「.30-06c春田弹」多的 c 拿掉。
  > 技術要點：#1156。Ammo Maker As1 衍生層 549 鍵以 `judge_batch` 對照現行英文（只取有效分支）初篩，標 25 鍵，由主代理逐條判定改 23 鍵，同類寫法（`X- gauge`）另修 3 鍵；另依翻譯與複核代理回報改 10 鍵（含 3 個重新編號後錯開的段落註解鍵）。CH 改 `sources/ch`，CN 偏離登記 `cn_overrides`（附 `as1_value`），皆登記 `ch_review_state`。CleanUI（#1157）新增的 176 筆 record 全在 `42.22/` 分支，PZ 42.21.0 只載入 `42.19/`，且兩分支的 88 鍵與英文完全相同，無需改動。上游刪除的 `Tooltip.json|_AM_ItemName_comment_5`（own 層段落註解鍵，現行版 Lua 與 script 無引用）一併刪除；Optimiser 的 `UI_MPOptim_TabJava` 仍定義在 `media/Translate/EN/UI_EN.txt`，依 own 層刪除條件保留。

## [42.21.0-1.65.0] - 2026-10-29

### Added

- **13 個 MOD 更新後新增的文字補上繁簡中文（824 項），本包自收的 2 個 MOD 另補 17 項。** Living NPC（同伴的生活習慣特質、吸菸需求與台詞、醫療實驗室的截肢與義肢介面、義肢與輪椅物品，519 項）、Symbiosis（血契眷屬的指令與方向提示、凝血刺槍等新能力、共生體印記外觀，110 項）、Senators Martial Arts Core（wrestling 流派改成拳腳連段，45 項）、Wounds Overhaul（取彈與植皮小遊戲、作弊選單，38 項）、TKS42 的武士刀與刀具刀鞘（32 項）、Extended categories 的備料與餐點分類（17 項）、Jeeve's Claims（16 項）、True Sewers（12 項），以及 Project Zomboid Optimiser、AWS、Gunsmith、Sandevistan、The Mission；本包自收的 ReloadAllAmmo 補上卸下彈匣的選單（4 項）、Hardship: Inertia 補上翻過櫃檯的動作與提示（13 項）。
  > 技術要點：追蹤器 2026-10-29 #1140–#1155「可能過時」。824 鍵走 `apply_wf_result`／`apply_translations` 進 `own_translations.json`；ReloadAllAmmo 與 Hardship: Inertia 是 own 目錄，17 鍵寫 own 目錄 CN 與 `sources/ch`；皆登記 `ch_review_state`。6 路翻譯、6 路對抗複核，採納 7 條（SMA 移速說明的「at 100」是設定值不是速度、Living NPC 義肢裝上條件是傷口「已閉合」不是「已癒合」、刮傷照本體譯名等）。16 個 MOD 以 steamcmd 重抓現行版重抽，15 個與 tracker record 逐筆相符；Symbiosis 在追蹤器之後又更新（共生印記物品 33 個改成 18 個、沙盒說明改寫），本機以 `backfill-en` 的計畫檔更新 `tracker-state` 與 `sources/en/3738109511.json` 後照現行版翻。重跑 prep 後缺口 0。

### Changed

- **上游改了英文的已出貨文字跟著改（51 項）。** Senators Martial Arts Core 的 wrestling 流派 23 個招式名與流派說明（整批改成刺拳、直拳、勾拳等連段）、Symbiosis 的血契眷屬說明（跟隨 4 小時、可下指令，強化後 12 小時）、上限提示與共生體外觀選項、Project Zomboid Optimiser 的 FSR 選項與說明、Wounds Overhaul 的取彈與取皮步驟、Living NPC 的禿頭機率選項（英文改用 percent）、Hardship: Inertia 的右鍵選單選項說明。
  > 技術要點：own 層 37 鍵經 `apply_translations` 更新 `en` 錨點與譯文；Symbiosis 5 鍵屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（附 `as1_value`）；Hardship: Inertia 1 鍵寫 own 目錄 CN 與 `sources/ch`；皆登記 `ch_review_state`。Symbiosis 另 6 鍵英文只差 `%`→`%%`，原譯不動。Optimiser 的 8 個 Pathfind 選項鍵上游 EN 檔已刪除，但 `MPOptim_UI_Settings.lua` 仍以 `MPOptim.GetText(鍵, 英文後備)` 讀取，保留並照 Lua 後備英文改譯，`en` 錨點改填後備字串、`_note` 記原因。
- **Dynamic Traits 14 個技能特質的說明不再是空白。** 上游把說明從空字串改成「烹飪經驗加成」這類文字，舊譯照舊版留空白。
  > 技術要點：#1140。`UI_trait_*desc` 14 鍵屬 As1 衍生層（As1 值是一個空格），改 `sources/ch`＋`cn_overrides` 並登記 `ch_review_state`；技能名繁中照 LangFor42、簡中照本體官方簡中。其中 7 鍵 SimpleOverhaulTraitsAndOccupations 同鍵仍是空字串，census 不算 owner；SOTO 的沙盒說明寫這類特質就是提高該技能經驗（`Sandbox_SOTO_SurvTraitsObtainable_tooltip` 以 Forager 為例），譯文對它也成立。
- **Dynamic Traits 與 SimpleOverhaulTraitsAndOccupations 共用的金工、誘捕特質說明改為各自顯示。** 兩個 MOD 的同名特質效果不同（經驗加成 vs 會一些配方），JSON 不出貨，改由條件譯文依啟用的 MOD 寫入各自的說明。
  > 技術要點：`UI_trait_metalwelderdesc`、`UI_trait_trapperdesc` 登記 `owner_conflict_decisions` `action: unship` 與 `unshipped_keys`（`owner_signature` 雙向背書），`owner_variants.json` 新增 2 條 `kind: conflict`（4 組）。#1139：`UI_trait_MechanicsDesc` 的 Dynamic Traits 改用本體英文，移到 `skip_owners`、重簽簽名，其餘兩組核准沿用。`OWNER_CONFLICTS.md` 重生。
- **修正照舊版英文翻或寫錯的已出貨譯文（86 項）。** The Mission 的任務按鈕（接取、領取）、任務狀態「進行中」（原本是「奔跑」）、任務欄位上限提示、「伐木工」疊字與第一夜名稱；Symbiosis 的升級效能數值（原本少了參數、永遠顯示「百分之 2%」）、血彈與凝血說明、合併失敗提示，以及繁中混用的簡體「体」；Dynamic Traits 的嚴重感冒與傷口感染改成「食物中毒值」、「饮鸩止渴」取得方式選項的簡中名稱和特質名一致；Gunsmith 的 PSG-1、SVD 改成半自動步槍；Wounds Overhaul 的檢查耗時說明；Project Zomboid Optimiser 的「一般」分頁與背景執行緒說明；Jeeve's Claims 的簡中漏字與 46 項繁中括號、分號格式。
  > 技術要點：本批 12 個 MOD 的 As1 衍生層 1,648 鍵以 `judge_batch` 對照現行英文（只取有效分支）初篩，標出 35 鍵，加上英文較長、信心低於 0.8 的 47 鍵，扣掉已裁決的 3 鍵後由代理逐條裁決：改譯 25 鍵。另依翻譯、複核與稽核代理回報修 15 鍵（`UI_Symbiosis_TraitEffectNext` 恢復 `%2`，Lua 會在後面接 `%`）。CH 改 `sources/ch`，CN 偏離登記 `cn_overrides`（附 `as1_value`），皆登記 `ch_review_state`；Jeeve's Claims 的 46 鍵只改繁中格式。

### Removed

- **上游已刪除的 Optimiser 與 Extended categories 文字不再出貨（12 項）。** Optimiser 的 Java MOD 載入、尋路時間預算與 FSR 預設名稱選項（8 項），Extended categories 的調味料與單份食物盒裝、箱裝分類（4 項）。
  > 技術要點：`sources/en` 全庫、tracker state 與 steamcmd 重抓的現行版 Lua 都沒有引用才刪，連同 `ch_review_state`。Extended categories 的 `CAEC_Utils.isKnownCategory` 以 `getTextOrNull` 判斷分類，現行版已不產生 NoExplicit／Portion 分類，As1 衍生層的 4 個同類鍵依 split 不變式保留。Symbiosis 刪除的 5 鍵屬 As1 衍生層，照舊保留。

## [42.21.0-1.64.0] - 2026-10-28

### Added

- **9 個 MOD 更新後新增的文字補上繁簡中文（347 項）。** Long Term Preservation Extended（鴨、鵝、孔雀肉的罐頭與醃肉、法式凍派、食物棒、岩鹽與鹽磚、有機肥料與脫粒配方，233 項）、Knox Aquarium（測試版工具的生物展覽、紅耳龜與彩龜等新生物、曬背台，79 項）、'80 MAN KAT1（車輛零件與配方，16 項），以及 Sandevistan 的手把設定、'92 AM General M998 的 M101A3 拖車配方、that DAMN Library、Pickup ATM & FirePlace & Well 的梯子、Project Thiccener 的人體模型選項、Totally's NATO Firearms Pack 的 MG3 彈鼓。
  > 技術要點：追蹤器 2026-10-28 #1118–#1138「可能過時」。347 鍵走 `apply_wf_result`／`apply_translations` 進 `own_translations.json`，登記 `ch_review_state`；4 路翻譯、4 路對抗複核，採納 1 條（Knox Aquarium 選項說明的 busy server 是「負載較高」）。上游英文寫錯名稱的 13 鍵照英文翻並在 `_note` 記錄：LTPE 附加包的鵝胸肉、小鵝肉罐頭英文寫成 Duck Leg／Duck Wing，6 個 Cured 物品英文錯位（配方 itemMapper 指的是鵝與孔雀），Collect Rice 配方實際是取種子。23 個 MOD 以 steamcmd 重抓現行版重抽，tracker record 逐筆相符；重跑 prep 後缺口 0。

### Changed

- **上游改了英文的已出貨文字跟著改（13 項）。** Knox Aquarium 的魚缸環形選單（加水改成可用身上的水或附近的雨水收集桶、水槽、湖泊，標題加上魚缸種類，活魚與運送時限以遊戲時間計算、睡覺也算，9 項）、Long Term Preservation Extended 的鹽磚改鑿成岩鹽、Knox Survivors 開門窗權限改成預設值並可由個別同伴指令覆蓋、Hardship: Brawling 整合 A-Life 時拳頭也能傷 NPC、Sandevistan 的 Viewpoint 自動偵測說明。
  > 技術要點：own 層 11 鍵經 `apply_translations` 更新 `en` 錨點與譯文；`ChiselSaltLick` 屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（附 `as1_value`）；Hardship: Brawling（own 目錄）寫 own 目錄 CN 與 `sources/ch`；皆登記 `ch_review_state`。that DAMN Library 拿掉自帶的各車翻譯段後，'63 VW Type 1 與 '92 M998 共 42 個配方名的英文錨點改由各車 MOD 的正式名稱決定，原譯已符合，只更新 `en`。
- **Containers! 的 4 台舊版 ISO 貨櫃半拖車名稱加回「舊版」。** that DAMN Library 不再定義這幾台車，車名只剩 Containers! 的 Legacy 版本；同 MOD 的新版貨櫃半拖車沿用原名，不加「舊版」兩組車會同名。
  > 技術要點：#1139。`IGUI_VehicleNameisoContainer2`／`3tanker`／`4`／`5` 只剩單一 owner，移除 4 筆 `owner_conflict_decisions` 與 4 條 `owner_variants`，改 `sources/ch`＋`cn_overrides` 並登記 `ch_review_state`。`Recipes|ISOMakeContainerDoor` owner 由 3 減為 2，維持原譯、重簽簽名，條件譯文移除 damnlib。`OWNER_CONFLICTS.md` 重生。
- **修正照舊版英文翻的已出貨譯文（24 項）。** that DAMN Library 的發電機放置提示、修補工具說明、三台福特 E-150 的車名（貝克曼思建築、摩爾汽修、神秘機器）、Volvo 245 旅行車行李架；Long Term Preservation Extended 的蒜末說明、空標籤罐、大量製作乾肉餅、其他類罐裝食品、熬製野豬油，以及鹽類配方的岩鹽與碎鹽用字和物品名一致；Project Thiccener 的屍體體型說明與「玩家體型」錯字；Better Pause 的自動暫停條件與「遊戲玩法」分區標題（原本空白）；萨博班消防指挥车、后侧窗與电灯开关的簡中；'80 MAN KAT1 加固保險桿和同系列配方用字一致。
  > 技術要點：本批 21 個 MOD 的 As1 衍生層 9,834 鍵以 `judge_batch` 對照現行英文初篩，標出 451 鍵；Stay With Me 與 Vanilla Foods Expanded（兩者 issue 只有刪鍵或 id-only 變更）以外的 115 鍵，加上英文較長、信心低於 0.8 的 75 鍵，由 2 路代理逐條裁決：改譯 20 鍵，另補 3 鍵鹽類用字。CH 改 `sources/ch`，CN 偏離登記 `cn_overrides`（附 `as1_value`），皆登記 `ch_review_state`；KAT1 保險桿是 own 層，只改繁中。

### Removed

- **上游已刪除的 Knox Aquarium 魚種專用缸文字不再出貨（17 項）。**
  > 技術要點：`sources/en` 全庫、tracker state 與 steamcmd 重抓的現行版 Lua 都沒有引用（Lua 以 `K.T('X')`／`K.M('X')` 組 `IGUI_KnoxAquarium_X`，搜過短名）才刪，連同 `ch_review_state`。Stay With Me 拿掉的 `IGUI_NotAlone_OverheadCyrillic` 與 Plysken 兩個 MOD 的 B41 前綴鍵屬 As1 衍生層，依 split 不變式保留；that DAMN Library 刪除的 686 鍵，110 鍵改由各車 MOD 定義、英文相同，其餘 As1 衍生層照舊保留。

## [42.21.0-1.63.0] - 2026-10-27

### Added

- **18 個 MOD 更新後新增的文字補上繁簡中文（346 項）。** Wounds Overhaul（燒傷分度、焦痂切開、植皮、壞疽、止血帶與新的處置小遊戲，128 項）、Modern Firearms System 社群修正版（新的 12 號霰彈彈匣、槍托組件與裝飾配件，52 項）、Senators Martial Arts Core（堂島之龍流派、連段與武術技能書，42 項）、Gunsmith: The 1993 Arsenal（TEC-9 系列、各種螺紋槍管與消音器，34 項）、Extreme Weather（反重力風暴與風暴面板，32 項）、True Sewers（下水道深處的攀爬選單與沙盒選項，17 項）、Live to Fight Another Day（8 項），以及 Burd's Survival Journals、Stay With Me、AHS、Immersive Searching、Willowbrook Bastion!、Extended categories、Jeeve's Drops、Tripping Zombies: Reborn、Dynamic Outposts、Surplus & Thrift、Complete Vanilla Firearms Expansion。
  > 技術要點：追蹤器 2026-10-27 #1090–#1117「可能過時」。342 鍵走 `apply_wf_result`／`apply_translations` 進 `own_translations.json`；Willowbrook（own 目錄、`cn_source: upstream`）4 鍵寫 `sources/ch`，簡中逐字照抄作者 `Translate/CN`。6 路翻譯、6 路對抗複核，採納 4 條修正：Wounds Overhaul 取皮小遊戲的 strip 改「標記長條」（原譯「皮條」容易誤讀）、Gunsmith 的 TEC-DC9M Mini 是型號暱稱、Extreme Weather 的 loose objects 照同 MOD 寫「鬆散物品」、'90 BMW E30 的 (Obsolete) 照本體寫「(已廢棄)」。28 個 MOD 以 steamcmd 重抓現行版重抽，tracker record 逐筆相符；重跑 prep 後缺口 0。

### Changed

- **上游改了英文的已出貨文字跟著改（重譯 8 項，另 87 項確認原譯仍成立）。** MFS 社群修正版的 M14、MEGA AR15、魯格 P08 裝飾彈匣與 Vortex UH-1 瞄準鏡（4 項）、Willowbrook 自動裝填器沒電時的提示（改成背包裡放電池就會自動恢復）、AHS 的治療模式說明（快速模式會略過小遊戲）、Extreme Weather 的停電說明（加上暴風雪）、'90 BMW E30 敞篷版側窗標示已廢棄。
  > 技術要點：own 層 11 鍵更新 `en` 錨點，其中 4 鍵譯文不變：Complete Vanilla Firearms Expansion 的 `Cugir Md. 91'` 多出的撇號判為上游筆誤、Extended categories 的 Husbandry→Animal Care 本體也譯「畜牧」、Stay With Me 只差 `%`→`%%`。Willowbrook 1 鍵寫 own 目錄 CN（作者簡中）與 `sources/ch`。KI5 的 Isuzu Trooper、Dodge Caravan、Nissan 240SX 這版第一次附上 EN 翻譯檔，83 個車名、零件與配方名逐鍵核對原譯仍成立（240SX 的前後車窗裝甲對照 `template_N240_armor.txt` 確認裝在側窗）；R32、Bronco、F350 Ambulance、Defender 只新增 `42.20` 夾，英文與已出貨相同。上游從 `42.20` 夾拿掉的 `90bmwE30CabrioMakeSideWindows` 在 `42.13` 夾與 that DAMN Library 仍有，As1 衍生層照常保留。
- **MFS 社群修正版與 Escape from Kentucky 共用的 3 個物品名重新裁決。** MFS 把 AA12 彈鼓改給 AA12、Origin-12、Saiga-12 共用並改名，共用譯名改「12 號 20 發霰彈彈鼓」，只裝其中一個 MOD 時各自顯示自己的名稱（Escape from Kentucky 仍是「AA12 20 發霰彈彈鼓」）；OTs-38 左輪與戰術核芯負重包維持原譯，裝 MFS 時 OTs-38 顯示完整名稱「OTs-38 斯捷奇金微聲左輪手槍」。
  > 技術要點：`owner_conflict_decisions.json` 新增 3 筆 translate，`owner_variants.json` 新增 3 條（6 組）；`Base.AA12Clip` 屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（附 `as1_value`）並登記 `ch_review_state`；`OWNER_CONFLICTS.md` 重生。
- **繁中「全息瞄準鏡」改台灣用語「全像瞄準鏡」（6 項）。** MFS 社群修正版的 558、552、HCO、Vortex UH-1，以及 Rain's Firearms 的兩款 EOTech；同 MOD 的配方名原本就寫「全像」。簡中照舊。
  > 技術要點：只改繁中（`sources/ch` 3 鍵、`own_translations` 3 鍵）。

## [42.21.0-1.62.1] - 2026-10-27

### Fixed

- **遊戲內 MOD 清單看不到本 MOD 的封面圖**：從 1.24.4 起，MOD 清單裡本 MOD 的封面一直是空白。現在 MOD 清單會正常顯示封面。翻譯沒有受影響，更新後不用做任何設定。

## [42.21.0-1.62.0] - 2026-10-26

### Added

- **同步如一漢化組 v3.12.0：新增 5,433 項繁簡中文，包括 As1 這版新收的 33 個 MOD。** 例如 Ros's Radical Animal Remaster（家畜與野生動物的新品種與稀有毛色，1,896 項）、Radio Trader（用對講機或無線電呼叫商人買賣物資，1,063 項）、Blackout Predators Extended（347 項）、The Only Cure+（截肢與模組化義肢，345 項）、Knox Inventory（339 項）、Wound Expansion（擦傷、穿刺傷等新傷口與醫療用品，260 項）、Real Vehicle Interiors（可走進車內生活的露營車與巴士，185 項）、H.E.C.U.（97 項）、Tarkov Field Medic（90 項）、The MRE Chronicles（87 項）。
  > 技術要點：As1 v3.12.0（Change Notes `<p id>`=1792982467）新增 25,435 個 (檔,鍵)。其中 19,804 鍵本包原本以 `own_translations` 自譯（見 Changed），198 鍵 `sources/ch` 已有；其餘 5,433 鍵繁中由 11 路翻譯、11 路對抗複核逐鍵對照上游英文直寫。全數登記 `ch_review_state`，worklist 清空。名冊依 `as1-list` 補登 33 個 MOD，`backfill-en` 全數成功，`snapshot.json` 重釘。As1 已收錄的 3 個 own 目錄退役（Puffin's Retro Relics、SMB steps、FTZ Carts & Trolleys），FTZ 有 11 鍵 As1 沒收，遷入 `own_translations`；split 以 `--allow-low-evidence` 接受移除 142 條因上游刪鍵消失的 owner edge。
- **補齊 As1 v3.12.0 新收 MOD 其餘未翻的繁簡中文：13 個 MOD 共 8,895 項。** Living NPC（同伴的個性、記憶、人際關係、成家、繼承、遠征與倉儲作息，5,303 項）、Sandevistan（脊椎植入物與身體負擔，1,452 項）、Cheat Menu 2.0 - Rax 重生版（868 項）、Fletcher 弓箭製作（弓、十字弓、箭矢與射箭技能，539 項）、Xanny Arms 槍械包（槍械、配件與散裝／盒裝／箱裝彈藥，458 項）、BADLANDS 特質與職業（291 項），以及 Radio Trader、Viewpoint - 3D 露營車、Burning Vehicles、Real Vehicle Interiors、Complete Vanilla Firearms Expansion、Project Viewpoint 與 Blackout Predators Extended。
  > 技術要點：prep 列出 8,403 條相異英文、8,895 鍵，全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫並登記 `ch_review_state`；重跑 prep 後這 33 個 wid 缺口為 0。分 20 組翻譯（Living NPC、Sandevistan、Cheat Menu、Fletcher 先建共用術語表），每組對抗複核。收尾統一：hotwire 照本體寫「短接啟動」、garden 寫「菜園」、兩個句點的省略寫「……」；15 鍵依各 MOD 語境以鍵層級另譯。Living NPC 的 `UI_LNPC_AI_Language` 是傳給 AI 的回覆語言代碼（作者 KO 版寫 `ko`），寫 `zh-TW`／`zh-CN`。譯者沒拿到原始檔、標為推測語境的鍵，以 steamcmd 下載現行版後對照 Lua 修正：Living NPC 技能條件「體能 3 級達成」、遠征「1 號小隊」（Lua 把鍵接在隊伍編號後）、家具指派提示照實際的選單名「指派這件家具」，Recall 功能統一寫「回顧」、簡中空欄位統一「栏位」；Xanny Arms 17 條「12 盒裝 → 1 箱」配方由「打包成箱」改「將盒裝子彈裝箱」；BADLANDS 藥癮說明的 vitamins 指原版 `Base.PillsVitamins`（B42 英文已改名 Caffeine Pills），繁中照 LangFor42 寫「咖啡因藥丸」。
- **補上 B42 實際讀取的物品名與配方名：153 項。** Blackout Predators Extended 86、Radio Trader 4、Plysken Battery Charger 2 個物品名，The MRE Chronicles 40、The Only Cure+ 21 個配方名，As1 只翻了 B42 不讀的舊式鍵，遊戲裡原本仍顯示英文。
  > 技術要點：前綴鍵 `ItemName_<fullType>`／`Recipe_<區塊名>` 照 As1 保留，把 CH 與有效 CN 複製成裸鍵寫進 `own_translations.json`，修好 verify [15]／[16]。Radio Trader 的 `ItemName_RadioTraders.BaseStationRadio` 在現行 script 與 Lua 都沒有對應物品，登記 `itemname_dead_allowlist.json`。
- **22 個 MOD 更新後新增的文字補上繁簡中文（973 項）。** Stay With Me（同伴的主武器指派，以及配槍、換彈、收到零件時的對話，306 項）、Knox Inventory（物品欄版面編輯器的預設、對稱、分組與材質音效，194 項）、Railroader（守車家具、車門、照明與電源、重新上軌提示與音效選項，143 項）、Extreme Weather（異常電波、血紅天空警報、下擊暴流、全球超級風暴、電磁風暴讓手電筒失效、山洪，138 項）、Senators Martial Arts Core（新的拳擊與格鬥連段、倒地追擊提示，56 項）、Survivor Briefing（簡報樣式與動態效果選項，36 項）、PZ Simple Crossbows（金屬弩箭的鍛造、裝盒與焊接修理，21 項）、Knox Survivors（派系到來、軍事設施清理、警察巡邏，18 項）、Extended categories（11 項）、The Long Dark Guns（9 項）、Live to Fight Another Day（公路塞車、巡邏車與抗議現場等場景，8 項），以及 Guns of 93、My So-Called Fashion、Neat Rocco's UI、Tripping Zombies: Reborn、Better Building Plus、Area Tasks、Viewpoint - Interface、TwisTonFire、Totally's Long Arm of the Law、Totally's NATO Firearms Pack、Hardship: Brawling（Project A-Life 整合選項）。
  > 技術要點：追蹤器 2026-10-26 #1064–#1066、#1068–#1088「可能過時」。新鍵走 `apply_wf_result`／`apply_translations` 進 `own_translations.json`；Hardship: Brawling 是 own 目錄，2 個新鍵寫 own 目錄 CN 與 `sources/ch`；7 路翻譯、7 路對抗複核。Knox 新增的 86 個測試台鍵（`IGUI_KnoxTB_*`）照 2026-10-22 裁定登記 `untranslatable_keys.json`：以 steamcmd 重抓 10-25 現行版，兩個子 MOD 仍不含 `KnoxTestBench.lua`。PZK VLC（#1065）的新車 `Vehicles_pzkTrailerFieldKitchen` 上游沒有車名翻譯鍵；同 MOD 的 `IGUI_VehicleNameVanSeats_Mural` 是 2026-10-24 裁定不出貨的原版車名，不補。

### Changed

- **上游改了英文的已出貨文字跟著改（重譯 80 項，另 24 項確認原譯仍成立）。** Hardship: Brawling 的沙盒選項與按鍵說明照新版重寫（拳頭、踢門、衝撞、格擋、持槍近戰、刀具暴擊與整合其他 MOD 的選項，42 項）；Railroader 的操作說明與職業、特質描述（16 項；職業特質的「啟動失敗時的電瓶耗電量減半」對照 Lua 的 `drainFactor` 確認）；Knox Survivors 的派系與人口設定說明（7 項）、Tripping Zombies: Reborn 的倒地說明、PZ Simple Crossbows 的生成倍率說明（各 4 項），以及 Guns of 93、Extreme Weather、Senators Martial Arts、El Hombre Paja 的個別文字。
  > 技術要點：own 層 20 鍵經 `apply_translations` 更新 `en` 錨點與譯文；As1 衍生層 18 鍵改 `sources/ch`，簡中有變的登記 `cn_overrides`（附 `as1_value`）；Hardship: Brawling（own 目錄）42 鍵寫 own 目錄 CN 與 `sources/ch`；皆登記 `ch_review_state`。確認原譯仍成立的 24 鍵英文只改大小寫、標點或措辭（The Long Dark Guns 的步槍名、Guns of 93 的護木與兩腳架、Glock 20／21、Neat Rocco's UI 的油量提示等），譯文不變。Senators 的 `UI_SMA_Move_boxing_powerCross` 英文錨點只差大小寫，更新 `en`、譯文不變。
- **如一漢化組 v3.12.0 收錄了本包原本自譯的 19,804 項，簡中改用 As1 譯文，繁中不變。** 涵蓋 Bundle Up!（5,682 項）、Stay With Me（3,711 項）、The MRE Chronicles、Project A-Life、Bloodlust Overwhelming、Knox Inventory、HydeCo. Knox Underground!、NotAlone NPC、Wess Admin Tools、Survivor Journals、Immersive Lore 等 46 個 MOD。
  > 技術要點：依 As1 同鍵優先，繁中沿用原譯落 `sources/ch`、刪除 own 條目，`ch_review_state` 改登記新的有效簡中。As1 簡中與原自譯不同的 16,774 鍵先以 judge_batch 對照英文初篩，標出 1,852 鍵可疑，再由 6 路逐鍵裁決：1,337 鍵仍採 As1、496 鍵維持原自譯、19 鍵重寫，後兩類登記 `cn_overrides`（帶 `as1_value` 錨點）。另有 3 鍵繁中改成和 As1 一致：`Clothing_Back`「背部」（欄位名）、`UI_MarkXI_HUD_MISSILE`「飛彈」、`zombie-nearby:5`「很近了」。
- **修正如一漢化組 v3.12.0 新收簡中的 247 處錯誤。** 大多是 Ros's Radical Animal Remaster 的品系、毛色與編號漏譯，讓不同物品同名（例：黑色、巧克力色、藍色的英國斑點兔都譯成「英国斑点兔」，三隻編號不同的小牛頭同名）；另有 Burning Vehicles 照舊版英文翻譯的燃燒規則說明、Tarkov Field Medic 少了百分比記號，以及 Blackout Predators Extended、Knox Inventory、Radio Trader 的個別誤譯。Stay With Me 同伴頭頂的中文對話維持顯示（As1 新值會把它關掉）。
  > 技術要點：繁中翻譯與複核時逐鍵標出 As1 問題，依現行英文改寫後登記 `cn_overrides`（帶 `as1_value` 錨點）並登記 `ch_review_state`。另以 `cn_overrides` 修 3 類：`MGsMRE_UmbrellaSmile_info` 的材質路徑被 As1 翻成中文、圖片載不到，還原檔名；`IGUI_NotAlone_OverheadCyrillic` 不是顯示文字，是 Stay With Me `BridgeData.overheadOk()` 讀的旗標，台詞或名字含非 ASCII 字元時只在值為 "1" 才顯示頭頂對話，As1 照英文寫 "0"，維持 "1"（#733）；Bundle Up! 的 PlantainCarton／PlantainCrate 照本體寫「车前草」。
- **重新背書多 MOD 共用鍵的裁決與條件譯文，並裁決 As1 新鍵帶進的 43 個共用鍵。** 原有 49 筆裁決與 84 組條件譯文的譯名不變，只因新 owner 加入或上游改英文更新簽名（含 #1089 Guns of 93 的 `Base.HK91` 去掉英文尾端逗號）。新裁決的 43 鍵：38 鍵英文只差拼法或大小寫、同指一物，維持或統一譯名（例：7.62x54mm／7.62x54R 是同一種彈藥；The Only Cure 與分支 The Only Cure+ 共用的截肢、假肢與手術文字；Fletcher 加入後的射箭技能說明）；5 鍵兩方說法互斥、改為不出貨，各 MOD 顯示自己的英文：`Base.Glock18`（Totally's Long Arm 的名稱寫成 Glock 17）、`Base.PPSHDrum`、GridRV 的兩則備份公告（更新前預告與更新後通知互斥）、`UI_quick_tip_joke27`。
  > 技術要點：`owner_conflict_decisions.json` 重簽 49 筆（含 4 筆 unship 的 `owner_signature`）、新增 43 筆（translate 38、unship 5），`owner_variants.json` 新增 18 組、更新 91 組；As1 衍生層改值的鍵改 `sources/ch`＋`cn_overrides`。unship 5 筆登記 `unshipped_keys.json`；`IGUI_KnoxTB_A_Settings` 的 `as1_value` 改填 As1 值。`OWNER_CONFLICTS.md` 重生。
- **其他用語修正。** The Only Cure+ 的 Mechanical Arm 4 個物品與配方改「機械手臂」「製作機械手臂」；PZK 三台鐵路作業版車名改「騎士·堅守鐵路作業版」；Railroader 的 shovel 照本體寫「鐵鍬」；Knox Inventory 存檔清單的 Played 是最後遊玩時間，繁中「已遊玩」改「上次遊玩」；Bundle Up! 的雜誌裝盒配方改「將雜誌裝盒」；Cheat Menu 系列共用的 3 鍵全形標點改半形、「您」改「你」；Living NPC 與 Cheat Menu 2.0 的「用戶端」統一為「客戶端」。
  > 技術要點：皆登記 `ch_review_state`。lint 棘輪擋下的 Knox 測試台 7 鍵「指針」是油表與發電機儀表的指針，不是滑鼠指標，登記 `lint_exemptions`（附 `ch_value` 錨點）。

### Removed

- **上游已刪除的 4 個鍵不再出貨**：Hardship: Brawling 的 PvP 傷害紀錄選項與說明（2 鍵）、Railroader 的煞車已施加／已鬆開兩個狀態提示（2 鍵）。
  > 技術要點：核實 `sources/en` 全庫、tracker state 與 steamcmd 重抓的現行版 Lua／script 都沒有引用才刪（Railroader 唯一的動態組鍵是 `IGUI_RR_DoorName_`），連同 `ch_review_state`。

## [42.21.0-1.61.0] - 2026-10-25

### Added

- **14 個 MOD 更新後新增的文字補上繁簡中文（110 鍵）。** 包括 Knox Inventory 新的設定頁分頁、準星面板與示範物品（43 鍵）、Project Zomboid Optimiser 的 FSR 畫面放大選項（12 鍵）、FTZ Carts & Trolleys 的汽修工具推車與屍體卸載選單（11 鍵）、Teto Plushies（10 鍵）、Live to Fight Another Day（8 鍵）、Tripping Zombies: Reborn 與 Willowbrook Bastion!（各 6 鍵）。
  > 技術要點：追蹤器 2026-10-25 #1050–#1063「可能過時」。As1 衍生 MOD 的 91 鍵走 `apply_wf_result`／`apply_translations` 進 `own_translations.json`；own 目錄的 Willowbrook（簡中照作者 `Translate/CN` 逐字照抄）、FTZ、Hardship: Inertia 共 19 鍵寫 own 目錄 CN 與 `sources/ch`。3 路翻譯、3 路對抗複核，採納 4 條修正：Knox 示範物品 School bag、Beans 照原版名稱寫「小型背包」「黃豆罐頭」，Tripping Zombies 的擊倒延遲與 Hardship 的衝刺後減速說明改清楚動作先後。Knox 新增的 100 個測試台鍵（`IGUI_KnoxTB_*`）照 2026-10-22 裁定登記 `untranslatable_keys.json`，兩個子 MOD 的 Workshop 版都仍不含 `KnoxTestBench.lua`。
- **Knox Inventory 設定頁的同一個分頁，依啟用的版本顯示各自的名稱。** 上游新增「Knox Inventory 1.0 BETA」子 MOD，把正式版的「遊戲」分頁改名為 Loot and bags；現在啟用正式版顯示「遊戲」，啟用 BETA 顯示「搜刮與背包」。
  > 技術要點：`IGUI_Knox_Page_game` 成為 owner 衝突（KnoxInventory 的 Game、KnoxInventoryBeta 的 Loot and bags），兩個分頁名指不同內容、沒有中性譯名，`owner_conflict_decisions.json` 裁決不出貨，`owner_variants.json` 補 kind conflict 兩組譯文；BETA 的測試台按鈕說明 `IGUI_KnoxTB_A_Settings` 同樣成為衝突，照測試台裁定不出貨。兩筆都登記 `unshipped_keys.json`，`OWNER_CONFLICTS.md` 重生。

### Changed

- **上游改了英文的已出貨文字跟著改（重譯 82 鍵，另 4 鍵確認原譯仍成立）。** Tripping Zombies: Reborn 的沙盒選項名改成「XX 機率」的寫法，說明都補上新的預設值；Barricades Hurt Zombies 的結構與載具傷害改成固定數值（預設 5，不再是百分比），傷害模式的說明逐一解釋各模式；Hardship: Inertia 的選項說明照上游縮短；Senators Martial Arts 的拳術連段改成「刺拳 - 後手直拳 - 左手過頂拳」這類逐拳寫法；Willowbrook Bastion! 的巔峰加成從 5% 改成 10%，招架改成「預留 (尚未實作)」；Knox Inventory 的開關物品欄按鍵說明拿掉已搬到新說明的括號。
  > 技術要點：As1 衍生層的繁中改 `sources/ch`，簡中有變的登記 `cn_overrides.json`（新增 34、更新 5，附 `as1_value`）；`own_translations` 19 鍵經 `apply_translations` 更新 `en` 錨點與譯文；Willowbrook 的簡中照作者 `Translate/CN` 最新版。

### Removed

- **上游已刪除的 6 個鍵不再出貨**：Willowbrook Bastion! 的閃避、耐力兩項舊巔峰說明與兩個舊加成標籤（4 鍵），Viewpoint - Interface 的兩個家具快捷鍵名稱（2 鍵）。
  > 技術要點：核實 `sources/en` 全庫、tracker state 與現行 Workshop 內容的 Lua 都沒有引用才刪，連同 `ch_review_state`。Willowbrook 的 `IGUI_WB_Peak_Desc_` 是以 `WB_RHT.PEAK_LADDER` 的 key 動態組鍵，現行清單已沒有 Dodge、Endur。

其餘追蹤單無需另外變更翻譯：Hug the Plushie（#1057）新增的是沒有顯示名稱的物品區塊；Project Zomboid Optimiser（#1056）新增的 240 筆，是同一組 12 個鍵分放在四個資料夾。

## [42.21.0-1.60.1] - 2026-10-24

### Added

- **22 個 MOD 更新後新增的文字補上繁簡中文（1,247 鍵）。** 數量較多的是 Smart Animal Waste 的新版介面（616 鍵）、Injectors 改版後的 22 支彩色注射器與沙盒選項（192 鍵）、Willowbrook Bastion!（95 鍵）、Locksmith（82 鍵）、Modern Firearms System 社群修正版（57 鍵）、Project A-Life（48 鍵）、Jeeve's Claims（37 鍵）與 Ammo Converter（30 鍵）。
  > 技術要點：追蹤器 2026-10-24 #1025–#1046「可能過時」。own 目錄的 Smart Animal Waste 與 Willowbrook（簡中照作者 `Translate/CN` 逐字照抄）寫進 own 目錄 CN 與 `sources/ch`；其餘 536 鍵走 `apply_wf_result`／`apply_translations` 進 `own_translations.json`。6 路翻譯、6 路對抗複核，採納 103 條修正，例如注射器顏色改成「注射器 (黑色, 青色)」的物品名格式、輪詢與衰減設定照 Lua 實際用法譯成「間隔」、hutch 照原版譯「畜欄」、配方點名的原版 4x Scope 照 LangFor42 寫「瞄準鏡 (4 倍)」。Ammo Converter 新配方的 Carton 沿用該 MOD 其他 80 多條配方的「(整箱)」，未採納改成「(整件)」的建議。
- **口徑或寫法不同的同名鍵，改成依啟用的 MOD 顯示各自的名稱（新增 19 個鍵）。** 包括 Escape from Kentucky 與 MFS 社群修正版的 9mm／9x39mm 彈鼓、彈匣、配方與 5 個生成機率選項，以及 Ammo Converter 各子模組的 .22／5.45 配方；例如生成機率選項在 Escape from Kentucky 顯示「[9mm]」、在 MFS 社群修正版顯示「[9x39mm]」。遊戲認不出啟用的 MOD 時，照舊顯示中性譯名。
  > 技術要點：這次上游更新新出現的 19 個衝突鍵補 `owner_variants.json` 條目（kind conflict，38 組），依 2026-10-23 使用者裁定「衝突鍵都為每個 owner 提供各自的譯文」。使用者 2026-10-24 授權雙模型審核：GPT-6 Astra（max）與 Claude 兩輪都同意同一份文字。同一輪核准兩組改寫原版文字的條件譯文：MFS 社群修正版的 `Base.9mmClip`（9x19mm 17發彈匣），以及 Moodle Effects Explained DTEM／EM 版的 `Moodles_Windchill_desc_lvl1`（檢查版本改成 42.20.1）。

### Changed

- **「MOD 文字衝突」提醒與清單改放在畫面右側，不再擋住剛進遊戲的角色。** 1.60.0 的提醒一進遊戲就跳在畫面正中間，會遮住角色周圍；現在改到右側、狀態圖示的左邊。在主選單打開清單時照舊置中。
  > 技術要點：使用者 2026-10-24 回報。`CatModLangConflicts.lua` 新增 `origin()`：遊戲中放玩家畫面右側、moodle 欄左邊（`UIManager.java:417`，寬度讀 `UIManager.getMoodleUI`）、垂直置中，垂直置中沿用原版 `ISModalRichText:update`。四個角落已有速度控制與家族 Toast、小地圖、側邊欄、多人聊天框；右側中段也是原版管理員訊息的位置（`ISAdminMessage.lua:147`）。E2E `conflict-notice-sp` 加位置檢查。
- **提醒最後多一段黃色的說明，寫出之後去哪裡再看清單。** 到「選項」的「模組」頁，在「繁體簡體模組翻譯」底下按「查看 MOD 文字衝突」；同一個地方也能關掉自動提醒。
  > 技術要點：`pack_ui.json` 的 `IGUI_CatModLang_NoticeHint` 只留「新舊版本只留一個」那句，路徑另成一段 `IGUI_CatModLang_NoticeReopen`（介面文字 25 鍵）；四個名稱都用遊戲實際的翻譯鍵帶入：`UI_mainscreen_option`、`UI_mainscreen_mods`（選項頁的分頁名，`MainOptions.lua:2798`）、`UI_CatModLang_Options`、`UI_CatModLang_OpenList`。這段用原版暫停選單 MOD 清單標示提醒的黃色 `<RGB:1,1,0>`（`ISPauseModListUI.lua:24`），使用者 2026-10-24 要求醒目。
- **看過的衝突清單改成記住最近 20 組。** 在 MOD 組合不同的伺服器與單機之間切換時，看過的組合不會再跳提醒；只有出現沒看過的衝突組合才會跳。
  > 技術要點：使用者 2026-10-24 裁定，取代 2026-10-23「和上次看過的不同才跳」。`Zomboid/Lua/CatModLangFor42_conflicts_seen.txt` 改為一行一組、最新在前（`CatModLang.seenAfter`），1.60.0 寫的單行檔照樣讀得懂。
- **彈藥轉換器（AmmoConverter）新增的子模組，彈藥轉換配方也依啟用的 MOD 顯示對應的中文。**
  > 技術要點：追蹤器 2026-10-24 #1049。新增的 ExtendedVanillaWeapons、VFExpansion2、VFExpansion3 子模組英文與既有組相同，Gunrunners 子模組改用 7.62x39mm 的英文：16 筆 owner 衝突裁決重新背書（.30-30／.30-06、7.62x51／.308 等口徑仍互斥，9 鍵維持不出貨，`unshipped_keys.json` 的 `owner_signature` 同步），簽名以 1,764 筆既有裁決自檢全符；15 個配方與 `ContextMenu_Inject`（Injectors 已不在 owner 名單）的條件譯文照新分組重排，譯文沿用。MFS 社群修正版把 `Base.9mmClip` 改名為 9x19mm 17-Round Magazine：這組屬於改寫原版文字，經雙模型審核核准後出貨（見上方 Added）。`OWNER_CONFLICTS.md` 重生。
- **上游改了英文的已出貨文字跟著改（重譯 164 鍵，另 30 鍵確認原譯仍成立）。** 例如 Smart Animal Waste 的距離與時間句型；Tactical Bags 的 6 個腰帶口袋改叫「戰術腰帶口袋 [N]」，和新的「戰術腰帶」分開；Locksmith 的提示改成「掛鎖」；Willowbrook 的預設值與彩蛋武器說明。
  > 技術要點：As1 衍生層的繁中改 `sources/ch`，簡中有變的登記 `cn_overrides.json`（附 `as1_value`）；Smart Animal Waste 的 Livestock Zone 改用原版名稱「畜牧區」，取代舊譯「動物區域」，`mod_names_zh.json` 的簡介同步。
- **Ammo Loot Drop 有 13 段說明是照舊版英文翻的，改照現行英文重譯。** 掉落率說明的數字與顏色段落、彈種清單漏掉的槍名都補齊；.30-06 彈匣與 .45-70 的寫法也和同 MOD 其他選項統一（春田、軍用彈）。Guns of Marz 的 AR-15 簡中物品名從「自动步枪」改成「民用步枪」，和英文 Civilian Rifle 與彈種清單一致。
  > 技術要點：As1 的譯文停在舊版英文、追蹤器又只回報英文有變的鍵，所以逐鍵對照該 MOD 現行出貨的 281 鍵找出；13 鍵與 `MarzGuns.AR15` 的簡中登記 `cn_overrides.json`。
- **Modern Firearms System 社群修正版的瞄準鏡配方改用原版物品名「瞄準鏡 (4 倍)」**，和這次新增的 Trijicon ACOG/RMR 配方一致。
- **同一個鍵被不同 MOD 指向不同東西的 24 個鍵重新裁決。** `Base.762Clip` 改成「AK系列7.62x39mm彈匣」，對 Totally's Cops and Robbers 的民用 AK 也成立；MFS 社群修正版與 Escape from Kentucky 口徑不同的 5 個生成機率選項，中性譯名拿掉口徑括號；Striker 12／Armsel Protecta 與 9mm／9x39mm 彈鼓等 4 個鍵沒有對兩邊都成立的譯名，改為不出貨。遊戲認得出啟用的 MOD 時，這些鍵照條件譯文顯示各自的名稱。
  > 技術要點：`owner_conflict_decisions.json` 新增 24 筆（translate 20、unship 4），`unshipped_keys.json` 新增 4 筆，簽名以 1,780 筆既有裁決自檢全符；`OWNER_CONFLICTS.md` 重生。

### Removed

- **上游已刪除的 309 個鍵不再出貨**：Smart Animal Waste 舊版介面 284 鍵、Injectors 舊藥劑名稱 23 鍵、Willowbrook 已移除的沙盒選項 2 鍵。
  > 技術要點：核實 `sources/en` 全庫、tracker state 與現行 Workshop 內容的 Lua／script 都沒有引用才刪，連同 `ch_review_state`。As1 衍生層的上游刪除鍵依 split 不變式保留。

## [42.21.0-1.60.0] - 2026-10-24

### Added

- **同一個翻譯鍵被不同 MOD 拿來指不同東西時，改成依你啟用的 MOD 顯示各自的譯文（2,038 個鍵、298 個 MOD）。** 例如 `Base.762Box`：Rain's Firearms 的是 7.62x51 彈藥盒，VFE、Totally's 等槍械包的是 7.62x39mm；以前只能出一個籠統譯名或乾脆不翻，現在遊戲載入時會看你啟用了哪些 MOD，套用對應的繁簡中文。同時啟用好幾個時，以模組順序最後載入的為準，和英文顯示一致。
  > 技術要點：新人工真相 `sources/owner_variants.json`（衝突鍵 2,038 鍵、4,286 組，每組 owner 各自的 CH／CN）。本包 shared Lua 注入器在載入期寫入 `Translator.BY_NAME`，物品名另 `setDisplayName`、配方名 `overrideTranslationName`、特質與職業說明以 `setDescription` 刷新；JSON 照舊出中性譯名或不出貨，作為認不出 owner 時的退路。JSON-only 邊界依 2026-10-23 使用者裁定修訂，只允許本包兩支 Lua。36 批翻譯、36 批對抗複核，複核修正 192 組（例：GaelGunStore 舊版物品名照 B42 實際載入的 script DisplayName 重譯、Coach Gun 是「馬車霰彈槍」、同 MOD 的雙聯彈匣與 Moodles 狀態名統一）。新 gate：prep 簽名與分組檢查（過時時輸出新分組與新簽名）、build 逐值 token／標記／簡體字與檔名白名單、verify [18] 資料檔與 [19] 本包 Lua、lint 掃各組繁中。特質／職業名稱（8 鍵）與 `Fluid_Name_`、`EC_Energy_` 在遊戲載入時就固定，執行期改不了，照舊只靠 JSON 裁決。
- **MOD 改寫了原版文字時，啟用該 MOD 才換成對應的中文（632 個鍵、69 個 MOD），套不套用由模組順序決定。** 例如槍械包把原版子彈改成「Box of .308 Rounds」，現在會顯示「盒裝.308子彈」；Moodle 說明類 MOD 加上的數值與效果、特質說明 MOD 列出的配方清單也有中文了。沒有啟用那個 MOD 的玩家看到的原版文字完全不變，句子裡沒改的部分照本體完全翻譯的譯法。建議的順序改為本體完全翻譯倒數第二、本包最後；不想讓 MOD 改寫原版文字，就把本體完全翻譯排到最後，這些地方會維持本體完全翻譯的譯法。
  > 技術要點：`owner_variants.json` 的 `kind: vanilla` 1,347 組由 GPT-6 Astra（max）與 Claude 逐組三輪討論審核（使用者 2026-10-23 授權取代逐案核准）：1,227 組雙方同意同一份最終文字才寫 `approved` 出貨；120 組不核准（只差大小寫、標點等無實質差異、最終文字和本體完全翻譯相同、英文和作者說明表矛盾、上游標錯物品）。基準改照本體完全翻譯（LangFor42），點名的特質名照它的特質畫面，技能標籤對齊技能面板。
  > 技術要點（順序）：使用者 2026-10-24 裁定改由載入順序決定，取代「注入器一律蓋過 LangFor42」。資料檔每列最前面加類型欄（`v` 本體鍵、`c` 衝突鍵），build 與 verify [18] 一起改；注入器在 `getActivatedMods()` 看到本體翻譯包 `CatLangFor42` 排在本包之後，就整批跳過 `v` 列，開機行多印 `vanilla=on|off`。E2E `owner-variants-sp` 加 `--base before|after` 兩種輪次，真實資料 CH 實機 PASS：排在後面時 632 個本體鍵全部跳過、其中 628 個確認保留 LangFor42 的值；排在前面時套用 40 個。
- **新增「MOD 文字衝突」提醒與清單。** 啟用的 MOD 之間有同一個翻譯鍵、英文卻不同時，進遊戲會跳一次提醒，列出互相覆蓋的 MOD；同一份清單看過就不再跳。附加包與補丁、MOD 改寫原版文字只列在清單、不跳提醒。本體完全翻譯排在本包之後時，清單的「MOD 改寫原版文字」分組會說明那些 MOD 版譯文目前沒有套用，以及怎麼調整。在模組選項可以隨時打開清單，也能關掉自動提醒；支援鍵盤（Esc、Enter、方向鍵）與手把。
  > 技術要點：client Lua 讀 `media/CatModLang/conflicts.tsv`（K 列來自 prep `--owner-report` 生成的 `sources/owner_conflicts.tsv`，V 列為各 MOD 改寫本體鍵數）；介面文字 24 鍵在新人工真相 `sources/pack_ui.json`，順序說明帶入遊戲「模組順序」按鈕的實際名稱；看過的清單記在 `Zomboid/Lua/CatModLangFor42_conflicts_seen.txt`。E2E `owner-variants-sp`、`conflict-notice-sp` CH／CN 實機 PASS，順序說明另以 `--define offshot=1` 截圖確認排版。
- **補齊 14 個 MOD 新增的繁簡中文，共 432 項。** Senator 武術核心（#1020，219 項）：以色列格鬥術、柔術、白眉拳、摔角等新流派的招式、連段、訓練雜誌與沙盒設定。Hot Brass 可見彈殼（#1012，42 項）：9x39mm 等新口徑的彈殼與彈頭，以及各彈種的組裝、拆解配方。動態前哨站（#1017，35 項）：新的屍潮設定頁與各地區標題。真實溫度（#1011，31 項）：冷氣機、分離式冷氣機、晾曬架與皮革乾燥的設定。Better Building Plus（#1021，31 項）：樓層、地下室與佔地範圍編輯。Knox Inventory（#1023，24 項）：發電機面板與家電圖示。兔子品種（#1019，20 項）：捷克、維也納等新品種與兔毛衣物。另有生活品質模組包 17 項（#1010）、Trees Have Loot 5 項（#1000）、'66 Pontiac 2 項（#1008）、TwisTonFire - WANTED 2 項（#1015）、FTZ 各式推車 2 項（#1022，推車滾動音效）、CleanHotBar 1 項（#1009）、Moodle Effects Explained 1 項（#1016，舊版變體公告）。
  > 技術要點：追蹤器 2026-10-23 開的「可能過時」issue。prep 抽 25 個 MOD 的缺口 429 鍵（370 條相異英文），依 MOD 分 4 路翻譯、4 路跨模型對抗複核（review-lane-codex），複核標出 13 條（Gunworks 配方改用已出貨的子彈名、Knox 家電圖示比對清單補「爐具」、晾曬架說明刪掉原文沒有的生效條件等），`apply_wf_result` 套用 24 欄後落 `own_translations`。FTZ 是 own 目錄，新鍵落 `sources/mods/3815775971/CN/UI.json`＋`sources/ch`。Moodle Effects Explained 的舊版變體公告 DTEM 與 Expanded Moodles 英文只差變體名稱：JSON 出中性值「這個變體」，條件譯文各自寫出名稱，裁決登記 `owner_conflict_decisions`。Knox Inventory 新增的 33 個測試台鍵依 2026-10-22 裁定登記 `untranslatable_keys.json`（#996）。新鍵皆以有效 CN 值登記 `ch_review_state`。

### Changed

- **修正既有譯文 153 項（繁中 142、簡中 24）。** 台灣譯名：Lamborghini 改「藍寶堅尼」（51 項）、Ford Escort 不再用大陸車名「福睿斯」（29 項）、「國際象棋」改「西洋棋」（7 項）；EHR 的陸用語改台灣說法（獻血→捐血、藥物相互作用→藥物交互作用、非甾體→非類固醇、干預→介入、心臟驟停→心跳停止、攝氏度→攝氏）。錯譯：Coach Gun 是「馬車霰彈槍」不是教練、Sacrificial Spear 是「獻祭長矛」、Colt Python 是「蟒蛇」而 Anaconda 是「水蟒」、Brita 的 Swedish AK5-C 是「瑞典AK5C」、Destroyable World Fences 是另一個 MOD 不是「模式」、黑膠唱片機要「連接」揚聲器；混入簡體或 OpenCC 誤轉的「跑尸」「程式碼」；同 MOD 用字統一（修理套件、踩踏力度、鑰匙胚、雙聯彈匣、揹帶，Knox Chronicles 守衛統一叫「華倫·派克」）。簡中：AK-74 被寫成 AK-47、柯爾特王牌不是左輪、EPR 的技能名照官方「电工」。
  > 技術要點：翻譯條件譯文時譯者與複核者回報的出貨層問題，逐鍵核實 EN、owner 與本體鍵後才改：繁中改 `sources/ch`／own 層，簡中偏離 As1 一律登記 `cn_overrides`（帶 `as1_value`），新有效 CN 值登記 `ch_review_state`，受影響裁決的 ch／cn 錨點同步更新並重生 `OWNER_CONFLICTS.md`。已裁決不出貨或本體同名的鍵不動。
- **Named skill VHS tapes 的錄影帶技能標籤改成技能面板上的名稱（繁中 30 項、簡中 42 項）。** 繁中「焊接、農耕、砌築、陷阱、打製石器」改為「金工、耕作、石工、誘捕、石器」；簡中另把「搜寻、裁缝」改為「搜索、缝纫」。同系列的原版錄影帶標籤也是同一套名稱。
- **MOD 文字裡點名原版特質或職業時，改用本體完全翻譯的名稱（繁中 539 項）。** MOD 的沙盒選項、說明、特質雜誌、基因與配方原本寫「勇敢」「老菸槍」「老兵」「優雅」「恢復快」「氣喘」，和特質、職業畫面上的「無所畏懼」「嗜菸如命」「退伍軍人」「身輕如燕」「快速恢復」「容易氣喘」對不上，現在一致了。Evolving Traits World、Zero to Chad、Hepha、IBR 基因、特質雜誌這類特質系統 MOD 的選項名稱與說明一併統一。MOD 自己的玩家特質英文和原版相同時也一樣（例如 Brawler 一律叫「鬥士」）。指技能（金工）、NPC 職務（廚師、農夫）、物品名、一般形容詞，或英文不同、只是中文剛好同字的 MOD 自訂特質時不改。順帶修正 Evolving Traits World 勇氣系統把「麻木不仁」寫成「勇敢」的錯譯。
  > 技術要點：使用者 2026-10-24 裁定特質名照家族本體翻譯包 LangFor42（以前照遊戲官方繁中，#409）。lint `opencc_fixes.json`「本體特質名」規則反過來抓官方名與舊 OpenCC 殘留寫法（84 條，replacement 為 LangFor42 名）；「金工」「廚師」「鐵匠」與 LangFor42 的技能、職業同名，只在後接特質·特性與特質雜誌語境抓；官方名是某個 LangFor42 名的頭或尾時加前後排除。候選分批找：規則命中 429、規則以外的官方名 52、英文點名但中文用其他譯法 119（去重 589）；再補英文大小寫相符的特質名 579、中文殘留官方名 89、英文舊名與連寫（Asthmatic、Obese、FastHealer）105。共 1,362 鍵由 GPT-6 Astra（max）逐處判斷；Claude 用程式逐筆檢查改動只動到名稱、標記與標點不變，非單純替換的逐句看過，並對特質系統 MOD 做同 MOD 一致性掃描，另改 22 鍵。改 539 鍵，其餘保留；規則命中而保留的 48 鍵登記帶 ch_value 錨點的 lint 豁免，掛在舊規則上的 51 筆豁免移除。GPT 判保留的 `UI_trait_HUD_Brawler`（英文就是 Brawler）改「鬥士」；GPT 判改的 Cats Mod 貓咪特質 Hunter 維持「獵手」（寵物特質不在特質畫面）。簡中官方名與 LangFor42 只差 2 個，語料沒有出現。
- **修正技能書內容與任務名稱（繁中 142 項、簡中 113 項）。** True Reading 的 Aiming 五卷與 Blacksmith 第 5 卷，中文原本不是照英文翻的：很多頁講的是別頁或別的主題，數字與例子也另外寫過，現在照英文重譯 89 頁。其他技能書另有 17 頁加了英文沒有的內容或寫錯（例如「量兩次，鋸一次」寫成「量三遍」、短吻鱷寫成鱷龜、省下 20 塊錢寫成 200 塊、獵物踢起泥土的方向寫反），一併重譯；Reloading 一頁把套筒「拉不順」寫成「拉不動」，只改這句。MetalWelding 第 3 卷的工廠名「福斯通用廠」改回「大眾通用廠」。The Mission 任務名：Rope Runner 不是「跳繩跑者」、Logging Detail 不是「年輪花紋」、Field Dressing 不是「荒野著裝」，The First Night 改「第一夜」、County Stride 改「闊步全縣」，攜帶床單繩的任務說明補回「床單繩」。繁中另把當公尺用的「米」改「公尺」、「只殭屍」改「隻殭屍」（The Mission、EPR、Sixth Sense、Wandering Zombies、矛與陷阱課程等 22 項），冶金名詞改用台灣譯名（麻田散鐵、肥粒鐵），Butchering 第 5 卷的「流水線」改「生產線」。
  > 技術要點：使用者核准修正特質名掃描順帶發現的錯譯。查 Aiming 時發現整個系列都對不上，改用 judge（TypeSafe）把 True Reading 全部 1,800 頁的英文與 As1 簡中逐頁比對（約 0.06 美元），標出 Aiming 66 頁、Blacksmith 第 5 卷 14 頁與另外 8 頁；判忠實但信心低於 0.8 的 36 頁交強模型複判，再找到 9 頁；高信心頁隨機抽 30 頁，1 頁偏離。英文沒改過，所以 tracker 不會開 issue。代理逐頁重判並照英文直譯 CH 與 CN（重譯 106 頁，Aiming 第 2 卷第 5 頁維持），GPT-6 Astra（max）分 5 組跨模型審查，採用 27 項修正（人稱、致死語意、術語統一、noble 金屬的電化學意義）。CN 偏離 As1 一律登記 `cn_overrides`（帶 `as1_value` 與判定理由），142 個鍵的有效 CN 值登記 `ch_review_state`；新譯文的 lint 命中改字 6 處、裁決保留 12 處，失效的 4 筆舊例外移除。APO 的「技工類型」查證後不改：本體 Mechanics 技能的中文就是「技工」。
- **和原版特質同名的 11 個 MOD 特質改名（繁中 25 項、簡中 22 項）。** 特質名改照本體完全翻譯後，這些 MOD 特質和原版特質撞名，特質清單會出現兩個一樣的名字。現在改成 Calloused「心腸冷硬」、SWFlimsy「體格單薄」、glassbody「易碎體質」、Frail「身體孱弱」、woodcutter「樵夫」、Lumberjack「伐木專家」、owlperson「貓頭鷹」、SQnightowl「晝伏夜出」、SWParamedic「救護員」、bloodshy「怕見血」、softstomach「腸胃嬌弱」，NumbTrait 與 SurvivorQuirks 沙盒選項裡的特質名一併改。
  > 技術要點：使用者 2026-10-24 核准。簡中有同樣撞名的一併改（Frail、bloodshy 的簡中沒有撞名，維持 As1），偏離 As1 登記 `cn_overrides`；改名後再掃一次沒有新撞名（「樵夫」與同 MOD 的職業同名、「救護員」與 3 個 MOD 的 Paramedic 職業同名，不在同一份清單）。
- **MOD 文字裡點名原版物品時，改用本體完全翻譯的物品名（繁中 4,118 項）。** 配方、說明、沙盒選項、任務獎勵、建造選單與 MOD 物品名原本照遊戲官方繁中寫「床單繩」「引擎蓋」「斗篷」「起司」「鏟子」「抑鬱藥」「托盤」，和物品欄的「逃脫繩」「引擎罩」「雨衣」「乳酪」「鐵鍬」「抗憂鬱藥」「棧板」對不上，現在一致了。Bundle Up 的成捆與箱裝物品、各車輛 MOD 的引擎罩與車門車窗、AuthenticZ 的同款衣物、MoreBuild 蓋的原版家具、ExtractionMode 的任務獎勵與交易清單都包含在內。介面用詞（選單、計時器、檔案、作為功能的日誌）、泛指的鞋子靴子襪子褲子、槍械零件（彈匣、機匣）、顏色與專有名詞不改，材質不明的 MOD 靴款與腰帶也不加「皮」。順帶修正（繁中 17 項、簡中 11 項）：KI5 車輛的 Door Armor 譯成「車窗裝甲」，改為「車前門裝甲」「車後門裝甲」「車門裝甲」；Brita 的供彈類型 Belt 是「彈鏈」不是腰帶；Crystal 啤酒拼成 Crysta（這三項簡中也改）；急救書把 180 磅寫成「一百八十斤」；長刀課程把 large knives 也寫成「大砍刀」；小馬玩偶的角色名統一為「櫻桃咬咬」「電線交錯」。
  > 技術要點：使用者 2026-10-24 裁定物品名照 LangFor42；簡中照 As1 與官方簡中，不在範圍。候選分三輪：中文含官方名、英文含該物品英文名（字界比對）的 3,755 個值，先排除 LangFor42 只在官方名外加限定詞的換名；英文整值或清單逐行等於原版物品英文名、中文卻是第三種寫法的 802 個值；補查腳本 DisplayName 英文後再找到的 554 個值（第一輪的英文對照漏了只寫在腳本裡的物品名）。GPT-6 Astra（max）分 35 批逐處判斷；Claude 用程式逐筆檢查標記、行數、`%` 與全形標點不變，再複查會加上材質或款式的換名：撤回 11 筆材質不明的 MOD 靴款「皮靴」與 3 筆會丟掉「西裝」的西裝褲，瞄準鏡與鋸短霰彈槍補回 LangFor42 名稱括號裡的倍率與「鋸短」，移除官方名以英文開頭時留下的空格。MOD 寫 Axe、Hand Axe 時照實際物品：ExtractionMode 的 `Quests.lua`、`Barters.lua` 指的是 B41 起就有的 `Base.HandAxe`、`Base.Axe`（「單手斧」「消防斧」），不套 B42 新增同名物品的「(老式)」。另外補了比對不到的寫法：英文詞序不同的 Scrap Electronics 15 項「電子零件→電子廢料」；官方名帶「空」字（空托盤、空鋁罐）、MOD 只寫「托盤」「鋁罐」時，英文是 pallet 的 15 項改「棧板」（tray 的蘑菇托盤等不改）、Tin Can 的 8 項改「錫罐」（Aluminum Can 不改）；英文寫 Engine Door、bonnet 或鏡像缺英文、但都指車輛引擎蓋的 21 項改「引擎罩」（True Reading 機械書把 engine cover 直譯的「引擎蓋」不是引擎罩，不改）。共保留 1,047 個值。lint `opencc_fixes.json` 新增「本體物品名」18 條（只收官方名夠獨特、判定時沒有任何保留例的換名，例如床單繩、乙型阻斷劑、十字鎬；含口徑的盒裝子彈名不收，MOD 自己的英文寫 .308 時那就是正確譯名）；盒裝菜單登記 lint 豁免，2 筆舊豁免重新錨定。改過的鍵以有效 CN 值登記 `ch_review_state`；6 個多 owner 衝突裁決的 ch 錨點更新，並重生 `OWNER_CONFLICTS.md`。
- **原版物品、車輛、製作站的 17 個名稱改由本體完全翻譯負責。** 原版的 5 種熱飲杯與陶碗水果沙拉、彩繪廂型車、營火、火坑、鐵砧、蒸餾器、陶藝工作臺、寬型藥品櫃等，原版翻譯檔沒有中文，由本體完全翻譯補上；本包以前也出貨了 MOD 版的寫法，本包排在後面時，沒裝那些 MOD 的玩家看到的原版名稱也會被改掉（例如彩繪廂型車變成「騎士·杜拉萬」）。現在本包不再出貨這些名稱。裝了 Long Term Preservation Extended、PZK VLC、Nick's Moveable Workstations、Pickup ATM & FirePlace & Well 的玩家，這些名稱改顯示本體完全翻譯的譯法（例如熱飲杯顯示「飲料」）。
  > 技術要點：使用者 2026-10-24 裁定，登記 `unshipped_keys.json` 第三類（原版名稱鍵歸本體翻譯包；定義從原版選項鍵放寬到原版程式、腳本、圖塊會查的名稱）；陶藝工作臺的 owner 衝突裁決改為 unship（`owner_signature` 雙向背書），條件譯文條目一併移除。收尾閘門 ⑦ 新增 [4]：成品與本機 LangFor42 出貨鍵的交集都要登記，原版不會顯示的 9 鍵（7 個 B42 不讀的 `Recipe_*`、PZK VLC 自己的主選單新聞、MOD 新增的「鑰匙」物品分類）登記在新人工真相 `sources/langfor42_shared_keys.json`；回歸測試 `test_langfor42_shared.py` 加進 CI。
- **Bunnies 兔子 MOD 的毛色「Orange」不再顯示成「橘貓」。** 這個翻譯鍵 KittyMod 與 Cats Mod 的貓咪品種也在用。現在依你啟用的 MOD 顯示：Bunnies 與 KittyMod 的 Orange 是「橘色」，Cats Mod 的 Orange cat 照樣是「橘貓」。
  > 技術要點：追蹤器 2026-10-23 發現 Bunnies（3809817126）也定義 `IG_UI|IGUI_Breed_orange`（#1024）。裁決的中性譯名改「橘色」（同 As1 對 KittyMod 同英文 `IGUI_Breed_orangemanx` 的譯法），簡中偏離 As1 登記 `cn_overrides`；條件譯文重分組成 KittyMod＋Bunnies「橘色」、Cats Mod「橘貓」。同批 Moodle Effects Explained（3747745835）拿掉 DTEM／EM 變體的 `42.20` 夾、改讀 `42.15`（#1016）：66 個條件譯文鍵的英文只差單一 `%` 寫法，照原譯文與核准重新簽名；Windchill lvl1 這兩個變體的檢查版本範圍變成 42.20.1，拆出的新組待雙模型重審、暫不出貨。重分組後 7 筆 lint 豁免的組序跟著改。
- **跟上 5 個 MOD 改過的英文（152 項）。** 動態前哨站把每個沙盒選項開頭的地名移到新的地區標題，選項名稱全部改寫（92 項）；Senator 武術核心的連段名稱改成出招順序，另有 Leaping knee 與反引號鍵（46 項）；Better Building Plus 9 項；真實溫度的發電機統計納入冷氣機（3 項）；更好的手電筒可以掛在一般背包上，不再只限登山包（2 項）。
  > 技術要點：own 層 151 鍵依新英文更新並同步英文錨點；真實溫度 3 鍵屬 As1 衍生層，繁中改 `sources/ch`、簡中偏離登記 `cn_overrides`（英文從 `(%)` 改成 `(percent)` 的那鍵寫「百分比」，不寫 `%%`）。Better Building Plus 另 2 鍵英文只改措辭，譯文維持。KI5 車輛 9 個 MOD 新收進自己 JSON 的配方英文（182 鍵）157 鍵與 damnlib 同英文、23 鍵是 VW Type 1（即金龜車），現行譯文都不改；82 Jeep J10、79 Camaro 上游刪除的 `HEADER_*` 殘鍵屬 As1 衍生層，照不變式保留；Guns of Marz、Hug the Plushie 只改腳本，沒有文字變更。
- **補譯時順帶修正既有譯文 23 項（繁中 23、簡中 11）。** 動態前哨站的設定頁標題改照 MOD 中文名「動態前哨站」（上游已從 Claimable Outposts 改名 Dynamic Outposts）；.38 Special 口徑名照本體完全翻譯的寫法統一為「.38 Special」（Hot Brass 的組裝、拆解與彈頭，以及穿甲彈、曳光彈配方，共 8 項）；Hot Brass 的 Persistent Casings 是「彈殼留存」不是「耐用彈殼」，10x25mm Auto 的簡中不再把 Auto 譯成「自动」，.38 彈殼名去掉多餘空格；SWMG 的 5.56x45mm 高壓彈口徑誤寫成 5.45x39mm；動態前哨站的同步訊息改用中文省略號「…」；真實溫度簡中說明把「窗户」寫成「床」；標點改半形（真實溫度除錯訊息 4 項、Hot Brass 強盜彈殼 2 項）。
  > 技術要點：4 路譯者與複核回報的「範圍外」逐項核實 owner、英文與層別後才改：As1 衍生層繁中改 `sources/ch`、簡中偏離登記 `cn_overrides`（帶 `as1_value`），own 層走 `apply_translations`。未採納 2 項：Bunnies 的 Czech Albino 已有裁決（中性「白化」）與條件譯文（Bunnies 組「捷克白化」）；生活品質模組包的說明比舊英文短，是因為生效的 `42.20` 夾英文本來就沒有警告句。

### Removed

- **真實溫度移除上游已刪掉的「對流過渡強度」沙盒選項（2 項）。**
  > 技術要點：own 層。全庫英文鏡像與追蹤狀態都已沒有 owner 定義，steamcmd 重抓的現行 Workshop 內容（Lua、沙盒設定、翻譯檔）零引用（tracker.md 第 5 條第 8 步）。

## [42.21.0-1.59.0] - 2026-10-22

### Added

- **新收錄 Custom Guns Camos 自訂槍械迷彩（#980 翻譯申請，54 項）。** 噴漆槍、塗裝選單（基本色、數位迷彩、虎斑迷彩、碎片迷彩、迷彩、特殊六類與各款圖案名稱）、補充油漆，以及各類圖案開關的沙盒設定。
  > 技術要點：使用者 2026-10-22 核准 own lane；作者只附 EN／ES，CH／CN 皆對照 EN 人工直寫，落 `sources/mods/3797940348/`（`origin: own`）與 `sources/ch`。加進名冊、watchlist（gen-watchlist）與 tracker 基準（backfill-en 首建），`mod_names_zh` 補「自訂槍械迷彩」；Lua 全部經 `getText` 讀 JSON，零 vanilla 碰撞、與 As1 鍵集無交集。
- **汐汐的靜謐小屋改為整包翻譯（#986，37 項）。** 原本只翻地圖選單的標題與說明，現在加上汐汐的背包、腰包、鑰匙圈、緊急救援套件、能量藥劑，以及冰箱、床、槍架、酒桶貨架等家具名稱與說明。
  > 技術要點：使用者 2026-10-22 核准擴大收錄；作者自附簡中，比照 Willowbrook 標 `cn_source: upstream`：CN 逐字照抄上游 `Translate/CN`（上游把 `Xixi_Wine_Barrel` 的鍵名多打一個空格，照作者用詞補「酒桶」），CH 以作者簡中為主、EN 為輔人工直寫。
- **補齊 14 個 MOD 新增的繁簡中文，共 228 項。** Knox Inventory（#996，66 項）：汽車儀表板上的面板字樣（暖氣、溫度、車燈、車窗、卡帶、搜台、調頻等，FM 與 KM/H 依作者設計保留英文）、各旋鈕與按鈕的提示、新聞頁示範面板，以及多人遊戲「分享我的音樂」「聽見他人的音樂」設定。Project A-Life - Jeem 擴充（#991，56 項）：0.7.5 版的發版檢查步驟（衣物保護居民、借背包給跟隨者、守衛留在崗哨等）、外出居民與基地建立失敗的提示，以及「居民在家放鬆」沙盒設定。另有 Surplus & Thrift：1993 衣櫥 38 項（#994，褲管塞進靴子的變體與動作）、軍用雨披：重製版 17 項（#983，各地點與款式的生成倍率）、Project Zomboid Optimiser 14 項（#990，尋路與區塊載入的 Java 進階選項）、True Sewers 下水道 13 項（#992，爬進管道、敲牆、挖掘、聆聽）、FTZ 各式推車 8 項（#995，簡易推車與手推車搬運家具）、TwisTonFire - 快速自動標記 6 項（#984，多人自動分享標記）、AHS 4 項（#985，CU 治療模式）、更好的手電筒 2 項（#982）、AWS 2 項（#987），TwisTonFire - WANTED、槍匠：1993 軍火庫各 1 項（#989、#993）。
  > 技術要點：ch／cn 逐鍵對照 EN 直寫；FTZ 各式推車落 own 目錄 `sources/mods/3815775971/CN`＋`sources/ch`，其餘 220 鍵落 `own_translations.json`；新鍵皆以有效 CN 值登記 `ch_review_state`。4 路翻譯、4 路對抗複核提出 45 條：本批譯文採納 20 條，例如 A-Life 的潛行專長統一為介面上的「潛行殺手」、測試布置給的是「民用防彈背心」與「黃豆罐頭」、引用的護甲選項寫完整標題「[專家] NPC護甲與衣物防護 (所有命中)」，True Sewers 的「太窄了: 得用爬的」是在管道裡想站起來時的台詞，Knox 儀表板模組說明的 lamps 是「指示燈」不是警示燈；範圍外 11 條採納 10 條（列入下方修正既有譯文）；不採納 15 條（句尾補空格不符本包慣例；Xixi 槍架照作者簡中不保留上游英文的開頭空格；「用戶端」見下方）。軍用雨披的「20 percent」寫成「百分之 20」（英文沒有 `%`，寫 `20%%` 會讓佔位符不對稱）。lint 棘輪抓出 2 處「搜索」改「搜尋」。16 個 wid 以 steamcmd 重抓，15,751 筆文本 record 的值 hash 與 tracker state 全數相符。

### Changed

- **依上游英文改值重譯 9 項。** Project A-Life - Jeem 擴充 7 項（#991，拿掉 A-Life 1.4／1.3.15 的版本限定字樣；殭屍咬傷設定改為說明咬傷對 NPC 的影響、每隻殭屍的咬人間隔與同時咬人上限）、Knox Inventory 1 項（#996，儀表板模組說明補上開關、卡帶與暖氣）、Plysken Irrigation Pipes 1 項（#988，要先製作的改為黏土灌溉管道）。
  > 技術要點：皆屬 own 層，連 `en` 錨點更新並登記 `ch_review_state`。
- **修正 12 處既有譯文。** 軍用雨披的 6 件「披肩斗篷」英文和其他同款一樣是 Military Poncho，改回「軍用斗篷 (顏色)」；Project A-Life - Jeem 擴充 4 項（服裝倉庫有 3 處寫成「衣物倉庫」，和實際選項名「服裝」對不上；測試布置的「一罐豆子」改為本體物品名「黃豆罐頭」）；更好的手電筒 2 項（壞掉的手電筒說明多了英文沒有的「燈泡損壞、修復前」，EGENEREX 被寫成「能科電池」）。
  > 技術要點：軍用雨披與 A-Life 擴充屬 own 層改 `own_translations.json`；更好的手電筒屬 As1 衍生層，只改繁中 `sources/ch`。複核另建議把更好的手電筒心跳設定的「用戶端」改「客戶端」，該鍵已有「技術語境用戶端是台灣慣用詞」的 lint 豁免，維持原譯。

### Removed

- **移除 155 項上游已刪除的原創翻譯。** Knox Inventory（#996）84 項：舊版儀表板的狀態字樣（車門、引擎、暖氣、車燈、後車廂等）、物品資訊的 Contents 列，以及已刪除的測試台項目；Project A-Life - Jeem 擴充（#991）71 項：「被搜刮過的世界」功能的選單與提示、從建築建立基地、外觀衣物，以及已移除的沙盒選項（冷靜下來、擁擠上限、目標區域、咬傷感染機率與屍變時間等）。
  > 技術要點：`sources/en` 全庫與 tracker state 已無 owner，現行 Workshop 內容的 Lua／script 也查無引用（含 `IGUI_Knox_Dash_`、`IGUI_Knox_Stat_` 動態組鍵與 `sandbox-options.txt`）；`ch_review_state` 同步移除，失效的 lint 豁免 1 筆一併刪除。
- **Knox Inventory 的測試台清單不再提供中文（195 項，另有本次新增的 111 項不翻）。** 測試台是作者自己驗證功能用的清單，讀這些字串的程式沒有隨 Workshop 版發布，玩家在遊戲裡看不到。
  > 技術要點：使用者 2026-10-22 裁定；`IGUI_KnoxTB_*` 共 306 鍵登記 `untranslatable_keys.json`（理由：`KnoxTestBench.lua` 不在 Workshop 內容，`KnoxScreen.lua` 註解 the bench is left out of the Workshop build），已出貨的 195 鍵自 `own_translations.json` 與 `ch_review_state` 移除。

其餘追蹤單無需另外變更翻譯：靴子擴充 11（#981）只改了 script 的 DisplayName，執行期由同 MOD 的 `ItemName.json`（Western Boots）勝出，且這兩個物品代號是本體鍵、本包不出貨；軍用雨披（#983）刪掉的 62 筆在 B42 不讀的 `_EN.txt`；Project Zomboid Optimiser（#990）新增的 244 筆裡，同一組 24 個鍵分放在三個檔，另一半在 B42 不讀的根層 `media/`。

## [42.21.0-1.58.0] - 2026-10-21

### Added

- **補齊 22 個 MOD 新增的繁簡中文，共 674 項。** Live to Fight Another Day 留得青山在（#976，168 項）：3.0 版的「第二章: 外面的世界」，包括世界中的各種場景（路障、檢查哨、撤離點、燃燒的房屋、萬人塚等）、遠處傳來的聲響、紙條、商人與前哨站，以及測試版「封鎖區士兵」職業的設定。互動小遊戲（#966，133 項）：Balatroid 撲克牌遊戲的盲注、底注、小丑牌、優惠券、消耗牌等介面。Moodle Effects Explained（#970，85 項）：裝了 DTEM 或 Expanded Moodles 時附加的數值說明，以及 DTEM 自訂狀態（過敏、嗜血、咖啡因、用藥過量等）。P4 My So-Called Toy（#962，81 項）：「四季物語」20 色彩色筆（用日本傳統色名）、新一卷的扭蛋與扭蛋機、地圖的傳統符號。倖存者簡報（#974，29 項）：安布雷拉外觀與筆記功能。另有 Rain's Axes & Blades 25 項（#971，武裝劍、戰斧、巨斧、晨星錘與鍛造配方）、ApocalipseBR Regioes 21 項（#964）、Airdrop 20 項（#967）、that DAMN Library 19 項（#957，白色標誌牌）、槍匠：1993 軍火庫 17 項（#975，射擊模式與保險）、KR FriOS Redux 16 項（#960，噴漆顏色）、Maskarad's Summer Car 14 項（#972，ECU 診斷）、Better Vanilla Firearms 12 項（#965）、Tripping Zombies: Reborn 10 項（#969）、Dynamic Outposts 6 項（#973）、簡潔介面 4 項（#958），The Mission 與 Trample Steam 各 3 項，車輛維修大修、簡潔快捷欄與 Hardship：肉搏各 2 項，敲碎大石與 Knox Inventory 各 1 項。
  > 技術要點：ch／cn 逐鍵對照 EN 直寫。簡潔介面與 Hardship：肉搏落 own 目錄（`sources/mods/<wid>/CN`＋`sources/ch`），其餘 668 鍵落 `own_translations.json`；新鍵皆以有效 CN 值登記 `ch_review_state`。7 路翻譯、7 路對抗複核共提出 52 條，本批譯文採納 22 條，例如 Live to Fight 前哨站 empty 是物資清空、flare 照本體譯「訊號彈」，扭蛋機台不是扭蛋，Balatroid 的 Current 盲注狀態譯「目前」。不採納 3 條：Gunsmith 的 JSP、Magnum 沿用同 MOD 既有的「被甲軟尖彈」「馬格南」；ApocalipseBR 的 `roll < 50` 寫成「小於」不是標記問題。主代理裁定 Moodle Effects Explained 的 `1/30 per game min` 是「每遊戲分鐘 1/30 機率」，不是每 30 分鐘一次。lint 棘輪抓出同 MOD 的特質名用了簡中官方譯名換字形（精神抖擻、昏昏欲睡、輾轉難眠、食慾旺盛），改為本體繁中「有活力」「貪睡」「失眠」「食量大」，「食量較小」也改為本體的「食量小」；「安全局」登記 lint 豁免（不是「全局」）。23 個 wid 以 steamcmd 重抓，18,071 筆文本 record 的值 hash 與 tracker state 全數相符。

### Changed

- **依上游英文改值重譯 19 項。** Live to Fight Another Day 3 項（#976，首次救援在各遊戲模式的機率、每次救援降低的機率範例）、ApocalipseBR Regioes 4 項（#964，除錯日誌的記錄內容、舊版全域 PvP 強制已被各區域的 forcedPvP 屬性取代）、倖存者簡報 3 項（#974，外觀增為 17 種等）、Hardship：肉搏 3 項（#977，格擋鈍器與斧頭也可能骨裂、刀刃不會；衝撞要按住一下才算）、互動小遊戲 2 項（#966，休閒撞球規則改為打進自己的球才能繼續擊球）、Airdrop 2 項（#967，指令需要多人模式管理員或單人偵錯模式、已註冊物品含模組物品）、Tripping Zombies 2 項（#969，布娃娃效果涵蓋絆倒、跌下樓梯與被擊倒）。
  > 技術要點：ApocalipseBR 的除錯日誌 2 項與 Airdrop 指令 1 項屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點）；Hardship：肉搏 3 項改 own 目錄；其餘屬 own 層，連 `en` 錨點更新；皆登記 `ch_review_state`。互動小遊戲的 `BalLevel` 只把 Lv. 改成 lvl.，譯文維持「Lv.%1」、只更新錨點。
- **重新裁決 4 個多 MOD 共用鍵（#979 等），另有 2 個改為不提供中文（見 Removed）。** Dynamic Outposts 加入強盜襲擊，攻擊圖示選項說明改為兩方都成立的「前哨站遭受屍潮與強盜攻擊時的狀態圖示」（#979）；Knox Inventory 1.0 BETA 的「周圍」欄說明多了 OldPoint 俯視鏡頭，採共通說明加一句具名的 BETA 專屬說明（#978）；Rain's Axes & Blades 的「Assemble Wakizashi (A)」與 Nihonto 同鍵，維持「組裝脅差」（#971）；`Base.357Clip` 三方都是 .357 手槍彈匣，由「DE手槍彈匣」改為「.357手槍彈匣」（#965）。
  > 技術要點：`owner_conflict_decisions.json` 更新 2 筆（`attackMoodles_tooltip` signature、`Base.357Clip` 出貨錨點）、新增 4 筆，寫入前以 1,767 筆既有裁決自檢全符；`OWNER_CONFLICTS.md` 重生，已裁決 1,773→1,777、尚未裁決 276→272。
- **修正 35 處既有譯文。** P4 My So-Called Toy 的 6 台扭蛋機原本和扭蛋同名，物品名與家具標題共 12 項改為「扭蛋機 (…)」；Airdrop 6 項沙盒說明譯自舊版英文（物資等級已不控制殭屍、箭頭可指向精確位置），依現行英文重譯；ApocalipseBR 地圖選點的 3 個座標顯示把 `%s` 寫成 `%d`，遊戲裡會顯示成字面的「%d」；Better Vanilla Firearms 改名後的 4 把槍與彈匣（L-F 手槍、MSR788 狩獵步槍與其 .30-30 彈匣、SN5906 手槍彈匣）；車輛維修大修的「引擎重构中」等 3 項改為「翻修」；Moodle Effects Explained 2 項選項說明（Moodles in Lua 是 MOD 名、字型大小只影響狀態圖示提示）；互動小遊戲 5 項全形標點、缺空格與「首領 盲注」多餘空格。
  > 技術要點：As1 衍生層改 `sources/ch`＋`cn_overrides`（新增 30、更新 1；1 項只改繁中），own 層改 `own_translations.json`；皆登記 `ch_review_state`。本節加上前兩節，`cn_overrides` 共新增 34 筆。

### Removed

- **移除 6 項上游已刪除的原創翻譯。** Knox Inventory 1.0 BETA（#978）刪掉的 5 個介面字串（完成、格、全部、太重、穿戴時重量），以及 Better Vanilla Firearms（#965）拿掉的 M16A2 突擊卡賓槍。
  > 技術要點：`sources/en` 全庫與 tracker state 已無 owner，現行 Workshop 內容的 Lua／script 也查無引用（含 `IGUI_Knox_` 動態組鍵的 Freshness 與設定滑桿名稱）；`ch_review_state` 同步移除。
- **Better Vanilla Firearms 與 VFE、Marz Vanilla Guns 共用的 2 個物品代號改為不提供中文。** `Base.CampCarbine` 在 VFE 是 .45 口徑的 MC-45 卡賓槍、在 Better Vanilla Firearms 是 9mm 的 LN-9 Trapper 卡賓槍；`Base.JS5_Clip` 分別是 KH-5 與 JS5 兩把不同衝鋒槍的彈匣。翻譯表沒辦法依你裝了哪個 MOD 切換，這兩項改為顯示各 MOD 自己的名稱（Better Vanilla Firearms 自帶簡中）。
  > 技術要點：登記 owner 衝突 `action: unship`，`unshipped_keys.json` 帶 `as1_value`＋`owner_signature`，比照 `Base.Glock23` 前例（型號與口徑都不同、上位詞在同 MOD 內分不出來）。

其餘追蹤單無需另外變更翻譯：Moodle Effects Explained（#970）修改的 456 筆都是覆蓋本體 Moodle 的鍵（「×」改「*」與相容行的用字），本包依政策不出貨；that DAMN Library（#957）移除的 85 款 Chevrolet Step-Van 字串、Better Vanilla Firearms 移除的開盒配方屬 As1 衍生層，依 split 不變式保留；Dynamic Outposts 修改的另一筆在 B42 不讀的 `UI_EN.txt`。

## [42.21.0-1.57.0] - 2026-10-20

### Added

- **補齊 11 個 MOD 新增的繁簡中文，共 2,147 項。** Stay With Me - Companion NPC（#949，1,433 項）：男女同伴走進各類建築與本體城鎮時的台詞、開車時（屍臭、引擎、天氣、酒後、無聊、健康）與步行時的事件台詞、裝水與梳洗等工作回報、閒聊／開玩笑／稱讚／調情／安慰的回應、收到古龍水／香水／美髮用品／首飾的反應，以及鍛鍊與六級訓練稱號、設定「家」的範圍、淋浴與梳洗、躺床、撬門、送禮等介面和 11 個沙盒設定（負重加成、每日友誼與戀愛上限、送禮與心情效果倍率、開始戀愛的條件等）。Knox Inventory（#953，367 項）：新的健康分頁（3D 身體、各部位傷勢與處置路徑、拖曳醫療用品處置）、汽車儀表板與車用收音機、房間名稱、模組開關、存檔保護提示與測試台說明。Roaming Survivors（#948，204 項）：倖存者 NPC 的警告、閒聊、討物資與對峙台詞，以及 11 個沙盒設定。Reactive Sound Events（#942，58 項）：聲響指示器、事件顏色、地圖上的收音機情報標記，以及優先城鎮與道路、允許俄亥俄河對岸事件兩個沙盒設定。MFS 社群修正版（#947，39 項）：反器材步槍的裝飾件彈匣、檢視武器的視角操作與新的「MFS 6 - 出廠配件與殭屍掉落」沙盒頁。另有 HDs Food Recipes 18 項（#943，肉丸義大利麵、炒馬鈴薯絲與食物保鮮設定）、colinel's Division Gadgets 14 項（#951，火砲、焚化、狙擊三種砲塔與研究配方、拆陶瓷板配方）、Hardship: Inertia 6 項（#952，後退時絆倒的設定）、Equipment UI 4 項（#944）、Survival HUD 3 項（#941），以及 Guns of Marz 1 項（#945，Glock-17 彈匣改了鍵名，沿用舊譯）。
  > 技術要點：ch／cn 逐鍵對照 EN 直寫；Hardship: Inertia 落 own 目錄 `sources/mods/3816083168/CN`＋`sources/ch`，其餘落 `own_translations.json`；新鍵皆以有效 CN 值登記 `ch_review_state`。10 路翻譯、8 路對抗複核（Knox 三組由同一位審查者跨組核對用詞）提出 46 條修正全數採納，例如 Knox 健康分頁的狀態改用本體健康面板譯名（髒繃帶、夾板、縫合）、Pour 是倒掉而非轉移液體、Roaming Survivors 的 the dead 指行屍、MFS 沙盒說明的 hers is used 是改由 Riko 的子模組處理掉落。主代理另改 2 處：瞄準反應「Normal」提示的開頭與共用選項同譯「一般／普通」；Thoridal 彈匣譯「索利達爾」，與共用的槍名一致。lint 棘輪抓出 8 處，改掉「通過」「污」與 4 處「對話框」，餐廳的「菜單」與儀表「指針」登記豁免。15 個 wid 以 steamcmd 重抓，21,466 筆文本 record 的值 hash 與 tracker state 全數相符。

### Changed

- **依上游英文改值重譯 13 項。** Reactive Sound Events 5 項（#942，Knox Relay 的廣播頻率由 99.8 改為 112.4，反應範圍說明補上「須介於最小與最大聲音範圍之間」）、Stay With Me 4 項（#949，擊殺數改為標題、視窗分頁「搜刮」「選單」、選單順序說明補上「取消勾選即可隱藏」）、Better Vehicle Dynamics 2 項（#946，Java 元件改為手動安裝的說明）、MFS 社群修正版 1 項（#947，標準哈里斯兩腳架 (摺疊)），以及 Knox Inventory 快捷欄模組說明 1 項（#953，見下一條）。
  > 技術要點：Reactive Sound Events 屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（新增 5，帶 `as1_value` 錨點）；其餘屬 own 層，連 `en` 錨點更新；皆登記 `ch_review_state`。Guns of 93（#939）的 `Base.HK94BarrelShroud` 只把「/w」改成「w/」，譯文不變、只更新錨點。
- **重新裁決 5 個多 MOD 共用鍵（#955 等）。** `Base.M21` 多了 Totally's NATO Firearms Pack（M21 Sniper Weapon System），三方都是 M21 狙擊步槍，維持「M21狙擊步槍」；MFS 社群修正版把 Solis'dar 改拼成 Thoridal，兩個英文名都是原版 MFS 中文名「索利达尔」的拼法（兩個 MOD 自帶的繁中都寫「索利達爾」），槍名與生成機率設定維持「索利達爾」；標準哈里斯兩腳架維持現值；Knox Inventory 的新子模組 KnoxInventoryBeta 把快捷欄模組說明寫得較短，改譯成兩版共通的「包含你雙手的快捷欄位列. 使用 Clean UI 等其他快捷欄模組時, 請關閉此項.」。
  > 技術要點：`owner_conflict_decisions.json` 更新 1 筆 signature、新增 4 筆（皆 `action: translate`），寫入前以 1,763 筆既有裁決自檢全符；`OWNER_CONFLICTS.md` 重生，尚未裁決的衝突 279→275。
- **修正 4 處既有譯文。** Roaming Survivors 兩則屍群情報把「the dead」誤譯成「死人」，改為「行屍」；Reactive Sound Events 一句廣播把「奔馳在路上」誤轉成「賓士在路上」；Uzi 裝飾件彈鼓的繁中誤寫成「彈匣」。
  > 技術要點：前兩項是 own 層（`own_translations.json`），後兩項只改 `sources/ch`，簡中原本就正確。

### Removed

- **移除 9 項上游已刪除的原創翻譯。** Stay With Me（#949）改版前的開車屍臭台詞 9 句：上游把屍臭事件拆成依附近屍體數（4／8／16 具）的三組新台詞，新台詞已補上。
  > 技術要點：`sources/en` 全庫與 tracker state 已無 owner；`BridgeDrive.lua` 只觸發 `EvCarSmell4／8／16`，舊池 `EvCarSmell_<Close|Near|Far>_N` 已無人讀取；`ch_review_state` 同步移除。

其餘追蹤單無需另外變更翻譯：Hug the Plushie!（#950）新增的 9 筆是擁抱用的 script 物品區塊，沒有顯示文字；Reactive Sound Events 另有 5 鍵只把 `%` 改成 `%%`，已出貨譯文本來就寫 `%%`；Survival HUD（#941）刪除的 `UI_optionscreen_ShowHandSlots`、MFS 社群修正版刪除的 `Base.索利达尔`、Guns of Marz 改名前的彈匣鍵都屬 As1 衍生層，依 split 不變式保留。Dildo GTA Weapon（#954）Workshop 頁面已無法存取，依政策保留翻譯並繼續監看。

## [42.21.0-1.56.0] - 2026-10-20

### Added

- **新收錄 Hardship: Brawling、Hardship: Inertia 與 FTZ Carts & Trolleys（#936–#938 翻譯申請）：共 198 項繁簡中文。** Hardship: Brawling（#937）101 項：徒手技能、「好勇鬥狠」特質與拳擊手職業、拳擊與裸拳纏手帶及製作配方、擊昏訊息、模組選項裡的格擋／用槍格擋／奔跑衝撞按鍵，以及格擋、前踢、奔跑衝撞、踹門、持槍砸擊、刀殺速度與玩家互毆等沙盒設定。Hardship: Inertia（#938）67 項：右鍵選單的「姿勢」（趴下、四肢著地、仰躺、起身、靠牆坐下）、模組選項的姿勢按鍵、安裝 Casualties Undead 時無法採取某姿勢的原因，以及移動慣性、地面姿勢、跌倒驚慌、手動上膛與換彈匣、攀爬高圍欄、殭屍拉扯等沙盒設定。FTZ Carts & Trolleys（#936）30 項：購物車、平板推車、洗衣推車、園藝推車、清潔推車、手推車與獨輪車，以及各推車容量與生成設定。
  > 技術要點：使用者 2026-10-20 核准 own lane，三個 MOD 作者都沒附中文，CH／CN 皆對照 EN 人工直寫，落 `sources/mods/<wid>/`（`origin: own`）與 `sources/ch`；加進名冊、watchlist 與 tracker 基準（`backfill-en` 首建），`mod_names_zh` 補中文名。Hardship: Brawling 上游 102 鍵中的 `UI_trait_BarFighter` 是本體鍵（作者把本體特質 Brawler 改名 Bruiser），依收錄鐵律不收，中文仍顯示本體的「打手」（簡中「斗士」）；MOD 自己的新特質 Brawler 因此譯「好勇鬥狠」，避免兩個特質在中文同名。其餘零 vanilla 碰撞、與 As1 鍵集無交集。3 路對抗複核提出 21 條修正全數採納（部分改用較短的措辭），例如奔跑衝撞說明改成「提高撞倒對方、降低自己絆倒的機率」、推踢在任一腿部或腳部受傷時就不能用、Wound Expansion 指的是神經損傷的失手掉落、Inertia 的地面速度／耐力／潛行設定只套用於趴下、四肢著地與仰躺，工地的袋裝混凝土改用本體譯名；lint 棘輪抓出 4 處「點擊／查看」，改為「按滑鼠左鍵／看看」。

## [42.21.0-1.55.1] - 2026-10-20

### Fixed

- **Rain's Firearms & Gun Parts 的 7.62x51 子彈、盒裝、箱裝不再顯示成 7.62x39mm（玩家回報）。** 這三種彈藥的物品代號也被 VFE、Totally's 系列等槍械 MOD 拿來當 7.62x39mm 彈藥，翻譯表沒辦法依你裝了哪個 MOD 切換，所以改為不提供中文：各 MOD 顯示自己的英文名稱，Rain's 的會顯示 7.62x51 Round、Box of 7.62x51 Rounds、Carton of 7.62x51 Rounds。
  > 技術要點：回報在本體翻譯包 MinidoracatLangFor42 #5。`ItemName|Base.762Bullets`／`Base.762Box`／`Base.762Carton` 登記 owner 衝突 `action: unship`，`unshipped_keys.json` 帶 `as1_value`＋`owner_signature`；比照 2026-08-29 #303 AmmoConverter 前例（口徑是承重資訊），上位口徑「7.62mm」也不採用，因為 Rain's 另有 `Base.762x39*`（7.62x39）。6 個在架 owner 以 steamcmd 下載查證，Translate 只有 EN 與 RU／HU／PL／ES／IT，沒有 CH／CN；3611718925/VFE Workshop API 查無（result 9）。`OWNER_CONFLICTS.md` 重生：不出貨 323→326、尚未裁決 278→275。

## [42.21.0-1.55.0] - 2026-10-19

### Added

- **新收錄 Dog Tired Armory（#935 翻譯申請）：245 項繁簡中文。** 沿牆組裝的軍械庫構件：木製、金屬、鐵管、軍用、收藏級五種等級的槍架（3／4 槍位與轉角 5 槍位，含左端、中段、右端、獨立版本）、長槍掛板、近戰武器掛板、手槍牆、彈藥櫃、收納櫃、轉角收納櫃，以及彈藥、步槍彈匣、手槍彈匣、手槍展示與復裝櫃檯，還有各櫃子上下層的分頁標題。
  > 技術要點：使用者 2026-10-19 核准 own lane，作者只附英文，CH／CN 皆對照 EN 人工直寫，落 `sources/mods/3816701056/`（`origin: own`）與 `sources/ch`；建造選單名（`IGUI_DTA_*`）與可搬運物品名（`DTArmory.Mov_DTA_*`）共用 129 條相異英文。加進名冊、watchlist 與 tracker 基準（`backfill-en` 首建），`mod_names_zh` 補中文名「Dog Tired 軍械庫」；零 vanilla 碰撞、與 As1 鍵集無交集。1 路對抗複核無修正。
- **補齊 15 個 MOD 新增的繁簡中文，共 231 項。** Backcountry ATV（#927，本田 CRF450／NXR Bros、哈雷-戴維森 Road King 與警用 Electra Glide 機車、山葉 Raptor、鈴木 Quadzilla 500 與重型多用途全地形車，各車生成率、城鎮停車場生成、原款全地形車顏色與翻正車輛，91 項）、Water Pipes（#922，可連結閥門的土壤濕度感測器：感測器視窗、上下限與訊號狀態、連結被拒原因、電池續航與連結範圍設定，48 項）、Area Tasks（#926，「移動物品」子選單的來源與目的地、把屍體拖進容器／車輛／垃圾桶、批次放誘餌與檢查陷阱，以及各種失敗訊息，44 項）、AHS - Advanced Health System（#916，心血管疾病、膝部退化性關節炎、營養性貧血與重度營養不良的名稱、提示與自述，12 項）、GridInventory（#924，從一堆物品裡挑數量的視窗與依角色特質散放的選項，9 項）、IDBFS（#920，6 本配方書的說明與「閱讀某書即可學會此製程」，7 項）、SnackTime 89（#914，改名的班布拉可可餅乾，4 項）、Arcadia RV Interiors（#923，房車電力製作分類與引擎／電池損壞影響引擎充電的設定，3 項），以及 Guns of 93、NeatUI Equipment、Survivor Briefing、Mod Manager Extension、Viewpoint - Interface、They Knew Continued 各 2 項、Locksmith 1 項。
  > 技術要點：全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫，新鍵皆以有效 CN 值登記 `ch_review_state`。3 路翻譯、3 路對抗複核提出 8 條修正，採納 3 條（Water Pipes 整棟接水管說明改為「無法接通的用水裝置所耗的鐵管會退還」；Area Tasks 的取出失敗訊息只在從容器或車輛取物時出現，「撿起」改「取出」；Mod Manager Extension 說明裡的面板列名改用已出貨的「更新說明」），不採納 5 條：rain collector 維持家族本體翻譯包 `Fluid_Container_Collector` 的「雨水收集器」（審查建議的「集雨器」不是本體譯名，3 條）；They Knew Continued 的 Tier 維持「一階／三階」，與本包已出貨的 Authentic Z 背包名「(一階)／(二階)／(三階)」一致（2 條）。22 個 wid 以 steamcmd 重抓，12,984 筆文本 record 的值 hash 與 tracker state 全數相符。

### Changed

- **依上游英文改值重譯 42 項。** Water Pipes 16 項（#922，改用本體物品名：水桶改容器、金屬管改鐵管、修理工具組改管鉗與大力膠帶、碎布改碎布條，四種水管的建造說明照新英文完整重寫並補上鐵管與陶管段的用料，閥門改為徒手轉動）、Area Tasks 9 項（#926，「移動地面物品」改名「移動物品」後的負重上限設定與失敗訊息、目的地距離設定補上容器／車輛來源）、Arcadia RV Interiors 7 項（#923，舊版紅色 10A 保險絲、允許房車內部直接使用電網供電、岸電改為整輛房車共用的固定參考速率，離開房車按鈕）、SalvageWorks 3 項（#921，削製編織針、剝取電線、回收產量倍率只套用於金屬與木材）、Survivor Briefing 2 項（#929，說明改為指向「預覽外觀」按鈕）、Guns of 93 2 項（#912，Mini-30 彈匣補上 7.62x39，9mm 消音器說明補上「武器配件. 無需工具.」），以及 GridInventory（#924，散放模式說明新增依角色特質一段）、Locksmith（#928，撬棍耐力消耗改為 0.05）、Junkyard Sentinel（#931，砲塔強度各級的步槍命中次數）各 1 項。
  > 技術要點：As1 衍生層 18 鍵改 `sources/ch`＋`cn_overrides`（新增 15、更新 2，帶 `as1_value` 錨點；Water Pipes 的 `WaterPipes_ForgeMetalPipe` 簡中與 As1 相同、不需 override），順手修掉 As1 舊簡中的「书香」與多餘引號；own 層 28 鍵連 `en` 錨點更新，其中 Water Pipes 4 鍵原譯已寫鐵管、只更新錨點；皆登記 `ch_review_state`。
- **重新背書 1 個多 MOD 共用鍵的裁決，譯名不變（#934）。** Guns of 93 新增的製作分類 `IGUI_CraftingCategories_Ammunition` 與 Hot Brass Ammo Crafting、Escape from Kentucky、MFS 社群修正版、Snake's ModPack 共用，五方都指彈藥製作分類，維持「彈藥」。
  > 技術要點：`owner_conflict_decisions.json` 更新 signature 並補記 reason，寫入前以 1,760 筆既有裁決自檢全符；`OWNER_CONFLICTS.md` 重生。

### Removed

- **移除 13 項上游已刪除的原創翻譯。** Arcadia RV Interiors（#923）不再能製作的房車保險絲配方 2 項與已退役的「舊版房車保險絲戰利品」沙盒設定 7 項；SnackTime 89（#914）改名前的 Bamboula 餅乾 4 項（新名 Bamboola 已補上）。
  > 技術要點：`sources/en` 全庫與 tracker state 已無 owner；Arcadia 的 `RVLootLegacyFuse` 雖仍留在 Lua 戰利品表（`retired=true`，保留存檔遮罩位置），但 `sandbox-options.txt` 已無此選項，Lua 也只對仍存在的設定組 `Sandbox_RVInterior_*` 鍵；`ch_review_state` 同步移除。

其餘追蹤單無需另外變更翻譯：They Knew Continued（#933）的 25 個沙盒標題只把 `%` 改成 `%%`，已出貨譯文本來就寫 `%%`；ERS - Energy Routing System（#915）與 ERS - Network Extend Pack（#917）新增的 New Worlds 版子模組英文與原版逐筆相同；The ARK Female Character Patch（#919）只是多了 42.20／42.21 版本夾、內容與 42.18 相同；Repair Floor Cracks（#918）只刪了 B42 不讀的 `ContextMenu_EN.txt`；Totally's NATO Firearms Pack（#913）新增的 `Base.M21` 沒有顯示名稱文字。

## [42.21.0-1.54.0] - 2026-10-19

### Added

- **同步如一漢化組 v3.11.0：新增 61 個 MOD 的繁簡中文，共 4,981 項。** As1 這版新收的 MOD 有簡中、本包補上對應繁中，例如 Mod Manager Extension（主選單模組管理器的資料夾、收藏集、排序與設定搜尋，492 項）、HydeCo. Orchard!（果樹、漿果、顏料與採液栓，387 項）、Too Many Emotes（動作輪盤與數百種動作名稱，359 項）、Surplus & Thrift: The 1993 Wardrobe（1993 年代服裝，252 項）、Useful Pallets（182 項）、Immersive Snow（積雪、胎痕與車窗結霜，181 項）、Yaki's Hair Salon（髮型與鬍型，178 項）、Keep Them Out（門閂、插銷與尖刺加固的新防禦系統，161 項）、Safehouse & Faction Control（158 項）、Pickup ATM & FirePlace & Well（152 項）、They Knew Continued（150 項）、Gunsmith（147 項），以及 HydeCo 的河狸、青蛙、知更鳥、松鼠系列、Knox Wildlife、Bunnies 等。另有 ClothesBox Redux、Evolving Traits World 等既有 MOD 補上 As1 新收的 204 項。
  > 技術要點：As1 v3.11.0 新增 16,227 個 (檔,鍵)、無變更與移除（`added − removed = Δas1_filekeys`＝169,443−153,216 對帳相符）。其中 11,041 鍵本包原本以 `own_translations` 自譯：依 As1 同鍵優先，繁中沿用原譯落 `sources/ch`、刪除 own 條目，簡中改用 As1；其餘 5,185 鍵繁中由 10 路翻譯、10 路對抗複核逐鍵對照上游英文直寫（複核修正採納 177 條、不採納 15 條：本體譯名「引擎零件」不加「備用」、本包慣用「吋」不改「英吋」、Rick Roll 梗保留「不會放棄你」），全數登記 `ch_review_state`。名冊依 As1 網站「正常」補登 86 個 MOD（`as1-list`，網站共 1,924 項），以 steamcmd 補抓 EN 後 split 歸屬覆蓋率 95.6%、owner 目錄 1,117→1,200；286 條既有 owner edge 因上游刪鍵消失，以 `--allow-low-evidence` 明示接受。
- **補齊 As1 v3.11.0 新收 MOD 其餘未翻的繁簡中文：50 個 MOD 共 17,260 項。** 上次同步時補登進名冊的 86 個 MOD，As1 沒翻到的文字這次全數補齊：Project A-Life - Jeem Extension（基地、居民、排班、任務、交易、對話與測試工具，3,719 項）、Lost Province（愛德華王子島的廣播與電視台詞、礦物、蘑菇、海產與料理配方，1,765 項）、Definitive Descriptions（職業、狀態圖示、技能與特質的詳細說明，1,564 項）、Gunsmith: The 1993 Arsenal（槍械、零件、彈藥與彈藥複裝，1,394 項）、Better Building Plus（建築型錄、屋頂與自動施工，990 項）、HydeCo. Knox Underground!（地下採礦、炸藥、真菌殭屍與氧氣，942 項）、Junkyard Sentinel（砲塔與感應網路，883 項）、HydeCo. Job Fair!（約 290 個職業與 28 個特質，676 項）、Distiller's Table（釀酒、蒸餾與酒窖，628 項）、Senators Martial Arts Core（587 項）、Brita's Weapon Pack B42 Unofficial Port（575 項）、Knox Inventory（542 項），以及 Sewers Under Every Town、Dynamic Outposts、A Whole Lot of Keyrings、Zombie Dismemberment、Beyond The Infection、El Hombre Paja、Live to Fight Another Day 等。
  > 技術要點：prep 列出 15,490 條相異英文、17,260 鍵，全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫，新鍵皆以有效 CN 值登記 `ch_review_state`；重跑 prep 後這 86 個 wid 的缺口為 0。分 30 組翻譯（7 個大型 MOD 先建共用術語表再分段平行翻譯）、30 路對抗複核提出 338 條修正，採納 337 條；不採納 1 條：Probertite 維持「板硼鈣石」，複核建議的「基性硼鈉石」無法證實。同一英文在不同 MOD 指不同東西的 8 鍵以鍵層級另譯（Knox Inventory 的 Back＝背部掛載欄位、Left＝剩餘量；A-Life 的 Resting＝休息中；Junkyard Sentinel 編輯器的 Fit＝縮放至視窗大小；Sewers 地圖的 Level %1＝第 %1 層；Gunsmith 的 Barrel／Hammer＝槍管／擊錘；Knox 測試台的 Prepare＝準備）。lint 棘輪抓出 60 鍵，改用本體繁中特質名（飆仔、勇敢、耳聾、近視等）、祕→秘、污→汙，測試結果的「通過」改「合格」。Distiller's Table 有 2 條英文其實是土耳其文、寫成 `%%15`，中文語序寫 `15%%`；`apply_wf_result` 的 `%[1-9]` 檢查會把 `%%15` 算成 `%1`，這 2 鍵改以 `apply_translations.py` 鍵層級落地。
- **補齊 8 個 MOD 新增的繁簡中文，共 221 項。** HDs Food Recipes（#904，無花果、芝麻、橡實凍、南瓜、羅勒青醬、狗狗熱狗、提拉米蘇、辣味鮪魚飯等新料理與食材，以及它們的製作、風乾、壓榨與研磨配方和加料料理選單名，134 項）、Modern Firearms System Community Fix Patch（#907，M249 SAW 與 Mk46 輕機槍、200 發機槍彈箱、M249 的固定式／傘兵型／戰術槍托、兩腳架與槍托管轉接器、Trijicon ACOG 附 RMR 瞄準鏡、零件摺疊與展開動作、製作配方與生成機率設定，40 項）、Knox Buildworks（#906，建造狀態標籤、擦除工具在同格構件間切換的提示、匯入藍圖時缺模組／被停用／需要新版的警告、顯示未學會配方的選項，19 項）、Standardized Vehicle Upgrades 3 Core（#902，圓形與平板長條燈、三款計程車頂燈、11 款驕傲旗計程車廣告與改裝分類，18 項）、GridInventory（#908，組合選單、物品選單附帶 3D 預覽、開發工具的顯示方式選項，6 項）、Icons Inventory（#905，方向鍵循環切換容器，2 項），以及 Guns of 93（#900，HK93 細長護木）、True Music（#901，磁帶損壞時的角色台詞）各 1 項。
  > 技術要點：全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫，新鍵皆以有效 CN 值登記 `ch_review_state`。3 路翻譯、3 路對抗複核提出 5 條修正全數採納（HDs Food Recipes 的生熱狗腸、它的烹煮提示與製作配方，簡中改用本體 `Base.Hotdog_single` 的官方譯名「烤肠」；海苔包辣味鮪魚飯與其配方的簡中，依本體 `Base.Seaweed` 改「海苔」）。SVU3 的 `IGUI_VehiclePartATA2RoofLightbarFlat1`／`Flat2` 依執行期 `IG_UI.json` 的英文翻譯（B42 不讀的 `IG_UI_EN.txt` 寫 Flat Lightbar 1／2，prep 取到的是這個死檔值）；Flat1 是上游把 `…LightbarFlat` 改名、英文仍是 Supernova Edge Lightbar，沿用舊譯「超新星鋒刃長條燈」。9 個 wid 以 steamcmd 重抓，14,917 筆文本 record 的值 hash 與 tracker state 全數相符。

### Changed

- **如一漢化組 v3.11.0 收錄了本包原本自譯的 11,041 項，簡中改用 As1 譯文，繁中不變。** 涵蓋 Snake's ModPack、Project Remnants、Vanilla Foods Expanded、Long Term Preservation Extended、RPG Inventory、This Is Me 等 46 個 MOD。
  > 技術要點：依 As1 同鍵優先，繁中沿用原譯落 `sources/ch`、刪除 `own_translations` 條目，`ch_review_state` 改登記新的有效簡中。下列 4 鍵 As1 新值不成立，以 `cn_overrides`（帶 `as1_value` 錨點）保留原簡中：`ContextMenu_LoadedAmmo`／`LoadedMixed`（Loaded Ammo 與 Load Ammo 共用，As1 的「已装填」只符合一方）、`AmmoMaker.44CasesCan`（As1 照上游英文誤植寫成 .34 口徑）、`Base.Padlock_Cut`（物品被譯成動作）。另有 4 個共用鍵的 As1 簡中對各 MOD 都成立，改用 As1 並更新 `owner_conflict_decisions` 的 cn 錨點。
- **修正如一漢化組 v3.11.0 新收簡中的 118 處錯誤。** 包括佔位寫錯（火藥數量 `%1` 被寫成固定的「1%」4 處）、照舊版英文翻譯而與現行說明不符（Survivor Briefing、Undying Optimizer、Safehouse & Faction Control 的設定說明）、漏譯整句或資訊（HydeCo 動物的預設值與調整方向、They Knew 防護服設定、河狸築巢說明）、誤譯（Knox Wildlife 的熊「不主動攻擊」與原文相反、馬鹿譯成馬、郊狼譯成狼、鴨帆布譯成鴨絨、樓層與地面混淆）、配方名漏譯而與一般配方同名（HydeCo. Orchard! 的油漆與顏料 26 項），以及表情名稱沒翻或半譯。
  > 技術要點：繁中翻譯與複核時逐鍵標出 As1 問題 115 筆，另一路依現行英文判定修 110 筆、維持 5 筆；連同 build placeholder gate 抓到的 8 筆標記不對稱（As1 漏或多 `<br>`／`<LINE>`、`%1` 寫成 `1%`，沿用原自譯簡中）共 118 筆登記 `cn_overrides`（帶 `as1_value` 錨點），皆登記 `ch_review_state`。
- **新收錄 MOD 加入既有共用鍵後，重新背書 71 個多 MOD 共用鍵的裁決，譯名不變。** 主要是 Brita's Weapon Pack B42 Unofficial Port 加入的槍械、彈匣與彈藥鍵，英文與既有 MOD 相同或同指一物；Base.MP9、556Belt、308Belt、Tooltip_Bayonet、ContextMenu_FireMode_Safe 5 鍵仍不出貨；Bandits 的「城鎮生成密度」標題在 Bandits NPC Tweaks 改寫為「[無作用]」，查證 Bandits 自己的 Lua 也已把這個功能註解掉，標題維持原意、由 As1 新收的說明鍵寫明無作用。
  > 技術要點：`owner_conflict_decisions.json` 71 筆更新 signature 並補記 reason（66 translate、5 unship，`unshipped_keys.json` 的 `owner_signature` 同步）；寫入前以 1,528 筆既有裁決自檢全符；`OWNER_CONFLICTS.md` 重生。新 owner 帶進 139 個尚未裁決的衝突（297→436，report-only），依 2026-09-27 裁定公開列出。ClothesBox Redux 上游 `ItemName.json` 自帶、As1 照抄的 12 個 B41 前綴死鍵登記 `itemname_dead_allowlist.json`（裸鍵已出貨）。
- **裁決 158 個新收 MOD 帶進的多 MOD 共用鍵：維持原譯 83 鍵、改寫 63 鍵、12 鍵改為不出貨。** 其中 135 鍵來自 Brita's Weapon Pack B42 Unofficial Port 與既有槍械 MOD 共用的物品、彈匣與說明。改寫的例子：.22 彈匣不再寫成「柯爾特王牌左輪手槍彈匣」；彈匣名拿掉與 Brita 新版不符的發數；Brita 新版已不再標為停用的舊 GunFighter 物品說明，改為中性的物品描述（近戰武器、槍械參考書、彈藥複裝零件等）；Brita 的 Hot Brass 盒裝彈頭、彈殼與裝藥 18 項首次出貨；Home Inventory、Claimable／Dynamic Outposts 計算單位不同的設定分別寫明；HydeCo 動物的毛色「棕色」不再寫成犬種名；Bandits 的「原始匪徒」選項依其 Lua 實際行為改寫。不出貨的 12 鍵兩方說法互斥（例如 Brita 統合版寫「此功能已停用」、新版寫的是操作說明），各 MOD 改顯示自己的英文。
  > 技術要點：`owner_conflict_decisions.json` 新增 158 筆（keep 83 筆以現值為錨點寫成 translate、translate 63 筆、unship 12 筆），signature 依 census 計算，重跑 prep 後 `_owner_conflicts` 歸零。改寫的 As1 衍生層 43 鍵改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點）；own 層 2 鍵與尚未出貨的 18 鍵落 `own_translations.json`；皆登記 `ch_review_state`。unship 12 筆登記 `unshipped_keys.json`（`as1_value`＝抑制前的有效簡中）。`OWNER_CONFLICTS.md` 重生，尚未裁決的衝突 436→278。`UI_options_claimableoutposts_attackMoodles_tooltip` 改用多數用法「客戶端」，原本為「用戶端」設的 lint 豁免一併移除。
- **支援清單補上 85 個新收 MOD 的中文名稱與簡介。** 例如 Project A-Life - Jeem 擴充、HydeCo. 就業博覽會！、HydeCo. 諾克斯地下世界！、槍匠：1993 軍火庫、蒸餾師工作臺 - 釀酒、動態前哨站、Knox Inventory - 塔科夫風格介面大改等。
  > 技術要點：簡介依各 MOD 現行 Workshop 說明撰寫，寫進 `sources/mod_names_zh.json`（737→822 筆），重跑 manifest 更新 `SUPPORTED_MODS.md`；名稱與遊戲內已出貨譯名一致（河狸、前哨站、陣營、匪徒）。
- **依上游英文改值重譯 7 項。** Guns of 93 4 項（#900，HK91／SR9／SAR-8 與 MP5／HK94 的圓形護木改名為細長護木，柯爾特 D 型框架的標靶握把改名為禮贈型握把）、HDs Food Recipes 2 項（#904，「提神人參茶」改為「人參茶 (耐力)」，物品與液體名同步）、Knox Buildworks 1 項（#906，規劃工具指南的擦除工具說明改為先移除外框標示的構件，同格有多個構件時用旋轉鍵往下切換）。
  > 技術要點：皆屬 own 層，連 `en` 錨點更新並登記 `ch_review_state`。
- **裁決 9 個多 MOD 共用鍵，皆維持原譯。** Standardized Vehicle Upgrades 3 Core 與 Infoteo's Vehicle Armor（#902）共用的 8 個車頂長條燈／旋轉警燈名稱與「改裝件安裝時間」沙盒標題：SVU3 只在 B42 不讀的 `IG_UI_EN.txt`／`Sandbox_EN.txt` 改了英文，遊戲實際載入的 `.json` 與 Infoteo's Vehicle Armor 完全相同，現行譯名對兩者都成立。
  > 技術要點：`owner_conflict_decisions.json` 新增 9 筆 translate，signature 照 census 值計算（census 取到死檔英文，`reason` 記明執行期英文）；寫入前以 1,594 筆既有裁決自檢全符；`OWNER_CONFLICTS.md` 重生，尚未裁決的衝突由 306 降為 297。

### Removed

- **移除 1 項上游已刪除的原創翻譯。** Knox Buildworks 原版擴充的可建造物「堆疊鋼管」（#906），上游定義檔只剩已出貨的「鋼管堆」。
  > 技術要點：`sources/en` 全庫與 tracker state 已無 owner，現行 Workshop 內容的定義檔與 Lua 也不再引用；`ch_review_state` 同步移除。

其餘追蹤單無需另外變更翻譯：Frockin Shirts & Ties!（#903）的 1,096 筆新增與刪除，是作者把 `media/scripts` 改名為 `media/Scripts`，548 筆文本英文逐筆相同，已出貨譯文照常生效。SVU3 刪除的 `Base.ATARoofLightItem` 仍由 tsarslib 以 Roof lights 定義，譯文保留；`IGUI_VehiclePartATA2RoofLightbarFlat` 屬 As1 衍生層，Infoteo's Vehicle Armor 仍在使用，保留。HDs Food Recipes 刪除的 `Fluid_Container_Carton` 是本體鍵，本包本來就不出貨。Guns of 93 的 21 個生成器物品 DisplayName 上游漏了逗號，不列入缺口。

## [42.21.0-1.53.0] - 2026-10-17

### Added

- **補齊 10 個 MOD 新增的繁簡中文，共 510 項。** Arcadia RV Interiors（#893，保險絲、保險絲盒、船用電池、電池艙、岸電樁、岸電電纜與兩本手冊各自的戰利品生成等級，房車電力物品的戰利品總倍率，岸電電纜的「連接電纜」「斷開電纜」按鈕與狀態，電網供電讀數，以及電力尚未載入時的連接提示，126 項）、Willowbrook Bastion!（#886，武器品階、擊殺進階與古刀自癒訊息，刀客、靈動、詭道、君子、先登等新招式與詞條，彩蛋武器掉落機率，四把槍與消音器的槍聲音量和試聽，提示框上色與負重修正的相容模式開關，105 項）、Guns of 93（#883，HK91／HK93／MP5／SR9／SAR-8 的護木、槍托、下機匣、提把、兩腳架與消焰器，湯普森衝鋒槍與它的彈匣、彈鼓、瞄具和零件，帶三爪轉接座的消音器，新彈匣，彈鏈修理與製作配方，2／3／4 發點射模式，102 項）、Project A-Life（#897，錯誤回報視窗，NPC 對話泡泡的大小、精簡顯示與移動時隱藏選項，銀色隔離兵團、黑玻璃分遣隊、鐵果園掠奪者三個後期敵對陣營，特種部隊、大型行軍團體、前哨站協同團體、前哨站獵殺隊、遠距槍擊反應與 NPC 腳步聲音量等沙盒設定，以及新的 NPC 數量預設「戰爭挑戰」，102 項）、GridInventory（#895，自動整理、類別篩選與搜尋列，溢出區與三種溢出行為，浮動背包視窗走遠自動關閉，物品資訊、重量與文字陰影，3D 檢視，裝備欄位選擇，單人忽略負重，50 項）、Yumi's Meat Expansion 2.0（#890，模組動物屠宰經驗倍率，13 項）、RPG Inventory（#896，選擇數量對話框，5 項）、True Music（#884，自動播放與磁帶槽，3 項）、Plysken Irrigation Pipes（#891，把堆肥或肥料一次全部倒入灌溉水，2 項）、Last Cup Coffee（#892，糖漿架與可可糖漿架說明，2 項）。
  > 技術要點：Willowbrook 依 `cn_source: upstream` 照抄作者簡中進 own 目錄，CH 以作者簡中為主寫進 `sources/ch`；其餘 405 項落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫；新鍵皆以有效 CN 值登記 `ch_review_state`。5 路翻譯、5 路對抗複核提出 14 條修正：採納 10 條（A-Life 的 speech box 與既有世界設定「NPC頭上的對話泡泡」是同一個功能，統一稱「對話泡泡」；GridInventory 溢出行為說明的首句語序；Arcadia 戰利品等級名在說明裡加引號）；改用其他寫法 3 條（Guns of 93 湯普森的 `M1928`／`M1` 照英文保留型號，因為 `Guns93GunConfigureSpawns.lua` 生成時會以「廠牌＋物品名＋A1＋Thompson＋彈種」重組名稱，加上槍種會拆開型號；A-Life 的 ownership checks 依 Lua 無法確定指開槍者還是控制權，改用中性的「歸屬判定」）；不採納 1 條（True Music 的 Cassette slot 維持「磁帶槽」，與同 MOD 既有的磁帶物品名一致）。Willowbrook 彩蛋掉落機率標題照作者簡中寫「(百分比)」；作者簡中的「」依 own 層 CN 用字規則（verify [14]）改為“”，共 8 項。16 個 wid 以 steamcmd 重抓，14,195 筆文本 record 的值 hash 與 tracker state 全數相符。

### Changed

- **依上游英文改值重譯 70 項。** Guns of 93 38 項（#883，配件說明補上「無需工具」或「需要螺絲起子安裝」，消音器口徑改寫成 .223 或 .30/7.62mm、.45 消音器補上 .40 S&W，扳機組的點射改為 3 發點射，可伸縮式槍托改成跨槍型共用的 A3 槍托名，自製手槍消音器改名，消音器配方名補上手槍／步槍）、Willowbrook Bastion! 19 項（#886，六把武器說明補上刀客、浴血奮戰、決死、靈動、君子、克己守心等新招式，萬人敵補上周圍敵人越多傷害越高，影襲與斬擊合併為詭道，同心改為下一擊必定暴擊、傷害大幅提高，關閉特效時的說明不再列出被關閉的招式，金箍棒打出豆腐的機率由 20% 降為 1%，「王道」觸發時的頭頂提示改為「給朕跪下!」）、Project A-Life 8 項（#897，遭遇機率預設 40 改 15、新角色迎接團體預設 4 改 8，NPC 對殭屍開槍頻率補上世界未滿 14 天時預設值視為 70，NPC 屍體掉落、裝備磨損、訪客敲門聲、隨機團體最短距離與 NPC 數量預設組的說明改寫）、Immersive Blackouts 2 項（#888，兩個標題改為「停電時間」「停水時間」，與本體同名設定一致）、Arcadia RV Interiors 2 項（#893，連接步驟改為使用「連接電纜」，搬移岸電樁前先斷開電纜）、HydeCo. Unlimited Cars 1 項（#885，鑰匙機率說明完整重寫：鑰匙可能在點火開關、手套箱、附近殭屍、附近容器或地上，燒燬的車輛與拖車不會有鑰匙）。
  > 技術要點：Guns of 93 36 項、A-Life 2 項、Immersive Blackouts 2 項、HydeCo 1 項屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（新增 39 筆、更新 2 筆，帶 `as1_value` 錨點）；Guns of 93 2 項、A-Life 6 項、Arcadia 2 項屬 own 層，連 `en` 錨點更新；Willowbrook 屬 own 目錄，CN 改取作者最新簡中，CH 依作者簡中重寫；皆登記 `ch_review_state`。Willowbrook 另有 8 個減重率設定英文只把 `%` 改寫成 `%%`，譯文原本就是 `%%`，不需變更；作者把簡中「[威凤]」修正為「[威风]」，CN 跟著更新（CH 原本就是「威風」）。
- **裁決 4 個多 MOD 共用鍵，皆維持原譯。** Guns of 93 新增的 MP5SD（script 顯示名 HK MP5SD）與 MP5/10（HK MP5/10）和其他槍械 MOD 的同鍵是同一把槍，「黑克勒-科赫MP5SD衝鋒槍」「黑克勒-科赫MP5/10衝鋒槍」對所有 MOD 都成立（#883、#899）；Last Cup Coffee 的 Portable Thermos 與 SapphCooking 的 Thermos 都是隨身保溫容器，維持「隨行保溫杯」（#892）；Better Containers 等三個 MOD 的武器分類「Weapon - Magazine (Fixed)」只差括號前空格，維持「武器-彈匣 (固定式)」（#887）。
  > 技術要點：`owner_conflict_decisions.json` 新增 3 筆 translate、MP5SD 更新 signature；signature 寫入前以 1,590 筆既有裁決自檢全符；`OWNER_CONFLICTS.md` 重生，尚未裁決的衝突由 301 降為 298。

### Removed

- **移除 17 項上游已刪除的原創翻譯。** GridInventory 的手把游標移動模式 4 項，以及沙盒「旋轉/縮放物品圖像」2 項（#895，這個開關改成用戶端選項，新鍵已另譯）；Willowbrook Bastion! 舊的「已關閉·」武器名 8 項，以及「火牆!」「高貴」「貼身腰掛」三則說明（#886）。
  > 技術要點：`sources/en` 全庫與 tracker state 已無 owner，現行 Workshop 內容的 Lua 與 script 也不再引用（Willowbrook 的 `Tooltip_wboff_*` 只剩 `EffectsSwitch.lua` 註解提及）；GridInventory 自 `own_translations.json` 刪除，Willowbrook 自 own 目錄 CN 與 `sources/ch` 刪除；`ch_review_state` 同步移除。

其餘追蹤單無需另外變更翻譯：Better Containers（#887）把翻譯檔由 `42.20` 搬到 `42.21` 版本夾，鍵值與已出貨譯文一致；Equipment UI（#889）移除 `EQUIPMENTUIPATCH` 子模組，19 個鍵仍由 `EquipmentUI` 子模組以相同英文提供；Slayer's Week One（#894）只改了遊戲不載入的 `42.20` 版本夾，有效的 `42.21` 早已含這些設定；Evolving Traits World（#882）只更新各語言翻譯完成度的統計數字，這些鍵依既有登記不翻譯（出貨會凍結數字）。Guns of 93 移除的 3 個物品與 1 則說明屬 As1 衍生層，依 split 不變式保留；21 個生成器物品的 DisplayName 上游漏了逗號，不列入缺口。Swim Skill（#898）的 Workshop 頁面登入後仍顯示「存取物品時發生問題」，依政策保留翻譯與監看。

## [42.21.0-1.52.0] - 2026-10-16

### Added

- **補齊 14 個 MOD 新增的繁簡中文，共 383 項。** Knox Buildworks（#877，舊木鑲板窗牆系列、壁掛式空調、無線電與電視等家電、閣樓木地板、煙囪帽、裱框畫與壁飾等可建造物件與 13 個子分類，擷取建築成藍圖的除錯工具訊息，以及允許匯入超過上限藍圖的沙盒設定，124 項）、Fruity Farmer Fruit Trees（#880，可可樹、咖啡、花生、鳳梨與甘蔗等新作物，各種水果冰淇淋與甜筒，咖啡豆與可可豆的烘焙研磨，甘蔗榨汁熬糖，111 項）、Long Term Preservation Extended（#869，黑熊、棕熊、野豬、山貓、郊狼、麋鹿的罐裝肉、鹹肉與臘肉，以及醃製罐頭的裝箱與開箱配方，55 項）、Vanilla Foods Expanded（#868，各種派的演進配方名、蛋白奶昔液體、沖飲與蛋白奶昔配方，35 項）、Arcadia RV Interiors（#878，電池艙與車輛管理器快捷鍵的沙盒設定、岸電箱開關、電路故障與岸電電纜收回的訊息，19 項）、Guns of Marz（#875，2 號口徑步槍、M203 榴彈發射器、M1／M1905 刺刀與新彈匣，16 項）、Wallpapers and More Paint Options（#866，典雅與素面護牆板、踢腳板、頂角線、腰線的安裝與移除，14 項）、Bandits Radio Expansion（#872，一般殭屍血腥效果，2 項）、Slayer's Week One（#879，清理小組的廣播，2 項），以及 Bicycle!（#867）、Hot Brass（#870）、Gunworks-gang（#874）、Natures Call（#873）、'62 Daimler Ferret（#881）各 1 項。
  > 技術要點：全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫，新鍵皆以有效 CN 值登記 `ch_review_state`。7 路翻譯、7 路對抗複核提出 6 條修正，採納 4 條（Fruity Farmer 的糖依本體譯「白糖」、Knox Buildworks 的 Chimney Pots 與同 MOD 物件說明一致改「煙囪帽」、Arcadia 快捷鍵說明引用的按鍵名改用既有的「進入或離開露營車內部」）；2 條不採納（建議沿用的本體鍵英文分別是 Red Oak Chair、White Phone，與本批英文不同名）。16 個 wid 以 steamcmd 重抓，14,533 筆文本 record 的值 hash 與 tracker state 全數相符。

### Changed

- **依上游英文改值重譯 129 項。** Arcadia RV Interiors 111 項（#878，房車電力系統全面改名與改寫：船用電池艙改稱「電池艙」，電池艙面板的電量標籤改為電量充足／中等／偏低／沒電，世界電網、岸電充電、電纜距離、電池消耗與快捷鍵提示等沙盒設定的標題與說明改成較短的寫法，保險絲、房車船用電池、岸電樁與岸電電纜的說明也一併改寫）、Natures Call 15 項（#873，特質說明補上具體數值，例如意外頻率、每小時失禁機率、單次排出比例）、Knox Buildworks 2 項（#877，「每個藍圖的最大構件數」沙盒設定與說明改寫為手動擴建上限，另寫明藍圖最多 10,000 個構件）、Fruity Farmer Fruit Trees 1 項（#880，作物名「葡萄藤」改為「葡萄」）。
  > 技術要點：Arcadia 16 項、Natures Call 15 項、Knox Buildworks 2 項、Fruity Farmer 1 項屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點；Arcadia「未安裝電池」英文改回 As1 當初的意思，撤除舊 override）；Arcadia 其餘 95 項屬 own 層連 `en` 錨點更新，其中 2 項舊版只存在 B42 不讀的 `_EN.txt`、這版才進 JSON，由 build 的 `own_anchor_drift` 報出後一併重譯；皆登記 `ch_review_state`。英文改了但譯文仍正確的只更新 `en` 錨點：Arcadia 2 項、Bandits Radio Expansion 4 項（#872，英文只把字面 `%` 改寫成 `%%`）。
- **裁決 1 個多 MOD 共用鍵。** Guns of Marz 新版把 Glock 17 改寫成 Glock-17，舊版（Old Version，已凍結）維持 Glock 17；同一把槍只差連字號，現行「格洛克17手槍」對兩版都成立，維持原譯（#875）。
  > 技術要點：`owner_conflict_decisions.json` 新增 1 筆 translate；`OWNER_CONFLICTS.md` 重生。

其餘追蹤單無需另外變更翻譯：'85 Chevrolet Step-Van（#871）在 `common` 補上 JSON 格式的 `IG_UI`／`Recipes` 翻譯檔（原本只有 B42 不讀的 `_EN.txt`），鍵名與英文都和已出貨譯文一致；'76 Chrysler New Yorker（#876）只改了 B42 不載入的根目錄 `media/scripts` 舊配方名，B42 的配方名早已是「製作小型復古車頂行李架」。Arcadia 上游移除的舊電池組建造沙盒設定 18 項、Vanilla Foods Expanded 移除的 2 個舊配方屬 As1 衍生層，依 split 不變式保留。

## [42.21.0-1.51.0] - 2026-10-15

### Added

- **補齊 7 個 MOD 新增的繁簡中文，共 36 項。** Project A-Life（#865，地圖小隊圖層的圖例：平民、軍方、執法、醫療、犯罪、精銳等陣營色票與在場、離線、地點、前哨站等標記；重啟後保留和平旅人、NPC 槍聲傳播距離兩個沙盒設定，16 項）、Fists of Survival（#864，讀完第一本拳擊手冊即可習得格鬥愛好者的沙盒設定，以及搭配特質即技能時的徒手格鬥進度說明，6 項）、PhunSprinters 2（#861，跑屍最低速度的沙盒設定，以及 PhunZones 區域編輯器的跑屍最高／最低速度欄位，6 項）、現代槍械系統（#860，新子模組的全域槍械傷害倍率沙盒分頁，3 項）、生活品質模組包（#859，「大吃一頓!」只吃到填飽肚子為止的智慧模式開關，2 項）、TwisTonFire - WANTED（#863，物品已在全域清單、將從存檔清單移入的標籤，2 項）、IDBFS（#862，New Worlds 版新增的汽油液體名，1 項）。
  > 技術要點：全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫，新鍵皆以有效 CN 值登記 `ch_review_state`；兩路對抗複核提出 2 條修正全數採納（A-Life 圖例的 Elite 依同 MOD 既有「精銳部隊」譯「精銳」；Feast! 停用時是從右鍵選單消失，不是隱藏設定本身）。A-Life 圖例的鍵名是英文的雜湊（`ALifeText.lua` 的 `Text.ui`），`Place` 同一鍵也可能被其他介面呼叫，取中性的「地點」。8 個 wid 以 steamcmd 重抓，14,163 筆文本 record 的值 hash 與 tracker state 全數相符。

### Changed

- **依上游英文改值重譯 54 項。** Project A-Life 49 項（#865，難度與 NPC 數量兩個預設組的標題、選項與說明改寫：難度改為容易／中等／困難／極限難度、NPC 數量改為極少／少／中等／多／最多；開局建築居民的預設改為罕見、寫明不超過建築數量上限，疫情爆發初期活動改為不會關閉此功能；NPC 對殭屍開槍頻率改為調低才會繞過殭屍；隨機團體淨空距離補上數值過高的警告；另有 33 項說明只更新結尾的預設值）、生活品質模組包 2 項（#859，「啟用更好的搜尋光照」改為「更好的搜尋」，說明改寫成慢跑或衝刺不再取消搜尋模式、但大幅降低發現機率）、PhunSprinters 2 1 項（#861，跑屍速度說明補上它是最高速度、可搭配最低速度，以及 PhunZones 區域可覆寫）、Fists of Survival 1 項（#864，格鬥愛好者說明補上可由閱讀習得）、IDBFS 1 項（#862，見下條）。
  > 技術要點：A-Life 37 項、生活品質模組包 2 項、Fists of Survival 1 項屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點）；其餘屬 own 層連 `en` 錨點更新；皆登記 `ch_review_state`。A-Life 把 roaming 一律改成 travelling：既有譯名「漫遊團體」也被其他未改動的說明引用，沿用不改；只有「關閉: 團體恢復為四處遊蕩」改為「四處移動」。英文只改 roaming 的 own 層 6 項只更新 `en` 錨點。
- **裁決 1 個多 MOD 共用鍵。** IDBFS 的工業儲槽液體機率說明：New Worlds 版改成可裝乙醇、生物燃料或汽油，Legacy 版（舊存檔用、已凍結）仍只有乙醇或生物燃料；兩版互斥、共用同一譯文，改為「世界中找到的工業儲槽裝有乙醇或生物燃料的機率 (New Worlds 版也可能裝有汽油)」（#862）。
  > 技術要點：`owner_conflict_decisions.json` 新增 1 筆 translate，依 2026-10-11「共通行＋具名專屬行」裁定的精神寫成共通內容＋括號點名 New Worlds 版；own 層連 `en` 錨點更新為 New Worlds 版英文；`OWNER_CONFLICTS.md` 重生。

其餘追蹤單無需另外變更翻譯：小鎮急難救援人員 - 主模組（#858）移除 `42.20` 版本夾、改回 `42`，875 個物品 script 的 DisplayName 原本都是佔位字「Placeholder」，移除後物品名照舊由 `common` 的 `ItemName.json` 提供，該檔英文不變，已出貨的 875 個物品名不受影響。

## [42.21.0-1.50.0] - 2026-10-14

### Added

- **補齊 14 個 MOD 新增的繁簡中文，共 1,290 項。** Read Your Manga（#843，《哆啦A夢》第 46–200 卷，以及《噬謊者》《20世紀少年》《晚安，布布》《魔法少女holoWitches!》《holoX MEETing!》《Holoearth Chronicles Side:E 大和神想怪異譚》六部新作，另有漫畫生成倍率的沙盒設定，507 項）、Stay With Me（#857，同伴裝備視窗與各部位欄位、區域搜刮設定與物品分類、擊殺里程碑台詞、收到電池、香菸、魚餌、無線電等物品時的回應，坐下休息、清除雜草、搜刮與釣魚等事件台詞，更新說明與錯誤回報產生器，448 項）、Arcadia RV Interiors（#851，房車電力系統：船用電池艙、岸電樁與岸電電纜、保險絲與保險絲盒、電源管理器，以及相關配方與沙盒設定，151 項）、Vehicle Repair Overhaul（#842，維修遞減與修復全損零件等開關、從地上與附近容器取用材料，以及新子模組「車輛拆解回收大修」各類零件的拆解時間，50 項）、TwisTonFire - WANTED（#850，掃描排除區域的新增、改名與清單切換，30 項）、ApocalipseBR Regioes（#848，地圖繪製區域、PvP／安全區、進入訊息、開門機率與殭屍感知規則，28 項）、Bicycle!（#846，警用與新配色自行車、運動水壺、後架包，以及腳傷無法踩踏的提示，22 項）、that DAMN Library（#844，簡易與三腳架路標及其繪製配方、輪胎修補條，21 項）、Modern Firearms System Community Fix Patch（#854，8.6mm AWM／M200 彈匣與裝飾件、槍托管轉接器、MFS 4 掉落規則頁的槍店展示櫃與軍用槍械限定等設定，19 項），以及 Coca-Cola Freezer ICE（#856，Dr Pepper 海報，5 項）、Bundle Up!（#849，牧草與草屑捆，4 項）、GridInventory（#855，拖曳時旋轉物品的快捷鍵，2 項）、Exact Minute Clock（#853，右鍵開啟鬧鐘設定，2 項）、Dark/Invisible Weapon Slings（#847，1 項）。
  > 技術要點：全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫，新鍵皆以有效 CN 值登記 `ch_review_state`。9 路翻譯、9 路對抗複核提出 30 條修正全數採納（同伴台詞「I'll take it.」統一為「我收下了」、garden 依同 MOD 既有譯文寫「花園」、Arcadia 小型物件的 Build 改「製作」、額定電流與 chance 的簡中「几率」等）。Read Your Manga 冊名依 2026-10-03 裁定 `_l`／`_s` 同譯《書名》第N卷；Arcadia 有 5 個鍵上游 `UI.json` 與殘留的 `UI_EN.txt` 不同值，依執行期 JSON 英文翻譯。16 個 wid 以 steamcmd 重抓，34,874 筆文本 record 的值 hash 與 tracker state 全數相符。

### Changed

- **依上游英文改值重譯 12 項。** Arcadia RV Interiors 8 項（#851，舊的房車電池組改為無作用的舊版物品、說明書改名「房車電力手冊」並改教船用電池艙／岸電樁／岸電電纜、空電池位、首次發現殭屍遭遇改為單人也可用、電池消耗預設改 0.5、舊的初始電池組開關標為無作用）、Modern Firearms System Community Fix Patch 3 項（#854，沙盒分頁「MFS 5 - 武器可靠度」、8.6mm 10 發 MK18 與 5 發 AWM 彈匣配方補上型號）、ApocalipseBR Regioes 1 項（#848，「請先畫完區域, 或先選擇兩個角.」）。
  > 技術要點：Arcadia 4 項與 Regioes 1 項屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點）；其餘屬 own 層連 `en` 錨點更新；皆登記 `ch_review_state`。Auto All（#852）3 項只把英文的字面 `%` 改寫成 `%%`，譯文原本就是 `%%`，只更新 `en` 錨點。
- **裁決 9 個多 MOD 共用鍵，改譯 7 項、不出貨 1 項。** Modern Firearms System 社群修正版與 Escape from Kentucky（#854）：8.6mm 100 發彈藥容器一方改稱機槍彈箱／彈鏈、一方仍是彈鼓，物品名與 3 個配方名改為「8.6mm 100 發機槍彈匣」；MG42／MG3 的 75 發彈鼓兩方口徑寫法互斥，物品名與配方名改為不寫口徑的「75 發機槍彈鼓」；兩方都沒有配方使用的 `8.6Drum` 改為「製作 8.6mm 機槍彈匣」；8.6mm 10 發彈匣兩方都成立，維持。沙盒選項 `EnableMFSCivilianFirearms` 在 EFK 仍有作用、在社群修正版已改為無作用並標示「已移至 MFS 4」，沒有兩方都成立的譯名，改為不出貨，玩家看到各自 MOD 自帶的中文。Vehicle Repair Overhaul 新子模組與 Chopped Vehicle Salvage 共用的拆解回收說明（#842）改為兩方都成立的共通兩行，第三行標明「車輛拆解回收大修」專屬的耗時、耗丙烷與先拆零件提示（舊譯只符合前者）。
  > 技術要點：`owner_conflict_decisions.json` 新增 9 筆（translate 8、unship 1，`unshipped_keys.json` 以 `owner_signature` 雙向背書）；依兩方 script 的 `MaxAmmo`／`AmmoType`／`GunType` 與 Lua 讀取沙盒變數的方式判定；改值的 6 鍵屬 As1 衍生層、1 鍵屬 own 層，皆登記 `ch_review_state`；`OWNER_CONFLICTS.md` 重生，尚未裁決的衝突由 309 降為 300。

### Removed

- **移除 3 項上游已刪除的原創翻譯。** Read Your Manga 的兩個漫畫生成器物品（#843）、Modern Firearms System Community Fix Patch 舊的 8.6mm 5 發彈匣 `Base.338Clip_5Rd_cat`（#854，已由 AWM 5 發彈匣取代）。
  > 技術要點：`sources/en` 全庫與 tracker state 已無 owner，現行 Workshop 內容的 script 與 Lua 也不再定義或引用（MFS 只剩註解提及）；`ch_review_state` 同步移除。

其餘追蹤單無需另外變更翻譯：Hanksie's Musical Wonders（#845）只把 MOD 資料夾由 `HMW` 改名為 `HMW (B42)`，2,361 筆鍵值不變；Read Your Manga 拆成 235 個子 MOD、物品名改由 `ItemName.json` 提供，838 個 DisplayName 只差一個空白、已出貨的冊名不受影響，舊版 `ItemName_EN.txt` 的 B41 前綴鍵與 17 個舊沙盒設定屬 As1 衍生層，依同步流程保留；Vehicle Repair Overhaul 的 Armour 改 Armor 譯文不變，移除的「整車拆解回收」開關屬 As1 衍生層、保留；Modern Firearms System Community Fix Patch 移除的兩個榴彈物品顯示名與兩個彈鼓配方屬 As1 衍生層、保留。

## [42.21.0-1.49.0] - 2026-10-13

### Added

- **SMB steps 補上 0.4.5 新增的 1 項繁簡中文。** 伺服器開著穿牆反作弊（`AntiCheatNoClip`）時，往上爬會被拒絕並顯示這則提示：反作弊會把往上爬的人拉回去，請管理員設為 4，往下爬不受影響（#840）。
  > 技術要點：own 目錄 CN＋`sources/ch`，CH／CN 逐鍵對照 EN 直寫，以有效 CN 值登記 `ch_review_state`；「穿牆反作弊」沿用本體伺服器設定說明的譯名。上游 52 鍵的 EN 值 hash 與 tracker state 全數相符，兩組動態組鍵（`ContextMenu_SMB_steps_Refused*` 6 個、`Tooltip_SMB_steps_Build*` 12 個）全數出貨。
- **補齊 12 個 MOD 新增的繁簡中文，共 2,445 項。** Project A-Life（#839，NPC 名牌與職稱、對話與回應、訪客與安全屋事件、聲望與態度、無線電與交談介面、編輯器說明，以及改版後重新分頁的沙盒設定：遭遇、突襲、受傷倒地與救援、建築搜刮、NPC 行為模組與標有「[專家]」的進階調校，2,244 項）、Long Term Preservation Extended（#830，罐裝、鹹肉罐裝與臘製的海狸肉、熊肉、人肉、殭屍腦等新食材與整盒裝，鑿岩鹽、各 DLC 相容版的醃肉、熬油、製罐與裝箱配方，132 項）、Aegis Panel（#835，依類別清除地板、家具、地上物品、植被、牆與窗戶，整塊區塊清除，補給包冷卻群組與發放物品的耐久、填充量、液體設定，32 項）、Mattnetic's Hide Anywhere（#838，體重、攜帶物品、藏身處類型與特質是否影響進入時間與進入資格的 6 個開關，12 項）、Pixel Strike Indicator & Health Bar（#837，Project Viewpoint 第一／第三人稱下血條與傷害數字的顯示位置，8 項）、Project Cook（#829，基礎物品留在物品欄或放回原容器，4 項）、Modern Firearms System（#831，戰術手電筒的聚光／開啟／關閉，3 項）、TwisTonFire - WANTED（#833，燧石與石灰石沉積的掃描，3 項）、CleanHotBar（#828，控制器輪盤顯示設定與 MOD 選項標題，2 項）、PhunSprinters 2（#832，跑屍速度，2 項）、Common Sense（#834，除錯輸出，2 項），以及 Furniture Push & Pull（#836，移動前先拆開堆疊容器的提示，1 項）。
  > 技術要點：全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫，新鍵皆以有效 CN 值登記 `ch_review_state`。15 路翻譯、15 路對抗複核提出 68 條修正全數採納；合併時統一 A-Life 跨群組的職稱譯法（17 個職稱各收斂成一種譯法，依陣營刻意區分的 Engineer／Picker／Cook／Outrider 等保留），faction 依 2026-10-09 家族裁定譯「陣營」，Beaver 對齊本體官方譯名「海狸」。A-Life 的鍵名是英文的雜湊（`ALifeText.lua` 的 `Text.key`），改字就是新鍵；12 個 wid 以 steamcmd 重抓，10,037 筆文本 record 的值 hash 與 tracker state 全數相符。

### Changed

- **SMB steps 的工具、材料、技能與按鍵改用本體譯名，共 5 項。** 延伸木梯要的「錘子」、延伸鋼梯要的「金屬棒」（配方收鐵條、鋼棒、鋼條任一種，不只鋼棒）、消防桿兩則說明裡打破地板用的「破牆大錘」；沙盒「攀爬會消耗體力」的說明改用本體的「攀爬繩索」、「肌肉拉傷係數」與「慢跑鍵」，消耗減少的條件改為「力量與體格越高」（原本寫成身強力壯、身體健康等特質，實際依的是力量與體格技能等級）。
  > 技術要點：own 目錄，CH 改 `sources/ch` 5 鍵，CN 改 own 目錄 3 鍵（錘子與金屬棒的簡中原本就對齊本體），改值的 CN 重新登記 `ch_review_state`；支援清單摘要的「奔跑鍵」同步改「慢跑鍵」。依據 `SMB_stepsRealism.lua` 以 `Perks.Strength`／`Perks.Fitness` 計算消耗、`SMB_stepsShift.lua` 以 `KeybindId.RUN` 判斷加速。
- **依上游英文改值重譯 218 項。** Project A-Life 214 項（#839，沙盒設定全面改寫：選項名改為描述效果，例如「啟用敵對 A-Life」改為「敵對陣營」，說明改成新的數值與規則，並在結尾補上預設值）、Aegis Panel 3 項（#835，補給包冷卻時間的 `%1` 改由 MOD 自帶單位，拿掉譯文寫死的「小時」；修理說明改為修復所選玩家身上所有物品、包含背包並補好衣物破洞）、Mattnetic's Hide Anywhere 1 項（#838，基礎進出時間說明改寫：進入可低至 0.25 秒、離開維持 1 秒下限，以及四個進入時間修正開關）。
  > 技術要點：A-Life 201 項、Aegis 3 項、Hide Anywhere 1 項屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點）；A-Life 13 項屬 own 層連 `en` 錨點更新；皆登記 `ch_review_state`。另把 A-Life 已出貨的 4 個「名字 - Runaway」由「逃家者」改為「逃犯」（同屬監獄脫逃陣營 `alife_lockup_escapees`，與本批新增的 4 人一致），已出貨的 18 個介面字串把 faction 的「勢力」改為「陣營」（與本批及 2026-10-09 家族裁定一致）；Long Term Preservation Extended VFX 為 `IGUI_CraftingCategories_Woodwork` 定義了英文 Woodworking，`en` 錨點跟上，譯名「木工」不變。
- **裁決 12 個多 MOD 共用鍵，改譯 7 項。** CleanHotBar 把三個熱鍵列設定的英文改寫（#828／#841）：彈藥文字改為三方都成立的「彈藥文字大小」，「手持裝備」「狀態列高度」維持。PhunSprinters 2 把月相跑屍機率說明的結尾改成「100 為不變、0 代表那幾晚沒有跑屍」，與舊版「留空或 0 不修正」相反（#832／#841）：5 項改為兩版都成立的「填100則不修正」。Common Sense 三個版本（#834）：開罐受傷機率說明改為「用刀具、剪刀等臨時工具開罐頭時受傷的機率」，撬門說明、撬門力量不足提示（維持兩種呼叫方式都能代入的 `%s`）與開罐受傷機率標題維持現值。
  > 技術要點：`owner_conflict_decisions.json` 新增 4 筆、重新背書 8 筆；改值的 7 鍵屬 As1 衍生層，改 `sources/ch`＋`cn_overrides` 並登記 `ch_review_state`；`OWNER_CONFLICTS.md` 重生，#841 的 8 條過時裁決清空。

### Removed

- **移除 23 項上游已刪除的 Project A-Life 原創翻譯。** 舊版的陣營與部隊名（Knox Cordon Detachment、National Guard Remnants 等）、對話介面標題與除錯工具說明（#839）。
  > 技術要點：A-Life 的鍵名＝`Text.hash(英文)`，現行 Workshop 內容的 Lua 已不含這些英文，`sources/en` 全庫與 tracker state 也無 owner；`ch_review_state` 同步移除。另 3 項（Careful、A-LIFE、Diagnostics）上游 EN 檔雖已移除，但現行 Lua 仍有同一英文字面（Careful 經野戰無線電的 `FieldRadio.ui(word)` 無 ctx 查表，算出的就是舊鍵），保留並在 `_note` 記引用處。

其餘追蹤單無需另外變更翻譯：TwisTonFire - WANTED（#833）另 46 項只是把既有鍵搬進 42.20 版本夾；Modern Firearms System（#831）新增的 4 個彈藥配方是本體同名配方；Project A-Life 移除的 6 個舊沙盒分頁標題、Aegis Panel 移除的 3 項與 Long Term Preservation Extended 移除的 `PackJarsFoodHorse` 配方屬 As1 衍生層（後者仍由 HM 相容版定義），依同步流程保留。

## [42.21.0-1.48.0] - 2026-10-12

### Added

- **補齊 10 個 MOD 新增的繁簡中文，共 539 項。** The MRE Chronicles（#825，安布雷拉公司系列口糧、配件包與合集盒，北方先鋒、凍原巡邏、冰川之境、南極口糧等寒地系列，三合一咖啡、松針茶、熱可可與番茄羅勒湯等熱飲湯品，5 份印刷品，以及新口糧的生成設定，266 項）、Knox Buildworks（#821，Vanilla Expanded 新增的山牆頂端飾板、博風板、屋簷封簷板、落水管出水彎頭與奇數跨距屋脊、墊高平屋頂等屋頂構件和群組、櫃檯與壁式層架等目錄子分類，以及除錯模式的自動化測試執行器與雜誌解鎖提示，167 項）、GridInventory（#824，容器按鈕大小、一次載入的世界容器上限、按住快速檢視、滾輪行為、切換物品欄快捷鍵與額外容器列數，29 項）、Modern Firearms System Community Fix Patch（#823，AK 與 M7 槍托管轉接器、裝飾用彈匣與彈鼓、5.45x39mm 75 發彈鼓配方，24 項）、My So-Called Toy（#817，背包左右登山扣與氣球掛點和對應選項，19 項）、KnoxGPS（#826，在地圖標記停車位置與進過的建築、前往我的車輛，12 項）、Exhaustive Power Rework（#827，停電音效音量、建築水箱的抽水泵啟停，7 項）、PhunMart 2（#819，收銀機帶零錢的機率與金額上下限，6 項）、Ammo Loot Drop · Guns of Marz（#822，40mm 鹿彈、高爆彈與燃燒彈的掉落設定，6 項），以及 Bundle Up!（#820，打包面板快捷鍵，3 項）。
  > 技術要點：全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫，新鍵皆以有效 CN 值登記 `ch_review_state`。7 路翻譯、7 路對抗複核提出 16 條修正全數採納（PhunMart 零錢說明拿掉譯者自行補上的「錢包」、GridInventory 貨架與 Economy 檔位、P4 說明句 `<br>` 前標點、MRE 餐點編號與合集盒寫法對齊同 MOD 既有譯文、Knox 測試套件的支撐牆）。Knox 屋頂沿用同 MOD 既有術語：Odd-Span＝奇數跨距、Hip End＝斜脊端、rake board＝博風板，Shakes 譯「木板瓦」以區分同批的 Shingles「木瓦」；MRE 的 Print Media `_info` 版面值照抄上游（已是 42.20.4 裸材質路徑格式）。

### Changed

- **依上游英文改值重譯 107 項。** Knox Buildworks 53 項（#821，Vanilla Expanded 44 個屋頂構件改用新命名，例如「半斜溝內角」改為「奇數跨距屋脊交會」、「屋頂區塊 9-x」改為「奇數跨距斜脊端」等；除錯測試執行器 9 項）、Ammo Loot Drop · Guns of Marz 42 項（#822，原版彈種的掉落設定補上「(原版)」；掉落機率與「只有持槍殭屍掉落」的說明依新英文完整重寫：彈種增為 35 種，補上彈鏈供彈與榴彈發射器彈藥只由士兵掉落），The MRE Chronicles 12 項（#825，熱食版本補上「(熱)」，抹茶綠茶與牛肉大麥的說明重寫，兩個口糧生成設定的清單補上新口糧）。
  > 技術要點：Knox 33 項與 Ammo Loot Drop 28 項屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點）；其餘 46 項屬 own 層，連 `en` 錨點更新；皆登記 `ch_review_state`。MRE 另 8 項只修英文錯字、PhunMart 2 的 2 項只把 `(%)` 改寫成 `(percent)`，譯文不變，只更新 `en` 錨點；Guns of Marz 的 40mm 發射器標題只刪了 Weapons，現譯成立。
- **裁決 39 個多 MOD 共用鍵，改譯 19 項。** Extensive Power Rework 停更版、Community 版與 Exhaustive Power Rework fork 共用的 38 個鍵（#827）：沙盒分頁標題改為三版共用的「電力重製 (EPR)」；fork 的水廠改看停水，「需要停電」相關的 3 項改用「停供」；Louisville 發電廠統一稱「路易斯維爾發電廠」；三版預設值不同的 3 項沙盒說明拿掉預設值；元件待修數改用兩種呼叫方式都能代入的 `%s`（原本的 `%d` 在 fork 會顯示字面）；面板按鈕拿掉方括號，損壞程度改為「初始損壞程度」，區塊與小節標題依 fork 的版面調整冒號與空格；中斷台詞改為「被打斷了, 晚點再繼續…」。其餘 20 項確認現譯成立（三版預設值相同的沙盒說明保留預設值）。Modern Firearms System 與其社群修正版的 5.45×39mm 彈鼓（#823）發數不同，物品名改為不寫發數的「5.45×39mm 彈鼓」。
  > 技術要點：`owner_conflict_decisions.json` 新增 39 筆；預設值依三版 `sandbox-options.txt` 比對，佔位與標點依三版 Lua 的呼叫方式與繪製方式判定；改值的 19 鍵皆屬 As1 衍生層，改 `sources/ch`＋`cn_overrides` 並登記 `ch_review_state`；`OWNER_CONFLICTS.md` 重生，尚未裁決的衝突由 344 降為 305。

### Removed

- **移除 57 項上游已刪除的原創翻譯。** Knox Buildworks Vanilla Expanded 舊的屋頂封簷板、30 度封簷板與尖頂、屋頂落水管與它們的群組名和說明（#821），已由新的屋頂飾條構件取代。
  > 技術要點：`sources/en` 全庫與 tracker state 已無任何 owner 定義這些鍵，steamcmd 抓下的現行 Workshop 內容也查無 `roofing_trim` 引用；`ch_review_state` 同步移除。

其餘追蹤單無需另外變更翻譯：Aquatsar Yacht Club（#818）只把既有的動力船與帆船定義複製到 42.17 版本夾，船名早已出貨；Bundle Up!（#820）另 1,623 個物品與配方區塊只搬了檔案位置；Exhaustive Power Rework（#827）另 10 項只把 `%%s` 改成 `%1`，現譯的 `%s` 在帶參 getText 下照常代入；My So-Called Bag（#816）移除的 9 項、Knox Buildworks 移除的 33 項、MFS 移除的舊彈鼓配方與 GridInventory 移除的 2 項屬 As1 衍生層，依同步流程保留。

## [42.21.0-1.47.0] - 2026-10-11

### Added

- **補齊 11 個 MOD 新增的繁簡中文，共 288 項。** Knox Buildworks（#811，屋頂輔助工具的屋頂型式、坡度、屋簷、出簷與各種無法生成的原因，規劃工具的房間切除與延伸、滴管工具、快捷欄、只顯示部分樓層與世界預覽設定，9 本建築雜誌與對應的配方知識，冰箱壓縮機、冷媒瓶、塑膠布等 7 種新材料與配方，以及雜誌、放置與編輯構件、預覽、屋頂、房間五篇新指南，194 項）、Water Pipes（#809，截止閥與配方、整棟建築一鍵接通水管的指令、結果與失敗原因、淨水器壓力傳遞設定，33 項）、PhunSprinters 2（#807，個人的跑屍嘶吼與狀態切換音量、是否排除 The Mutants 的六種變異體、原版跑屍替換方式、除錯顯示選項，25 項）、PhunMart 2（#808，在地圖上標記開過的販賣機、標記顏色與大小，16 項）、Tow Truck（#805，拖吊車掛接時間與 Java 版本檢查設定，5 項）、NeatUI Equipment（#815，CleanUI 外觀、面板不透明度、衣物收納提示，5 項）、NeatUI XP Drop（#810，技能圖示大小與數字速度，4 項）、Custom Gamepad UI（#804，武器輪盤隱藏未掛載的武器，2 項）、Bloodlust Overwhelming（#814，冥想解除壓抑嗜血值的修正值，2 項），以及 Advanced Medicine（#812，紀錄在開啟後被他人修改的提示）、Modern Firearms System Community Fix Patch（#813，對門傷害）各 1 項。
  > 技術要點：全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫，新鍵皆以有效 CN 值登記 `ch_review_state`。4 路翻譯、4 路對抗複核提出 12 條修正全數採納（Knox 屋頂的 Lean-to 是所有單坡佈局共用的名稱、不限依附式；雜誌名的長凳與路面對齊同 MOD 子分類；快捷欄 slot 譯「槽位」、texture 譯「紋理」對齊本體官方譯名，並同步到指南內文）；PhunSprinters 2 的 The Mutants 變異體名、Zombie Speed 選項值引用與本包既有譯名、本體官方標籤一致；Water Pipes 的 metal pipe 用本體官方譯名「鐵管」。

### Changed

- **依上游英文改值重譯 11 項。** Knox Buildworks 6 項（#811，「不只是裝飾」指南補上窗簾，新增燈光、玻璃與窗簾一節；規劃模式指南改寫為由「規劃」按鈕進入、四個分頁與懸停預覽；建造佇列指南改為物資、建造與收集區域；目錄卡片大小；「移除所選」改為「刪除所選」）、Washing Menus Improved 2 項（#806，汙水可清潔的物品補上繃帶、牛仔布條與皮革條）、NeatUI XP Drop 2 項（#810，數字大小補上「正常: 100」與倍率說明）、Modern Firearms System Community Fix Patch 1 項（#813，熱成像說明的作者名改為 Gogumi）。
  > 技術要點：Knox 5 項與 Washing Menus 2 項屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點）；其餘屬 own 層連 `en` 錨點更新；皆登記 `ch_review_state`。MFS 熱成像標記模式說明上游只加了換行，只更新 `en` 錨點。
- **裁決 56 個多 MOD 共用鍵，改譯 4 項。** 槍械 MOD 共用的榴彈發射器提示（#813）：MFS 社群修正版改寫成舊式與新式兩種發射器，改為兩行並陳——第一行「按 G 裝填, 按 G 開火」對所有槍械 MOD 都成立，第二行說明 MFS 新式發射器按 G 切換榴彈模式後用一般的裝填與射擊鍵。PhunSprinters 與 PhunSprinters 2 共用的沙盒設定（#807）：除錯選項改為「輸出詳細的除錯資訊」（兩版對是否需要重啟的說法相反），提示音量改為「跑屍狀態切換提示音量」，說明改成黃昏或惡劣天氣時開始、黎明時停止。其餘 52 項確認現譯成立：射速、噪音、後坐力延遲（MFS 改寫成 Auto fire rate、Noise range、Shot delay）、MFS 與 Escape from Kentucky 的選項說明（只差 MFS 為提示框加的換行）、PhunSprinters 兩版的提示與沙盒說明（只差 rabid zeds／sprinters 的稱呼或 `%`／`%%` 寫法），以及兩版共用的軍用感應器物品名。
  > 技術要點：`owner_conflict_decisions.json` 新增 54 筆、重新背書 2 筆（`IGUI_WeaponUI_FireRate`、`Tooltip_GunP`）；改值的 4 鍵屬 As1 衍生層，改 `sources/ch`＋`cn_overrides` 並登記 `ch_review_state`；`OWNER_CONFLICTS.md` 重生，尚未裁決的衝突由 397 降為 343。
- **修正 Knox Buildworks 把「樓層」譯成「等級」的 4 處。** 規劃模式的「Use my level」按鈕是切到角色所在的樓層，改為「使用我所在樓層」，規劃模式指南引用的按鈕名一併更新；簡中的藍圖摘要「等级 %1」與新藍圖提示「在当前等级创建」也改為楼层。
  > 技術要點：依據 `PlanningMode.lua` 的 `onUsePlayerLevel()` 以 `math.floor(player:getZ())` 設定藍圖樓層、藍圖摘要 `%1` 填 `blueprint.level`。4 鍵皆屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點）並登記 `ch_review_state`；建造階段的「Level N」（`IGUI_KBW_Level`）維持「等級」。

### Removed

- **移除 4 項上游已刪除的原創翻譯。** NeatUI XP Drop 的數字大小四段選項（特大／大／一般／小，#810），已改為數值滑桿。
  > 技術要點：`sources/en` 全庫與 tracker state 已無任何 owner 定義這些鍵，steamcmd 抓下的現行 Workshop 內容也查無引用（`NeatXPSettings.lua` 改用 `addSlider`）；`ch_review_state` 同步移除。

其餘追蹤單無需另外變更翻譯：Evolving Traits World（#803）只改了每版重算的翻譯統計數字（已登記不翻譯）；Custom Gamepad UI（#804）另 7 項只把說明裡的 `%` 改寫成 `%%`，譯文原本就是安全寫法；PhunSprinters 2（#807）移除的骷髏外觀設定 2 項屬 As1 衍生層，依同步流程保留。

## [42.21.0-1.46.0] - 2026-10-10

### Added

- **新收錄 SMB steps 的繁簡中文，共 51 項。**（#780 翻譯申請）可攀爬垂直梯子與消防桿的 MOD：爬上／爬下與跨到左右兩側的選單、建造下一段梯子的材料需求與無法攀爬的原因、木梯／鋼梯／消防桿的建造說明，以及攀爬耗費體力、失足摔落的沙盒設定。
  > 技術要點：使用者核准 own lane 收錄，新建 `sources/mods/3813489363/`（`origin: "own"`），作者只附 EN／PTBR，CN 寫進 own 目錄、CH 寫進 `sources/ch`，皆對照 EN 直寫，零 vanilla 碰撞；已加進名冊、watchlist 與 tracker 基準，上游改英文會開「可能過時」issue。
- **補齊 14 個 MOD 新增的繁簡中文，共 1,200 項。** Stay With Me（#801，可選男性同伴後的人稱版本、「支援我」「待在我後面」兩種戰鬥姿態、砍樹與清理工作的指令和回報、手電筒與體力條選項、技能升級提示，以及上下車、車上、天候、光線、送禮與幫忙穿戴時依親密程度變化的台詞，1,061 項）、Modern Firearms System Community Fix Patch（#797，瞄準鏡重製與零件回收配方、槍背帶與槍托緩衝墊、武器卡彈的沙盒設定、熱成像瞄準鏡標記樣式，31 項）、RPG Inventory - NeatUI（#800，沉浸式搜尋的各項設定與伺服器同步提示，28 項）、Roaming Survivors（#799，陣營遷移據點、玩家要求陣營搬走的對話與沙盒設定，22 項）、Pinoy Survival Foods（#795，鴨仔蛋與白仁蛋的盒裝、湯鍋煮製與配方，18 項）、Frockin Splendor! Vol.5（#787，紅色款收納箱、衣物防塵袋與三級容器掉落倍率設定，14 項）、Bloodlust Overwhelming（#798，Lifestyles: Hobbies 三級正念對失控與喊叫機率的修正設定，12 項）、Wallpapers and More Paint Options（#781，頂角線、腰線、素面踢腳板與兩款護牆板的配方，5 項）、Frockin Stompers!（#791，容器掉落倍率設定，3 項）、Yumi's Fishing Expansion（#789，指定下一次釣到的漁獲，2 項），以及 Ammo Loot Drop（#782）、Willowbrook Bastion!（#785）、Better Vanilla ALICE Suspenders（#788）、Better Vanilla Filters and UI（#790）各 1 項。
  > 技術要點：Willowbrook 依 `cn_source: upstream` 照抄作者簡中進 own 目錄、CH 寫進 `sources/ch`；其餘全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫，新鍵皆以有效 CN 值登記 `ch_review_state`。Stay With Me 沒有後綴的鍵是女性同伴，`<鍵>Male`／`SocM_*` 是男性版（Lua 以 `getTextOrNull` 探測），兩邊句型一致只換人稱。6 路翻譯、6 路對抗複核提出 7 條修正全數採納（keep watch 不限夜間、手電筒「光線昏暗時」自動開啟、本體物品名鐵管／刮傷／焊工面罩／丙烷噴燈／鋼棒）；繁中「污」統一寫成 corpus 慣用的「汙」。

### Changed

- **依上游英文改值重譯 10 項。** Ammo Loot Drop 與 Guns of Marz 版各 1 項（#782／#796，彈匣掉落說明依新英文完整重寫：補回原本漏掉的顏色標記與「共用 N 種彈匣」，Guns of Marz 版的槍枝與彈匣數更新為 90／49／34）、Wallpapers and More Paint Options 2 項（#781，黑白上漆配方由「踢腳板」改為泛指的「裝飾」）、Better Vanilla Filters and UI 1 項（#790，濾芯耐久倍率說明改為「數值越高越耐用」）、Plysken Attachments Reborn 1 項（#792，背包掛件減重說明補上武器與工具維持原重，並補齊原本縮寫掉的條件）、Water Pump 1 項（#793，水管連接改為抽水機連接）、Skill Journal 1 項（#794，補上增益較大的讀者能從同一頁多拿經驗）、Bloodlust Overwhelming 1 項（#798，沒有正念或乙型阻斷劑時喊叫機率才是 100%）、RPG Inventory - NeatUI 1 項（#800，停用 RPG 物品欄與沉浸式搜尋即可改回原版物品欄）。
  > 技術要點：Ammo Loot Drop 系列、Better Vanilla Filters、Plysken、Water Pump、Skill Journal 共 6 項屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點）；其餘屬 own 層，連 `en` 錨點更新；皆登記 `ch_review_state`。兩個 MOD 的「彈匣預裝彈量」說明只改措辭（turns up → arrives），譯文不變，只更新 `en` 錨點。
- **裁決 2 個多 MOD 共用鍵，改譯 1 項。** Modern Firearms System 社群修正版把 Firearm Rubber Components 改名為 Firearm Optics Components（#797），兩邊都由拆解瞄具取得，物品名改為兩方都成立的「槍械配件零件」；拆解配方維持「拆解武器配件」。
  > 技術要點：裁決登記 `owner_conflict_decisions.json` 並重生 `OWNER_CONFLICTS.md`；`Base.part4_cat` 屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`。

### Removed

- **移除 9 項上游已刪除、MOD 不再使用的原創翻譯。** Stay With Me 8 項（#801，送衣服與首飾時的舊台詞，已改為依親密程度分組的新台詞池）、Wallpapers and More Paint Options 1 項（#781，「雕刻踢腳板」配方改名為「雕刻素面踢腳板」）。
  > 技術要點：`sources/en` 全庫與 tracker state 已無任何 owner 定義這些鍵，steamcmd 抓下的現行 Workshop 內容也查無 Lua／script 引用（Stay With Me 的穿戴台詞改由 `BridgeMoments.line` 以「池名_親密度」組鍵；同前綴的 NotAlone NPC Mod 3785948334 也無引用）；`ch_review_state` 同步移除。

其餘追蹤單無需另外變更翻譯：Frockin Splendor! Vol.3／Vol.4、Frockin Wiseguys!（#783／#784／#786）與 Vol.5、Frockin Stompers!（#787／#791）回報的大量刪除，是作者把 `media/scripts` 資料夾改名為 `media/Scripts`，追蹤器比對大小寫而誤判；遊戲不分大小寫照樣載入，物品英文與譯名都沒變，已修正追蹤器並重抽這 5 個 MOD。Knox Immersivity B42（#802）在 Steam API 查無資料，但實際開啟 Workshop 頁面仍可存取（標題註明即將更新），翻譯保留。

## [42.21.0-1.45.0] - 2026-10-10

### Added

- **補齊 13 個 MOD 新增的繁簡中文，共 352 項。** Yumi's Fishing Expansion（#769，129 種漁獲的腐爛版物品名）、PhunMart 2（#768，24 款販賣機家具與其中 19 款的未通電版本、3D 販賣機與全細節顯示選項、販賣機 3D 材質與 2D 圖塊設定、錢包已滿提示，58 項）、Modern Firearms System Community Fix Patch（#777，.300 BLK、7.62×51mm、7.62×54mmR 的彈匣、彈鼓與彈鏈盒、多款槍械的彈匣裝飾件與製作／轉換配方、HK416D 與 MSR 生成機率，34 項）、Willowbrook Bastion!（#764，唐僧的袈裟、如意金箍棒、九齒釘耙、降魔禪杖、斬馬刀與彩蛋武器，以及戰術背包、背心、腿包與牛馬包的減重設定，31 項）、Wess Admin Tools 與伺服器版（#772／#773，刪除最近的車輛、修理並補齊所有零件、右鍵選單項目開關、生成失敗提示，30 項）、Extended categories（#767，容器、烹飪、畜牧與「工具-槍械」等分類，23 項）、ModernFirearmsSystem（#766，封鎖製作配方的沙盒設定、槍口煙霧與拋殼特效選項，13 項）、NeatUI XP Drop（#774，數字大小、數字顯示在面板下方、額外面板顯示在上方，10 項）、Bloodlust Overwhelming（#778，冥想相關設定、立即狂暴所需累積嗜血值、NPC 嗜血值修正，10 項）、[SVRP] ClassicBows（#776，除錯模式、命中計算用最低瞄準等級、僅從屍體回收箭矢、回溯戰利品生成，8 項）、NeatUI Equipment（#779，關閉 NeatUI Equipment、重設面板大小與位置，4 項）、IDBFS（#771，Legacy 分支提示），以及 HK416D 突擊步槍的物品名。
  > 技術要點：Willowbrook Bastion! 依 `cn_source: upstream` 把作者簡中逐字抄進 own 目錄 CN，只有 4 個沙盒標題的裸 `(%)` 逸出成 `(%%)`；繁中以作者簡中為主寫進 `sources/ch`。其餘全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫，新鍵皆以有效 CN 值登記 `ch_review_state`。Yumi's Fishing Expansion 的腐爛魚名依已出貨的生魚名機械改寫「X (生)」→「X (腐爛)」；Extended categories 依該 MOD 已出貨的各段譯名組字，新段 Farming＝耕作、Husbandry＝畜牧；PhunMart 販賣機家具名沿用已出貨的販賣機物品名。3 路翻譯、4 路對抗複核提出 3 條修正，採納 2 條（Gifted XP 改譯「天賦體驗」，與平價／豪華體驗排成同一組等級名），退回 1 條（工業儲槽是台灣慣用語）；另將 Wess 伺服器版的 `IGUI_WAS_*` 統一用該 MOD 既有的「載具」。

### Changed

- **依上游英文改值重譯 18 項。** [SVRP] ClassicBows 7 項（#776，沙盒標題加上 [SVRP]、傷害倍率改稱弓弩傷害倍率、箭矢回收機率與各設定說明補上新增的說明句）、PhunMart 2 4 項（#768，商店視窗圖片的選填覆寫、圖塊朝向順序改為東、南、西、北、斷電圖塊與 2D 圖塊說明）、Playable Minigames 3 項（#770，跳棋與西洋棋說明補上「或把棋子拖到該格」與王車易位的新走法）、Willowbrook Bastion! 2 項（#764，泰山寶環改名八面漢劍，物品名與鍛造配方）、NeatUI XP Drop 1 項（#774，取代收音機與電視的所有經驗值提示）、Bloodlust Overwhelming 1 項（#778，停用嗜血值壓抑記憶也會停用冥想造成的累積）。
  > 技術要點：PhunMart 的 3 項屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點）；Willowbrook 的 2 項改 own 目錄 CN（照抄作者新簡中）與 `sources/ch`；其餘屬 own 層，連 `en` 錨點更新；皆登記 `ch_review_state`。
- **裁決 11 個多 MOD 共用鍵，改譯 5 項。** damnlib 把 89 款 Land Rover 衛士的 3 種共用輪胎改名為 Land Rover 輪胎（#762／#765），譯名拿掉只屬 89defender 的「89款」（越野輪胎另拿掉「衛士」）；ModernFirearmsSystem 與社群修正版分別把原版狩獵步槍稱作 Remington MSR 與 MSR2（#766／#777），彈匣裝飾件與生成機率改為「雷明頓 MSR 系列」。MSR 模組化狙擊步槍、IDBFS 兩個分支的 4 項液體機率設定（只差 `(%)`／`(%%)`）維持現值。
  > 技術要點：裁決登記 `owner_conflict_decisions.json` 並重生 `OWNER_CONFLICTS.md`；As1 衍生的 2 項走 `sources/ch`＋`cn_overrides`（生成機率沿用既有覆寫、改值補理由），輪胎 3 項與新收的 `Base.HK416D_cat` 屬 own 層並附 `_note`。

### Removed

- **移除 120 項上游已刪除、MOD 不再使用的原創翻譯。** Yumi's Fishing Expansion 的 112 個物品名（#769，110 種熟漁獲，以及生魚子醬與魚子醬握壽司）、[SVRP] ClassicBows 舊版 `SVRPClassicBowsLocal` 的 4 項沙盒設定（#776，已改名為不帶 Local 的新設定）、PhunMart 2 的斷電圖塊欄位與說明（#768）、Wess Admin Tools 伺服器版的「無法修理該載具」「正在修復最近的載具」（#773）。
  > 技術要點：`sources/en` 全庫與 tracker state 已無任何 owner 定義這些鍵，steamcmd 抓下的現行 Workshop 內容也查無 Lua／script 引用（Yumi 另以不帶模組前綴的物品名與 `.. "Cooked"` 組字搜過；ClassicBows 的 `SVRPClassicBowsLocal` 只剩讀舊存檔沙盒值的後備路徑，`sandbox-options.txt` 已無此頁）；`ch_review_state` 同步移除。Wess Admin Tools 客戶端版的 2 項（#772）屬 As1 衍生層，依同步流程保留。

其餘追蹤單無需另外變更：'91 RANGE ROVER Classic（#760）、[B42] Bandits NPC（#763）、'89 LAND ROVER Defender（#765）新增的鍵只是換了版本資料夾，英文與已出貨譯文一致；Evolving Traits World（#761）只改了每版重算的翻譯統計數字（已登記不翻譯）；CD: Survivor Breed Pack（#775）只改了 `common` 資料夾的 2 段犬種描述，遊戲實際載入的 `42` 資料夾仍是舊英文，譯文維持不變。

## [42.21.0-1.44.1] - 2026-10-09

### Changed

- **繁中的「派系」統一改稱「陣營」，共 231 項。** 和遊戲本體、其他系列 MOD 用同一個詞：Book Tracker、Dynamic Trading、Bandits NPC（包含「匪徒陣營 1–16」的設定）、Knox Chronicles、Knox Survivors、CSR、Project A-Life、Roaming Survivors 等。簡中維持如一漢化組的原文。
  > 技術要點：`sources/ch` 176 鍵（190 處）、`own_translations.json` 的 ch 55 鍵（65 處）、`mod_names_zh.json` 摘要 2 處（重跑 manifest 更新 SUPPORTED_MODS.md）。依 EN 分類：Faction 209 鍵（其中 49 鍵沒有歸檔的上游英文，依鍵名與內容判斷）；Bandits 的 Clan 18 鍵，同一個 MOD 的其他設定原本就寫「陣營」，一併改成陣營；unaffiliated 與 Join／Leave them 4 鍵。`sources/terminology.json` 同步本體新增的 replace 規則「派系→陣營」，`lint_ch.py` [E] 自此擋住新出現的「派系」。`Sandbox_DynamicTrading.BanditHouseRoamerEligiblePercent_tooltip` 的 lint 豁免錨點隨新值重算（保留「被選中」的裁決不變）。

## [42.21.0-1.44.0] - 2026-10-08

### Added

- **補齊 12 個 MOD 新增的繁簡中文，共 665 項。** Knox Aquarium（#758，魚缸放置與環形選單、加水與排水、改成乾式棲地養老鼠與家鼠、混養缸與單一物種缸、魚種與體型限制，以及單人遊戲也會出現的測試版工具，376 項）、Extended categories（#747，鍛造、建築、耕作、釣魚、畜牧、金屬、石材、木材等材料的盒裝／捆裝／箱裝分類、各類「/武器」複合分類、文學-書籍／娛樂，以及新的分類細緻度選項囤積者／平衡／精簡，77 項）、Wallpapers and More Paint Options（#743，新的壁紙與裝飾瓷磚、三款踢腳板與雕刻／上漆配方，54 項）、Palm Pilot（#752，PalmPilot 上的西洋棋單人對局與附近玩家的多人對局、邀請與斷線提示、PalmPilot 生成率設定，44 項）、Bloodlust Overwhelming（#755，新的「瞬殺閃現」發作與相關沙盒設定、失控時攻擊或前往 NPC 的設定與角色台詞，36 項）、Roaming Survivors（#759，倖存者上下車的指令、狀態與台詞，24 項）、Dead Magic（#748，新儀式「催生」與儀式手冊、防風雨珠寶附魔、魔法書重新命名，18 項）、Modern Firearms System Community Fix Patch（#753，.30-06 勃朗寧自動步槍彈匣與 M1919 彈鏈、.303 路易士彈盤與製作配方、多款彈匣裝飾件，17 項）、Tikitown & PowerPlant（#744，熬煉豬油與骨脂、過濾油脂的配方與鍋裝產物，9 項）、Playable Minigames（#750，二十一點牌桌字樣、胡桃木棋盤配色、設定頁標題、Wordle 顏色說明，8 項）、Livestock Panel Plus（#754，公雞啼叫已移到獨立 MOD Rooster Crow 的更新通知）、Off-Grid: Solar Power（#756，只能在俯視視角使用的提示）。
  > 技術要點：全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫，新鍵皆以有效 CN 值登記 `ch_review_state`。Knox Aquarium 拆三批平行翻譯並共用譯名表；測試版工具在單人遊戲對所有玩家顯示（`K.betaToolsAllowed` 單人視同管理員），照一般文字翻譯，動物名沿用本體（老鼠／家鼠）。Extended categories 的 69 個分類名依該 MOD 已出貨的各段譯名組字，新出現的段：Blacksmithing 鍛造、Animal Care 畜牧（本體技能名）、Metal 金屬、Stone 石材、Wood 木材、Book 書籍。6 路對抗複核提出 21 條修正、採納 17 條；Knox Aquarium 兩位複核者對同一組詞各自改向對方（Inspect 檢視／查看、Expire 過期／超過時限），統一採「檢視」與「超過時限」（活魚運送時限到期，不是食物過期）。

### Changed

- **依上游英文改值重譯 9 項。** Adaptive Wear System 3 項（#749，批次修復說明改為「重複修復可將完整性恢復至 100%」、最多件數改由第一個參數帶入；撕開床單也會獲得裁縫經驗）、Project Remnants - Logistics, AI & UI Patch 1 項（#757，卸貨提示改為停在安全屋內並選擇「車輛卸貨」）、PZTrainer 2 項（#751，無限彈藥需要的相容補丁改為 B42.21）、Bloodlust Overwhelming 1 項（#755，從死亡暴走恢復時的台詞「好吧.」改為「沒事, 我死不了.」）、Wallpapers and More Paint Options 2 項（#743，棕石與紅白瓷磚的物品名由「瓷磚包」改為「瓷磚」，與同系列一致）。
  > 技術要點：Adaptive Wear System 與 Project Remnants 屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點）；其餘屬 own 層，連 `en` 錨點更新；皆登記 `ch_review_state`。Extended categories 7 項「工具-鍛造/武器-*」（#747）上游只把 Blacksmithing 改成 Blacksmith，譯文不變，只更新 `en` 錨點；As1 衍生的「工具-鍛造」維持並登記已審。

### Removed

- **移除 10 項上游已刪除、MOD 不再使用的原創翻譯。** Livestock Panel Plus 公雞啼叫的 5 項設定（#754，功能已移到獨立 MOD Rooster Crow）、Playable Minigames 的「其他遊戲的預設值」「目前不提供保險」（#750，改由新的設定頁標題與牌桌字樣取代）、Roaming Survivors 的「adminHelp」與「拉到附近 (修正小屋生成點)」（#759）、CleanHotBar 的使用控制器時自動恢復快捷欄（#745）。
  > 技術要點：`sources/en` 全庫與 tracker state 已無任何 owner 定義這些鍵，steamcmd 抓下的現行 Workshop 內容也查無 Lua／script 引用；Roaming Survivors 的鍵是英文原文的雜湊（`IGUI_RNPC_<tHex(英文)>`），另以英文原文搜過 Lua。`ch_review_state` 同步移除。Quality of Life Modpack 的 4 項 Nimble 上限設定（#746）只從 42.20 分支刪除，42.18／42.19 舊分支仍定義並引用，依規則保留；Adaptive Wear System 1 項（#749）屬 As1 衍生層，依同步流程保留。

其餘追蹤單無需另外變更：Wallpapers and More Paint Options 改由翻譯檔提供的 40 個瓷磚、油漆、木器著色劑物品名，與 Knox Aquarium 的 3 個空魚缸物品名本來就已出貨。

## [42.21.0-1.43.0] - 2026-10-08

### Added

- **補齊 8 個 MOD 新增的繁簡中文，共 37 項。** Immersive autoHIDE HUD（#738，切換物品時顯示快捷欄、物品欄與容器同時顯示、保持顯示武器、在車內保持顯示小地圖、其他視窗與面板動畫、暫停時顯示全部，12 項）、Evolving Traits World（#734，翻譯狀態分頁改用 Weblate 後的完成度標題、總行數與說明，7 項）、Kitsune's Crossbow Mod（#741，回收折斷的長／短／木弩箭配方與說明，5 項）、SoapZ（#739，蜂蜜皂、盒裝蜂蜜皂與製作配方，4 項）、Fred's Night Vision Goggles（#736，夜視顏色選項，4 項）、CleanHotBar（#737，使用控制器時顯示／自動恢復快捷欄，2 項）、The Darkness Is Coming 2（#742，防毒面具濾芯消耗速率設定，2 項）、Hemp Roll（#740，自製捲菸紙）。
  > 技術要點：全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫，新鍵皆以有效 CN 值登記 `ch_review_state`。物品名沿用本體譯名（金屬廢料、鋒利燧石片、防毒面具濾芯、捲菸紙）與 SoapZ 既有「盒裝12塊」格式。Evolving Traits World 另有 25 個鍵是每版由 Weblate 重算的翻譯統計數字（`UI_ETW_TranslationStats_*`），上游各語言檔都留空、引擎保留英文檔的現值，翻了反而會把數字凍結在舊版，登記 `untranslatable_keys.json` 不補譯。

### Changed

- **依上游英文改值重譯 2 項。** Evolving Traits World 徵求翻譯維護者的提示改為「詳情請見創意工坊頁面」（#734）；Fred's Night Vision Goggles 的夜視亮度說明拿掉「越綠」（新增了白色夜視，#736）。
  > 技術要點：Evolving Traits World 屬 As1 衍生層，改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點）；Fred's Night Vision Goggles 屬 own 層，連 `en` 錨點更新；兩者皆登記 `ch_review_state`。
- **6 個與其他 MOD 共用的鍵完成裁決，全部維持現值。** CleanHotBar 的彈藥文字高度、武器耐久警告、手持裝備、狀態列高度（與 RE Hotbar、BritaCombinedB42 共用，三方英文只差拼寫、大小寫或 height／size 的說法，#737）；Hemp Roll 與 B42 Horticulture 共用的「錫罐菸斗 (大麻)」「菸斗 (大麻)」（#740）。
  > 技術要點：`owner_conflict_decisions.json` 新增 6 筆 translate，`OWNER_CONFLICTS.md` 重生。

### Removed

- **移除 The Darkness Is Coming 2 上游已刪除的 2 項原創翻譯（#742）。** 沙盒設定「[危險霧氣] 屍體病累積速率」與其說明，上游改為防毒面具濾芯消耗速率。
  > 技術要點：`sources/en` 全庫與 tracker state 已無任何 owner 定義這兩鍵，steamcmd 抓下的現行 Workshop 內容也查無 Lua／script／沙盒選項引用；`ch_review_state` 同步移除。Evolving Traits World（10 項）與 Immersive autoHIDE HUD（6 項 FPS 計數器）的上游刪除鍵屬 As1 衍生層，依同步流程保留。

其餘追蹤單無需另外變更：damnlib（#735）新增的 3 個 Land Rover 輪胎物品名本來就已出貨。

## [42.21.0-1.42.0] - 2026-10-07

### Added

- **補齊 13 個 MOD 新增的繁簡中文，共 895 項。** Bundle Up!（#725，新的獸皮／皮革成捆與大捆、陶器與骨器盒裝、鍛造與石器零件盒裝、香草與作物的箱裝、乾草與纖維的大包，以及對應的打包／拆包配方，522 項）、Stay With Me（#733，同伴的外觀編輯、戰鬥模式，以及依親密程度變化的戰鬥喊話，187 項）、Companion Dogs（#724，獸醫照護的草藥、酊劑與配方、幫狗洗澡與夾除跳蚤、草本免疫 Moodle，80 項）、Extended categories（#722，醫療／紀念品／工具與防具的複合分類，以及建築、清潔、書寫等新分類，58 項）、Backcountry ATV（#732，翻正全地形車、側持槍枝、引擎音量與生成率設定，14 項）、Dead Magic（#723，快速施法欄位與按鍵設定，12 項）、Neat Lockpicking（#729，撬棍小遊戲按鍵、耐力消耗與彈子阻力設定，7 項）、Off-Grid: Solar Power（#731，一鍵關燈的結果提示，6 項）、Home Brewing（#728，4 項）、Immersive Searching（#727，2 項）、CleanUI（#718）、The Best Lockpicking（#719）、Global Storage SiK（#726）各 1 項。
  > 技術要點：CleanUI 是 own 目錄（CN 寫 own 目錄、CH 寫 `sources/ch`），其餘 894 項落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫，新鍵皆以有效 CN 值登記 `ch_review_state`。Bundle Up! 的 512 個物品名依 MOD 配方 itemMapper 解出內容物，以「容器前綴＋內容物名稱」組字：Box 盒裝、Carton 箱裝、Case 大箱裝、Crate 板條箱裝、Bundle 成捆、Large Bundle 大捆，繩子／床單繩後綴沿用已出貨慣例；新出現的 Bale 定為「大包」（本 MOD 已用「捆包」稱 bundle）。內容物繁中取家族本體翻譯包 LangFor42 的譯名（本體官方繁中有「土豆」「西蘭花」、把車前草譯成「芭蕉」等），簡中取本體官方簡中。Extended categories 的複合分類沿用該 MOD 已出貨的各段譯名組字。2 路翻譯加主代理組字後經 Codex、Grok 4 路對抗複核，24 條修正提議採納 23 條（Stay With Me 的 It got you 依已出貨用語改為「傷到你了」、破門喊話不寫死是門、One more hit 與 One more 分開譯；撬棍的 stamina drain 照本體「耐力」；Pack Seed Packets in Box 補上「裝入」以免讀成「種子包裝盒」；Extended categories 的 Writing 簡中對齊已出貨的「写作」），退回 1 條（I'll go to them 是對應「去對付它們」模式的回應，保留「對付」）。Backcountry ATV 的 quad 統一用已出貨載具名「多用途全地形車」的「全地形車」。

### Changed

- **依上游英文改值重譯 76 項。** Bundle Up! 60 項（種子小袋改為「盒裝X種子包」55 項，以及對應的打包／拆包配方與 3 項沙盒設定，#725）；Take A Bath And Shower 10 項 Moodle 說明（上游由第一人稱改為第二人稱，「我」改為「你」，#721）；Companion Dogs 2 項（哈士奇品種說明依現行英文重寫、爪子受傷機率預設改為 0.4% 並補上戰鬥等級遞減說明，#724）；Livestock Panel Plus 2 項（啼叫音量設為 0 可只讓自己聽不到、多人遊戲由伺服器決定啼叫時機，#730）；Neat Lockpicking 1 項（撬棍小遊戲改顯示自訂按鍵，#729）；Off-Grid: Solar Power 1 項（備用發電機轉換說明，#731）。
  > 技術要點：own 層 64 鍵連 `en` 錨點更新；As1 衍生層 12 鍵改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點），皆登記 `ch_review_state`。Take A Bath And Shower 另有 6 項上游只把 I 改成 You、譯文本來就沒寫主詞，維持現值並登記已審；40 項上游改成佔位字 Not Used（該 Moodle 等級不會顯示），維持現值。
- **7 個與其他 MOD 共用的鍵完成裁決，其中 6 項改為對每個 MOD 都成立的譯名。** 拆汽水包配方由「拆包蘇打水」改為「拆包汽水」（Liel's Drinks 與 Bundle Up!，Soda 是汽水而非碳酸水）；PZK 的 SWAT 箱式貨車在 Small Town First Responders 改名為一般的 Franklin Box Van，繁中拿掉「特警版」；四個撬鎖 MOD 共用的撬鎖技能說明拿掉只屬 Neat Lockpicking 的小遊戲與折斷機率，回到「玩家在沒有鑰匙的情況下, 強行撬鎖的熟練程度」；Neat Lockpicking 與附加包 Lockpicking Master 共用的自製撬鎖工具、撬鎖工具、撬鎖雜誌說明，拿掉只屬一方的材料與構造細節。耐儲食物分類維持「食物: 不易腐壞」。
  > 技術要點：`owner_conflict_decisions.json` 新增 7 筆 translate；改值的鍵改 `sources/ch`，CN 偏離 As1 者走 `cn_overrides`（撬鎖技能說明撤掉舊 override、回到 As1 原譯），皆登記 `ch_review_state`；`OWNER_CONFLICTS.md` 重生。Lockpicking Master 在同一分支的 `Tooltip.json` 與死檔 `UI_EN.txt` 寫了不同英文，prep 的 census 取到死檔值，裁決改以執行期 `Tooltip.json` 的英文判斷。

### Removed

- **移除 2 項上游已刪除、所有 MOD 都不再使用的原創翻譯。** Extended categories 的「配飾-上身/園藝」（上游改為「園藝/配飾-上身」，新鍵已補）；Companion Dogs 的「治療中: %1」（改為帶痊癒時間的新提示）。Extended categories 會用「這個分類有沒有翻譯」決定要不要再細分，殘留的舊鍵會讓中文玩家多出英文玩家沒有的分類。
  > 技術要點：以 `sources/en` 全庫與 tracker state 確認沒有任何 owner 仍定義這兩鍵，並對 steamcmd 抓下的現行 Workshop 內容查 Lua／script 引用（Companion Dogs 只剩 `IGUI_PD_VetRow_courseCure`）；`ch_review_state` 同步移除。As1 衍生層的上游刪除鍵（Small Town First Responders 90 個物品名，#720）依同步流程保留。

### Fixed

- **修正 Stay With Me 的同伴說話時頭頂不顯示對話（#733 玩家回報）。** 這個 MOD 拿翻譯鍵 `IGUI_NotAlone_OverheadCyrillic` 當開關：台詞或名字含英文以外的字元時，只有這個鍵是 1 才會顯示在頭頂。本包原本照英文寫 0，所以中文玩家的同伴回應都不顯示，取的中文名字也會被換回預設名；現在改為 1，與西班牙文、義大利文、俄文翻譯相同。
  > 技術要點：`own_translations.json` 該鍵 ch／cn 改為 `"1"`（`en` 錨點維持上游 `"0"`），`_note` 記下機制（`BridgeData.overheadOk()`），登記 `ch_review_state`。own 層值為純數字或 yes／no／on／off 的 122 鍵逐一看過，其餘是顯示用文字、數值選項或上游檔頭標記，沒看到其他同類旗標。

## [42.21.0-1.41.0] - 2026-10-05

### Added

- **補齊 12 個 MOD 新增的繁簡中文，共 866 項。** Extraction Mode（#715，車庫的車輛／拖車部署與收回、PvP 部署小隊、藏身點住戶與訪客邀請、以物易物服務與交易物品，396 項）、Willowbrook Bastion!（#704，本批起整包收錄：大夏龍雀、漢環首刀、苗刀等中式冷兵器與招式說明、21 式戰術裝備、消音器、鍛造配方與沙盒設定，142 項）、Wounds Overhaul（#713，心搏停止與電擊器、取出子彈與修剪傷口小遊戲、昏厥、依體重計算血量，83 項）、The Butcher's Table（#711，肝、心、腎、牛肚、舌等內臟料理，以及肉凍、骨頭湯、俄式鹽漬豬油等配方，58 項）、Try Before You Wear（#716，試穿預覽的舒適度、行動力、姿勢與重設選項，58 項）、Extended categories（#707，改版後的盒裝／箱裝分類與飲品、乳製品等新分類，55 項）、Snake's ModPack（#717，可攀爬梯子的右鍵選單、彈藥製造的背心與背包、地圖彩蛋鑰匙卡，34 項）、Cone Vision Outline（#708，17 項沙盒設定）、Sauce Tooltips（#710，鑰匙可開啟的房間與位置提示，9 項）、PhunZones 2（#709，區域內 6 種變異體的生成率與說明，7 項）、VorpallySauced（#706，抹除彈匣上的「悸動」銘印，5 項）、Smart Radial Menu（#705，一鍵關閉所有響鈴鬧鐘，2 項）。
  > 技術要點：Willowbrook Bastion! 是 own 目錄，使用者 2026-10-05 核准由地圖選單擴大為整包；作者自附簡中，比照 2026-10-04 裁定標 `cn_source: upstream`，CN 逐字照抄上游 `Translate/CN` 寫進 own 目錄，CH 以作者簡中為主、EN 為輔寫進 `sources/ch`。其餘 724 項落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫。新鍵皆以有效 CN 值登記 `ch_review_state`。6 路翻譯後經 Codex、Grok 6 路對抗複核，45 條修正提議採納 41 條（Extraction Mode 的 extraction transaction 是撤離作業而非交易、server authority 是「由伺服器執行」而非權限、owner unavailable 是無法取得車主身分；Willowbrook 戰術棒球帽補上「帽簷朝前」、[天道] 補上不會被處決、容器掉落開關控制的是武器不是容器；The Butcher's Table 的 Aspic (Pot) 依內容物在前寫成「肉凍 (蒸煮鍋)」、Forged Pot 照本體「粗製蒸煮鍋」；Wounds Overhaul 的 ripped sheets 照本體「碎布」等），退回 4 條（Willowbrook 頭盔與帽子沿用作者的「星空迷彩」、停用前綴沿用作者與英文的「灰燼使者」、交易清單照上游英文寫醫用酒精、台灣「以下／以上」本就含本數）。lint 另抓出 registration 誤用「登錄」、「查看」「點擊」共 10 項改為「登記」「檢視」「點選」；client 的「用戶端」登記 lint 豁免。Try Before You Wear 有 1 鍵的 `UI.json` 與 `UI_EN.txt` 只差引號跳脫，prep 取到 `.txt` 值，`en` 錨點改為執行期 json 值。

### Changed

- **依上游英文改值重譯 14 項。** Snake's ModPack 4 項地圖彩蛋獎勵畫面（上游由西班牙文改為英文，物品名對齊為「邪教徒鐮刀」「獻祭匕首」，#717）；Extraction Mode 2 項交易物品（肥皂與維他命改為整瓶清潔劑與醫用酒精，#715）；Wounds Overhaul 2 項（傷口面板改顯示剩餘血量、手動縫合設定改名為縫合小遊戲，#713）；Plysken Attachments Reborn 2 項小型容器掛載欄位補上可掛的袋子、用品包、收納盒（#712）；Smart Radial Menu 3 項（裝填／卸彈改用本體用語「清空彈匣」，補上簡中原本漏譯的子選單與排入佇列，#705）；Try Before You Wear 1 項手把按鍵提示補上款式與選項鍵（#716）。
  > 技術要點：own 層 6 鍵連 `en` 錨點更新，`own_anchor_drift` 6→0；As1 衍生層 8 鍵改 `sources/ch`，其中 7 鍵 CN 走 `cn_overrides`（帶 `as1_value` 錨點），皆登記 `ch_review_state`。The Butcher's Table 的 Dry Chicken 與 Smart Radial Menu 另 2 項上游只改字或標點，現行譯文不變，同樣登記已審。
- **The Butcher's Table 的「蕎麥 (鍛造平底鍋)」改為「蕎麥 (粗製蒸煮鍋)」。** Forged Pot 是本體的粗製蒸煮鍋，原譯連鍋具都譯錯；現在與本批新增的「肉凍 (粗製蒸煮鍋)」一致。
  > 技術要點：As1 衍生層 1 鍵改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點），登記 `ch_review_state`。
- **2 個與其他 MOD 共用的鍵完成裁決，譯名不變。** Extended categories 刪掉自己的「槍托」分類後，其餘 8 個 MOD 的英文都沒變，維持「武器配件-槍托」；The Butcher's Table 的 Dry Fish Fillet 與 Food Drying 的 Dry Fish 都是風乾魚肉的配方，維持「風乾魚肉」。
  > 技術要點：`owner_conflict_decisions.json` 重簽 `IG_UI|IGUI_ItemCat_Stock`、新增 `Recipes|DryFish`（translate），`OWNER_CONFLICTS.md` 重生。

### Removed

- **移除 92 項上游已刪除、所有 MOD 都不再使用的原創翻譯。** Extraction Mode 63 項（改版前的車庫提示、送貨容器與撤離訊息、暖氣目標溫度設定等）、Extended categories 29 項（舊的彈殼材料盒裝／箱裝分類、敲製石器的武器複合分類，以及弓、彈鼓、小飾品、對講機分類）。Extended categories 會用「這個分類有沒有翻譯」決定要不要再細分，殘留的舊譯名會讓中文玩家多出英文玩家沒有的分類，這次一併消除。
  > 技術要點：以 `sources/en` 全庫與 tracker state 確認沒有任何 owner 仍定義這些鍵，並對 steamcmd 抓下的現行 Workshop 內容查 Lua／script 引用，含動態組鍵（Extraction Mode 的 `IGUI_ExtractionMode_Barter_` 組字、Extended categories 的 `CAEC_Utils.isKnownCategory` 以 `getTextOrNull` 探測分類）；`ch_review_state` 同步移除 19 筆。As1 衍生層的上游刪除鍵（Extended categories 137、Extraction Mode 46、Try Before You Wear 1）依同步流程保留。

其餘追蹤單無需另外變更：Modern Firearms System Community Fix Patch（#714）新增的 5 個拆解與修理包配方本來就已出貨；Herbalist（#703）的 NoBiofuel 版把配方分類鍵改回已出貨的 `IGUI_CraftCategory_Herbalist`，舊鍵與「玉米餅 (未烹飪)」仍由主版 Herbalist 使用，保留。

## [42.21.0-1.40.0] - 2026-10-04

### Added

- **95 張 MOD 地圖的地圖選單標題與說明改顯示繁中／簡中。** 開新遊戲選世界、選出生點時，地圖名稱與介紹不再是英文，例如 Mount Crow City 顯示「烏鴉山市 (原版)」、Greenport 顯示「肯塔基州, 綠港」。涵蓋小地圖支援清單上新收錄的 69 個地圖 MOD（77 張地圖：Atlanta、Coryerdon、Daisy County、Greenport、Kingsmouth North、Nellis Air Force Base、Vila Z、唐人街、銀杉谷等），另補已支援的 SecretZ 15 張據點、提基鎮、浣熊市與泰勒斯維爾。作者原本就附簡中的 12 個 MOD，簡中沿用作者原文、繁中依作者簡中翻譯。地圖英文名是佔位字（如 MyMap、空白）或遊戲讀不到的舊格式時，改用地圖本名。只翻地圖選單文字，這些 MOD 的物品等其他文字不在本次範圍。
  > 技術要點：own lane 新增 69 個目錄（`origin: own`；作者自附簡中者標 `cn_source: upstream`，CN 逐字照抄上游 `Translate/CN`）共 77 檔 147 鍵；已在名冊的 As1 衍生 MOD 共 18 張地圖 36 鍵落 `own_translations.json`；全數登記 `ch_review_state`。英文取自 map.info；map.info 寫 `See media/lua/shared/Translate/EN/<資料夾>/title.txt` 的 6 張（B42 不讀這種 B41 舊格式，英文玩家看到的是那串路徑），改取 `title.txt`／`description.txt` 內容。名冊登記後 `backfill-en` 補齊 EN 證據，69 個 MOD 的 EN 鍵與 As1 譯文零交集，不影響 split 歸屬。tracker 不抽 map.info，作者改地圖標題或說明不會開「可能過時」issue。`apply_translations.py` 的本體碰撞檢查與 `build_mod.own_anchor_drift` 的過時比對，對 `title`／`description` 改為只比同檔名（同 split、verify [12]）：舊寫法按裸鍵名比，前者擋下全部地圖鍵、後者把 36 鍵誤報成過時；`test_own_anchor_drift.py` 補情境（舊實作會失敗）。未收：Path of Zenith（上游 EN JSON 含未逸出的換行，`backfill-en` 拒收）、EchoCreek MilitaryBase 與 Atlanta Safe Zone（地圖資料夾名含非 ASCII 字元）。
- **補齊 15 個 MOD 新增的繁簡中文，共 377 項。** Evolving Traits World（#686，新增「酗酒者」特質的戒斷 Moodle、輕／中／重度與沙盒機率設定，以及取代「沙發馬鈴薯」的「討厭健身房」特質，83 項）、Gore's SVU4 Core（#697，點火鎖芯、渦輪增壓器、中冷器等 12 種引擎零件與製作配方、車窗與輪胎配方、7 色汽車噴漆，81 項）、ClothesBox Redux（#683，迷彩服、背心、包款等服裝，78 項）、Knox Buildworks（#700，側欄分類、放大鏡預覽、規劃模式的物資與構件等介面，56 項）、Smart Animal Waste（#702，16 項）、Legendary Naginata（#693，12 項）、CD: Survivor Breed Pack（#699，大麥町犬與同伴加成，12 項）、Modern Firearms System Community Fix Patch（#701，BAR 與 ARX200 的彈匣等，10 項）、PhunZones 2（#696，8 項）、True Moozic（#694，5 項）、Vehicle Military Zones（#690，4 項）、The Best Lockpicking（#691，4 項）、Legendary Katana Wakizashi（#695，4 項）、[B42] Sandbox Options（#689，2 項）、[MT] Tactical Bags（#692，左右兩款武器槍套，2 項）。
  > 技術要點：Smart Animal Waste 是 own 目錄（CN 寫 own 目錄、CH 寫 `sources/ch`），其餘全數落 `own_translations.json`；ch／cn 逐鍵對照 EN 直寫，新鍵皆以有效 CN 值登記 `ch_review_state`。5 路翻譯後經 Codex、Grok 2 路對抗複核，28 條修正提議採納 15 條（Knox 指南的 next game update 是下一輪遊戲迴圈而非版本更新、物資說明的 access 不是權限、MFS 的 BAR 沿用已出貨的「勃朗寧自動步槍」、ClothesBox 兩件迷彩長褲的簡中對齊官方「军用长裤 (沙漠迷彩)」格式等），退回 13 條（薙刀修復配方的 Sheet Metal 沿用同系列「金屬板」、新英文已拿掉 Beretta 的 ARX200 彈匣不補廠牌、簡中「大麦町犬」本為大陸通用名）。

### Changed

- **依上游英文改值重譯 93 項。** Gore's SVU4 Core 35 項沙盒設定說明（裝甲吸收比例、耐久與重量倍率、隨機裝甲生成機率等整段改寫）與 7 項物品（噴漆改為「汽車噴漆 (紅)」格式、車身包膜捲、工業流體小型儲槽改為只收汽油與淨水，#697）；Knox Buildworks 19 項介面與指南（#700）；Smart Animal Waste 16 項（#702）；Evolving Traits World 7 項（「沙發馬鈴薯」改為「討厭健身房」、健身狂說明補上伏地挺身與波比跳，#686）；ClothesBox Redux 4 項服裝名（#683）；Responsive Pivoting 2 項（#687）；Tripping Zombies 1 項（布偶物理需開啟「啟用物理受擊反應」、多人需搭配 Ragdolls in Multiplayer，#698）；PhunZones 2 1 項（#696）；Modern Firearms System Community Fix Patch 1 項彈鼓配方（#701）。
  > 技術要點：own 層 22 鍵連 `en` 錨點更新（其中 ClothesBox 3 鍵上游只改拼字或大小寫，只更新錨點），As1 衍生層 58 鍵改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點），Smart Animal Waste 16 鍵改 own 目錄 CN＋`sources/ch`，皆登記 `ch_review_state`；`own_anchor_drift` 由 22 筆歸零。Smart Animal Waste 另有 36 鍵上游只改標點、大小寫或單複數，現行譯文不變。
- **12 個與其他 MOD 共用的鍵完成裁決，其中 5 項改為對每個 MOD 都成立的譯名。** 隨身聽說明不再寫 Sony（各 MOD 刻意用 Sany／Zony 仿名，Talis New Music 則是另一段說明），改為「可攜式磁帶播放器」；車內音樂選項改為「磁帶播放器」（簡中原為「磁带录音机」）；Escape from Kentucky 與 MFS 社群修正版的 7.62 彈鼓口徑不同，改為「7.62mm 100 發彈鼓」；M240 彈鏈盒與其配方拿掉單方的 M240／NATO 標示。其餘 7 項確認沿用（褲管塞入／拉出、製作奶油、解除短接、連接揚聲器、插入磁帶／唱片）。
  > 技術要點：`owner_conflict_decisions.json` 新增 12 筆 translate；改值的 5 鍵改 `sources/ch`＋`cn_overrides` 並登記 `ch_review_state`；`OWNER_CONFLICTS.md` 重生。

### Removed

- **移除 45 項上游已刪除、所有 MOD 都不再使用的原創翻譯。** Gore's SVU4 Core 31 項（舊的消音器與引擎零件配方、舊零件製作沙盒設定）、Evolving Traits World 9 項（沙發馬鈴薯的沙盒設定與說明）、Smart Animal Waste 4 項、[MT] Tactical Bags 1 項（武器槍套改為左右兩款）。沙發馬鈴薯的特質名稱仍被 Evolving Traits World 遷移用的舊特質引用，保留。
  > 技術要點：以 `sources/en` 全庫與 tracker state 確認沒有任何 owner 仍定義這些鍵，並對 steamcmd 抓下的現行 Workshop 內容 grep Lua／script 確認無引用；`ch_review_state` 同步移除。保留的 `UI_trait_CouchPotato` 由 `42.19/media/scripts/ETW_Traits.txt` 的 `ETW:CouchPotato` 以 UIName／UIDescription 引用，理由記在該鍵 `_note`。As1 衍生層的上游刪除鍵（Gore's SVU4 Core 122、Legendary Naginata 6、Herbalist 1、Tactical Bags 1）依同步流程保留。

其餘追蹤單無需另外變更：Herbalist（#685）把配方分類鍵改名為已出貨的 `IGUI_CraftingCategories_Herbalist`，其餘鍵只換了來源檔；Totally's NATO（#688）只把 9 頂貝雷帽搬到另一個 script 檔，英文不變。

## [42.21.0-1.39.0] - 2026-10-03

### Added

- **補齊 18 個 MOD 新增的繁簡中文，共 3,384 項。** Read Your Manga（#662，新收錄的 33 部漫畫共 1,848 冊，如《SPY×FAMILY 間諜家家酒》《BLUE LOCK 藍色監獄》《灌籃高手》《第一神拳》《哆啦A夢》，另有 2 個漫畫生成器物品）、Till Death Do Us Part - Marriage Companion（#678，家庭與育兒、嬰兒照護、醫療照護、指甲 Moodle、配偶互動選單與大量沙盒設定，1,080 項）、Dead Magic（#674，每個法術與儀式的開關及耐力／疲勞消耗設定，206 項）、HydeCo. Clay（#668，陶瓷動物擺飾與泥漿鑄模配方，82 項）、Legendary Tactical Weapons（#675，改版後的生成設定與刀劍收納箱，54 項）、Modern Firearms System Community Fix Patch（#680，新彈匣、裝飾彈匣與零件改裝配方，46 項）、W900 Semi-Truck（#665，9 項）、Totally's NATO and Commonwealth Firearms（#663，特種部隊貝雷帽等，9 項）、Legendary Satchel（#670，8 項）、Legendary Fanny Pack（#669，8 項）、HydeCo. Unlimited Cars（#666，8 項）、El Eternauta（#676，Favalli 潛水面罩與服裝說明，5 項）、末日鎮屍錄（#682，強化度化殘魂，4 項）、GaelGunStore（#671，4 項）、Livestock Panel Plus（#681，公雞啼叫音量，3 項）、Extended categories（#672，3 項）、Fred's Night Vision Goggles（#664，3 項）、Hold Crouch to Sit（#679，2 項）。
  > 技術要點：除末日鎮屍錄外全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫（cn 不經簡繁轉換），新鍵皆以有效 CN 值登記 `ch_review_state`。末日鎮屍錄依 `cn_source: upstream` 把簡中逐字照抄上游 `Translate/CN` 進 own 目錄、繁中以作者簡中為主直寫進 `sources/ch`。7 路翻譯後經 Codex、Grok 8 路對抗複核，43 條修正提議採納 34 條（隱私卡片、同伴等 Marriage Companion 用語統一；嬰兒背帶是穿戴物不是提籃；特種部隊群；El Eternauta 的濾芯；瞄具「柔化」視野等）。漫畫書名逐部查證台灣代理與大陸官方譯名，冊名格式見下方 Changed；《神樂缽》依 lint 異體字規則用「缽」。Legendary Satchel／Fanny Pack／Tactical Weapons 的新生成設定比照已出貨的 Legendary Backpack／Cap／Duffelbag 句型。

### Changed

- **依上游英文改值重譯 90 項。** Marriage Companion 82 項沙盒設定（對話文字大小改為百分比選項、主控台訊息抑制說明、休閒活動頻率、「家庭與育兒」「關係弧線」分類前綴等，#678）；HydeCo. Unlimited Cars 3 項自訂預設說明補上原版數值對照（#666）；Read Your Manga 的沙盒頁名改為 MOD 名、「符合世界觀」選項拿掉 1993 年前的限定（#662）；Totally's NATO 的兩件 CAF OG 107 綠色衣褲（#663）；GaelGunStore 的瞄具畫面開關說明（#671）。
  > 技術要點：own 層 85 鍵連同 `en` 錨點更新，As1 衍生層 5 鍵改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點），皆登記 `ch_review_state`；build 的 `own_anchor_drift` 由 81 筆歸零。其中 4 鍵上游 `Sandbox.json` 已改字、同分支的 `Sandbox_EN.txt` 仍是舊文，舊版 `own_anchor_drift` 因而漏報，當時以 census 新舊比對補抓（檢查本身的修正見下一條）。
- **原創翻譯的過時檢查改為只比遊戲實際載入的英文。** 同一 MOD 同時有 `.json` 與舊的 `_EN.txt` 時，舊 `.txt` 不再讓上游改過字的鍵被當成最新。修正後再抓出 Marriage Companion 4 項沙盒設定（家庭與育兒、關係弧線分類下的同名選項）依新英文重譯；Helicopter Event Expansion Framework 4 項（上游只把 `%` 寫成 `%%`）與 Arcadia 丙烷罐 3 項只更新英文錨點。Arcadia 的譯文刻意沿用較新的 `UI_EN.txt`（通用丙烷車、噴槍不能供應丙烷），理由記在該鍵 `_note`。
  > 技術要點：`build_mod.own_anchor_drift` 逐 owner 只取執行期勝出來源：可載入 json > script DisplayName > 死檔（`*_EN.txt`、非白名單檔名、B41 `ItemName_` 前綴鍵），同級時版本夾蓋過 `common`，優先序沿用 `prep_mod_strings._src_rank`；跨 owner 仍是任一相符即算最新。`test_own_anchor_drift.py` 補 4 組情境（舊實作在新情境下失敗）。
- **105 個與其他 MOD 共用的鍵完成裁決：104 項採用（或確認沿用）對每個 MOD 都成立的譯名，1 項改為不出貨中文。**
  - Modern Firearms System 原版與社群修正版共用的 76 鍵：修正版本批把 M7 改稱 Battle Rifle、308ClipU 改稱 7.62x39 AK 彈匣、56S 改稱 SKS，譯名改為兩版共通的「M7 步槍」「7.62mm 30 發彈匣」「北方工業 56 式半自動步槍」；彈匣／彈鼓模式切換配方註明「部分版本需先卸下所有配件」；原版誤寫成 .338 的 5 發彈匣配方依兩版實際產物改為 .44 馬格南；下掛榴彈配方不再與 40mm 高爆榴彈撞名；背包系列改用原作者的型號與名稱，鋼鞭拿掉兩版互斥的外形詞。御林長刀的攜行件原版稱刀鞘、修正版稱背帶，找不到共通說法，改為不出貨，兩版各自顯示作者的名稱。
  - GaelGunStore 與 Brita、Rain's、Totally's 槍械共用的 21 個槍械與彈藥物品名：拿掉只屬單方的廠牌或細節（AK5C、L85、P90 彈匣），M9A3 依本包「廠牌＋型號＋種類」慣例補上貝瑞塔，其餘確認現譯成立。
  - Marriage Companion 與其醫療框架子模組共用的 7 個醫療選單與藥品說明，改為兩邊共通的寫法；Extended categories、Global Storage SiK、QoL Compendium 的「食物-易腐爛」分類確認沿用。
  > 技術要點：`owner_conflict_decisions.json` 新增 105 筆（translate 104、unship 1，`unshipped_keys.json` 同步以 `owner_signature` 雙向背書）；census 簽名寫入前以既有 1,341 筆已裁決鍵自檢全數相符。改值的 34 鍵：As1 衍生層改 `sources/ch`＋`cn_overrides`，own 層連 `_note` 更新，皆登記 `ch_review_state`；`OWNER_CONFLICTS.md` 重生。
- **Read Your Manga 兩部漫畫的繁中書名統一**：《RE：從零開始的異世界生活 第三章：零之真實》有 11 冊殘留半翻英文的舊譯，《銃夢：LAST ORDER 最後的任務》有 13 冊用了另一個書名，改成與同系列其他冊一致。
- **Read Your Manga 全部 7,622 冊的冊名拿掉「(大)」「(小)」。** 每一冊都有兩個物品：同一本漫畫平放或立放（物品右鍵選單可切換），不是大小兩種版本；原本的標示會在切換擺法時讓書名跟著變，英文原名與作者的簡中翻譯也都不區分。現在兩種擺法都顯示「《書名》第 N 卷」。
  > 技術要點：`_l`／`_s` 由 `ModelSwapper.lua` 的 Set Sideways／Set Upright 互換物品類型。As1 衍生層 5,774 鍵以 `cn_overrides.json`（帶 `as1_value` 錨點）＋`sources/ch` 拿掉後綴，own 層新收的 1,848 冊直接改 `own_translations.json`，皆登記 `ch_review_state`。

其餘追蹤單無需另外變更：Metro 2033 Universal Charger（#677）只把 MOD 資料夾改名，鍵與英文不變；Drink Smart（#667）只把全形百分號改成 `%%`，現行譯文早已是 `%%`；Read Your Manga 其餘 838 冊只是書名的空白與標點變動。Legendary Tactical Weapons／Satchel／Fanny Pack、El Eternauta、Read Your Manga 上游刪除的舊沙盒與物品鍵屬 As1 衍生層，依同步流程保留。

## [42.21.0-1.38.0] - 2026-10-02

### Added

- **補齊 16 個 MOD 新增的繁簡中文，共 496 項。** RPG Inventory（#660，外觀設定、分頁、容器規則與控制器操作說明，114 項）、Auto All（#655，自動農耕／釣魚選項、停止原因與沙盒設定，108 項）、Roaming Survivors（#659，上游整批改寫的 NPC 對話與陣營介紹，60 項）、Casualties Undead（#661，截肢者用牙齒啃下廢木材、再用布膠帶綁出簡易義肢的小遊戲與對應物品、配方，49 項）、Legendary Professions and Traits（#648，各職業與特質的點數花費設定，39 項）、Guns of 93（#644，左輪手槍握把、扳機零件、消音器與雷明頓 7400 步槍等，38 項）、PhunMart 2（#651，20 項）、Military Backpack（#658，四色軍用露營背包與配方，12 項）、PhunZones 2（#649，A-Life NPC、地圖邊框／填色與殭屍生成處理選項，11 項）、Legendary Cap（#645，10 項）、Arcadia Refillable Propane Tanks（#656，9 項）、Knox Survivors（#652，8 項）、Legendary Duffelbag（#646，8 項）、Dead Magic（#650，4 項）、Take A Bath And Shower（#647，3 項）、'70 Chevelle（#653，側儲物箱，3 項）。
  > 技術要點：全數落 `own_translations.json`，ch／cn 逐鍵對照 EN 直寫（cn 不經簡繁轉換），新鍵皆以有效 CN 值登記 `ch_review_state`。7 路翻譯後經 Codex、Grok 4 路對抗複核採納 26 條修正：RPG Inventory 的 Context 統一為本體「右鍵選單」、Roaming Survivors 時間詞 `%3` 移到句首、Ruger Security-Six 的簡中零件名對齊主物品「鲁格治安六」、Legendary Cap 的 Flashlight 不再譯成頭燈、'70 Chevelle 的 Side Storage 對齊同系列「側儲物箱」等（Grok 有 2 條的繁中誤用「幸存者」，改回「倖存者」後採納）。Arcadia 的 `UI.json` 與 `UI_EN.txt` 不同步，依 census 取 `.txt` 新文，與 Lua 現行同時支援 Filibuster 與 F700 卡車一致。

### Changed

- **依上游英文改值重譯 24 項。** Casualties Undead 四肢截肢特質說明補上新玩法（#661）；RPG Inventory 5 項容器規則說明（#660）；Knox Survivors 9 項沙盒設定：同伴與命令頁、配偶繼承、實驗性 NPC 駕駛、右鍵命令選單、舊版工具櫃（#652）；RadArchery 的存檔破壞警告改為「此版停止更新、新版另開 Workshop 項目」公告（#654）；PhunZones 2 的 PVP 說明補上關閉時爆裂物與火焰失效（#649）；Arcadia 丙烷罐提示不再限定 Filibuster 卡車（#656）；Military Backpack 沙盒的容量與減重標題加上背包名（#658）；Project Exile 衣物祝福改為只減少戰鬥速度懲罰（#657）；PhunMart 2 的管理按鈕與遊玩時間里程碑說明（#651）。Guns of 93 的鹿角握把只是上游修正拼字，譯文不變（#644）。
  > 技術要點：own 層 19 鍵連同 `en` 錨點更新（`Base.ColtStagGrip` 只更新錨點）；As1 衍生層 5 鍵改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點），皆登記 `ch_review_state`。build 的 `own_anchor_drift` 由 18 筆歸零。
- **36 個與其他 MOD 共用的鍵完成裁決：29 項採用（或確認沿用）對每個 MOD 都成立的譯名，7 項改為不出貨中文。**
  - Guns of 93 與 Brita、Rain's、Totally's、Better Vanilla Firearms 共用的槍彈名：柯爾特 9mm 衝鋒槍彈匣不再寫死 635 型與 32 發，彈藥袋說明拿掉只屬 Guns of 93 的「需要螺絲起子」，其餘 12 項確認現譯成立。.223／.308 彈鏈（Brita 同代號是盒式彈匣）與刺刀說明（Guns of 93 可按 Z 切換，Brita 不支援刺擊模式）改為不出貨，兩邊各自顯示自己的英文。
  - PhunZones 舊版與 PhunZones 2 共用的區域設定：殭屍、土匪欄位標籤改為「殭屍」「土匪」（舊版是勾選允許、2 代是下拉選單），區域檢查間隔與小工具說明改為兩版共通的寫法。「不提示」開關與其說明（兩版勾選方向相反）、殭屍與土匪設定的說明（2 代改成下拉選單後已無共通說法）改為不出貨：PhunZones 2 顯示上游英文，舊版的這 4 個鍵會顯示代號。
  - 射箭技能說明拿掉只屬 RadArchery 的「延長有效射程」；Auto All 的負重受傷停止訊息拿掉 BETA 版沒有的「健康值下限」提示。
  > 技術要點：`owner_conflict_decisions.json` 新增 36 筆（translate 29、unship 7），unship 的 7 鍵同步登記 `unshipped_keys.json`（`owner_signature` 雙向背書）；census 簽名寫入前以既有 1,305 筆已裁決鍵自檢全數相符。改值的 9 鍵屬 As1 衍生層，CH 改 `sources/ch`、CN 改 `cn_overrides`（`UI_AA_stop_hurt` 回到 As1 原值，移除舊 override），皆登記 `ch_review_state`；`OWNER_CONFLICTS.md` 重生。
- **Casualties Undead 繁中的「假肢」統一為台灣用語「義肢」**（36 項，含物品、技能與特質名），與這次新增的簡易義肢字串一致。
- **Knox Survivors 沙盒分頁標題的分隔符號統一**：繁中 5 個舊標題的「－」改為「諾克斯倖存者 - …」，與新增的 3 個分頁一致；簡中 2 項改回 As1 的「诺克斯幸存者-…」寫法。

### Removed

- **移除上游已刪除的 63 個原創翻譯鍵**：Roaming Survivors 改寫對話後失效的 61 個舊台詞鍵（#659），以及 Knox Survivors 移除的自動化 QA 測試選項與說明（#652）。全庫已無其他 MOD 定義這些鍵，`ch_review_state` 登記一併移除。

其餘追蹤單無需另外變更：93 款雪佛蘭薩博班（#643）與 '67 Commando（#642）只是把檔案移到 42.20 版本夾，內容不變，車名與配方都已有中文。Legendary Duffelbag、Legendary Cap 改名前的沙盒鍵（17 項）與 Guns of 93 移除的 5 個鍵屬 As1 衍生層，依同步流程保留。

## [42.21.0-1.37.0] - 2026-10-02

### Added

- **同步如一漢化組 v3.10.1，新增約 7,000 項繁中翻譯。** As1 這版新收錄大批 MOD（Knoxbound、Project Exile、Project A-Life、Industrial Revolution、Jeeves Claims、Super Zed Plus、Companion Dogs Squad、Pinoy Survival Foods、MWP Weapons 等），簡中逐字沿用 As1，繁中逐鍵對照上游英文直譯（#638）。
  > 技術要點：`sources/snapshot.json` 重釘 v3.10.1（Change Notes `<p id>` 1790847334、`source_tree` 42.21）；split 後 CN 唯一鍵 149,121、證據歸屬 95.4%。worklist 7,004 鍵由 29 批翻譯落 `sources/ch` 並登記 `ch_review_state`，token 不符的 100 鍵重譯；再經 12 路 Codex／Grok 對抗複核採納 298 條修正（對齊本體物品名如瓦斯噴槍、鐵撬、湯鍋、電子零件，以及同 MOD 術語統一），另依 lint 棘輪統一點選／檢視／拖曳等用語。As1 已收錄的 4 個原創翻譯目錄退役，1,038 項原創 CH 直接沿用為 corpus。
- **補齊 318 個 MOD 共 38,337 項原本顯示英文的翻譯。** 涵蓋上游 `Translate/EN` 有、我方未收的鍵，以及 script 定義的物品名；World Decay（新 ID 3791219108）一併收錄。全庫可補的物品名缺口與 JSON 缺口皆清為零。
  > 技術要點：`prep_mod_strings` 全庫抽出 34,371 條相異字串，201 批 ch／cn 逐鍵直譯（cn 不經簡繁轉換）落 `own_translations.json`，並以有效 CN 值登記 `ch_review_state`。65 路對抗複核提出 1,600 條修正；Grok 線的 797 條再經 Codex 逐條二次驗證（採納 541、改寫 94、退回 162），最後採用 1,430 條。同一英文在不同 MOD 語意不同者逐鍵分譯（`IGUI_RPGInventory_Grid` 格狀 vs `UI_CHB_PowerGrid` 電網、NPC 陣營 `Post` 崗哨）。另有 11 個尚未出貨的 owner 衝突鍵裁出中性譯名並登記 `owner_conflict_decisions.json`（斷線鉗、The Ark 的巴比／孩子／凱勒）。
- **補上 Long Term Preservation Extended 5 個新配方的中文名稱**：製作瓶裝醋、製作醋壺、製作瓶裝清潔劑（含醋款）與製作玻璃調味罐 (空)。上游這幾個配方沒有翻譯鍵，原本直接顯示英文配方代號（#627、#630）。
  > 技術要點：`Translator.getRecipeName()` 查不到時回傳區塊名本身（42.21.0 `Translator.java:691`），故以區塊名原樣（含空格）作為 `Recipes.json` 鍵寫入 `own_translations.json` 並附 `_note`，主版與 SE 版共用。18 張「可能過時」追蹤單（#623–#637、#639–#641）新增的 1,632 項文字，1,542 項已由上面的全庫補鍵補齊，其餘 90 項 As1 v3.10.1 已收錄。

### Changed

- **支援／監看名冊獨立化：所有支援的 MOD 都由本包自行登記、追蹤更新與補鍵，As1 只作為支援範圍與簡中用語的參考。**
  > 技術要點：`sources/mod_registry.json` 成為唯一名冊（1,271 筆：active 1,266、retired 5），watchlist＝`(metadata − retired) ∪ active`，tracker／manifest／verify 都不再讀 As1 名單。`tracker.py as1-list` 改為「把 As1 名單（type 3）與 split 已歸屬、但名冊尚無的 wid 補登為 active」，只增不減；As1 改標或移除只列出，退役需人工查證。本次補登 612 筆，watchlist 1,285 個。README、Workshop 簡介、討論串稿與 GitHub About 的說明與模組數同步改寫（1280+ 個模組、1600+ 個模組 ID）。
- **舊譯「諾克斯郡」統一改為「諾克斯縣」**（繁中 28 鍵），與本體 Knox County 譯名一致。
- **Pinoy Survival Foods 的 Alfonso Light 簡中改為「阿方索淡味白兰地」**：它是白蘭地，As1 原譯「淡啤」有誤，經 `cn_overrides.json` 修正（物品名與液體名兩鍵）。
- **4 個已從 Workshop 下架的 MOD 改列 retired**（3725803503、3729663486、3756131291、3776795836；Steam API result 9、steamcmd 無法下載）。其中 World Decay 已換新 ID 3791219108 重新上架，改追蹤新 ID。
- **owner 衝突重新裁決 238 項**：上游改值後簽名過時者重簽 226 項、改譯 10 項（Base.50Clip、G43、M39、MK18、SVDK、Thompson 等），2 項（`Base.MP9`、`Tooltip_LabSyringe`）找不到對所有 MOD 都成立的譯名，改為不出貨。
  > 技術要點：`owner_conflict_decisions.json`／`unshipped_keys.json` 同步更新，`OWNER_CONFLICTS.md` 重生。
- **632 項原本放錯檔或用舊鍵形而不會生效的翻譯歸位。** verify [13] 受困鍵與 [16] Recipes 死鍵共 632 項改以現行鍵名寫入 `own_translations.json`（附 `_note`）；`itemname_dead_allowlist.json` 由 4,580 條修剪為 1,558 條（補鍵後又有 114 條的裸鍵已補上）。
- `prep_mod_strings` 不再把 B41 舊式 `ItemName_<fullType>` 鍵列為缺口：B42 只查裸 fullType，補了也是死鍵（census 仍保留它們供 unship 雙抑制判定）。
- `cn_overrides.json`：As1 已自行修正的 4 筆退役，上游改值的 2 筆重錨 `as1_value`。
- **依上游英文改值重譯 22 項，另 11 項只更新英文錨點。** Extraction Mode 11 項沙盒說明加入新的「自由漫遊」模式規則（屍潮間隔與情報中心加成、乘車撤離燃料、道路封鎖），死亡救援改為骨折盡量上夾板（#629）；Dynamic Traits 兩個致病頻率設定補上「設為 0 停用」（#632）；The Best Lockpicking 的沙盒頁名、經驗倍率與開鎖小遊戲選項改為「舊版 (簡易)／新版 (彈子鎖芯)」（#635）；Drink Smart 的低口渴飲水設定與「可飲用的量不足」提示（#636）；Livestock Panel Plus 的公雞啼叫補上只對單人遊戲有效（#641）；TT_PowerPlant 的解藥說明改為只能遏止感染、無法治癒（#623）。Ammo Maker 2 項只是上游修正疊字（#633），SMP AmmoMaker、Neat Crafting 等 9 項只是大小寫或措辭微調，譯文不變。
  > 技術要點：own 層 24 鍵連同 `en` 錨點更新；As1 衍生層 9 鍵改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點），皆登記 `ch_review_state`。其中 10 鍵是更早幾輪上游改寫時 `en` 錨點沒跟上，這次以 own 錨點對 issue 所屬 MOD 的上游現值全量比對才抓出。The Best Lockpicking 的 6 個沙盒鍵另由舊版 The Best Lockpicking [B42.20]、Lockpicking Skill、Neat Lockpicking 共用，改取對每個 owner 都成立的中性譯名（「最佳開鎖」→「開鎖」，「可能存在錯誤」只屬舊版而移除），新增 6 筆 `owner_conflict_decisions.json` translate 裁決。DTEM 兩鍵順帶把 Day Length 對齊本體「每日長度／一天长度」。經 Codex、Grok 對抗複核採納 4 條修正。
- **CAExtendedCategories 類別名統一**（#640）：上游把分類鍵由 `XOrY` 改名為 `X__Y`，新鍵沿用舊譯；同時把 7 項「家用工具/…」統一為同 MOD 其他類別使用的「家用物品/…」，「工具/廢品」改為「工具/雜物」。
- **全面比對原創翻譯與上游現行英文：451 筆過時的英文錨點全部更新，其中 293 筆譯文跟著修正。**
  - Survivor Journals 等 116 段日記與說明：上游已把換行改成真正的換行，譯文原本存的是字面「\n」，一併改正（若 MOD 不再自行轉換，舊譯文會直接顯示「\n」）。
  - Mr Brollow's Skyblock 69 個配方名改為上游現行寫法（直接顯示產物名稱），並對齊本體物品譯名，例如鐵條、鋼條、大鐵塊、布膠帶、手鋸條、鉚頭工具。
  - Till Death Do Us Part 48 項沙盒說明依上游精簡後的英文重譯。
  - GaelGunStore、Modern Firearms System 的槍械、彈藥與配件名稱跟上新英文（.303 British 彈藥、M16 提把瞄準鏡、SnipeX 消音器、Cyclone AK 突擊步槍、槍械清潔套件等）；Modern Firearms System 早期 EN 檔裡的中文與代號已換成正式英文名。
  - Legendary Katana 的 9 個上色配方由「製作傳奇武士刀」改為「為傳奇武士刀上色」；Global Storage SiK 的武器分類改用本體技能名「長刀／短刀／長棍／短棍」。
  - 其餘：Ogrim 縫紉台的布捲改為「布捲 (材質)」結構、Common Sense 的開罐受傷說明、Cyes Push Doors 的按鍵說明等。
  > 技術要點：own 錨點對上游有效分支勝出值逐筆比對（owner＝`wid/root`，同 workshop 多個 MOD 分開算），分四類：換行表示法 116、只差大小寫或標點 57、語意變動 267、多 owner 11。語意類分 5 批由翻譯代理判斷保留或重譯（重譯 160），再經 Codex、Grok 兩線複核；Skyblock 配方以 script 的產物比對本體 `ItemName`，41 筆改用本體譯名。多 owner 類中 GaelGunStore Legacy 的「英文」其實是物品 ID，不算衝突；G36 與 `cat_AutoReload` 的現譯對各 owner 都成立，新增 2 筆 translate 裁決。所有更動的鍵都以有效 CN 值登記 `ch_review_state`。
- **再補 2 筆上游改字的英文錨點，原創翻譯的過時檢查也會比對 `.txt` 英文。** More Description For Traits 的「撞到殭屍或倖存者時跌倒」改為上游現行的「機率略為提高」。
  > 技術要點：先前 451 筆的比對沿用 `tracker.is_effective`，它把 B42 不讀的 `*_EN.txt` 一律排除；但這些鍵的上游英文只寫在 `.txt`，本包 `.json` 譯文是唯一能載入的文字，上游改字時一樣要跟。補比後另有 24 筆只需更新錨點（Gore's 沙盒 18、SVRP ClassicBows 沙盒 4、Mixology 傳單版面 2：上游 `.txt` 只剩空白版面，但 42 版材質仍在，維持現有圖片版面）。`build_mod.py` 新增 `own_anchor_drift`，build 時列出 own `en` 與上游有效分支英文（含 `.txt`）不符的鍵（report-only），回歸測試 `scripts/test_own_anchor_drift.py`。

### Removed

- 自 `mod_registry.json` 移除 31 個舊 helper 遷移時代、既不在 As1 名單也無任何歸屬或裁決依據的 wid（連同其 `sources/en` 鏡像與 tracker state）；仍出現在 owner 衝突裁決中的 16 個保留。同批原本移除 38 個，其中 7 個後來查出本包仍出貨它們的原創譯文，已補回：More Description For Traits、PhunZones、Proximity Inventory、Imperial Chops!、Extensive Power Rework B42、Yaki's BarberShop 改回 active，已下架的 3625348470 改列 retired。另補登從未登記的 Bag Upgrade Plus（3668094025）。名冊現為 1,271 筆（active 1,266、retired 5）。
- **刪除 191 筆已失效的原創翻譯。** 這些鍵遊戲不會查，或對應的 MOD 內容已不存在，留著只會在全域字串表裡和別的 MOD 撞名。
  > 技術要點：own 層 3,130 筆找不到上游英文的條目逐類查證，刪除者連同 `ch_review_state` 登記一併移除。B41 前綴鍵 7（裸鍵已出貨）；放錯檔且正確檔已有同鍵 4；只存在於死分支的 script 區塊 53、英文 17；舊 VFE（3611718925，已下架）底線鍵形與其他區塊名對不上的 Recipes 77 中，經比對現行 craftRecipe 區塊名後刪 71（新版 VFE 3761077099 的 22 個區塊都已出貨；`Place20BulletsInBox` 實際區塊為小寫開頭）；`IGUI_CraftCategory_` 8（Neat Crafting 依 `UI_CraftCat_`→`IGUI_CraftingCategories_`→`IGUI_CraftCategory_` 順序查名，這 8 個分類的 `IGUI_CraftingCategories_` 都已出貨，查不到這一層）；全 Workshop 與下載快取 23,051 個 lua／txt 有效分支檔都查無引用 8（如上游實為 `Base.762x39Drum73` 的 Drum75）。先前因本機沒有上游檔案而刻意保留的 23 筆，這次下載現行版查證後也刪除：Aegis Panel 21 筆事件與導演面板鍵（事件名稱已改寫死在 `Aegis_EventStudio.lua`）、organizedCategories 的 `UI_OC_AlphabeticalCategorySort_tooltip`（現行 Lua 主動移除這個舊選項）、Better Sorting 的 `IGUI_ItemCat_CookBrew`（已無此分類）。有引用的 8 筆保留並在 `_note` 記下引用處（Bag Upgrade Plus 的液體容器與分類、SRJ／tsarslib 分類、W900 的 `IGUI_MSW_VehicleBlacklisted`、'89 Defender 的車頂架提示）。
- 移除 CAExtendedCategories 上游已刪除的 9 個原創翻譯鍵（金工工具與武器零件的組合分類，#640）。

其餘追蹤單無需另外變更：ReloadAllAmmo（#628）只把翻譯檔從 42.20.3 版本夾搬到 42.21，鍵與英文不變；Long Term Preservation Extended 的 `MakeJar4`、`Tooltip_item_UseForRefill` 兩版英文已一致，原中性譯名照樣成立（#630）。上游刪除或改名的 As1 衍生層鍵（CAExtendedCategories 239、The Best Lockpicking 23、LBB42 7、Drink Smart 5、Long Term Preservation Extended 1）依同步流程保留。

## [42.21.0-1.36.0] - 2026-09-29

### Added

- **補齊 6 個 MOD 新增或缺漏的繁簡中文，共 438 項。** Ammo Maker（#616，彈藥部件拆成一般／盒裝／袋裝／舊／軍用五類後，各地點的生成機率、數量上限與擲骰次數設定，以及用坩堝批量鑄造彈頭、批次拆解彈藥，215 項）、Long Term Preservation Extended（#619，新增的罐裝胡椒粉、碎胡椒、胡椒袋與調味罐，以及馬肉與 VFX 聯動子模組的罐裝／鹹／臘肉品和對應配方，105 項）、Snake's ModPack（#622，Le Gourmet Ultimate 的甘蔗種植、紅糖與甘蔗牆／門框／窗框建造，訊號干擾器、SnakeVille 地圖與《無線電訊號》雜誌等，72 項）、Tikitown & Powerplant（#618，新子模組 ScrapWorks 的廢料工坊配方與 5 本回收文摘，26 項）、Evolving Traits World（#617，鍛鍊寬限期、鍛鍊判定次數與超級免疫的諾克斯感染存活條件，10 項）、Extraction Mode（#621，NPC 來源模組選項與 A-Life 襲擊訊息，10 項）。
  > 技術要點：全數落 `own_translations.json`，CH／CN 逐鍵對照 EN 直寫並經 Codex、Grok 對抗複核，採納 11 條修正（牛腱子肉沿用同 MOD 既有譯名、「空調味罐」易誤讀成冷氣、CN 的 faction 統一為「派系」、三個 CN 配方名把 Preserved 誤譯成「已保存」等）；Grok 認為「調味料」不含鹽而建議刪掉括號，未採納。Long Term Preservation Extended 的 90 項馬肉／VFX 鍵原屬 As1 `_unsorted`，As1 v3.9.1 同步（4dfe389）時被上游移除後一直缺譯，這次補回。ETW 新增的 `UI_ETW_AAA_TranslationVersion` 是給翻譯者的版本註記，ETW 以 `getModFileReader` 直接讀自己的語言檔比對版本、不經 `getText`，登記 `untranslatable_keys.json` 不出貨。

### Changed

- **依上游英文改值重譯 39 項。** Ammo Maker 的彈頭鑄造說明補上原料「小型鐵製／鋼製物品」、拋光劑改為用於小型金屬物品（#616）；Evolving Traits World 的免疫系統改為百分比門檻並加入超級免疫、睡眠系統新增一小時寬限期、「吃苦耐勞」補上耐力儲備的數值說明、健身規律度加上計算範例（#617）；Dead Magic「最後神盾」改為清除一般傷口感染、不治癒諾克斯感染（#620）；Extraction Mode 的匪徒設定改為可選 NPC 來源模組（Bandits／A-Life）（#621）；Le Gourmet Ultimate 甘蔗堆說明改為取出甘蔗放上乾燥架（#622）。
  > 技術要點：As1 衍生層 20 鍵改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點）並登記 `ch_review_state`；own 層 19 鍵連同 `en` 錨點更新。另 5 個 own 鍵上游只改大小寫、動詞形或 `%`→`%%`，只更新 `en` 錨點；Ammo Maker 7 個 As1 段落註解鍵只把 ITEMS 改成 ITEMs，譯文不變。
- **Long Term Preservation Extended 與其 SE 版共用的 2 個鍵改用兩邊都成立的譯名。** 主版的「製作罐裝保存食品」改成香料（Spices），SE 版仍是鹽（Salt），統一為「(調味料)」；補充說明改為「空的調味料容器」（主版是調味罐、SE 版是鹽罐）。
  > 技術要點：`owner_conflict_decisions.json` 新增 `Recipes|MakeJar4`、`Tooltip|Tooltip_item_UseForRefill` 兩筆 translate 裁決；census 簽名先以既有 1,286 筆已裁決鍵自檢全數相符才寫入，`OWNER_CONFLICTS.md` 重生。
- **Long Term Preservation Extended 5 個既有配方名與這次新增的同名配方統一。** 「製作肉乾餅」改為「製作乾肉餅」（與物品名一致）、「熬製脂油」改為「熬製牛脂」；簡中「打开食品罐装盒 (已保存)」等 3 項把 Preserved 誤譯成「已保存」，改為「腌制食品」「整盒罐装食品」。
  > 技術要點：As1 衍生層；CH 改 `sources/ch`、CN 改 `cn_overrides`，皆登記 `ch_review_state`。

### Removed

- 移除上游已刪除的 3 個原創翻譯鍵：Ammo Maker 的「生成彈藥部件」選項與說明（上游拆成五類部件各自的開關），以及 Snake Mechanical Overhaul 的 `Read_Tire`（上游改為 `ReadTire`／`ReadTire2` 兩個配方，沿用原譯名「檢視汽車輪胎」）。

其餘追蹤單無需另外變更：Long Term Preservation Extended 移除的 `Base.SaltEmpty`（SE 版仍在用）與 ETW 改名前的 `UI_ETW_aaa_TranslationVersion` 屬 As1 衍生層，依同步流程保留。

## [42.21.0-1.35.1] - 2026-09-29

### Fixed

- **Last Cup Coffee 的「開心」狀態提示改為正確顯示剩餘分鐘數，主控台也不再持續報錯。** 上游譯文把帶入分鐘數的格式寫錯，提示只會顯示「剩餘時間: %d 分鐘」，而且遊戲每次更新這個提示，主控台都會記一行格式錯誤；繁中與簡中都受影響（Steam 玩家回報）。
  > 技術要點：`UI_moodle_LCC_Happy_time` 屬 As1 衍生層（`_unsorted`），As1 譯成 printf `%d`；Last Cup Coffee（3740865682）以 `getText(key, minutes)` 帶參呼叫，上游 EN／CN 皆為 `%1`。引擎先把數字參數轉成字串，`%d` 必定格式化失敗（42.20.2 起被攔下，每次記一行 WARN 並回傳原文）。改走 `cn_overrides`＋`sources/ch` 改回 `%1`，已登記 `ch_review_state`。

## [42.21.0-1.35.0] - 2026-09-29

### Added

- **補齊 6 個 MOD 新增的繁簡中文，共 243 項。** My So-Called Toy（#611，11 款車輛比例模型與套件、模型漆與工具、組裝進度與塗裝配方，113 項）、GaelGunStore（#613，武器手電筒／雷射開關、槍管下掛榴彈發射器、準星樣式、新版瞄準與後座力系統、手動上膛、生成槍械附帶配件機率與散裝子彈設定、折斷的箭矢與弩箭，91 項）、Generator Powered Buildings（#612，除錯記錄設定與「需在發電機附近安裝電燈開關」提示，18 項）、Fred's Night Vision Goggles（#608，4 款夜視儀的使用壽命設定，8 項）、Modern Firearms System（#614，物品生成封鎖器設定，7 項）、organizedCategories（#609，CD／影視的經驗與配方分類、釘選與固定，6 項）。
  > 技術要點：全數落 `own_translations.json`，CH／CN 逐鍵對照 EN 直寫並經兩個外部模型（Codex、Grok）對抗複核，採納 5 條修正。My So-Called Toy 的車款名沿用本體官方譯名（全地形、瓦盧林、珂賽特、飛鏢）。

### Changed

- **依上游英文改值重譯 4 項。** GaelGunStore 把彈藥與彈匣拆成兩個生成選項（「子彈生成機率」「彈匣生成機率」），武器燈快捷鍵說明改為只切換手電筒（#613）；Modern Firearms System 的榴彈配方改名為「製作 40mm 高爆榴彈」（#614）。
  > 技術要點：As1 衍生層 3 鍵改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點），own 層 1 鍵連同 `en` 錨點更新；皆登記 `ch_review_state`。`Sandbox_GGSLO_prob_ammo_mags` 新增 owner 衝突裁決：WAR（3630196063）的英文只在 B42 不讀的 `Sandbox_EN.txt`，採 GaelGunStore 語意出貨，已接受殘留。GaelGunStore 移除 5 個按鍵、把武器面板的 `IGUI_WeaponUI_DamegeMax` 改標為 Damage（仍以 `getMaxDamage()` 取值），造成 6 筆既有裁決簽名過時，逐筆複核後維持原譯並重新背書。
- **已對照 Build 42.21 檢查：本包照常運作，最低支援版本維持 Build 42.20.4。** 42.21 沒有改變模組翻譯的載入方式，報紙／傳單的版面格式也與 42.20.4 相同。
  > 技術要點：42.21.0 反編譯比對 `Translator` 只新增 `getMoveableDisplayName(IsoObject)`（沿用同一套 Moveables 鍵，本包的 MOD 家具名稱也會出現在製作視窗標題）；前綴路由、formatFixer、版本夾選擇與 script 解析未變。`PrintMedia.lua` 未改，42.21 恢復的 `loadstring` 不影響解析，verify [17] 契約照舊。追蹤器的遊戲版本預設值改為 42021，讓 MOD 的 `42.21/` 版本夾被當成有效分支（對版時 3 個監看 MOD 已帶此資料夾，內容與原有效分支相同）。

### Removed

- 移除上游已刪除的 6 個原創翻譯鍵：organizedCategories 的「釘選至頂端」「固定在此物品欄」（上游改用新的「釘選」「固定」）、GaelGunStore 的「開啟 GGS 資訊」按鍵，以及 Modern Firearms System 已刪除的新版 40mm 高爆榴彈、5 發榴彈彈匣與其製作配方。

### Fixed

- **遊戲 42.21 新增的原版家具名稱「Cooking Pit」不再被本包改寫。** 本包原本附帶的「石砌火坑 (石磚)」會蓋過官方名稱；現在改由遊戲本體與本體中文翻譯包顯示（沒裝本體中文翻譯包時會是官方英文）。
  > 技術要點：`sources/vanilla_keys.json` 以本機 42.21.0 安裝重新擷取（EN∪CH∪CN），新增 73 個（檔,鍵）：Recipes 50、IG_UI 9、Credits 7、UI 5、Moveables 1、ContextMenu 1。出貨抑制自 CH／CN 剔除 `Moveables.json|Cooking_Pit`（As1 `_unsorted` 來源，未歸屬特定 MOD）；其餘 72 個本包原本就沒有出貨。

其餘追蹤單無需變更：TreesHaveLoot（#607）只把翻譯檔搬到 42.15 版本夾，鍵與英文不變；RotatorsLib（#610）新增的 5 款半掛拖車，車名本包已有中文；GaelGunStore 刪除的 38 個舊配件生成設定與 5 個按鍵、My So-Called Toy 改名的 2 個右鍵選項屬 As1 衍生層，依同步流程保留。

## [42.20.4-1.34.0] - 2026-09-27

### Added

- **補齊 6 個 MOD 新增的繁簡中文，共 216 項。** Evolving Traits World（#600，新特質沙發馬鈴薯／厚衣派／薄衣派、健身特質系統、腿部骨折／燒傷病房患者／身受重傷的動態移除設定、心理／身體特質分頁，58 項）、SnackTime 89（#601，Kix／Chocos／香果圈／Trio／Weetos 麥片與碗裝、瑪拉巴泡泡糖、皮奇布里歐、聖米歇爾與露怡的餅乾蛋糕，63 項）、ZoneTools（#603，耕作分類的收穫／播種／澆灌工具、分類選單與對應的區域上限設定，35 項）、Puffin's Retro Relics（#606，收藏系列選單與 9 個系列名、三角旗與復古遺物的 3D 放置、背包絨毛玩偶裝飾，28 項）、Extraction Mode（#605，車庫升降機顯示切換、8 個任務的委託與完成對話、「候選疫苗」任務新需求，26 項）、CAExtendedCategories（#602，手槍彈鼓／弓／彈鼓／冷凍食物／防具配飾分類，6 項）。
  > 技術要點：全數落 `own_translations.json`，CH／CN 逐鍵對照 EN 直寫並經兩個外部模型對抗複核。ETW 的 `Sandbox_ETW_FearOfLocationsSystemExclusiveFears*` 是 As1 已譯鍵的改名：選項名沿用舊譯，tooltip 修正舊譯「只會同時擁有」與「互斥」矛盾的寫法。

### Changed

- **依上游英文改值重譯 23 項。** Evolving Traits World 戈登風格加成新增揮擊速度、健身狂的經驗值加倍改為限定等級進度 5%–95%（#600，3 項）；ZoneTools 圖示提示的快捷鍵不再寫死 F8（#603）；Extraction Mode 19 項沙盒說明：遊戲模式改名為「合作 | 單一藏身點」「合作/PvP | 多藏身點」、屍潮改為五波遞增、救援會一併清除中毒／食物中毒／肌肉拉傷／疲勞，以及道路封鎖、燃料、車庫閒置、升級技能、供暖、起始裝備等說明改寫（#605）。
  > 技術要點：As1 衍生層 4 鍵改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點）；own 層 19 鍵更新 `en` 錨點與 CH／CN，其中 17 鍵是更早一輪上游改寫時 `en` 錨點就沒跟上（tracker 只比對相鄰兩次基準，這次改以 own 錨點對上游現值全量比對才抓出）；已審鍵同步 `ch_review_state`。

### Removed

- 移除 SnackTime 89 上游已刪除的「SnackTime麥片碗」（`SnackTime89.ST_CerealBowl`，上游改為各品牌碗裝）。

其餘追蹤單無需變更：Livestock Panel Plus（#604）新增的公雞啼叫 2 項已於 1.33.0 收錄；ETW 移除的 4 個沙盒鍵屬 As1 衍生層，依同步流程保留；Puffin's Retro Relics 移除的 4 鍵只是從遊戲不讀的 `IG_UI_EN.txt` 拿掉，`IG_UI.json` 仍有同鍵。

## [42.20.4-1.33.0] - 2026-09-27

### Added

- **新收錄 11 個 MOD，共 534 項繁簡中文。** Fishing Overhaul BR（巴西漁獲擴充，202 項：巴西淡水魚與傳說大魚、魚類圖鑑說明、標本與串魚繩）、Prawns Pry Open（撬開上鎖門窗與車輛，83 項）、Constown（康斯鎮地圖，140 項家具與招牌名稱＋地圖標題說明）、Kentucky Workstation Salvage（工作站拆解回收，37 項，工作站名沿用官方譯名）、Faster Cloth Ripping（快速撕扯衣物，19 項）、Reading Reworked（閱讀機制重做，17 項沙盒設定）、Elevators（可運作的電梯，13 項）、ReloadAllAmmo（一鍵裝填所有彈匣，7 項）、Camden County（卡姆登郡地圖，7 項物件名稱＋地圖標題說明）、Cisterns（石砌蓄水池，3 項）、Raven Creek（渡鴉溪地圖，標題與說明）。
  > 技術要點：own lane（`sources/mods/<wid>/`，`origin: own`），CH／CN 逐鍵對照 EN 直寫。Constown 另依 `pinevilletiles.tiles` 的 GroupName＋CustomName 補 22 個作者 EN 鍵名大小寫不符而失效的 Moveables 鍵；Camden County 自 `SpoonDefinitions.tiles` 取 7 個；三張地圖的選單標題／說明取自 `map.info`，落 `<地圖資料夾>.json`。Cisterns 的翻譯資料夾是小寫 `translate`（tracker 抽不到），建造名走 xuiSkin DisplayName→`Recipes.json` 去空格鍵。
- **登記追蹤 8 個 As1 已翻、先前未登記的 MOD，並補齊缺鍵。** Food Drying（補 91 項：乾燥漿果、VFE 聯動食材、晾乾架、配方與沙盒）、Nihontō 正宗日本刀大修（補 65 項：大太刀／短刀刀鞘、丁子油、山茶花、背刀快捷欄槽位）、NeatUI Equipment（補 28 項）、Better Cooking（補 10 項，含 8 個 Lua 有呼叫但作者沒寫英文的設定鍵）、Vanilla Fishing Fix（補坐著釣魚 3 項）、ST Additions - Better Hutches、Total Weight Rebalance、ATA Dadge RT Turbo。
  > 技術要點：`mod_registry` 登記 → `backfill-en` → 重跑 split，把原本落在 `_unsorted` 的 728 鍵歸屬到各自 `sources/mods/<wid>/`；缺鍵走 `own_translations.json`。`owner_conflict_decisions.json` 新增 2 筆 translate 裁決（`Autotsar.ATADodgeTuningMag`、`ForgeKatanaBlade`，沿用既有中性譯名）。
- **補上已支援 MOD 玩家看得到但先前漏掉的文字，共 46 項。** Vehicle Repair Overhaul 的 20 個車輛拆解回收配方名、Zombie Virus Vaccine 7 個實驗室設備的建造名稱、Livestock Panel Plus 新版 11 項設定、Improved Soundoptions 主選單音效 4 項、Pack Mule 背心左右快捷欄、ATA 零件製作分類（原本顯示成 `IGUI_CraftingCategories_Autotsar` 代號）、DAMN 露營車床位三。
  > 技術要點：VRO 上游 EN 用底線鍵（`Salvage_Vehicle_*`）而配方區塊名含空格，原譯永不命中；ZVV／Food Drying／Cisterns 的建造名走 `XuiSkinScript` 以去空格 DisplayName 查 `Recipes.json`；快捷欄走 `IGUI_HotbarAttachment_<type>`；Nihontō 沙盒 `WakizashConditionMax` 拼字與 JSON 鍵不符另補。這幾類 tracker／coverage 都抽不到，全部落 `own_translations.json` 並附 `_note`。
- **`OWNER_CONFLICTS.md` 公開列出尚未裁決的 MOD 共用鍵衝突。** 兩個 MOD 用同一個代號指向不同東西、本包還沒查證出共通譯名時，也會列出各 MOD 的英文與目前出貨的中文，遇到譯名對不上可以在頁面上用 Workshop ID 搜尋。
  > 技術要點：`render_owner_report()` 新增待裁決節（census 中未登記台帳的衝突＋目前出貨繁中）；因這節隨上游變動，`tracker.refresh_manifest()` 排程時一併重生，`OWNER_CONFLICTS.md` 列入 `MANIFEST_OUTPUTS`。

### Changed

- **裁決全部 196 個 MOD 共用鍵衝突，待裁決清單歸零。** 171 個採中性譯名或照主要 MOD 語意出貨（其中 31 個改寫：去掉只屬其中一個 MOD 的限定詞，例如 ISO 貨櫃拖車的「舊版」、Hybrid Gun Repair 新舊版措辭、Boots Expanded 兩版鞋子數值改寫成範圍、「沒有動力」改為「沒有電力」）；ATA 系列 6 個車輛部件（前備箱、側裙、涉水喉、前翼、尾翼、梯子）維持照 ATA 語意的中文。25 個判定為不同東西、改為不出貨中文，各 MOD 顯示自己的英文：Hephas Vitamins 與 SCP 包的 20 句台詞、Wandering Zombies 新舊版相反的 3 個選項、Raccoon City 與 Table Saw 的「無法開啟」提示、Corvette C6 與 Daihatsu Hijet 撞名的車輛部件。
  > 技術要點：`owner_conflict_decisions.json` +196（translate 171／unship 25），`unshipped_keys.json` +25（帶 `owner_signature`／`as1_value`）；As1 衍生鍵改寫走 `sources/ch` 29 鍵＋`cn_overrides.json` 29 鍵，own 層 2 鍵直接改；所有 translate 鍵的有效 CN hash 登記 `ch_review_state`。ATA 那 6 鍵的另一方（DaihatsuHijetTruck、CorvetteC6）英文只在 B42 不讀的 `IG_UI_EN.txt`，已記為接受殘留：這兩個 MOD 會看到 ATA 語意的中文。

## [42.20.4-1.32.0] - 2026-09-27

### Added

- **補齊 Area Tasks（區域任務，3793163745）的繁簡中文，共 153 項。** As1 已收錄舊版的 110 項，這次補上新版新增的 43 項：門窗防護選單（關窗、窗簾、木板／金屬片／鐵棒加固、拆除加固）、拆解家具、丟屍出窗、所有石材／木材，以及時間速度、搬運負重上限、拆解上限、木板加固方式等沙盒設定。
  > 技術要點：`mod_registry` 登記後 `backfill-en` 落地 `sources/en` 鏡像；重跑 split 把原本落在 `_unsorted` 的 110 鍵歸屬到 `sources/mods/3793163745/`（同時接受 3633421539 上游退場造成的 37 條 owner edge 移除，另有 2914075159／3395614151 隨現行證據重新歸屬）。新增 43 鍵走 `own_translations.json`。
- **新收錄 1 個 MOD：Smart Animal Waste（智慧動物糞便處理，3808507911）。** 回收箱的右鍵選單、流程管理視窗（流程地圖、堆肥箱與儲物分頁、各種狀態與提示）、模組選項、27 項沙盒設定與通知訊息，共 502 項，繁簡皆有。作者雖附簡中，但這裡的繁中、簡中都是逐項重新翻譯。
  > 技術要點：own lane（`sources/mods/3808507911/`，`origin: own`）；上游有效分支僅 `42/`，自帶 `Translate/EN` 的 ContextMenu／IG_UI／Sandbox／Tooltip 共 502 鍵，`Mod.json` 2 鍵不收；零 vanilla 碰撞，Lua UI 全走 `getText`。registry／watchlist／`sources/en` 鏡像同步落地，`ch_review_state` +502。
- **新收錄 1 個 MOD：末日鎮屍錄（Tales of Taoist Exorcism，3806373669），補上繁中 243 項。** 道士職業與特質、道術境界與法術說明、玄門法市、收鬼罈與役鬼指令、32 件法器與材料名稱、3 個畫符配方。這是中國作者的 MOD，簡中維持作者原文，只新增繁中。作者寫死在程式裡的幾段簡體字（「感染度」浮字、「五雷敕令」、測試用右鍵選項）翻譯包補不了。
  > 技術要點：own lane（`sources/mods/3806373669/`，metadata `cn_source: "upstream"`）：CN 逐字照抄上游 `Translate/CN`，CH 以作者簡中為主、EN 為輔人工直寫；有效分支僅 `42/`，零 vanilla 碰撞。`AGENTS.md` 新增 `cn_source` 規則，讓日後上游更新時只重譯 CH。

### Changed

- **重新校對 Area Tasks 全部 153 項繁中，並修正 16 項簡中。** 簡中修正包括把 trowel 誤譯的「抹刀」改為園藝鏟、shears 誤譯的「剪刀」改為羊毛剪、「完整镰刀」改為長柄鐮刀、黏土／小樹枝／白粉病對齊本體譯名，並讓「不想要」清楚表示本體物品標記。
  > 技術要點：簡中修正寫入 `cn_overrides.json`（帶 `as1_value` 錨點）；153 項繁中改寫 `sources/ch`，有效 CN hash 已登記 `ch_review_state.json`。

## [42.20.4-1.31.0] - 2026-09-27

### Added

- 補齊 8 個 MOD 新增的繁簡中文，共 199 項：CAExtendedCategories（#595，彈藥／材料的盒裝、箱裝、彈匣、彈鼓分類與金工工具分類 95 項，另含記錄等級沙盒設定）、Vanilla Foods Expanded（#594，雞翅、調味粉、備料配方與自製乳酪熟成名稱 56 項）、CleanUI（#591，容器按鈕欄數、還原預設值、附近轉移含地面等 12 項）、organizedCategories（#589，物品固定功能 7 項）、Neat Crafting（#592，清單／網格佈局與記住篩選等 5 項）、Refillable Propane Tanks（#598，Filibuster 丙烷車輸送）、PixelStrikeIndicator（#599，秒殺數字）、Dead Magic（#596，魔法護盾總上限）。

### Changed

- 依上游英文改值重譯 16 項：PixelStrikeIndicator 10 項說明改指向新的「顯示○○特效」選項名稱，「改用實際失去的血量」補上近戰數字會變小的說明；CleanUI 容器按鈕位置 2 項；Plysken Solar Revolution 電池老化改為百分比速率（#597）；Rain Cleans Blood 改為在每位玩家附近清洗（#587）。
  > 技術要點：As1 衍生層 2 鍵改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點）；own lane 目錄與 own 層鍵直接改 CN／CH，已審鍵同步 `ch_review_state`。

### Removed

- 移除 CleanUI 上游已刪除的計時動作保護 3 鍵（`UI_CleanUI_TimedActionFix*`）。

其餘追蹤單無需變更：Neat Crafting & Neat Building – XP & Mod Display（#593）新增 13 鍵既有譯文已涵蓋、措辭微調不影響譯意；Decoholic（#588）新增鍵全在遊戲不載入的舊版本分支；Grab and Drop（#590）移除的 2 鍵屬 As1 衍生層，依同步流程保留。

## [42.20.4-1.30.0] - 2026-09-25

### Added

- 補齊 5 個 MOD 新增的繁簡中文，共 109 項：Evolving Traits World（#580，新特質骨質脆弱／骨骼強健／畏寒／喜寒／怕熱／喜熱／電視迷、對應沙盒設定與戰鬥／非戰鬥特質分頁）、organizedCategories（#581，物品釘選與重新命名）、Take A Bath And Shower（#583，汙垢不適階段與浴鹽說明）、JeevesHordes（#585，屍潮殭屍服裝類型權重）、Simple Suppressors（#586，消音器手冊配方說明）。RotatorsLib（#582）新增的 Oshkosh M911 車名既有譯文已涵蓋。

### Changed

- 依上游英文改值重譯 7 項：Evolving Traits World 的嗜血機制說明 4 項（改為擊殺直接累積進度）、Simple Suppressors 口徑轉接器預設等級（4→2），Better Dressed 2 項措辭微調僅更新英文錨點。
  > 技術要點：As1 衍生層 4 鍵改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點），own 層 3 鍵連同 `en` 錨點更新；已審鍵同步 `ch_review_state`。

### Removed

- 移除 Evolving Traits World 上游已改名的 2 個 own 沙盒鍵（`Sandbox_ETW_CarryWeightCounter*` → `Sandbox_ETW_CarryWeightSystemCounter*`，譯文沿用）。

## [42.20.4-1.29.0] - 2026-09-24

### Added

- 補齊 6 個 MOD 新增或缺漏的繁簡中文，共 285 項：Modern Firearms System（#578）、TT_PowerPlant 電廠（#576）、ExtractionMode（#574）、Helicopter Event Expansion Framework（#579）、ExactMinuteClock（#573）、AbuelitaLinda（#577）。

### Changed

- 依上游英文改值重譯 157 項，主要是 Modern Firearms System 的交易介面（上游對調了買賣按鈕）、14.5mm 彈藥、槍械與配件名稱、生成機率選項，另含 Helicopter Event Expansion Framework 7 項與 ExtractionMode 1 項。
  > 技術要點：As1 衍生層 142 鍵改 `sources/ch`＋`cn_overrides`（帶 `as1_value` 錨點），own 層 15 鍵連同 `en` 錨點更新；皆登記 `ch_review_state`。

### Removed

- 移除 Modern Firearms System 上游已刪除的 15 個介面／沙盒／提示翻譯鍵。

### Fixed

- 追蹤器不再把「原本有語料、這次抽出 0 筆」當成上游全刪：自動排程改判為下載殘缺、不推進狀態（#575 Frockin Splendor! Vol.6 的 1,050 筆曾因此被清空，已還原）。

## [42.20.4-1.28.1] - 2026-09-24

### Changed

- 小地圖／世界地圖的原版選項名稱（建築、詳細標記、等軸測投影、其他玩家標記等 6 項）改由本體中文翻譯包提供，本包不再出貨；同時安裝多個中文翻譯時，不會再因載入順序出現不同名稱，也修正了「等距縮放」的誤譯。
  > 技術要點：6 個 `IGUI_MapOption_*` 鍵登記進 `sources/unshipped_keys.json` 新類別（原版選項鍵，由本體翻譯包負責），真相層保留；CatLangFor42 1.26.2 已補齊對應譯名，MiniMap 0.28.4 fallback 用詞一致。

## [42.20.4-1.28.0] - 2026-09-22

### Added

- 新增 Outbreak Smokers 的繁簡中文，涵蓋煙燻爐介面、沙盒設定與食物名稱，共 168 項（#445）。
- 新增 Frockin Splendor! Vol.6 的 519 項繁簡中文服裝、配件與收納用品名稱（#491）。
- 新增 Snake's ModPack Build 42 的 4,529 項繁簡中文，涵蓋料理、農漁業、彈藥製作、汽車維修、物品與操作說明（#501）。
- 新增 HEF 直升機事件框架的 171 項繁簡中文，涵蓋事件提示、音效選項與沙盒設定（#552）。
- 補齊 Playable Minigames（原 Playable Pool）的 1,085 項繁簡中文，涵蓋撞球、飛鏢、棋牌與文字小遊戲的介面、規則及設定。
- 補齊 Evolving Traits World 的 14 項精神狀態與腿腳不靈設定、Hoarder's Delight 的 20 項食品盒打包配方，以及 Gunworks-gang 的 1 項物品名稱。
- 補齊 P4Decoholic 的 16 項模型檢視器操作、預覽限制與設定說明（#570）。
- 補齊 AllInfo 的 212 項伺服器隱藏資訊設定、磨利與修復提示，以及特質變動說明（#571）。
- 補齊 HomeBrewing 的 3 項木桶架說明與上下移動選單，清楚說明三層擺放方式與容量（#572）。

### Changed

- 更新 Playable Minigames 的支援資訊，統一新舊介面的電腦玩家與棋類名稱，並釐清重新擺球操作的說明。
- 整理上游改名、合併及刪除文字後的模組對應資料，保留既有翻譯內容。

### Fixed

- 修正小遊戲快捷鍵名稱的翻譯落點，避免譯文存在卻無法顯示。

## [42.20.4-1.27.9] - 2026-09-22

### Added

- 同步如一漢化組 v3.9.1 新增的 13,104 個翻譯項目，補齊繁體中文，並保留仍適用的既有人工譯文。
- 補齊擬真疾病模組的 13 個治療用品名稱與 43 個介面、角色台詞，避免物品顯示英文或字串代碼。

### Changed

- 跟上 Knox Chronicles 的任務、信使與交易商品描述，修正上游簡中未跟進新版英文的內容。
- Aegis Panel 與 Nested Health Info 改由上游收錄內容承接，既有補譯不遺失。
- 納入擬真疾病與空投補給模組的上游追蹤，更新支援清單。

### Fixed

- 修正解剖提示中乾燥義的「幹」誤字。
- 修正車輛部件分類將「機械系統」誤譯為「醫療系統」的繁簡中文名稱。
- 修正 More Traits 一本限量版雜誌的繁簡中文說明：內容應為收集分解氣體並轉化為丙烷，而非食人食譜。
- 完成 721 筆高確定性翻譯修正，涵蓋數值、物品類別、型號、條件與功能說明；繁中與簡中同步對照現行英文。
- 修正 As1 v3.9.1 同步後的支援 MOD 追蹤、檔案歸屬與配料標籤檔域配對。

## [42.20.4-1.27.8] - 2026-09-14

### 玩家摘要

- **跟上 7 個原已支援模組，補上 21 個字串並修訂 18 個說明。** 繁中與簡中皆對照新版原文維護。
- **Dynamic Traits 的特質說明跟上新版。** 咖啡因與酒精戒斷、藥物與植物過敏、情緒變化、運動及汽車維修經驗不再沿用過時描述。
- **The Only Cure 的假肢製作配方恢復中文。** 新增假肢熟悉度與左右側經驗倍率說明；Authentic Z 也補上新的一階背包升級配方。
- **Manage Containers 的套用、捨棄與重設確認補齊中文。** 容器配置變更前的提示更清楚。
- **Burd's Survival Journals 補上動態特質相容選項。** 清楚說明日記不會恢復進度計數器，也不會重發「充分準備」特質的起始物品。
- **Global Storage SiK 的設定確認與分類提示補齊中文。** 儲存被拒、未收到確認及自動分類停止時，會說明草稿保留與後續操作。
- **Jeeves 的聊天名稱顏色說明補上適用條件。** 只有 Discord 機器人未提供顏色時，才使用這些設定。
- **支援版本與安裝方式不變。** 仍支援 Build 42.20.4+；重新啟動遊戲即可載入新翻譯，無須重開存檔。

### Added

- 新增 21 個雙語字串：The Only Cure 6、Authentic Z 1、Manage Containers 4、Burd's Survival Journals 4、Global Storage SiK 6。

### Changed

- 修訂 18 個既有說明：Dynamic Traits 11、Jeeves 6、Global Storage SiK 1。
- 跟進 The Only Cure 的兩個假肢配方改名，移除已由新名稱承接的舊翻譯。

### Fixed

- 區分日記可恢復的特質與不會恢復的進度、起始物品獎勵。
- 共用特質名稱保留適用各模組的中性譯名；效果互不相同的共用說明仍交由各模組顯示原文。

### Notes

- 本次僅維護原已支援模組；未同步 As1 快照，未新增或維護 Lua 相容層。
- FamilyZ Advanced Medicine 的檔名與配方鍵調整已有對應翻譯；Nested Health Info 已移除的兩個文字不再被使用，保留既有來源資料、不另造翻譯。
- 遊戲本體翻譯保護、最低支援版本、Mod ID 與 Workshop ID 維持不變。

## [42.20.4-1.27.6] - 2026-09-13

### 玩家摘要

- **跟上 7 個原已支援模組，補譯 233 個新字串、修訂 22 個既有說明。** 繁中與簡中皆逐鍵對照新版原文維護。
- **AllInfo 補上 183 個字串並修訂 22 個說明。** 新版設定分類、釣魚、畜牧、醫療與裝備提示補齊中文；負重、耐力、恐慌及駕駛特性說明跟上新版。
- **Tikitown 補上 31 個字串。** 急救練習假人、六種練習配方，以及 Proxima 醫療訓練錄影帶與字幕都有中文。
- **Extraction Mode 補上 7 個字串。** 合作與撤離 PvP 模式、突襲輪換間隔及附近撤離訊號都有中文，並清楚說明 PvP 設定不影響合作模式。
- **Cats Mod 補上 6 個字串。** 貓咪突然撲來的提示、趴上肩膀快捷鍵及替代按鍵說明補齊中文。
- **Smart Radial Menu 補上 4 個新版設定字串。** 自訂模組選單與原版環形選單的顯示順序都有中文。
- **Take A Bath And Shower 補上 2 個設定字串。** 自動更換衣物時保留哪些裝備，以及沐浴仍會弄溼衣物的限制，現在都有完整說明。
- **支援版本與安裝方式不變。** 仍支援 Build 42.20.4+；重新啟動遊戲即可載入新翻譯，無須重開存檔。

### Added

- 新增 233 個雙語字串：AllInfo 183、Tikitown 31、Extraction Mode 7、Cats Mod 6、Smart Radial Menu 4、Take A Bath And Shower 2。

### Changed

- 修訂 AllInfo 的 22 個特性說明，跟進新版數值、條件與效果。
- 移除 AllInfo、Dead Magic 與 Tikitown 已不再使用的 61 個原創舊字串；現行附魔物品與石灰漿名稱保留既有中文。

### Fixed

- AllInfo 不再沿用搜刮屍體增加壓力、短眠者額外恢復及舊版駕駛速度限制等過時說明。
- 補齊自動換裝保留項目的大小寫、分隔方式與沐浴效果限制。

### Notes

- 本次只維護原已支援模組的文本；未同步 As1 快照，未新增或維護 Lua 相容層。
- 遊戲本體翻譯保護、最低支援版本、Mod ID 與 Workshop ID 維持不變。

## [42.20.4-1.27.5] - 2026-09-12

### 玩家摘要

- **跟上 6 個原已支援模組，補譯 357 個新字串、修訂 65 個既有字串。** 繁中與簡中皆逐鍵對照新版原文維護。
- **Tomb's Wardrobe 替代版補上 129 個字串。** 新版服飾穿戴選單、背包容量與減重設定補齊中文；墨鏡的高低位置不再誤用低腰穿著的說法。
- **Extraction Mode 補上 97 個字串並修訂 11 個說明。** 新交易品項、服務與車輛路線封鎖提示都有中文；死亡處理補上保留全部裝備選項，並釐清隨機損失裝備的向上取整規則。
- **Global Storage SiK 補上 39 個字串並修訂 28 個說明。** 存取確認、目錄傳輸、區域規則與磁碟操作補齊中文；清楚區分終端機已安裝軟碟機與物品欄持有裝置的條件。
- **Dynamic Traits 補上 56 個字串並修訂 12 個名稱與說明。** 新特質、情緒管理書製作與設定補齊中文；過敏、感冒與選配能力懲罰說明跟上新版，木工不再誤稱伐木工人。
- **Cats Mod 補上 18 個字串。** 貓咪外出提袋、收納與放出動作，以及距離、忙碌與乘車限制都有中文，貓碗名稱也能在新版正確顯示。
- **Simple Suppressors 補上 18 個字串並修訂 14 個說明。** 機油存量、乾涸損傷、高溫磨損、消音範圍與製作要求跟上新版，不再顯示舊的耐久發數與漏油規則。
- **支援版本與安裝方式不變。** 仍支援 Build 42.20.4+；重新啟動遊戲即可載入新翻譯，無須重開存檔。

### Added

- 新增 357 個雙語字串：Tomb's Wardrobe 替代版 129、Extraction Mode 97、Dynamic Traits 56、Global Storage SiK 39、Cats Mod 18、Simple Suppressors 18。

### Changed

- 修訂 65 個既有字串：Global Storage SiK 28、Simple Suppressors 14、Dynamic Traits 12、Extraction Mode 11。
- 跟進服飾與特質模組的新版命名，保留其他模組共用文字的中性譯名。
- 移除 Cats Mod 與 Simple Suppressors 已不再使用的 6 個舊字串。

### Fixed

- 修正木工被誤稱為伐木工人，以及新版墨鏡選單誤用低腰穿著的問題。
- 補回 Global Storage SiK 對軟碟機必須安裝於終端機的條件。
- 補齊 Extraction Mode 簡中死亡處理的適用範圍與隨機損失裝備的取整說明。

### Notes

- 本次只維護原已支援模組的文本；未同步 As1 快照，未新增或維護 Lua 相容層。
- 遊戲本體翻譯保護、最低支援版本、Mod ID 與 Workshop ID 維持不變。

## [42.20.4-1.27.4] - 2026-09-11

### 玩家摘要

- **跟上 9 個原已支援模組，補譯 294 個新字串、修訂 177 個既有字串。** 繁中與簡中皆逐鍵對照新版原文維護。
- **Pixel Strike Indicator 補上 192 個字串並修訂 166 個設定與說明。** 世界資訊規則、血條與傷害數字的預設外觀、設定代碼分享、存檔槽與預覽操作補齊中文；權限限制、連續命中合併及減少動態的說明跟上新版。
- **MedievalZ 補上 51 個裝備與製作文字。** 新增的中世紀護甲、零件與不同樣式罩袍都有中文，物品名稱與製作選單保持一致。
- **M923 軍用卡車補齊 16 個新版製作選單。** 車門、裝甲、貨箱木板等配方不再因新版更換名稱而顯示英文。
- **自動操作與貓咪互動補齊中文。** AutoAll 新增 14 個、修訂 5 個字串，彈藥裝盒與裝箱的來源及剩餘數量更清楚；Cats Mod 補上 8 個呼喚、距離與冷卻提示；Sleep-to-Sleep 補上 7 個休息統計文字。
- **PhunCure 的機率單位不再混淆。** 兩個版本分別使用萬分比與百分比，現在會並列各自的填值方式；PhunCure 2 另補上 6 個診斷提示。
- **統計與停水停電說明更準確。** KillCount 釐清死亡後統計與不重置伺服器的設定；Immersive Blackouts 說明日期欄位變空白代表輸入格式無效。
- **支援版本與安裝方式不變。** 仍支援 Build 42.20.4+；重新啟動遊戲即可載入新翻譯，無須重開存檔。

### Added

- 新增 294 個雙語字串：Pixel Strike Indicator 192、MedievalZ 51、M923 軍用卡車 16、AutoAll 14、Cats Mod 8、Sleep-to-Sleep 7、PhunCure 2 診斷提示 6。

### Changed

- 修訂 177 個既有字串：Pixel Strike Indicator 166、AutoAll 5、KillCount 2、Immersive Blackouts 2、PhunCure 共用機率說明 2。
- Pixel Strike Indicator 的世界權限、個人外觀、設定代碼與預覽操作說明跟進新版，移除一個上游已退役的舊分類文字。

### Fixed

- PhunCure 兩版本的掉落率說明分別標明萬分比與百分比，避免以錯誤單位填寫設定。
- 修正 KillCount 對不重置伺服器的設定指示，以及 Pixel Strike Indicator 對未受光照目標的說明。
- 修正新版 M923 製作選單缺少中文的問題。

### Notes

- 本次只維護原已支援模組的文本；未同步 As1 快照，未新增或維護 Lua 相容層。
- 遊戲本體翻譯保護、最低支援版本、Mod ID 與 Workshop ID 維持不變。

## [42.20.4-1.27.3] - 2026-09-10

### 玩家摘要

- **補譯 98 個新字串，修訂 38 個既有字串。** 繁中與簡中皆逐鍵對照各模組新版原文維護。
- **Cats Mod 補上 67 個字串。** 貓咪迷路與重逢、送禮、天氣反應、個性和相伴統計都有中文。
- **Simple Suppressors 補上 26 個字串並修訂 36 個設定與說明。** 消音器相容性、熱度顯示、製作進程及口徑選擇補齊中文；機油說明跟上新版，不再誤寫成定期換油或拆下濾清器就立刻損傷引擎。
- **Extraction Mode 的任務地點跟上新版。** 零號病人樣本改至路易斯維爾總醫院尋找；另補上車庫缺少提示與供暖目標溫度設定，共新增 3 個、修訂 2 個字串。
- **Better Clothing Info 補上 2 個設定文字。** 衣物除錯資訊開關與說明補齊中文，可辨識物品類型及穿戴部位。
- **Motorious Zone 新增車系保留各自原名。** 虛構品牌與真實車名附加模組共用同一個代號，維持各自的英文名稱，避免中文翻譯改掉玩家選用的命名方式。
- **支援版本與安裝方式不變。** 仍支援 Build 42.20.4+；重新啟動遊戲即可載入新翻譯，無須重開存檔。

### Added

- 新增 98 個雙語字串：Cats Mod 67、Simple Suppressors 26、Extraction Mode 3、Better Clothing Info 2。

### Changed

- Simple Suppressors 的 36 個設定名稱與說明跟進新版分類、口徑開關、機油損傷門檻及舊換油設定的停用狀態。
- Motorious Zone 新增車系沿用既有命名衝突裁決，保留主模組與真實車名附加模組各自的英文名稱。

### Fixed

- 修正 Extraction Mode 兩段零號病人樣本任務文字仍指向舊醫院的問題。
- 修正 Simple Suppressors 機油過低損傷的間隔、加倍條件與預設值說明。

### Notes

- 本次只維護原已支援模組的文本；未同步 As1 快照，未新增或維護 Lua 相容層。
- 遊戲本體翻譯保護、最低支援版本、Mod ID 與 Workshop ID 維持不變。

## [42.20.4-1.27.2] - 2026-09-09

### 玩家摘要

- **跟上 11 個原已支援 MOD 的文本更新，補譯 536 個新字串、修訂 118 個既有字串。** 繁中與簡中皆逐鍵對照原文維護。
- **SnackTime89 補上 376 個字串。** 未開封麥片、收藏卡與貼紙名稱、卡片說明及檢視選單補齊中文，年份與收藏編號完整保留。
- **Simple Suppressors 補上 37 個字串並修訂 88 個說明。** 機油補充與保養、漏油、消音器維修及受熱效果都有中文；製作需求、耐久度與戰利品設定跟上新版。
- **Knox Chronicles 補上 37 個字串並修訂 18 段任務文字。** 供水任務的兩階段維修、材料與工具需求、危險提醒及獎勵更清楚，並補上主選單閃光效果的光敏警語。
- **自動化與特質設定跟上新版。** AutoAll 的操作與設定文字、Evolving Traits World 的哮喘及勇氣進度說明，繁簡兩側同步更新。
- **其他模組補譯。** P4 My-So-Called Snack 新增 12 張小浣熊男孩貼紙及說明；另補上 WayMoreCars、ExerciseWithCorpses、Functional Appliances 與 PSR 的新增或改寫文字。
- **服飾選單更精確。** Frockin Splendor 補上 12 個分類文字，並修正共用的衣物閉合與往下調整動作，避免把其他模組的操作誤寫成扣夾克或穿低衣物；左右穿戴方向尚待上游釐清，維持原值。
- **支援版本與安裝方式不變。** 仍支援 Build 42.20.4+，Mod ID 與 Workshop ID 不變；重新啟動遊戲即可載入新翻譯，無須重開存檔。

### Added

- 新增 536 個雙語字串：SnackTime89 376、Simple Suppressors 37、Knox Chronicles 37、AutoAll 24、P4 My-So-Called Snack 24、Evolving Traits World 16、Frockin Splendor 12，以及其他原已支援模組合計 10 個。

### Changed

- 修訂 118 個既有字串，繁中與簡中皆跟進新版原文；不以自動簡繁轉換取代翻譯。
- 收藏品沿用現行食品品牌與貼紙系列譯名，保留卡片上的專名、年份及編號。

### Fixed

- 修正消音器戰利品、磨損、音量與相容性說明中的過時條件，並避免把單次補油量誤寫成最終油位上限。
- 修正共用服飾選單過度限定衣類與動作的譯文；未能證實的左右方向不擅自改寫。

### Notes

- 本次只維護原已支援模組的文本；未同步 As1 快照，也未新增或維護 Lua 相容層。
- Frockin Splendor 的左右穿戴文字仍待上游釐清，相關問題保留追蹤；不將尚未證實的方向標示為已完成。
- 遊戲本體翻譯保護與最低支援版本維持不變。

## [42.20.4-1.27.1] - 2026-09-08

### 玩家摘要

- **跟上 14 個 MOD 的上游更新，補譯 207 個新字串、修訂 133 個既有字串。** 繁中與簡中皆逐鍵對照原文維護。
- **Hot Brass Ammo Crafting 補上 85 個字串。** 彈頭、底火、整盒材料、裝填工作檯，以及組裝、拆解與裝盒配方都有中文。
- **Burd's Survival Journals 補上 53 個新字串並修訂 11 個說明。** 涵蓋日記維護、收益遞減恢復、每位玩家獨立領取與 Lifestyle 志向還原；材料名稱與遊戲物品欄一致。
- **Global Storage SiK 補上 39 個新字串並修訂 69 個說明。** 分類修正、無主網路繼承、管理員選項與物品轉移狀態皆跟上新版；容器範圍與終端連結距離的說明分開呈現。
- **Cats Mod 的自動活動設定補齊中文。** 睡意、玩耍、抓癢、趴肩與伸展等 16 個狀態或設定文字，保留各自的距離、次數與冷卻條件。
- **食品與電子物品名稱跟上原文。** P4 My So-Called Snack 的巧克力、貼紙改用 SPIFFOMAN 新名稱；Better Electronics 的簡中警報器與手冊名稱不再沿用過時標題，並補上水獺鼻。
- **修正容易誤解的說明。** AmmoMaker 的產量單位由舊文 0.02g 更新為 20g；Simple Suppressors 明確說明 .44 消音器可裝在沙漠之鷹，但不支援 .44 馬格南左輪手槍；兩則貼紙名稱移除多餘反斜線。
- **其他更新。** Authentic Z 水兵帽、TNFP 彈匣、OC's Packing 木炭整箱、AutoLoot 排除不需要物品、Guns of Marz 彈匣分類，以及 Arcadia 小型丙烷儲存站設定文字。
- **安裝方式與支援版本不變。** 仍支援 Build 42.20.4+，Mod ID 與 Workshop ID 不變；重新啟動遊戲即可載入新翻譯，無須重開存檔。

### Added

- 新增 207 個雙語字串：Hot Brass Ammo Crafting 85、Burd's Survival Journals 53、Global Storage SiK 39、Cats Mod 16，以及其他原已支援模組合計 14 個。

### Changed

- 依原文更新 133 個既有字串；其中繁中實際改值 122 個、簡中實際改值 101 個，兩語分別審核，不以自動簡繁轉換代替翻譯。
- 移除日記與全域倉儲模組已不再使用的 10 個原創舊字串；已確認沒有其他模組繼續使用這些代號。

### Fixed

- 修正貼紙名稱中的多餘反斜線，並將日記維護所需材料對齊遊戲官方名稱。
- 修正 AmmoMaker 與 .44 消音器的過時說明，以及 Better Electronics 簡中名稱與原文不符的問題。

### Notes

- 本次只維護原已支援模組的文本更新；未新增 MOD、未同步 As1 上游快照，也未新增或維護 Lua 相容層。
- 保留原有遊戲本體翻譯保護；最低支援版本仍為 Build 42.20.4。

## [42.20.4-1.27.0] - 2026-09-07

### 玩家摘要

- **跟上 19 個 MOD 的上游更新，補譯 1,143 個新字串。** 最大宗是 Global Storage SiK 大改版（603：整套物品分類階層「食物與飲料 > 易腐壞 > …」、終端機／區域／網路管理介面、除錯分類與 DETAIL 子日誌沙盒）、Pixel Strike Indicator（170：載具狀況條、環境傷害、爆炸 BOOM!! 效果、預設組合與即時預覽）、Gun Attachment 3D Preview（120：配件槽名、戰術連動手錶迷你 HUD、彈匣目錄、預設組合）、Mathebas Infinite Ammo（79）、Cye's Push Doors（56：強制開啟、屍群推開數量、PvP）、Knox Chronicles（47：信用點、日誌、設施）等。
- **修訂 129 個上游改文的既有譯文。** Pixel Strike Indicator 的 91 段沙盒／選項說明依上游整段改寫重譯；Global Storage SiK 21 個（成員／群組術語改名、程式設計流程改文）；Cye's Push Doors 15 個沙盒說明；Alice's Weapon Sling 的舊減重零件改標「舊版物品 - 請勿使用」。

### Added

- **跟上 19 個原始 MOD 的上游文本更新，補譯 1,143 個新鍵**（#426–#444 可能過時 issue）：Global Storage SiK 3750612158（603，`own_translations`）、Pixel Strike Indicator 3793657917（170，own lane 目錄 `sources/mods/3793657917/`）、Gun Attachment 3D Preview 3781102421（120）、Mathebas Infinite Ammo 3495695428（79）、Cye's Push Doors 3780683663（56）、Knox Chronicles 3778350501（47）、alice's Weapon Sling 3775549570（18）、blackout predators 3766513120（17）、Modern Firearms System 3633421539（12：QBU-203 精確射手步槍等）、Immersive Blackouts（5）、Vanilla Outfits Expanded（4：連帽衫 (運動套裝)／長褲 (迷彩) 等沿用括號屬性格式）、AutoTailoring（3）、guns93（2：柯爾特單動陸軍左輪手槍）、LPTB42／Livestock Panel Plus（各 2）、Cheat Menu PX／PSR／AutoAll（各 1）。

### Changed

- **依上游改文修訂既有譯文 129 鍵**：Pixel Strike Indicator 91 鍵直改 own 目錄 CN＋corpus（上游整段改寫沙盒／選項 tooltip，重譯並補齊中英數間距；27 鍵僅同義改寫維持原譯）；As1 lane 35 鍵走 `cn_overrides.json`（帶 `as1_value` 錨點）＋corpus＋`ch_review_state`——Global Storage SiK 19（`Family`→`Group` 群組改名、`Programming` 系列改文與 `%1` 佔位符、分隔符 `·`→`|`、Relay／Addons tooltip 全改寫）、Cye's Push Doors 15（沙盒說明改寫）、Gun Attachment 3D Preview 1（`Toggle Loadout` On/Off 格式）；own 層 3 鍵（GS `DebugCatSiKUI` 2、Alice `WeightReductionPart`→`Legacy Item - Do Not Use`「舊版物品 - 請勿使用」）。
- Pixel Strike Indicator 上游移除 `UI_PSI_Reset`／`_tooltip` 2 鍵，自 own 目錄與 corpus 同步退役。其餘上游移除鍵（GS 23、Immersive Blackouts 4、MIA 1）屬 As1 衍生層或 own 層錨點缺口，維持 report-only 不動。

### 驗證

- 翻譯由 5 個平行 lane 逐鍵直寫 ch／cn，再由 Codex（gpt-6-astra，ultra）＋Grok 兩條唯讀 lane 對抗複核：Codex 50 項採納 49（`SHELL HOLDER`「彈殼托」→「霰彈固定器」、配件圖例「提升／下降」→「有利變化／不利變化」、`Crowd Opening Capacity`→「開門可推開的殭屍數量」、傷口提示「咬傷是否已感染」→「玩家是否因咬傷而感染」、Masonry 對齊本體「石工」、PSI 名稱對齊既有「像素打擊指示」、31 處中英數間距；拒絕 `QBU203` 保留裸型號——沿用同 MOD `QBU-191 精確射手步槍` 格式）；Grok 25 項採納 19（`Open Red`→狀態分頁、cn「物件」→「物体」×5、Ingredient→食材、Produce→蔬果／果蔬、Clothing 衣物→服裝對齊路徑鍵、Literature→書刊、Bags→袋子、`uses`→次；拒絕 Tactical Link 連動→連結與含亂碼的 5 項）。lint 棘輪另修 12 處（查看→檢視×5、點擊→點選×3、算法→演算法、登錄→登記／合格／選取）、裁決 15 鍵 keep 登記 `ch_review_state`。
- build 綠、`verify_dist` 16/16 PASS、冪等雙跑 183 檔零 diff、owner decision gate 綠、`test_vanilla_no_override` 零覆蓋、`test_serialization` 全合規、`lint_ch` 棘輪全零、`manifest` 重生（PSI 161→329 鍵）＋`--check` 零漂移、CI 18 支回歸測試＋tracker self-test 全過；`--cn-diff v42.20.4-1.26.0` CN 改值 1,272 鍵、待複核 0。

## [42.20.4-1.26.0] - 2026-09-06

### 玩家摘要

- **新收錄 1 個 MOD：Pixel Strike Indicator & Health Bar（像素打擊指示與血條）。** 打中目標跳出傷害數字、爆擊／爆頭／秒殺／落空／升級特效、殭屍與動物血條、韌性條與血量百分比——模組選項頁全部選項與說明、沙盒 20 項伺服器上限設定與長篇說明共 161 個字串，繁簡皆有。兩個模組選項頁的頁名是作者寫死在程式裡的英文，翻譯包補不了。
- **跟上 15 個 MOD 的上游更新，補譯 215 個新字串。** 含 Break Big Rocks 全套鍛造／鑄造工具配方、HydeCo Clay 金屬條／錠的瓷模具鑄造與重鑄配方、Evolving Traits World 七個動態特質（控槍人士／樂天派／理想體重／奧運選手／靜如處子／拆解專家／街頭混混）的沙盒選項、AutoAll 自動烹飪取水與治療／錄影帶新選項、P4 My So-Called Toy 的「斯皮福電子雞」玩具與傳單、Take A Bath 汙垢清洗沙盒、NeatUI XP Drop 新選項、Knox Chronicles 日誌 NPC 頁等。
- **修訂 30 個上游改文的既有譯文。** FNVG 夜視儀支架去掉「頭戴式」並替零件加「(零件)」標示、沙盒說明改為「決定此物品的稀有度」；HydeCo Clay 鋁／黃銅／銅的鑄造配方由「條」改為「錠」；TT PowerPlant 右鍵動作「注射興奮劑」→「服用藥物」；ETW 精神狀態說明「憤怒」→「無聊」；AutoAll 劣質食材門檻說明改由「避免變質和燒焦的食物」選項獨立控管；Lean And Lie 按鍵鎖定說明補上睡袋／帳篷與分割畫面不套用一段。

### Added

- **收錄 #410 Pixel Strike Indicator & Health Bar（3793657917）原創翻譯，共 161 鍵**（own lane，`sources/mods/3793657917/`；registry／watchlist／`sources/en` 鏡像同步落地）：上游自帶可載入的 `Translate/EN/UI.json`（114 鍵：模組選項頁的選項名、選項值、tooltip）與 `Sandbox.json`（47 鍵：20 項伺服器上限設定與多段 `<RGB:>` 分色長說明），有效分支僅 `42/`，零 vanilla 碰撞、零跨 mod 衝突。CH/CN 逐鍵對照 EN 人工直寫；術語對齊本體官方（韌性／韧性、殭屍故事／僵尸设置、末日／启示录、加固板、滑鼠右鍵／鼠标右键），圖片字 CRITICAL!!／HEADSHOT!!／INSTAKILL!!／MISS／LEVEL UP!! 與字型名保留英文；Sandbox 長說明保留段落與 `<RGB:>` 標記、依中文每行 16–20 字重新斷行。`PSI_Options.lua:44`／`:115` 的兩個選項頁名為 Lua 寫死字面，不走翻譯表、不處理，已於 `mod_names_zh.note`／SUPPORTED_MODS 公開並請申請者向作者回報。
- **跟上 15 個原始 MOD 的上游文本更新，補譯 215 個新鍵**（#411–#425 可能過時 issue；`own_translations.json`）：Break Big Rocks（48：組裝／鍛造／鑄造／製作／熔鑄全套工具配方名與「BBR 鍛造」分類，工具名逐一對齊本體官方物品名）、HydeCo Clay（46：瓷模具鑄造鐵／鋼條與錠、條↔錠重鑄、簡易臺鉗零件、臺砧／方砧模具、取出各金屬錠、木棧板堆疊）、Evolving Traits World（38：七個特質的沙盒標題／需求欄／tooltip，特質名沿用既有 `UI_trait_*` 譯名、技能名對齊本體）、AutoAll（34：自動烹飪先取水、受汙染水、治療缺工具／缺乾淨繃帶、夾板、錄影帶只看已讀技能書、健康下限、忽略非敵對 NPC、休息時閱讀）、TT PowerPlant（14：Proxima 醫療線 ImmunoStasis 系列物品／配方／tooltip）、P4 My So-Called Toy（13：Spiffotchi 統一譯「斯皮福電子雞／斯皮福电子鸡」，含 42.20.4 新格式傳單版面資料）、Take A Bath And Shower（8：入浴劑效果時限、汙垢清洗）、NeatUI XP Drop（8）、Knox Chronicles（5：日誌 NPC 頁、遺體名）、Vanilla Outfits Expanded（1：工裝短褲）。

### Changed

- **依上游改文修訂既有譯文（22 個 As1 lane 鍵走 `cn_overrides.json`＋corpus，8 個 own 鍵直改）**：
  - FNVG（#413，17 鍵）：`Night Vision Head Mount`→`Night Vision Mount`——夜視儀支架去「頭戴式」（物品名、快捷欄附件名、配重安裝／拆下配方、沙盒選項名）；四款夜視儀與支架的 `_PART` 物品補「(零件)」以區分整件；沙盒 tooltip 由「百分比生成機率」改為「決定此物品的稀有度」，Rhino 支架補「設定為0可禁止生成」。6 個 `spawn chance`→`spawn probability` 語意未變、譯文維持。
  - HydeCo Clay（#418）：`Cast Aluminium/Brass/Copper Bar`→`… Ingot`，配方名「鑄造X條」→「鑄造X錠」（含 `Recipe_` 孿生鍵共 6 鍵）；既有 `SmashClay*` 6 鍵一併對齊本體物品名（檯式鐵砧→臺砧、塊狀鐵砧→方砧、臺鉗→簡易臺鉗）。
  - Evolving Traits World（#411）：`UI_ETW_Vitals_Mental_tooltip` 取樣項目 anger→boredom（憤怒→無聊）；`UI_trait_NoodleLegsDesc` 上游把技能名 Sprinting 改為本體現行 EN 名 Running，本體 CH／CN 仍是「衝刺／冲刺」故譯文不動、只更新 `en` 錨點；`UI_trait_PetTherapyDesc` 僅上游錯字修正，不動。
  - TT PowerPlant（#412）：`ContextMenu_Tikitown_Inject` `Inject Stim`→`Take Medicine`，「注射興奮劑」→「服用藥物」。上游把 `ImmunoStasis3`／`NeuroCline7R` 物品名改由 `Translate/EN/ItemName.json` 供給，既有 own 譯文照樣生效、不退役。
  - Project Cook（#415）：`IGUI_PJCK_CookingTooltip` `Open Cooking Panel`→`Cooking`，「開啟烹飪面板」→「烹飪」。
  - Lean And Lie（#421）：`UI_optionscreen_TchAL_KeyLock_tooltip` 補譯新增的「地面（睡袋、帳篷）與分割畫面不套用」一段。
  - AutoAll（#423）：`UI_AA_opt_cookBadFromLevel_tt` 變質食材移出等級門檻、改由「避免變質和燒焦的食物」選項獨立控管。
  - Knox Chronicles（#424）：`UI_KCMAIN_REPAIR_WORKBENCH` `Repair workbench`→`Repair`，「維修工作檯」→「維修」。
- 未進缺口的新增鍵皆有明確原因：`script_item`／`script_craftRecipe` 區塊名屬純變更偵測（TT 8、HydeCo 34、P4 2、VOE 3、RotatorsLib 1）；Break Big Rocks 的 47 個 `Recipe_BBR …` 落在 PZ 不載入的 `Recipes_EN.json`（B41 死檔，B42 只查 `Recipes.json` 裸區塊名）；twistdwimc 6 鍵與 TT 3 鍵此前已出貨。

### 驗證

- 翻譯由 4 個平行 lane 逐鍵直寫 ch／cn，再由 Grok＋Codex 兩條唯讀複核 lane 對抗審查；採納 2 項修正（AutoAll `ripped sheet` 對齊本體 `Base.RippedSheets`「碎布／碎布条」、`always watched`「一律照看」→「一律照常觀看」），另依 lint 棘輪修 3 處（`對象`→「患者」、`查看`→「檢視」×2）。
- build 綠、`verify_dist` 16/16 PASS、冪等雙跑 183 檔零 diff、owner decision gate 綠、`test_vanilla_no_override` 零覆蓋、`test_serialization` 全合規、`lint_ch` 棘輪全零、`manifest --check` 零漂移、CI 18 支回歸測試＋tracker self-test 全過；`--cn-diff v42.20.4-1.25.0` CN 改值 250 鍵、待複核 0。`test_print_media_contract` 的出貨 `_info` 數量棘輪 19→20（P4 傳單）。

## [42.20.4-1.25.0] - 2026-09-05

### 玩家摘要

- **新收錄 2 個服裝 MOD。** Vanilla Gear Expanded（執法單位制服與戰術裝備）與 Vanilla Outfits Expanded（急救員制服、阿拉伯頭巾、骷髏包巾、冬季外套等）共 88 個物品名，繁簡皆有。
- **跟上 14 個 MOD 的上游更新，補譯 494 個新字串。** 含 VorpallySauced 三卷講道錄音帶逐句字幕、AmmoMaker《彈藥世界》月刊、Authentic Z 警用背包、Evolving Traits World 新特質說明等。
- **繁中特質名全面對齊遊戲本體。** 各 MOD 沙盒設定與配方裡提到的本體特質，改成你在角色特質列表實際看到的名字（無所畏懼→勇敢、畏首畏尾→懦弱、伐木工→斧頭人、麻木不仁→麻木、眼疾手快→靈巧、學習神速→學習高手、嗜菸如命→老菸槍……），共 340 處。
- **修訂 26 個上游改文的既有譯文**，統一 VorpallySauced「悸動」譯名。

### Added

- **收錄 #393 Vanilla Gear Expanded（3401134276）與 #394 Vanilla Outfits Expanded（3783094058）原創翻譯，共 88 個物品名**（own lane，`sources/mods/<wid>/`）：兩個 mod 皆無 `Translate/EN`，文本只有 `42/media/scripts` 的 item DisplayName（module `VGE`／`VOE`），零 vanilla 碰撞、零跨 mod 衝突。CH/CN 逐鍵對照 EN 人工直寫，參照本體官方服裝譯名（防彈背心、阿拉伯頭巾、包巾、獄警、胸掛等）。VGE `Shirt_PrisonGuardRiot` 上游 DisplayName 漏尾逗號屬上游 script 格式錯誤，不補、已於支援清單註記。
- **跟上 14 個原始 MOD 的上游文本更新，補譯 494 個新鍵**（#395–#408 可能過時 issue；`own_translations.json`）：
  - VorpallySauced（3645781559）：新增三卷講道錄音帶「血債未償 I／II／III」共 311 鍵逐句字幕（`Recorded_Media.json`）、錄音帶物品名，以及戰地秘錄／沙盒成長模式等 UI 與 Sandbox 新鍵。講道經文採和合本，術語沿用悸動／銘印／羈絆／血契。
  - FruitTreeChop（75）、AlicesMultiWear（`*_LB` 下背背包）、guns93（柯爾特單動陸軍左輪與握把）、AmmoMaker（回收配方、《彈藥世界》1–5 月刊、沙盒）、Evolving Traits World（腿部骨折／一無所有／受傷沙盒）、Authentic Z（警用／SWAT／警長背包 Tier 1–3、製作分類）、Detailed Skill Tooltips（焊接數值）、KnoxChronicles（內容更新通知）、AP（Aegis 區域訊息）、TwisTonFire QoL、HMW（Hello Kitty 吉他）、AllInfo。

### Changed

- **CH 本體特質名對齊本體官方繁中（#409）**：corpus 與 own 層共 **340 處**把「As1 簡中特質名換字形」改為本體 CH 玩家實際看到的名字——無所畏懼→勇敢、畏首畏尾→懦弱、伐木工→斧頭人、麻木不仁→麻木、眼疾手快→靈巧、笨手笨腳→手指不靈、快速恢復→恢復快、學習神速→學習高手、井井有條→有條理、視夜如明→貓眼、嗜菸如命→老菸槍 等 62 個特質（ETW／SOTO／Hepha／BCR／GydeTraitMags／ZeroToChad／XVirus／InventoryTetris／NumbTrait 等 mod 的沙盒與配方文案）。逐鍵對照上游 EN 判定「是否在指本體特質」，一般敘述（焊工面罩、伐木工襯衫、JOJO 星塵鬥士）與 mod 自訂同名特質（Calloused、Frail、SQ 夜貓子）不動。NumbTrait 的 mod 自訂 Numb 階級改譯「無感」，避免與本體 Desensitized「麻木」撞名。`lint_ch [A]` 新增「本體特質名」75 條規則當棘輪。
- **tracker layer-A 基準拆成每 wid 一檔**：`tracker-state/en_corpus_hashes.json`（50.8 MB，已觸 GitHub 單檔 50 MB 警告、每次 backfill 全檔重寫）拆為 `tracker-state/en_corpus_hashes/_meta.json`＋`<wid>.json`（669 檔）。記憶體形狀不變，所有 consumer 統一走 `tracker.load_corpus_hashes()`／`write_corpus_hashes()`；backfill 逐 mod 只寫該 mod 一檔。不影響翻譯內容。
- **依上游改文修訂既有譯文**：
  - VorpallySauced：Pastor Mike Reeves 併入 R.L. Morrison、日誌改名「持刃者戰地秘錄」（物品名／配方／日誌標題／`Open Journal`→「翻開秘錄」）、`CompIntro_I/II/IV/V/VI` 與 `JournalIntro_Manifestations` 對應段落改寫（`cn_overrides.json`＋corpus）。
  - VorpallySauced：統一 The Stir 譯名——`CompIntro_I/II/V/VI/VIII` 五段長文殘留的「異動／异动」全部改為「悸動／悸动」，與同 mod 其餘 UI 鍵及新增講道字幕一致。
  - AllInfo：Ax-pert／體重系列特質效果依 B42.20 新機制更新（擒抱效果、撲窗絆倒），繁中體重特質名對齊本體官方（肥胖／嚴重過輕／骨瘦如柴）；`ThreadPick` 改為芳綸線。
  - Evolving Traits World：`UI_trait_DeprivedDesc`／`UI_trait_InjuredDesc` 補上新增的機制說明；`UI_trait_QuietDesc`／`UI_trait_ScrapperDesc` 移除上游已刪除的技能加成句。
  - AmmoMaker `Sandbox_ammomaker_BirdExYield_tooltip` 補上 0.02g 口徑；guns93 `IGUI_ContextMenu_ForParts` 補上「(銷毀)」。
- **owner 衝突裁決**：`ContextMenu_LowerBack`／`ContextMenu_OnBack`（Alice 兩個 mod vs LegendaryDuffelbag）登記 translate，維持現值「裝備在後腰」／「裝備在背部」。

### 驗證

- 翻譯由 5 個平行 lane 逐鍵直寫 ch／cn，再由 3 條 Grok 複核 lane 對抗審查；採納 15 項修正（AmmoMaker 藥筒／榴彈殼句型對齊、FruitTreeChop 果名對齊本體、講道跨鍵語意反轉 2 處等），駁回 4 項（`UI_trait_BrokenLegDesc` 為多 owner 中性裁決、體重特質名以本體 CH 為準）。
- build 綠、`verify_dist` 16/16 PASS、冪等雙跑 183 檔零 diff、owner decision gate 綠、`test_vanilla_no_override` 零覆蓋、`test_serialization` 全合規、`lint_ch` 棘輪全零、`manifest --check` 零漂移；`--cn-diff v42.20.4-1.24.4` CN 改值 517 鍵、待複核 0。

## [42.20.4-1.24.4] - 2026-09-05

### 玩家摘要

- **模組清單新增專屬圖標。** 遊戲的 Mods 管理清單中，本包現在會顯示自己的「CH」圖標，一眼就能從一長串模組裡找到。
- **更新封面圖。** Workshop 與遊戲內的封面（poster／preview）換上新版視覺。
- **純外觀更新，文案與功能皆未變動。** 本次未新增支援 MOD、未修改任何翻譯字串與遊戲機制；仍支援 Build 42.20.4+，Mod ID 與 Workshop ID 不變。

### Added

- **模組清單圖標**：新增 `MOD/.../42/CH.png`（32×32）並於 `mod.info` 登記 `icon=CH.png`。

### Changed

- **更新封面**：`MOD/.../42/poster.png` 與 `MOD/MinidoracatModLangFor42/preview.png`（兩者同圖）。

### 驗證

- build 綠、`verify_dist` 16/16 PASS（未帶 `--allow-missing-as1`，含 As1 來源漂移檢查）、
  冪等雙跑 183 檔零 diff、`lint_ch` 棘輪全零；相對 `v42.20.4-1.24.3` 的 CN 改值 0 鍵、
  待複核 0 鍵；`manifest --check` 四個生成物零漂移。
- 本輪未動真相層與任何文本，`STEAM_DESCRIPTION.md` 的覆蓋率／模組數宣稱沿用上一版事實，無需重算。

## [42.20.4-1.24.3] - 2026-09-05

### 玩家摘要

- **修正 SOTO 沙盒設定的特質名稱。** 簡中「替笨如牛」修正為遊戲本體的「体笨如牛」；繁中同步使用本體特質名「笨拙」。
- **統一 Plysken 系列沙盒標題。** 冷凍革命與附件系統重製版統一使用「普利斯肯」，與太陽能革命、灌溉管道的既有沙盒名稱一致。
- **僅修正文案，功能與安裝方式不變。** 本次未新增支援 MOD、未修改遊戲機制；仍支援 Build 42.20.4+，Mod ID 與 Workshop ID 不變。

### Fixed

- **修正沙盒設定錯字與同系列譯名不一致**（[#391](https://github.com/Minidoracat/MinidoracatModLangFor42/issues/391)）：
  - `Sandbox_SOTO_ClumsyRemovable`：修正 As1 簡中原值的「替笨如牛」為本體特質名「体笨如牛」；繁中同步對齊本體的「笨拙」。
  - `Sandbox_PFR`／`Sandbox_PAR`：繁簡兩側的沙盒標題統一使用「普利斯肯」，與既有 `Sandbox_PSR`／`Sandbox_PIP` 一致；保留「附件系統重製版」的既有用詞。

### 驗證

- build 綠、`verify_dist` 16/16 PASS（含 As1 來源漂移檢查）、冪等雙跑 183 檔零 diff、
  owner decision gate 綠、`lint_ch` 棘輪全零；相對 `v42.20.4-1.24.2` 的 CN 改值 3 鍵、
  待複核 0 鍵。
- 18 支純 repo 回歸測試與 tracker self-test 全過；對本機本體 48,718 個 (檔,鍵)
  零覆蓋、`test_serialization` 3,120 檔合規。

## [42.20.4-1.24.2] - 2026-09-05

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **補上 7 個模組共 117 個新增字串。** 量較大的是 AEGIS 伺服器管理面板的
  「規則區域」新功能 52 鍵、CD: Cats 貓同伴的新指令與心情 29 鍵、公車站快速旅行
  的單向站設定 12 鍵、Arcadia 可填充丙烷罐的 5 組新開關 10 鍵，以及
  76 雪佛蘭 C/K 系列新增的 10 款車身塗裝名。
- **修正 3 個已跟不上上游的說明。** Plysken 太陽能革命的蓄電池組錯誤訊息改成
  上游新版的診斷式說明（會告訴你要檢查牆面缺口）；Arcadia 可填充丙烷罐的
  兩則提示不再寫「原版丙烷罐或噴燈」——該版起支援的容器與工具已擴大。
- **修掉 4 個永遠不會顯示的翻譯。** Alice 武器揹帶的熱鍵欄名稱原本跟著上游放在
  錯誤的檔案裡，上游本次已修正落點，本包同步移除失效的那一份。
- **車輛塗裝名沿用官方譯名。** 福索石油、麥考伊、卡洛威園藝、三月嶺工程車
  四個 Knox 郡商號都採用遊戲本體既有的中文名稱。
- **有效覆蓋率維持 100.0%。** 現行有效上游翻譯鍵 112,358 個中已覆蓋 112,352 個；
  餘 6 鍵只存在於已下架、無法重新下載的 FR Operator。
- **支援版本與安裝方式不變。** 仍僅支援 Build 42.20.4+；Mod ID 與 Workshop ID 不變。

### Added

- **tracker issue #380–#383、#385、#387–#389 補譯 117 鍵／110 條相異字串**（7 個 mod）：
  `UI` 52、`IG_UI` 48、`Sandbox` 16、`ItemName` 1。CH／CN 逐鍵對照 EN 分別直寫，
  未用簡繁轉換器。三個翻譯 lane（Claude／Grok）分工後互相對抗式複核。
  - AEGIS Panel（3766508989）52 鍵：`UI_Aegis_Rz*` 規則區域全套（區域清單、
    地圖選區工具、PvP／電力／供水三態、徽章與範本）。術語錨定既有 881 條
    `UI_Aegis_*`；**CN 沿用該 mod 既有的「丧尸」而非全庫多數的「僵尸」**。
  - CD: Cats（3791294616）29 鍵：`IGUI_PD_*_cat` 新增的四種指令（分散注意、
    尋回、前往、嗅聞）與心情說明。句型取自同族狗版既有 `IGUI_PD_*`，
    狗版「吠叫」在貓版改為「嘶叫」；`saddlebags` 沿用既有「馱袋／驮袋」。
  - BusStopFastTravel（3711522956）12 鍵：單向（僅抵達）站點與「全部清除」。
  - Arcadia 可填充丙烷罐（3786849936）10 鍵：Fossoil／Gas2Go 大型儲罐、
    模組相容品、提燈氣瓶與 The Workshop 容器共 5 組開關。
    `drainable` 依本體官方 `IGUI_ItemType_Drainable` 譯「可清空」。
  - 76chevyKseries（3161951724）10 鍵：`76chevyKseriesExpanded` 子 mod 新增的
    車身塗裝名，Fossoil／McCoy／Calloway Landscaping／March Ridge Construction
    四個採本體官方譯名。
  - Cats Mod（3779907776）2 鍵、WayMoreCars（3520758551）2 鍵的新 Sandbox 選項。

### Changed

- **3 個真過時鍵重譯**（issue #384、#388），CN 走 `cn_overrides`（帶 `as1_value`
  錨點）＋CH corpus＋`ch_review_state` 三處背書：
  - `IGUI_PSR_PowerBank_IndoorsOnly`：上游把 "Battery Bank must be placed in an
    enclosed room!" 改寫成診斷式長句（要玩家找牆面缺口與漏掉的角落）。
  - `UI_RPT_NoTargets`／`UI_RPT_Refill`：上游同版把可填充目標由本體丙烷罐／噴燈
    擴大到「受支持的容器與工具」，As1 CN 的「游戏原版丙烷储罐或喷灯」已與實際相反。

### Removed

- **退役 `UI.json` 的 4 個 `IGUI_HotbarAttachment_AliceSling*` 死鍵**（issue #386）：
  `IGUI_` 前綴由 `getTextInternal()` 硬路由到 `igui` map，放在 `UI.json` 永不被查。
  上游本次已把這批鍵從 `UI.json` 搬到 `IG_UI.json`；本包 `IG_UI.json` 早有同值
  正確落點，故移除 own 層失效的那一份。

### 驗證

- build 綠、`verify_dist` 16/16 PASS、冪等雙跑零 diff、owner decision gate 綠、
  `OWNER_CONFLICTS.md` 同步、vanilla 對本機本體 48,718 鍵零覆蓋、
  `test_serialization` 3,120 檔合規、`lint_ch` 棘輪全零、manifest 四生成物零漂移、
  CI 18 支回歸測試全過、7 個 wid 重跑 prep 缺口 0、有效覆蓋率 100.0%。

## [42.20.4-1.24.1] - 2026-09-03

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **補上 9 個模組共 226 個新增字串。** 量較大的是「敲碎大石頭」56 鍵、
  All The Info 46 鍵、Peachey 蒸餾 44 鍵、簡易消音器 26 鍵與 Cats Mod 24 鍵；
  另包含 ETW 新特質 18 鍵、Extraction Mode 與 Project Cook 各 5 鍵，以及
  organizedCategories 的 2 個新設定文字。
- **修正 13 個已跟不上上游的說明。** All The Info 的 11 個特質效果依 9/2 新原文
  重譯；Extraction Mode 的車輛進場提示補回「變危險前」的安全時間語意，M9 初始裝備
  說明則刪除已被獨立手電筒選項取代的舊註記。
- **修正 Cats Mod 貓抓柱名稱。** 上游沿用 B41 的舊式翻譯代號，B42 不會讀取；
  本包補上引擎實際查詢的 `Base.CatScratcher`，物品欄不再退回英文／內部名稱。
- **避免錯誤車名覆蓋。** Motorious Zone 的虛構品牌與 Real Names Addon 的
  Volkswagen Vanagon 共用三個代號、卻代表不同命名模式；單一 JSON 無法依啟用模組切換，
  故不出貨這三鍵，各版本玩家會看到自己模組的英文車名。
- **有效覆蓋率維持 100.0%。** 現行有效上游翻譯鍵 112,222 個中已覆蓋 112,216 個；
  餘 6 鍵只存在於已下架、無法重新下載的 FR Operator。
- **支援版本與安裝方式不變。** 仍僅支援 Build 42.20.4+；Mod ID 與 Workshop ID 不變。

### Added

- **tracker issue #367–#374、#376–#379 補譯 180 鍵／174 條相異字串**（8 個 mod）：
  `Sandbox` 70、`Recipes` 49、`IG_UI` 25、`ItemName` 19、`Tooltip` 7、`UI` 6、
  `ContextMenu` 4。CH／CN 逐鍵對照 EN 分別直寫，未用簡繁轉換器。
  - BreakBigRocks 56 鍵：坩堝／熔鍊／錠／熔融金屬命名對齊本體。
  - Peachey Distillation 44 鍵：醋母／陳釀／醪／愛爾啤酒（CN 麦酒）沿用同 mod 既有值。
  - SimpleSuppressors 26 鍵、CatsMod 24 鍵、ETW 18 鍵、ExtractionMode 5 鍵、
    Project Cook 5 鍵、organizedCategories 2 鍵。
- **All The Info（3781129962）新增 46 鍵**（issue #375）：42 個
  `UI_AllInfo_perk_*` 技能等級效果與 4 個特質效果。

### Changed

- **owner 衝突新增 4 筆裁決**：
  - Motorious Zone 三個 `IGUI_VehicleNamefhq85Vanagon*`：base 虛構車名
    `Krichten Minibus III` vs Real Names Addon 真實車名 `Volkswagen Vanagon (T3)`，
    無誠實中性譯名，依 #244 同型先例 `unship`；兩個 owner 都有可載入 EN JSON，
    抑制後會顯示各自英文車名。
  - `UI_trait_BrokenLegDesc`：ETW 與 OCsChallengeTraits 詳略不同但同為開局腿部骨折，
    現行譯文即共同核心，登記 `translate` 背書後維持不改。
- **All The Info 74 鍵 `<br>` 改為 `\n`**：42.20.0+ 的
  `Translator.getTextInternal()` 本就把 `<br>` 轉成換行，出貨顯示等價；直寫換行也避免
  42.19 以前 `ISRichTextPanel` 吃掉標籤前文字。
- Workshop 長期描述新增 Ko-fi／GitHub「支持作者」區塊，並由 manifest 同步
  `workshop.txt`。

### Fixed

- **13 個上游改寫鍵重譯**：All The Info 11 鍵（特質機制與數值修正）；
  Extraction Mode 2 鍵（車輛進場安全時間補回 `before it gets dangerous`，
  M9 初始裝備 tooltip 移除已不存在的手電筒耦合敘述）。
- **Cats Mod `ItemName_Base.CatScratcher` 死鍵補洞**：上游 item 位於
  `module Base`、且缺 `DisplayName`；補引擎實際查詢的裸鍵 `Base.CatScratcher`，
  module 取自 schema 10 `script_item` 第一手證據，非 suffix 猜測。
- `build_mod.suppress_unshipped()` 不再把未命中的 owner 衝突登記誤報為「可退役」。
  第二類登記的退役判準在 prep census；誤刪會讓 owner 衝突恢復 blocking。

### 已裁決不跟進

- **AnthroTraits（issue #369）19 鍵零動作**：上游只把 `%1%` 改為 `%1%%`
  （42.20.1 `formatted()` 安全逸出），英文內容逐字未變；本包譯文早已符合 `%%` 契約。
- **Long Term Preservation Extended 270 個刪除 record 零動作**：全部位於
  `42.12/` 或已移除的 UI 子 mod 分支，非 B42.20.4 有效分支。
- Motorious Zone 三個 Vanagon 車名鍵不補中性譯名，理由與 fallback 結果已公開於
  `OWNER_CONFLICTS.md`。

### 驗證

- build 綠、verify 16/16、確定性冪等雙跑零 diff（183 檔）。
- owner decision gate／`OWNER_CONFLICTS.md` 同步、lint 棘輪全零。
- dist CH/CN 對本機本體 48,718 個現有 `(檔,鍵)` 零覆蓋；serialization 全綠。
- CI 18 支純 repo 回歸測試全過；12 個 tracker wid 重跑 prep 有效缺口 0。
- `coverage_survey.py`：112,222 個有效鍵中覆蓋 112,216（100.0%），唯一缺口為
  已下架、無法重新下載的 FR Operator 6 鍵。

## [42.20.4-1.24.0] - 2026-09-02

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **有效覆蓋率達到 100%。** 補上 40 個模組共 3,435 個字串，現行有效上游翻譯鍵
  111,978 個已全數覆蓋（唯一例外是已下架、抓不到上游的 FR Operator）。量最大的是
  「諾克斯建築工坊」1,812 個建造物名稱（家具、屋頂、牆面構件），術語已與先前譯好的
  2,400 多筆對齊。上游每天都在更新，之後新增的文本由追蹤器偵測後持續補譯。
- **新收錄 8 個模組的原創翻譯。** RPG 技能樹（多人）、我可能需要打火機、Pawject
  Meowboid 貓咪、ArcherLib、檢視武器、負重能力調整 42、RPG 技能樹（單人）、拾荒技能。
  這些如一漢化組未收錄，由本包自行翻譯（支援清單標「〔原創翻譯〕」）。
- **修正 RPG 技能樹多人版的數值提示。** 單人版與多人版共用同一組提示代號但數值不同
  （例如飢餓 -5% vs -2.5%、經驗 +25% vs +5%），原譯照單人版寫，多人版玩家看到的數字
  一直是錯的。遊戲字串表無法依模組切換，改為只寫效果方向（「降低飢餓消耗」）對兩版都
  正確；3 個連稀有度標籤都不同的飾品提示則不出貨。
- **修正「酒癮」特質描述。** 兩個特質模組共用同一代號但機制不同，原譯照其中一個寫，
  改為兩者皆真的描述。
- **支援版本與安裝方式不變。** 仍僅支援 Build 42.20.4+；Mod ID 與 Workshop ID 不變。

### Added

- **B 類補譯 3,180 鍵／2,859 條相異字串**（32 個已收錄 mod，走 `own_translations`）。
  KnoxBuildworks(3772269882) 1,812 鍵；各批術語以 dist 既有 2,415 筆 KBW 譯文為準統一
  （Valley=斜溝、Slope=坡面、Shingles=木瓦、Cinderblock=水泥磚/煤渣砖、Classic Brick=
  經典磚、Panel=鑲板、Clapboard=雨淋板、Roof End=屋頂端牆；既有無先例者取一版：
  Pyramid=尖頂、Shallow Roof=緩坡屋頂、Sheet=板片、Cap=封蓋），ch 856／cn 825 筆經
  正規化。合併端對 21 組 `(in, out)` 做 index-aligned en 位元組比對，21/21 相符。
- **A 類 own lane 開案 8 個 mod／255 鍵**（使用者 2026-09-02 核准）。沿用 2026-08-30
  批次的 metadata 格式（`origin:"own"`＋note），CN 直寫 `sources/mods/<wid>/CN/`、CH 直寫
  `sources/ch/`、翻譯＝已審登記 `ch_review_state`。FR Operator(3452171674) 已下架排除。
- `itemname_dead_allowlist.json` 登記 6 條 `SVRP_CB_*_broken`：上游 B41 鍵形漏寫 module
  （script 的 fullType 是 `Base.SVRP_CB_…`），裸鍵已出貨，前綴鍵為隨上游帶入的死資料。

### Changed

- **owner 衝突裁決 49 筆**：
  - RPGSkillTree 單人版(3621388762) vs MP 版(3628753926) 39 筆——As1 收的是單人版數值，
    MP 玩家一直被誤導。25 筆刪數值只留效果方向；11 筆 `UI_RPG_Status_*` 只差大小寫沿用；
    3 筆稀有度標籤本身分歧（`[Legendary]` vs `[Rare]`、`[Rare]` vs `[Normal]`）無誠實交集，
    unship 並與 `unshipped_keys.json` 雙向背書。
  - `UI_trait_alcoholicdesc`：SOTO 全文對 jiggasGreenFire42 錯，改交集。
  - `Sandbox_XPGain_tooltip`：兩個 Scavenging mod 預設值 2 vs 5，刪預設值。
  - `ContextMenu_Back/Low/Open`：NATO Firearms 的槍套位置／服裝狀態與服裝 mod 語意相近，
    現值對所有 owner 皆真，沿用。`IGUI_Breed_*`、`Sandbox_Efficiency_*` 沿用。
- lint 清償：[A]/[B]/[E] 14 鍵機械替換；`文件夾`→`資料夾`、「通過這道關卡」改寫避開
  regex；[C] 3 鍵登記已審。

### Fixed

- `coverage_survey.py` 兩處口徑缺陷，讓它與 `prep_mod_strings` 對同一筆人工裁決給出
  相反結論：(1) `unshipped_keys.json`（已裁決不出貨）與 `untranslatable_keys.json`
  （已裁決不補譯）未扣出分母——前者 280 鍵（同鍵多 owner 各計後 668）卡住上限 99.75%；
  (2) `target_file` 把 `Mod` 當一般白名單檔路由，但 `readModTranslation()` 只對該 mod
  自己的目錄讀、本包出貨只會改到本包自己在清單上的名字——本批因此漏出
  `Mod_ChainsawB42Dev_*` 兩鍵、dist 多出 `Mod.json`，build／verify／lint 三道全綠
  （verify [13] 白名單本來就含 `Mod`），靠 `git status` 看到新檔才發現。已改回 None。

## [42.20.4-1.23.0] - 2026-09-02

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **補上 34 個模組的新增文字，共 3,779 個字串。** 上游作者這段時間新增或改寫的內容
  （任務、對話、交易商、沙盒設定、物品名等）先前顯示英文，本次全部補齊繁中與簡中。
  量最大的是「Knox Chronicles」任務系統、「Extraction Mode」撤離模式與
  「Puffin's Retro Relics」。
- **修正 27 處「上游改了說明、中文還停在舊版」的譯文。** 其中兩處原本會誤導玩家：
  「有用的油桶」的漏斗加速說明寫成「無論是否啟用『是否需要漏斗』」，上游原文其實是
  **停用該選項時此加成無效**（語意相反）；「Extraction Mode」的死亡處理設定原譯寫
  「突襲死亡處理」，上游已改為適用**所有地點含藏身點**，且「失去 50%」的算法是
  向上取整而非「正好一半」。
- **兩則疫苗提示改為中立描述。** `ZVirusVaccine` 與 `zReVaccin 3` 共用同一組提示代號
  但機制不同，原譯照著其中一個 MOD 寫（「健康時請勿使用」「小機率治癒」），裝另一個
  MOD 的玩家會被誤導。遊戲的字串表是全域單一映射、無法依啟用狀態切換，故只保留兩邊
  都成立的敘述。
- **有效覆蓋率 94% → 97%。** 現行有效上游翻譯鍵 112,290 個中已覆蓋 108,534 個。
- **支援版本與安裝方式不變。** 仍僅支援 Build 42.20.4+；Mod ID 與 Workshop ID 不變。

### Added

- **34 個 MOD 的上游新增鍵補譯：3,779 個出貨鍵、3,004 條相異字串**（清償 tracker
  issue #330-#364 全部 34 張「可能過時」）。缺口以 `prep_mod_strings.py` 重算，已濾掉
  死版本分支、`vanilla_keys.json` 本體同名鍵、前綴不在 `Translator.getTextInternal()`
  路由表上的死鍵，以及 `untranslatable_keys.json` 登記項，故數字與 issue body 的原始
  record 數不同。落點：`UI` 3,097／`IG_UI` 347／`Sandbox` 210／`Recipes` 74／
  `ItemName` 30／`ContextMenu` 16／`Tooltip` 4／`DynamicRadio` 1。
  ch/cn 逐條各自撰寫，未用簡繁轉換器。
  > 技術要點：切 20 批平行翻譯後，合併端對 20 組 `(in, out)` 做 index-aligned 的
  > `en` 位元組比對（20/20 相符）——共享 kernel 會在批次間覆寫全域變數，多個 agent
  > 實測踩過，`en` 被別批汙染時下游只會報「漏譯」而看不出成因。
  > 另做跨批正規化：同一組並列顯示的字串被切到不同批時各批各自選詞，玩家會在同一份
  > 任務清單裡看到混用。已統一 KnoxChronicles 派系名（Knox Workforce 兩種譯法）、
  > Tier 1-5 說明句式（分裂在兩批）、20 組任務標題核心，並確立交易商 NPC 人名一律
  > 保留拉丁原文（翻譯集內沒有任何 NPC 姓名鍵，音譯會與頭頂顯示名對不起來）。

### Changed

- **27 筆上游改值鍵重譯**（逐鍵取上游現行 EN 與現行譯文比對；另 56 筆語意仍相符維持
  原譯、34 筆變動落在 PZ 不載入的版本分支、4 筆原先未收錄已併入補譯）：
  - `Sandbox_ImmersiveBlackouts_{Electricity,Water}Cooldown_tooltip`：上游改為
    「恢復後|中斷後」雙段格式，舊譯仍在講單段 min-max。
  - `Sandbox_ExtractionMode_RaidDeathHandling`(+`_tooltip`)：上游改名為 Death
    Handling 且 tooltip 明示適用所有地點含藏身點；tooltip 另補上游新增首句、修正
    `half ... (rounded up)` 誤譯為「正好一半」與 death location 誤譯為「戰場地點」。
  - `UI_Aegis_CarryWeight{Hint,Prompt,Tooltip}`：上游改為「固定值、力量與特質不再
    計入」，舊譯只講範圍；CN 原值 `范围 5 到 1000.0 恢复游戏默认值.` 是漏字壞句。
  - `UI_P4HasBeenRead_*`／`ContextMenu_P4HasBeenRead_*` 12 鍵：上游把 enable/disable
    改成 Resume/Pause（暫停語意）、適用對象由書籍擴及一般物品、新增 CD/VHS 範圍。
  - `IGUI_ExtractionMode_Quest_*` 6 鍵：bourbon→whisky、漏掉的 notepads、
    `daily logistics deliveries`。
  - `Sandbox_ConditionalSpeechAllowClientModOptions_tooltip`：上游由 non-admin
    改為 `players (including the host)`。
  As1 衍生層的 CN 偏離一律登記 `cn_overrides.json`（帶 `as1_value` 錨點），CH 改
  `sources/ch/` 並登記 `ch_review_state.json` 背書。
- **owner 衝突裁決 10 筆**（`owner_conflict_decisions.json`）。其中
  `Tooltip_CmpSyringeWith{Plain,Quality}Vaccine` 兩鍵改值中性化：3615135168
  ZVirusVaccine42BETA 與 3643703198 zReVaccin 3 對同鍵給的英文是不同實作，保留單側
  才有的機制會誤導另一 owner 的玩家。其餘 6 筆現行譯文已是中性交集（冷凍櫃／冰箱
  關閉、MarzGuns 戰術換彈、MuscleManager 三個不寫單位的設定項）登記背書沿用；
  `UI_trait_Pluviophile/PluviophobiaDesc` 因上游改寫英文而簽名過時，交集結論不變、
  只重新背書 signature。
- `STEAM_DESCRIPTION.md` 有效覆蓋率 94% → 97%（`coverage_survey.py` 重算：有效鍵
  112,290、已覆蓋 108,534、缺口 3,756）。GitHub repo 的 About description 同步為
  `670+ 個 Workshop 模組（830+ 個模組 ID）`（原停在 `460+`；該處不在版控內，
  `manifest --check` 與 CI 都看不到，已補記進 AGENTS.md 發布步驟 3b）。
- CI action 更新：`actions/checkout` 7.0.0→7.0.1、`astral-sh/setup-uv` 8.3.2→10.0.1
  （v9 的 `prune-cache` 預設改 false 與 v10 的 `enable-cache: auto` 敏感事件停用快取
  兩項 breaking 對本 repo 皆無影響——5 個呼叫點全部顯式 `enable-cache: false`）。

### Fixed

- `apply_wf_result.py` 的陸用語預篩對「內存」「默認」「視頻」寫成裸字串，未帶
  `sources/terminology.json` 那三條規則的 guard，於是把台灣正當語境判成陸用語而拒掉
  整批——語料慣用的「你必須在藏身點內存活」會命中「內存」。已對齊 guard，並在
  `test_apply_gates.py` 情境 5 雙向釘住（4 個正當語境放行、4 個真陸用語擋下）。

### Notes

- **刪除鍵不清理**：34 張 issue 列出的 172 個 removed 條目中，65 筆上游現行仍有同名鍵
  （換檔案或分支、非真作廢）、74 筆我方未出貨或前綴無路由、33 筆確為殘留死鍵。殘留鍵
  刻意保留：`split_sources` 有「As1 衍生層與快照逐鍵相等」的不變式，刪了下次重拆會
  再生；出貨死鍵引擎不會查到（玩家零影響），移除需連動 corpus 與審查台帳。
- **issue #365 Show Weapon Stats MP 不收錄**：steamcmd 逐檔查證該 MOD 完全沒有
  `Translate/` 目錄，43 個介面標題全是 Lua 字面常值，唯一查翻譯表的 `getText` 是查
  本體既有鍵。撞上 JSON-only 邊界，已附可複驗資訊請提交者轉交作者。
- **issue #348 FR_Operator（已下架）關閉**：Steam API 複查仍 `result=9`；翻譯保留
  不清理。關閉是安全的——`build_removed_plans()` 只吃 `newly_removed`，而
  `classify_changes()` 的 gate 是 `if not prev.get("removed")`，state 已標記過的 wid
  不會再產生 plan（self-test 情境 9 釘住此行為）。

## [42.20.4-1.22.1] - 2026-09-01

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **補上「原版食物擴充」屠宰肉品的中文名稱（6 種）。** 牛胸肉、牛腱子肉、牛小排、
  小牛排、豬五花肉、豬肋排在屠宰後會標示品質等級（上等／中等／劣質肉塊）。這 6 個名稱
  是**本包先前的收錄缺口**（上游 8/30 才新增這個檔案，本次補齊），未收錄時繁中玩家會
  看到上游自帶的冗長描述式名稱。
- **多人伺服器請一併更新本體翻譯包。** 在伺服器上屠宰取得的肉品，名稱是由伺服器端組好
  後才送給玩家的——**這是遊戲本體在多人環境的行為，不是本包也不是那些模組造成的**；
  官方尚未修復，由本體翻譯包 42.20.4-1.23.0 以客戶端還原處理。兩包一併更新才會完整
  顯示中文。

### Added

- **VFE 屠宰品質基底名 6 鍵**（`IG_UI.json` 的 `IGUI_AnimalMeat_BeefBrisket`／
  `BeefShank`／`BeefShortRibs`／`VealCutlet`／`PorkBelly`／`PorkRibs`）。官方
  `ButcheringUtil.lua:394` 以 `getText("IGUI_AnimalMeat", getText(baseName),
  getText(extraName))` 組屠宰肉品名，`baseName` 走這六鍵；上游 8/30「Added quality
  cuts」隨附新增 `Translate/EN/IG_UI.json`，我方 EN 鏡像未涵蓋該檔故從未收錄。
  譯名與 dist `ItemName` 的 `VFX.*` 逐字對齊（同一物品的屠宰基底名）；CN 逐鍵對照
  en 直寫大陸用語，未用轉換器。走 `own_translations.json`（As1 未收錄 VFE 的
  `IG_UI.json`）。
  > 技術要點：`tracker.py backfill-en --force` 偵測上游新增 271 鍵——6 個
  > `translate_en`（即本批）＋265 個 `script_item`（`vfx_recipetags*.txt`／
  > `vfx_recipetagsbase.txt` 對既有 item 加 Tags 的區塊名記錄，234 個已有譯文、
  > 31 個全是 `Base.*` 且 31/31 命中 `vanilla_keys.json` 基準，依「vanilla 出貨抑制」
  > 硬原則一個都不出貨）。baseline 遷移交排程處理（`tracker.py issue` 會自動 commit
  > state，不在本次發版範圍）。
  > 技術要點（跨包）：本批只修單機。MP 下 `ButcheringUtil` 在 server 端組名，而
  > server 的翻譯 map 永遠不含 mod 鍵（`GameServer.java:597` `Translator.loadFiles()`
  > 在 `:1400` `loadMods` 之前），故英文名會被烘進 `InventoryItem.name` 同步給 client。
  > 該路徑由本體翻譯包的登記簿 A33 分支處理，需 42.20.4-1.23.0 搭配。

## [42.20.4-1.22.0] - 2026-08-31

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **同步 As1 v3.8.0，新增 23,715 個翻譯鍵並更新 38 筆既有譯文。** 本次新增內容涵蓋
  物品、槍械、彈藥、配方、特質、介面與沙盒設定；所有繁中／簡中均依現行上游文字逐項審核。
- **新增或補齊 86 個 Workshop 項目的追蹤與支援資訊。** 支援清單目前包含 658 個在架
  Workshop MOD、834 個 mod ID，另保留 16 個已下架項目的翻譯。
- **清償 #319–#327 全部 tracker issue。** Authentic Z、Herbalist、ETW、RealFirearms、
  Organized Categories、GaelGunStore、ModernFirearmsSystem 等更新已跟進，現行缺口為 0。
- **強化翻譯正確性與安全性。** 修正口徑、發數、型號與舊配方名稱；不同 MOD 共用同一
  代號時採中性譯名或停止出貨衝突鍵，且持續維持對遊戲本體 48,718 個翻譯鍵零覆寫。
- **追蹤管線改為第一手證據歸屬。** 新 MOD 可先登記追蹤，再由上游 EN 鏡像建立 owner；
  stale watchlist、部分鏡像遺失、壞 worklist 與不完整來源樹都會在出貨前阻斷。

### Added

- **#325 As1 v3.8.0 同步**：逐鍵審核 22,919 個新增鍵與 16 個改值鍵，CH 全數依現行 EN、
  As1 CN、專案術語與既有定名人工／多模型複核；`ch_review_state.json` 同步登記。
- **自有 MOD 追蹤 bootstrap**：新增 `sources/mod_registry.json`，watchlist 取 registry active
  與 `sources/mods` metadata 聯集；新 MOD 可先登記 wid、回填 EN，再由 split 自動閉環。
- **#327 ModernFirearmsSystem 更新**：補齊 39 個現行 JSON／物品名缺口與 14 個新增
  craftRecipe 顯示名；繁中、簡中逐項獨立翻譯，口徑、型號、發數與 UI 動作方向均經
  Claude／Grok 雙模型覆核及人工仲裁。
- **#319–#324、#326 追蹤器 issue 清償**：補齊 743 個現行 JSON 翻譯鍵，涵蓋
  Authentic Z 背包、Herbalist 製作分類、ETW 新特質與 350 項沙盒設定、RealFirearms、
  Organized Categories、GaelGunStore 的武器資訊頁與控制介面；#324 現行鍵已全數覆蓋。

### Changed

- **歸屬改為 evidence-first**：`split_sources.py` 不再依賴停更的外部 helper，改以
  `sources/en/<wid>.json` 中 runtime-effective `.json` `translate_en` 與
  `script_item_dn` 證據重建 516 個 As1 owner 目錄；6,161 條只來自 B41 `.txt`、
  mod 根目錄或已被新版覆蓋分支的舊 owner edge 經全量稽核後移除（有效 edge 誤刪 0）。
  地圖 `title`／`description` 僅按同檔名歸屬，避免跨地圖交叉污染。
- **支援清單與上游追蹤擴充**：相較同步前新增 86 個受支援 Workshop 項目；
  77 個已有 runtime-effective owner metadata，9 個先以 registry-only 保留追蹤身分。
  metadata 與 active registry 聯集目前共 674 項，watchlist 675 項；registry-only 鍵數
  顯示 `?`，直到 EN→owner 閉環。新收 MOD 的 EN mirror、hash baseline、繁中名稱與摘要
  均已納管。
- **own lane 清理**：22 個已被 As1 納管的 origin:own 目錄退役，1,129 個仍屬原創的鍵遷入
  `own_translations.json`，另移除 6,107 個已由 As1 供值的重複原創鍵。
- **#327 上游改值複核**：逐項比對 99 個 `translate_en` 改值；82 個現行譯文仍準確，
  17 個依新 EN 修正（含 7.62×51mm 100 發彈鼓、AK-103／AK-12、AMB-17、M110 SASS、
  CMMG Mk47 Mutant、VSSM、IPSC 補償器與 .50 BMG 彈藥盒）。
- **#321／#326 上游改值複核**：逐項比對 48 個 `translate_en` 改值；43 個現行譯文
  仍準確或屬 vanilla 抑制鍵，5 個依新 EN 修正（Gym Rat 完整機制、M1917 Enfield、
  Mosin-Nagant M1891、Springfield M1903 與鹿彈彈丸）。

### Fixed

- 補正本批 37 個 `ItemName_` 與 7 個 `Recipe_` B41 前綴死鍵：有現行 script 實據者補裸鍵，
  無法精確確認 module 者依「禁止 suffix 猜測」原則登記 allowlist。
- own map 的 `title`／`description` vanilla collision 改採檔域判定；一般 own 鍵仍維持
  跨檔裸鍵防線。本機 PZ 的 48,718 個本體 `(檔,鍵)` 仍維持零覆寫。
- `lint_ch.py` 的 A/B/E 棘輪重新清零；藥物「交互作用」、技術「用戶端／登錄檔」、
  餐飲「菜單」等台灣合法語境以附值錨點的 lint exemption 固化。
- 補齊證據鏈 fail-closed：tracker runtime 會逐次重算 metadata／registry expected universe，
  stale watchlist 在 API／下載前即阻斷；verify [13] 獨立驗 expected wid ↔ current state ↔
  EN mirror 的 rid/hash exact closure，部分鏡像遺失不再被降級成 WARN。
- EN 空檔／壞 rid／非有效分支、上游 Translate 壞 JSON、vanilla 基準空 bucket、
  CH corpus 缺失與 worklist entry 壞 schema 均改為阻斷；manifest 對 metadata 目錄缺失、
  source mod 子目錄缺 metadata、或 zero-row universe 都不再 no-op 回成功。泛用
  `title`／`description` allowlist 也精確到 `檔名|鍵`。
- **owner 衝突收斂**：#319 新增的 16 個 owner 衝突以不綁物品類型／MOD 名稱的中性
  動作與快捷鍵名稱背書；#327 的 `Sandbox_ADWWF` 與 `Base.FedorovAvtomat` 同樣完成
  中性裁決。owner decision gate 增至 1,000 筆。遠端 tracker merge 另使 Authentic Z
  68 個歷史 `ItemName_` 前綴失去 DisplayName 實據；已以現行 exact `script_item`＋既有
  裸鍵對帳後登記，未猜 module。

### Verification

- `verify_dist.py` 16/16 PASS；確定性雙跑 183 個檔案零 diff。
- 18 支 repo 回歸測試與 `tracker.py self-test` 16 情境全過；owner decision gate
  1,000 筆背書、lint A/B/C/E/F 全零、本機 vanilla 48,718 個 `(檔,鍵)` 零覆寫。
- 合併並清償 #319–#327 最新 tracker universe 後，有效覆蓋率為
  **104,809 / 111,998＝93.6%**；八張 tracker issue 的現行 actionable gap 均為 0，
  其餘 7,189 個缺口屬其他原始 MOD。

## [42.20.4-1.21.0] - 2026-08-30

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **一次補上 2,457 個新翻譯鍵，並更新 352 筆既有譯文。** 其中 1,740 個新鍵來自 34 張「可能過時」issue、106 個來自 Puffin's Retro Relics，另有 611 個是本次清查常用 MOD 後補上的 JSON 翻譯。
- **22 個常見但原本未納入本包的 Workshop MOD，現在都已列入支援。** 新增 610 個繁中／簡中鍵，涵蓋 AllTheInfo、兩款 Ford 車輛、Lawnmower、InspectUI、Campers、Oshkosh M911、Alice's Weapon Sling、Working Gun Rack、Plysken Solar Revolution 等；只處理能由 `Translate/*.json` 生效的文字，沒有新增或修改 Lua 覆寫。
- **截圖裡的三個英文改裝配方已補齊。** `ATAJeepBumper`、`ATASamaraHoodItem`、`ATAMustangHoodItem` 現在會顯示「切割吉普牧馬人保險桿」、「切割雪佛蘭薩馬拉引擎蓋」、「切割福特野馬引擎蓋」。
- **Dreams 的 207 篇夢境與 1 句醒來台詞全部重新翻譯。** 上游不是只改標點，而是把整批故事全文重寫；舊中文已對不上情節。本版逐篇依現行英文重譯，保留所有段落、數字與格式標記。
- **新增 Puffin's Retro Relics 原創繁中／簡中翻譯。** 收錄 101 個懷舊收藏品名稱與 5 個分類／背包掛載名稱，包括瘋狂球、絨毛玩偶、桌遊、球隊三角旗與摔角夥伴玩偶。
- **進一步避免不同 MOD 共用同一代號時顯示錯名。** owner 衝突裁決由 402 筆增至 983 筆；無法同時對多個 MOD 成立的文字不再出貨，讓各 MOD 顯示自己的英文，而不是把另一個 MOD 的車名、槍名、職業說明或彈藥口徑蓋上去。唯一已知例外是 FRAcceptableGunsDemo 的 `ContextMenu_FireMode_Safe`：該 MOD 把英文留在 B42 不載入的舊格式檔，抑制衝突中文後會顯示字面鍵名；這項低影響殘留已接受。
- **Workshop 封面更新。** 替換 `poster.png` 與 `preview.png`；安裝方式、Mod ID 與最低支援版本不變，仍只支援 Build 42.20.4+。

### Added

- **相對 `v42.20.4-1.20.0` 新增 2,457 個出貨翻譯鍵**（以 dist CH 鍵集實算）：
  - **#283–#292 共 10 張可能過時 issue**：補齊 403 鍵，最大批為 GaelGunStore 及其彈藥／配方相容內容（329 鍵）；另含 Fitness Overhaul、organizedCategories、bodilyfunctions 等。
  - **#294–#312、#314–#318 共 24 張可能過時 issue**：補齊 1,337 個直接缺口，包含 HydeCo Clay 1,148 鍵、Guns of 93 56 鍵、More Builds 25 鍵、AmmoConverter 23 鍵、Dreams 11 鍵，以及多個沙盒、車輛、分類與 UI 更新。
  - **#313 Puffin's Retro Relics（Workshop 3788360646）106 鍵**：own-mod lane 原創 CH／CN（`ItemName` 101、`IG_UI` 5），As1 未收錄、零 vanilla 碰撞、零 owner 衝突。
  - **22 個新支援 Workshop 項目 610 鍵**：AllTheInfo 337、Crown Victoria 37、Elgin Street Sweeper 37、Lawnmower 32、InspectUI 31、Campers 29、Oshkosh M911 24、Refillable Propane Tanks 24、Alice's Weapon Sling 15、Working Gun Rack 9、TheShortcut 8、Plysken Solar Revolution 7，其餘 10 個 MOD 合計 20 鍵。
  - **Autotsar Tuning Atelier - Fjord Mustard 1 鍵**：補上 B42 `craftRecipe ATAMustangHoodItem` 的配方名稱。
- **22 個新 own-mod lane 與 tracker baseline**：新增 23 個 mod ID、20 個新 tracker state baseline 與 19 份 EN mirror；UsefulMetal 只有非文字型 script records，依 tracker 契約不建立空 mirror。
- **支援清單擴充**：相對 1.20.0，在架 Workshop MOD 548→571、mod ID 715→739；另有 16 個已下架項目保留翻譯。watchlist 565→588，所有新收錄 MOD 後續改文都會由每日排程追蹤。

### Fixed

- **Dreams（1945359259）208 個既有鍵重譯**：`IGUI_Dream1..207` 與 `IGUI_Dream19_Say` 全文依現行 EN 重寫；CN 以 `cn_overrides.json` 錨定 As1 原值，CH 更新 corpus，並逐鍵登記 `ch_review_state.json`。
- **352 筆既有出貨值更新（含上述 Dreams 208 筆）**：其餘 144 筆為槍械框架與相容清單、車輛零件、陶藝材料與流程、沙盒檢查間隔、Aegis 時間口徑、Bodily Functions 佔位設定、More Builds 模組名稱及其他上游改義文本的修正／同步。
- **Alice's Weapon Sling 的 4 個快捷欄名稱搬到正確檔案**：上游把 `IGUI_HotbarAttachment_*` 放在 `UI.json`，但 PZ 只會從 `IG_UI.json` 路由 `IGUI_` 鍵；本包已重新歸位，避免譯文存在卻永遠顯示英文。
- **Plysken Solar Revolution 的 3 個英文殘留**：補上抽水機、氣象站與蓄電池組；另外 4 個相關鍵已由該 MOD 自帶 CH／CN 翻譯，未重複收錄。
- **owner 衝突治理**：裁決台帳 402→983；`unshipped_keys` 236→280。新增 581 筆完整 owner census 背書，44 個無誠實中性譯名的鍵登記不出貨；連同上游改名自然退場的 2 鍵，dist CH 本版淨移除 43 鍵。
- **HydeCo Clay 的 B41 `ItemName_` 死鍵**：36 個前綴鍵已有正確裸 fullType 出貨，依現行 `script_item` 實據登記 allowlist。
- **SF2／MK／TMNT／運動球隊與影視專名交叉複核**：Puffin 收藏品 106 鍵經全量審核，修正海外版《快打旋風 II》Balrog／Vega／M. Bison 對應、EyeXombie 品牌名與 Waldo 簡中定名。

### Changed

- **封面資產縮小並更新**：`poster.png`／`preview.png` 由 419,804 bytes 更新為 297,282 bytes。
- **Workshop 長期描述與支援清單同步**：公開數字更新為 580+ 個 Workshop MOD、730+ 個 mod ID；SUPPORTED_MODS、README 與 `workshop.txt` 同步重生。
- **公開 JSON／Lua 邊界說明修正**：README、Steam 長期描述與 `workshop.txt` 現在明確區分「新收錄與後續維護一律 JSON-only」和早期既有、已凍結的 BanditsWeekOne 開日貼圖 Lua 相容層，不再以「完全不掛 Lua」概括實際出貨內容。
- **tracker state 跟進 8/27–8/30 上游更新**：只保留 JSON／script 可形成翻譯的語料；純 tracker 狀態變動不影響玩家出貨內容。

### 已裁決不跟進

- **Lua 寫死文字與自有文字系統不複寫**：本次只新增 PZ `Translate/{CH,CN}/*.json` 能處理的文字；沒有為任何 MOD 新增 Lua consumer 相容層。
- **純格式安全變動不重譯**：上游僅把 `%` 改成 `%%`、大小寫或撇號者，既有 dist 已符合 formatted() 安全契約時維持原譯。
- **無玩家可見 JSON 文本者零動作**：只新增／刪除 script 區塊識別字、失效版本夾或來源路徑搬移的 issue，不建立死翻譯。
- **跨 MOD 同鍵新內容不強行套用**：Detailed Descriptions（#316）的衝突職業描述保留安全舊值或依 owner 裁決不出貨，不把單一 MOD 的內容全域灌給其他玩家。

### 驗證

- 18 支本機 `test_*.py` 全過；CI 所列 17 支純 repo 回歸測試全過；`tracker.py self-test` 15 情境全過。
- `build_mod.py build` 通過；`verify_dist.py` **16/16 PASS**（FAIL 0）。
- 確定性雙跑 **181 個檔案零 diff**。
- `verify_dist.py --cn-diff v42.20.4-1.20.0`：**2,808 個 CN 值變動，待複核 0**。
- owner decision gate：**983 筆背書、0 blocking**；`OWNER_CONFLICTS.md` 同步。
- `lint_ch.py` 五類棘輪全零；本機 PZ 本體 **48,718 個 `(檔,鍵)`** 與 dist CH/CN 零交集。
- `test_serialization.py`：**3,989 個受版控 JSON** 全合規；`manifest --check` 無漂移。
- 有效覆蓋率重算：**86,480 / 88,213＝98.0%**，Workshop 長期描述的「約 98%」仍成立。

## [42.20.4-1.20.0] - 2026-08-26

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **修好 Build 42.20.4 之後報紙／傳單／日記頁的圖片不見的問題。** 42.20.4 改了遊戲讀取這類圖文版面的方式，本包 19 筆版面資料還是舊寫法，玩家打開疾管署公告、研究員日記（6 頁）、迪克西加油站與李施德霖傳單、幸運籤文（10 張）時，圖片位置只剩一塊素色方塊。全部改成新寫法後恢復正常。
- **疾管署公告（CDC）的版面資料本來就是壞的，這次一併補完整。** 上游授權包的這一筆從中間就斷掉了，任何版本都讀不到圖，不是 42.20.4 才壞的。缺少的材質路徑已依上游原始 MOD 的英文原文補回。
- **最低支援版本提高到 Build 42.20.4。** 新舊寫法互不相容，42.20.3 及更早的版本讀不懂新寫法，所以必須提版；本包一向只支援最新穩定版。
- 翻譯文字與標題一個字都沒動，只有版面資料的寫法改變。

### Fixed

- **`Print_Media.json` 的 19 個 `*_info` 全數遷移為 42.20.4 契約**（CH／CN 各 19 筆）。
  42.20.4 的 `PrintMedia.lua` 重寫了 rich-text 解析器：`texture` 直接進
  `getTexture(value)`、`font` 直接進 `UIFont.FromString(value)`、其餘 key 直接進
  `tonumber(value)`，**不再 eval Lua 表達式**；同版把 Lua 全域 `loadstring`／`loadstream`
  移除（反編譯比對：`LuaCompiler.register()` 與 `J2SEPlatform.java:59` 的唯一呼叫點在
  42.20.3→42.20.4 之間整段消失）。舊值 `texture:getTexture("X")` 於此版被當成材質路徑
  字面查詢、必然查無，且三條失效路徑全部靜默（`Texture.getSharedTexture` 吃例外回 null、
  `UIFont.FromString` 未知名稱回 null、`tonumber` 失敗回 nil），故 build／CH parity／lint
  三道原本全綠。遷移為純機械去殼——只移除 `getTexture(" ")` 外殼，材質路徑、版面數值與
  As1 原有的空白排版逐字不動。
  - **As1 lane 7 鍵**（`Print_Media_CDC1_info`、`Print_Media_DiaryPage1..6_info`）：CN 走
    `cn_overrides.json` 登記（帶 `as1_value` 錨點），CH 改 `sources/ch/Print_Media.json`，
    並依 registry 背書 gate 於 `ch_review_state.json` 登記 7 筆有效 CN hash
    （DiaryPage 6 筆為更新、CDC1 為新增）。**未手改 `sources/mods/**`**。
  - **own lane 12 鍵**（`DixieGasCoke`、`ListerineConvenience`、`Fortune1..10`）：改
    `own_translations.json` 的 `ch`／`cn`；`en` 欄是「擷取當時上游原文」錨點，上游
    （`3409143790` 有效分支 `42.20.0`）尚未跟上 42.20.4，故刻意不動並以 `_note` 記錄。
- **`Print_Media_CDC1_info` 的上游截斷值補完整**。As1 原值在 `texture:getTexture (` 處
  斷掉、連 `>` 都沒有；斷點正好落在 `getTexture("` 的內嵌雙引號前（研判為上游轉檔未逸出該引號），
  **任何遊戲版本都取不到材質**——不是 42.20.4 才壞。完整材質路徑
  `media/textures/printMedia/FlyerPics/CDC1.png` 取自 `sources/en/3403180543.json`
  （BanditsWeekOne 的 `42.18` 與 `42.20` 兩分支同值），與 As1 截斷值前綴逐字相符。

### Changed

- **`42/mod.info` 的 `versionMin` 42.20.1 → 42.20.4**（相容性必要條件，非政策性提版）：
  42.20.4 才把解析器由「eval 值裡的 Lua 表達式」改成直接呼叫，兩種格式互不相容——
  新格式的裸路徑交給舊解析器 eval 會失敗（`media/textures/...` 在 Lua 文法下是連續除法
  與欄位存取，執行期必然踩 nil operand，不是單純的語法錯誤），舊格式在 42.20.4 則被當成
  材質路徑字面查詢。README 的「支援版本」與 `STEAM_DESCRIPTION.md` 同步為 Build 42.20.4+，
  `workshop.txt` 的 `description` 由 `manifest` 重生。`modversion` 未動。

### Added

- **`verify_dist.py` 第 [17] 項「Print Media 42.20.4 契約」**（15→16 項 gate，編號 5 保留空缺）。
  以 Java 語意重跑一次解析器（`string.split` 是 `String.split(regex)`、`string.trim` 是
  `String.trim()`，見 `StringLib.java:1405-1421`），對 dist CH／CN 的 `Print_Media.json`
  逐個 `*_info` 驗：值須以 `<` 開頭、每個元素須有 `>` 收尾、`type` ∈ {parent, text, texture}、
  每個欄位須恰好一個 `:`（多的會被引擎靜默丟棄）、key 不得重複或為空（後值靜默覆寫）、
  `type:text` 須有非空正文（`#data[2]` 對 nil 會拋錯）、parent／texture 的 `>` 之後不得有
  內容（不會被使用）、`texture` 須為非空裸路徑、`font` 須為 34 個 `UIFont` enum 常值之一、
  其餘 key 須為純十進位**有限**數值常值，並驗 CN／CH 的 `_info` 鍵集對稱。
  數值規則刻意**比 `tonumber` 嚴格**——PZ 的 `tonumber` 是 `Double.parseDouble` 加 nan／inf
  fallback（`KahluaUtil.java:290-303`），`1.5f`／`Infinity`／`abcinf`／`1e309` 那類
  「解析得出來」的值出現在座標欄一律是缺陷。另對 `shadow`／`visible`／`enabled` 出 WARN：
  消費端是 Java `boolean` 欄位（`AtomUIText.java:23`、`AtomUI.java:22-23`），而本格式只
  產得出 Double／nil，這些 key 寫什麼都不生效（本體自己就有 20 處 `shadow:true`）。
  校準證據：對本體 42.20.4 自己的 161 個 `_info`（1,016 個元素）只命中那 20 處
  `shadow:true`（`tonumber("true")`＝nil ⇒ 陰影無效），其餘全數放行、零 WARN。
- **`scripts/test_print_media_contract.py`**（回歸測試，已納入 `tests.yml`，16→17 支）。
  鎖住 Java 字串語意（`"texture:".split(":")` 尾端空欄位被丟棄＝觸發 RICH TEXT ERROR；
  `String.trim()` **不去**全形空白，用 Python `str.strip()` 會漏放行 `texture:\u3000media/...`）、
  28 種禁止形式（`getTexture(`、`UIFont.`、`145/255.0`、`12+165`、`960/2`、`true`／`false`、
  空／截斷 texture、引號殘留、未知 type、未知字型、多重冒號、重複／空 key、text 缺正文、
  JDK 專屬數值形式、指數溢位…）、5 種合法形式（含本體的 textureless 彩色方塊與負小數
  pivot／angle）、boolean key 的 WARN-not-FAIL 分級，以及現況出貨檔 19×2 鍵全綠。

### 驗證

- `build_mod.py build` 通過；`verify_dist.py` **16/16 PASS**（新增 [17]，FAIL 0）。
- 確定性雙跑 `--compare-dist` 零 diff。
- 17 支純 repo 回歸測試全過（新增 `test_print_media_contract`）。
- `lint_ch.py` 棘輪全零；`manifest --check` 無漂移；`test_serialization.py` 行尾正規形式全過。
- 本機 PZ 本體 CH／CN 零覆蓋（`test_vanilla_no_override.py`）。
- 分析經 Claude／Codex／Grok 三方交叉核實，兩處原始推論被修正：
  - Grok／Codex 都指出「42.20.4 才移除 `loadstring`」不足以單獨證成版本邊界。補查後
    確立三層證據：(a) `LuaCompiler.register()` 與其唯一呼叫點 `J2SEPlatform` 在
    42.20.3→42.20.4 之間整段消失；(b) 本機 mtime——`PrintMedia.lua`、`ISReadABook.lua`
    與本體 `Translate/EN/Print_Media.json` 三者同為 42.20.4 更新當下的
    `2026-08-26 19:37:21`，而 `ISPrintMediaTextPanel.lua`／`PrintMediaDefinitions.lua`
    仍是 2026-04-21；(c) 姊妹專案 `MinidoracatLangFor42` 的 `HARDCODE_REGISTRY.md` 以
    **Steam depot manifest 42.20.3→42.20.4 逐檔 delta（舊檔 SHA1 由 manifest 驗證）**
    記載：改值範圍只有 `projectzomboid.jar`、4 份 Lua 與 18 語系的 `Print_Media.json`，
    官方 EN 162 筆改值全在 `Print_Media.json`、`<type:text>` 內文逐段零變更、只遷移標記，
    根因即「`PrintMedia.lua` 與 `ISReadABook.lua` 移除翻譯值內的 `loadstring` 執行」。
  - Codex 指出材質載不到時 `AtomUITexture` 會把 null texture 視為 ready 並畫純色矩形
    （`AtomUITexture.java:37-63,122-143`），不是「什麼都不畫」；玩家摘要據此改為
    「圖片位置只剩一塊素色方塊」。同批依 Codex 的 Q5 建議補強 gate（多重冒號、重複／空
    key、text 正文、`>` 後殘留內容、有限性檢查、boolean key WARN）。

### 尚未執行

- 實機驗證（進遊戲讀報紙／傳單／日記頁確認圖片顯示）。
- `3403180543`／`3615135168`／`3405131820` 三個上游 MOD 本機未訂閱，材質檔存在性僅由
  上游 EN 鏡像的路徑一致性佐證（本體 `FlyerPics/` 135 檔中確認無同名檔，故確為 MOD 自帶）；
  `3409143790` 的 `Fortune1..10.png` 已於本機 workshop 有效分支 `42.20.0` 實體確認存在。

## [42.20.2-1.19.0] - 2026-08-25

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **清償 #275–#282 共 8 張「可能過時」issue，補譯 573 個鍵。** 最大一批是 N&C's Narcotics——這個 MOD 原本幾乎沒有中文（我方只有 1 個鍵），本次以它的上游改值為觸發點做了全 MOD 盤點，補了 422 鍵。
- **修正 4 組會讓玩家看到錯誤內容的既有翻譯。** 右鍵選單的「注射」原本顯示成模組名稱「注射針劑模組」；RealFirearms 兩個沙盒選項的原版槍械對應互相錯位；物品欄的製作分類漏掉「材料」；SapphCooking 的手沖咖啡漏掉沖煮方式、會與法式濾壓版混淆。
- **統一 SapphCooking 與大麻類 MOD 的既有譯名。** 燉煮系菜名統一用「燉」（原本部分寫「燴」）、銅湯鍋與平底煎鍋的料理成品標出容器、水菸壺／錫罐菸斗／菸斗／捲菸／夾鏈袋改用與遊戲本體及其他 MOD 一致的名稱。部分既有物品因此改名。
- **MinimalDisplayBars 確認不用改。** 上游只是移除了遊戲根本不會載入的舊版本資料夾，實際生效的內容沒變。
- **修正治理報告的來源標註錯誤。** 有兩個 MOD 明明有可用的英文檔卻被標成「死檔」，會讓後續「要不要出貨這個鍵」的判斷誤估代價。

### Added

- **#279 N&C's Narcotics（3404956403）422 鍵**：以本 issue 的 16 筆 Tooltip 改值為觸發點做全 MOD 盤點。含大麻品種（AK-47／北極光／酸柴油／大麻花粉）、吸食器具、毒品與製毒實驗器材、大麻食品、成癮特質與狀態說明。
- **#276 organizedCategories_core（3370707195）63 鍵**：`IGUI_OC_SortOrder_*` 排序方案管理 UI、`IGUI_OC_ChangeDisplayCategory_*` 對話框、新增分類名。
- **#280 SapphCooking_B42（3409143790）47 鍵**：乳酪與凝乳製程、銅鍋料理成品、咖啡濾紙族與相關配方。
- **#281 BurdSurvivalJournals（3639628777）16 鍵**：志向（Ambitions）系統 UI、Lifestyle: Hobbies 相容性沙盒選項、技能重學時間縮放三選項。
- **#278 bodilyfunctions（3396456841）15 鍵**：擦拭用品家族與生理需求物品。另補 5 個裸 craftRecipe 鍵——上游用 B41 的 `Recipe_<X>` 鍵形，而 B42 的 `Translator.getRecipeName()` 只查裸區塊名，去前綴後 5 個名稱精確對上該 MOD 有效分支的現行區塊名。
- **#275 RealFirearms（3238830225）3 鍵**：Sten MK II (S) 消音衝鋒槍、其彈匣與沙盒選項。
- **#282 ImprovisedSilencers（3779164273）2 鍵**：動態消音器與噪音降低 Tooltip。

### Fixed

- **`ContextMenu.json|ContextMenu_Inject`**：As1 CN 把動詞 `Inject` 誤譯成「注射针剂模组」（即 mod 名稱），對 6 個 owner 全不成立，玩家會在右鍵選單看到模組名。CH 改 corpus、CN 走 `cn_overrides` 登記為「注射」。已核對六個 owner 的鍵集，無任何一家另設「標示注射物」的子選單。
- **`IG_UI.json|IGUI_ItemCat_*_material` 11 鍵**：上游加上 `- Material` 後綴，我方譯文漏「材料」。依同族既有 `survivalTrapping_material`＝「生存 (陷阱, 材料)」的格式補齊。
- **`Sandbox_RealFirearmsOptions_{556x45_RF_Mini14,762x51_RF_M14}`**：上游把「Vanilla: JS-14 - 」前綴在兩鍵之間搬移，我方譯文停在舊版本、兩鍵前綴錯位互換，沙盒選項顯示錯誤的原版槍械對應。
- **`SapphCooking Brew Coffee*` 11 鍵**：上游由 `Brew Coffee` 改為 `Brew Pour-Over Coffee`，我方漏「手沖」語意；該 MOD 另有 French Press 與 Thermos 等別的沖煮法配方會混淆。
- **譯名對齊同 MOD 既有出貨值**（多模型交叉複核後修正）：slow-cook 系 10 類「燴」→「燉」（Stew／Risotto／Feijoada／Stroganoff／Arborio Rice）、Paella→西班牙海鮮飯、Noodle Soup→湯麵、Mac and Cheese→乳酪通心粉、Cheese 族→乳酪；SapphCooking 容器 27 鍵（`SaucepanCopper*` 家族 25/25 統一「裝有X的銅湯鍋」、`FryingPanForged_*` 4 鍵「平底煎鍋 (X)」、`PanForged_Oil` CH/CN 平行化）——既有不變式是「key 名含容器→譯文標容器」，與 en 是否寫容器無關；Bong→水菸壺 41 鍵（對齊 `Greenfire.Bong_*`）、Can Pipe→錫罐菸斗（本體 `Base.CanPipe`）、Pipe→菸斗、Joint→捲菸、Baggie→夾鏈袋／自封袋（對齊 `KD.*`）、Crack CN→快克；anabolic steroids→CH 同化性類固醇／CN 合成代谢类固醇；Opium Seeds→罌粟種子；CN Cured／Curing 族 9 鍵熟成→醇化。
- **`prep_mod_strings.converge_owner` 的 `src` 優先序**：`src`（抑制後 runtime fallback 來源）原本沿用值層的分支優先序，導致有效版本夾的死檔 `_EN.txt` 覆蓋 `common` 的可載入 `.json`。`3437429771/Injectors` 與 `3650035249/CAExtendedCategories` 因此在 `OWNER_CONFLICTS.md` 被錯標「死檔」，錯告方向是「把有英文底層的說成沒有」，讓維護者以為 unship 後玩家看到字面鍵名、代價被高估。新增 `_src_rank`（可載入 JSON > script > 死檔），只在同等級才沿分支優先序覆寫；`out` 的值覆寫與 `census_signature` 輸入均未變，既有 402 條裁決 signature 不漂移。補 4 個回歸情境。

### 已裁決不跟進

- **#277 MinimalDisplayBarsNutritionsB42（3388844542）零動作**：99 筆「刪除」的 record 路徑全在 `mods/.../42.15/`，而 state 現行 98 筆全在 `42.20/`。依 `ZomboidFileSystem.loadMod()` 只疊加唯一最佳版本夾，`42.20` 早已是有效分支且內容未變、`42.15` 一直失效。prep 有效缺口 0。
- **`UI_OC_AlphabeticalCategorySort_tooltip`（#276 上游刪鍵）保留**：上游已刪但 own 層仍出貨。本機未訂閱 `3370707195`、無法查證 Lua consumer，故刻意保留並在 `_note` 記錄完整摘除清單與 Lua 搜尋詞——移除有「玩家看到字面鍵名」的退化風險，保留最壞只是出貨死資料（該前綴為 organizedCategories 專屬、撞名風險極低）。

### 驗證

- `build_mod.py build` 通過；`verify_dist.py` **15/15 PASS**（FAIL 0）。
- 確定性雙跑 **181 個檔案零 diff**。
- `verify_dist.py --cn-diff v42.20.2-1.18.1`：**602 個 CN 值變動，待複核 0**。
- 16 支純 repo 回歸測試全過（`test_owner_json_en` 37→42 項，新增 4 個 `src` 優先序情境）。
- owner decision gate：**402 筆背書、0 blocking**；`OWNER_CONFLICTS.md` 同步。
- `lint_ch.py` 五類棘輪全零（[A]0 [B]0 [C]0 [E]0 [F]0）。
- 本機 PZ 本體 **48,718 個 `(檔,鍵)`** 與 dist CH/CN 零交集。
- `test_serialization.py`：**3,906 個受版控 JSON** 全合規。
- `manifest --check` 無漂移；內容 commit `13756dd`。
- 譯文經 Claude／Codex／Grok 三方分工產出後交叉對抗複核，再以 `review-plus` deep／strict 跑三輪多 lane review（共 14 條 finding 全部修正）。

## [42.20.2-1.18.1] - 2026-08-24

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **清償 #261–#273 共 13 張「可能過時」issue。** 依有效版本夾、JSON 載入規則與現行 EN 重算後，補譯 127 鍵、同步 4 個既有譯文。
- **補齊多個近期更新 MOD 的介面與設定。** 包含 organizedCategories、N&C's Narcotics、Long-Term Preservation、The Only Cure、Way More Cars、Take A Bath And Shower、Beanie Babies、UH-1B 與 TT Power Plant。
- **修正 OCsChallengeTraits 與 Horse 的過時說明。** 房屋火災特質改為沙盒關火時帶燒傷開局；Horse 更新幼馬與肉丸警告文案。
- **TrueSmoking 與 TrapManager 經複核確認不用改譯。** 前者只是有效版本路徑複本，後者只是將百分號改成已相容的 `%%` 寫法。
- **已下架的 Rain 的斧與刃維持翻譯保留。** Workshop 頁仍無法存取；既有訂閱者與側載玩家仍可使用翻譯，日後重新上架會自動恢復追蹤。

### Added

- **#261 TT Power Plant**：補譯改名後的鍛造石灰漿物品名。
- **#262 organizedCategories**：補譯 24 個本次新增／修改的分類操作與設定鍵。
- **#263 N&C's Narcotics**：補譯 22 個本次新增／修改的美沙酮、類固醇狀態與除錯設定鍵。
- **#264 UH-1B Helicopter**：補譯雙掛鉤掛載貨物操作。
- **#266 Way More Cars**：補譯 2 個禁止原版車輛生成的沙盒設定鍵。
- **#268 Beanie Babies**：補譯 Seamore the Seal 的物品名、標籤與拆標籤配方，共 3 鍵；`bb_dummy` 維持內部佔位、不出貨。
- **#269 The Only Cure**：補譯 3 個新增特質說明。
- **#270 Take A Bath And Shower**：補譯自動／手動模式 2 鍵。
- **#271 Long-Term Preservation Extended**：補譯 69 鍵，包括 42 個 Sandbox、4 個 Recipes，以及從不可載入 `UI_EN.json` 救回正確 `UI.json` 的 23 個 UI 鍵。

### Fixed

- **#272 OCsChallengeTraits**：同步 2 個上游改文；補回 House Fire 特質並改正「多人無效」的過時說明。
- **#273 Horse**：同步 2 個上游改文，更新幼馬類型與肉丸警告。
- **#265 TrueSmoking**：155 筆 headline 新增經確認是 42.20 路徑複本；有效 149 鍵早已完整出貨，無需改檔。
- **#267 TrapManager**：18 筆 headline 修改中，有效 9 鍵只改百分號逸出；CH/CN 原本已使用 `%%`，無需改檔。

### 已裁決不跟進

- **#274 Rain 的斧與刃**：Steam Workshop 實開仍為無法存取。依下架預設政策保留翻譯與 watchlist，不清除 source tree；若重新上架，追蹤器會自動恢復。

### 驗證

- `build_mod.py build` 通過；`verify_dist.py` **15/15 PASS**。
- 確定性雙跑 **181 個檔案零 diff**。
- `verify_dist.py --cn-diff v42.20.2-1.18.0`：**131 個 CN 值變動，待複核 0**。
- 16 支純 repo 回歸測試全過；tracker self-test 15 情境全過。
- owner decision gate：396 筆背書、0 blocking；`OWNER_CONFLICTS.md` 同步。
- `lint_ch.py` 五類棘輪全零。
- 本機 PZ 本體 48,718 個 `(檔,鍵)` 與 dist CH/CN 零交集。
- `test_serialization.py`：3,906 個受版控 JSON 全合規。
- `manifest --check` 無漂移；內容 commit `443e038` 的 CI 綠燈。

## [42.20.2-1.18.0] - 2026-08-24

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **同步如一漢化組 As1 v3.7.1：新增 75 個 MOD，As1 唯一鍵淨增 42,489。** 新增與更新內容均完成繁中真相層、簡中出貨、追蹤清單、支援清單及確定性重建。
- **新支援 Chopper Drop、Aegis Panel、More Builds。** 本包新增 2,431 個真相鍵：Chopper Drop 原創 1 鍵、Aegis Panel 1,092 鍵、More Builds 1,338 鍵；Chopper Drop 另承接 As1 已收錄的 90 鍵，實際涵蓋 91 鍵。
- **物品名確證缺口歸零。** #221 首批補譯 2,543 鍵，#231 再補 3,522 鍵；另逐鍵確認 398 個渲染載體、分類哨兵、dummy、placeholder 與音效代理屬內部實作，不應翻譯。
- **清償 66 張「可能過時」issue，共補譯 2,096 鍵。** 三個批次為 34 張／867 鍵、18 張／543 鍵、10 張／23 鍵；另完成 AmmoConverter 378、HydeCo 自動車庫門 191、Conditional-Speech 76、RotatorsLib 18 鍵。
- **多 MOD 共用鍵改為可稽核治理。** 396 筆 owner 衝突裁決均以 signature 與對應出貨／抑制錨點背書，`OWNER_CONFLICTS.md` 公開記錄，發版閘門為 0 blocking。
- **發版前再做一次跨模型複核。** 修正 More Builds 111 個簡中舊場景／材質名、MarzGuns 5 個 crate 量詞與 24 個配方名；Burd Journals 全審 210 個 CN 差異，登記 174 筆已審 hash、22 筆 CN override，並修正 27 筆 CH。

### Added

- **As1 v3.7.1 同步**（#239）：新增 75 個 MOD，`as1_unique_keys` 淨增 42,489；保留 As1 CN canonical import，CH 逐鍵人工維護，不使用簡繁機轉。
- **Chopper Drop（`3678109350`）混合收錄**（#246）：本包原創 `Base.ChopperDropRadio` 1 鍵；另有 As1 `_unsorted` 90 鍵，實際出貨 91 鍵。新增 metadata 使其納入 watchlist 與支援清單。
- **Aegis Panel（`3766508989`）原創翻譯 1,092 鍵**（#213）：UI 1,025、Sandbox 67；簡中逐鍵對 EN 修正 24 筆上游誤譯，繁中人工翻譯。Lua 寫死的說明與紀錄依 JSON-only 邊界不處理，已於支援清單揭露。
- **More Builds（`515555911`）原創翻譯 1,338 鍵**（#185）：ContextMenu 1,044、Tooltip 230、UI 45、Sandbox 19。260 個 `craftRecipe` 全部 `ignoreFromBuildMenu`，顯示名走 MOD 自有 ContextMenu，故不新增 `Recipes.json`。
- **物品名補譯兩批**：#221 補譯 2,543 鍵；#231 補譯 3,522 鍵並將確證玩家可見缺口歸零。
- **`sources/untranslatable_keys.json`**：登記 398 個已查證的內部／測試／渲染鍵；prep 與 coverage 共用 canonical identity，壞損資料 fail-closed。
- **Owner conflict 公開治理**（#245）：新增 `has_json_en`／`en_source`、`OWNER_CONFLICTS.md`、`--owner-report-check` 與 CI 同步閘門。
- **Tracker schema 9→10**：script 物品名改用完整 fullType；追蹤範圍收斂為可形成 JSON 翻譯的來源，Lua-only 變動不再開 issue。
- **行尾／編碼棘輪**：`test_serialization.py` 驗證 3,906 個受版控 JSON 為 LF、UTF-8 無 BOM。

### Fixed

- **三批 stale issue 清償**：34 張補譯 867 鍵、改譯 45 鍵；18 張補譯 543 鍵、完成 15 筆 owner 裁決與 19 值上游同步；10 張補譯 23 鍵、同步 7 值並完成 2 筆 owner 裁決。
- **#184 Frockin Splendor**：補譯 37 個服裝物品名與 1 個缺失的分類鍵；確認根因是翻譯鍵缺口，而非載入順序或 Lua 寫死文字。
- **#247 AmmoConverter**：補譯 378 個彈藥轉換配方，收斂 27 個既有核心配方及 3 筆 owner 裁決；Grok 複核後再統一 5 個 MarzGuns crate 量詞與 24 個 recipe 產物名。
- **#259 HydeCo Automatic Garage Doors**：補譯 191 鍵，統一車庫門、鏈傳動元件、遙控器、電池與狀態用詞。
- **#254 Conditional-Speech**：補譯 76 鍵，新增 15 個觸發事件族的分類與角色自語；最終有效鍵 568/568 涵蓋。
- **#249 RotatorsLib**：補譯 18 鍵；三軸車 Middle 部件改為「中」並與真 Rear 部件區分；修正軍用車生成倍率預設值 0.5。
- **#230／#232 owner 衝突清償**：無誠實中性譯名者改為不出貨，避免單一全域 JSON 值覆蓋另一個 MOD 的實體。
- **More Builds 回顧性校正**：修正 111 個簡中舊品牌、舊場景、木材、顏色與家具類型名稱。
- **Burd Journals 發版差異**：逐鍵複核 210 個 CN 變動；22 筆必要偏離改走 `cn_overrides`，修正作者句型、來源 tooltip、Worn／Damaged 區分、函式識別字空格、lore 反義與破句等 27 筆 CH。

### Changed

- **ItemName／prep／coverage 身分統一**：`ItemName_Base.Foo` 與 runtime `Base.Foo` 使用同一 canonical identity；`stale_schema` 正確列入「重抽即消除」分類。
- **Owner decision gate**：現況 396 筆裁決背書、0 blocking；`OWNER_CONFLICTS.md` 與來源同步。
- **JSON-only 邊界明文化**：不新增／修改 MOD Lua 覆寫；Lua 寫死文字、自有 UI 與不可載入檔名只做範圍揭露或回報上游。

### 已裁決不跟進

- **Aegis Panel 的 `AegisHelpContent` 與部分 moderation log**：上游 Lua 寫死英文，沒有 JSON key；依專案邊界不新增 Lua 覆寫。
- **More Builds 上游三組 name／tooltip 自身矛盾**：各自依 EN 保守翻譯，不猜 sprite 或改寫 MOD 行為。
- **無法以單一全域 JSON 誠實表達的 owner 衝突**：維持不出貨；玩家由各 MOD 自己的英文 fallback，避免把另一個 MOD 的專屬譯文套過去。

### 驗證

- `build_mod.py build` 通過；`verify_dist.py` **15/15 PASS**，未使用 `--allow-missing-as1`。
- 確定性雙跑 **181 個檔案零 diff**。
- `verify_dist.py --cn-diff v42.20.2-1.17.0`：**51,939 個 CN 值變動，待複核 0**。
- 16 支純 repo 回歸測試全過；tracker self-test 15 情境全過。
- owner decision gate：396 筆背書、0 blocking；`OWNER_CONFLICTS.md` 同步。
- `lint_ch.py` 五類棘輪全零。
- 本機 PZ 本體 48,718 個 `(檔,鍵)` 與 dist CH/CN **零交集**。
- `test_serialization.py`：3,906 個受版控 JSON 全合規。
- `manifest --check` 無漂移；`main` 的 `tests` workflow 綠燈。

## [42.20.2-1.17.0] - 2026-08-16

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **跟上 28 個模組的上游更新，補譯 629 個文字。** 大宗是 **Burd 生存日記** 227 個（日記外觀自訂、多人權限管理、筆記編輯器）、**死靈法術** 189 個（遺物效果、研究樹細節、法術檢視面板、附魔後綴）、**PZLinux** 74 個（契約零件名與訓練課程）、**整盒整箱彈藥掉落** 60 個（新武器掉落子模組的沙盒選項）、**空間避難所** 27 個、**Gore's SVU4** 18 個（消音器配方）。
- **修好 65 個配方名一直顯示英文的問題。** 這些配方我方其實早就譯好了，但譯文掛在 Build 41 時代的舊鍵名上，Build 42 根本不會去讀——玩家在製作選單看到的還是英文。涵蓋養蜂、製陶、太陽能板、義肢、萬能膠帶、槍械維修、彈藥裝箱等 20 多個模組。同時新增自動檢查，防止同類問題再發生。
- **消音器與煞車的名稱改成跟遊戲本體一致。** 原本做出「重型高性能消声器」裝上車卻顯示「消声器 (高级)」，同一個東西兩個名字。現在製作選單與成品名稱統一用官方譯名（繁中「老舊／普通／高性能剎車」、簡中「制动器 (老式/普通/高级)」）。
- **路障傷害殭屍的設定說明改對了。** 車輛傷害的預設值與說明文字一直沿用舊版（寫「按生命值百分比計算」、預設 5%），但上游早就改成固定扣血模型（預設 15，實際扣 0.15 點血，不是 15%）；兩個已停用的冷卻時間選項也補上「已棄用」標示。
- **簡體中文的用詞在地化。** 修正 12 類台灣說法：核准→批准、检视→查看、重新命名→重命名、重新整理→刷新、栏位→槽位、载入→加载、套用→应用、储存→保存、拖曳→拖动、选取→选中等。
- **`.357` 子彈的繁中名稱跟上本體**（麥格農→馬格南）。本體自己 `.44` 用「麥格農」、`.357` 用「馬格南」，我方逐鍵跟各自的官方譯名，以玩家實際在遊戲裡看到的為準。

### Added

- **`verify [16]` Recipes 死鍵 gate**（`scripts/verify_dist.py`）。`Recipe_<X>` 是 B41 `Recipes_EN.txt` 時代的鍵形，`craftRecipe_<X>` 是上游在 B42 端多加了 script 類型名當前綴；兩者 B42 都不讀——配方顯示名走 `Translator.getRecipeName(name)` → `recipe.get(name)` 裸區塊名查表（`CraftRecipe.java:362`，`ScriptBucket` 只 trim 不去空格）。前綴鍵去前綴後對得上上游現行區塊名、卻沒出貨該裸鍵即 FAIL。四道設計要點各對應一個實測過的失效模式：(a) **濾有效版本分支**（沿用 `tracker.resolve_effective_branches()`／`is_effective()`，不另寫第二套）——8,816 個區塊名有 1,889 個只存在死分支，首版漏了這道濾網就誤把 Firearms 的 `ConvertAmmo`／`DetractStock`／`ExtendStock` 判成缺口（現行 42.16 已改名 `ToggleStock`）；(b) **還原方向不可寫成 `body.replace("_", " ")`**——上游區塊名會混用空格與底線（`SVRP_CB_Pack Metal Arrows`），全換空格會把區塊本來就有的底線也換掉而漏報，改以區塊名底線化後當索引鍵、原形也收（JSON 鍵允許空格）、精確命中優先；(c) **歧義 fail-closed**——`Foo Bar_Baz` 與 `Foo_Bar Baz` 底線化後會自然撞名，只記 WARN 會放行真缺口，故候選中有任一未出貨即 FAIL 要求人工裁決；(d) **實據殘缺 fail-closed**——`mods` 形狀壞損／`records` 非 dict／濾後區塊名少於 `RECIPE_BLOCKS_MIN`(1000)／allowlist `entries` 形狀壞損都擲例外轉 FAIL，因為空 blocks 會讓判定全部回空、gate 綠燈，那是最危險的失效模式（比照 `[12]` 對 vanilla keys 的量級門檻）。另對 `extractor_schema < 5` 的 mod 出 WARN 讓已知的局部漏報盲區可見（schema 5 起才掃全部 `media/scripts` 目錄；現況 2 個停在 schema 3），刻意不判 FAIL——schema 落後是正常狀態，mod 沒更新就不會重抽。
- **`sources/recipe_dead_allowlist.json`** 人工真相層（`[16]` 的豁免登記，schema `{"entries": {"<裸區塊名>": "<理由>"}}`）。目前留空：唯一符合條件的 `Dismantle Headphones` 撞本體 vanilla，由 `vanilla_keys.scoped_keys` 基準自動放行——登記反而會被反向棘輪報過時，且基準日後移除該鍵時過時豁免會靜默接手放行。
- **`scripts/test_recipe_dead_keys.py`** 30 組情境回歸測試，**含對 checked-in dist 實跑一次**——其餘全是 synthetic fixture，只有它們的話真實 dist 新增死鍵時 CI 仍會全綠（`[16]` 不依賴 As1 快照，CI 上跑得動，不像 `[8]`）。納入 `tests.yml`（9→10 支）。
- **補譯 629 鍵**（28 張「可能過時」issue #155–#183 的實際缺口）：Burd 生存日記 227（`sources/mods/3639628777/CN/` own lane，含新增 `ContextMenu.json`／`Sandbox.json` 兩檔）、Dead Magic 189、PZLinux 74（契約零件名與訓練課程技能名逐鍵吻合本體 `ItemName`／`IGUI_perks_*`，含刻意的繁簡不對稱；`{1}`／`{2}` 佔位符原樣保留，不誤轉 `%1`）、AmmoLootDrop 60、Spatial Refuge 27、Gore's SVU4 18、AmmoConverter 9（口徑名 CH 跟本體 CH、CN 跟本體 CN，兩者刻意不對稱）、WayMoreCars 5、LFB42／LSB42 各 3、P4MySoCalledSnack 3、CleanUI 2、QAMARK 2、TABAS 1、ModManager 1、SVRP ClassicBows 4。
- **清償 65 個既有裸配方鍵缺口**（`[16]` 上線後盤點所得）。這些鍵的譯文早已存在、卻掛在永不被查的前綴鍵上，玩家在製作選單看到英文。`en` 錨點一律取有效分支的上游值（`firearmsOpenBoxOfBullets20`／`50` 原本誤取 42.12 舊分支的 `Open Box of Bullets`，現行 42.16 是 `Open Box (20 Bullets)`／`(50 Bullets)`）；多 owner 共用的 4 鍵附 `_note` 記裁決理由（`Make DIY Battery`／`Make Inverter`／`Make Solar Panel` 屬 Immersive Solar Arrays 原版與其 B42.13 fork，`firearmsOpenBoxOfBullets20` 屬 Firearms 與已停更的 CJ Firearm，值對每個 owner 都成立）。涵蓋 12 個 MOD（Authentic Z 14、Firearms 11、傳奇薙刀 11、ISA 原版與 B42.13 fork 12、Hepha 7、FR Used Cars 4、信用卡提款 3、PZK VLC 2、Spongie 敞開外套 2、唯一療法 2、CJ 槍械 1），`RECIPE_COVERAGE_AUDIT.md` 的逐 MOD 缺口數與進度清單已同步；另有 3 鍵經有效分支過濾判定為假缺口（只存在 42.12–42.13 死分支、現行已改名 `ToggleStock`）不補。

### Fixed

- **#170 SVRP ClassicBows 的 4 鍵誤用 B41 前綴鍵形**（雙邊 review 攔下的 blocking）。`Recipe_Craft_{Metal,Wooden}_{Arrows,Bolts}_from_Plank` 改為上游現行裸 craftRecipe 區塊名 `Craft Metal Arrows from Plank` 等，以 `tracker-state` 的 `script_craftRecipe` 記錄逐一核實（`sha256(區塊名)[:12]` 對得上，非推測）。原本玩家用木板製箭那 4 列仍顯示英文，而 build／verify 14 項／lint 三道全綠——這正是本版新增 `[16]` 的直接由來。metadata note 同步更正上游 EN 鍵數（Recipes 33→37、`Recipe_*` 21→25、JSON 死鍵 81→85，並註明 legacy `Sandbox_EN.txt` 11 鍵不計，B42 完全不讀 `.txt`）。
- **#169 Gore SVU4 同一製作選單內兩套用詞**。等級與車型詞一律對齊本體 `ItemName`：CH「老舊／普通／高性能」＋「剎車／消音器／備用引擎零件」、CN「老式／普通／高级」＋「制动器／消声器／引擎零件」（本體自身繁簡不對稱是刻意的，各語言各自跟本體）。原本 CN 新鍵寫「高性能」而本體是「消声器 (高级)」、既有煞車鍵已寫「高级」；CH 側則是煞車鍵停在「老式／高階」而本體是「老舊／高性能」。連帶修正車型詞（新鍵「重型／標準」→沿用既有「商用型／標準型」）與 `Tooltip_GSEPC_*` 三鍵的等級敘述。
- **#160 BarricadesHurtZombies 只修一半**。補齊車輛側鄰鍵 `VehicleBaseDamage`（預設 5%%→15%%）／`_tooltip`（改寫為「固定扣 0.15 點血、基礎金屬車 0.1875、**不是** 15%」）／`VehicleDamageCooldown` 與 `ThumpDamageCooldown` 標籤（補「已棄用, 不再生效」）。原本同一設定頁裡結構傷害說「固定 HP」、車輛傷害說「按生命值百分比」，且預設值 5 是上游從未有過的數字。CN 走 `cn_overrides` 帶 `as1_value` 錨點。
- **own 層 CN 殘留台灣用語 12 類**。核准→批准、检视→查看、重新命名→重命名、重新整理→刷新、栏位→槽位、载入→加载、套用→应用、物件→物体、储存→保存、拖曳→拖动、选取→选中、关掉→关闭。判準是 As1 CN 語料詞頻（「重新命名」全庫 0:22、「检视」0:107、「套用」1:154、「栏位」5:108），**非機械替換**：「小物件」「实体储存」與敘事口吻的「关掉」屬大陸同樣成立，「把袜子按颜色重新整理」（動詞整理）、「当防水套用的避孕套」（分詞誤判）一律不動。`verify [14]` 只擋 著／牠／妳／「」，詞級在地化無法機械判定——這是 `AGENTS.md` 真相模型第 6 條點名的盲區。
- **CH `.357` 彈藥名跟本體**（麥格農→馬格南，5 鍵）。本體 `Base.Bullets357` 是「.357馬格南子彈」而 `Base.Bullets44` 是「.44 麥格農子彈」，本體自身不對稱；我方逐鍵跟各自的官方譯名，`.44` 保持不動。
- **倒裝語病**「每具你擊殺的殭屍」→「你每擊殺一具殭屍」（CH/CN 同步，2 鍵 ×2 語言）。
- **`AGENTS.md` 的 `[15]` schema 敘述**：寫成頂層 `{"<裸fullType>": "<理由>"}`，實際是 `{"entries": {...}}`（既有文件錯誤，順手更正；該檔不進版控故不在 commit 內）。

### Changed

- **退役 3 個誤補的死分支裸鍵**：`ConvertAmmo`／`DetractStock`／`ExtendStock`（Firearms `2256623447`）只存在 42.12–42.13 分支，現行有效分支 42.16 已改名 `ToggleStock`，出貨無用。屬我方自有資料、不受 `split_sources` 不變式限制，連同 `ch_review_state` 對應登記一併移除。
- **`ch_review_state` 新增 728 筆、更新 15 筆**（`git diff v42.20.2-1.16.0..HEAD -- sources/ch_review_state.json` 可複驗）。除新譯與改譯外，也涵蓋 registry 背書 gate 要求的 `cn_overrides` 命中鍵——漏登則日後 CN 漂移不受 `verify [11]` 監測而 gate 全綠。

### 驗證

兩個內容 commit（`cd372e2`／`17be975`）**各自**跑過完整鏈，不是只有最終狀態綠：build → `verify_dist`（14/14 → 15/15 PASS，未帶 `--allow-missing-as1`）→ 冪等雙跑 `--compare-dist` 零 diff（173 檔）→ `lint_ch` 棘輪全零 → 回歸測試（9 支 → 10 支）→ `test_vanilla_no_override` 對本機本體 48,718 個 (檔,鍵) 零覆蓋 → `tracker.py self-test` 十四情境 → `manifest --check` 同步。release 前另跑 `--cn-diff v42.20.2-1.16.0`：CN 值變動 725 鍵、**待複核 0**。CI `tests` workflow 於 `17be975` 綠燈（含新增測試對 checked-in dist 的實跑）。

## [42.20.2-1.16.0] - 2026-08-15

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **新支援三個模組、共 1,147 個文字。** **職場知識（Working Knowledge）** 754 個：檔案櫃與辦公桌裡的 372 種職場文件，讀一次給對應技能一次性經驗，文件名與說明全翻。**死靈法術（Dead Magic）** 383 個：法術、儀式、附魔、遺物與奧術研究樹的完整介面。**臨時消音器（Improvised Silencers）** 10 個：金屬管、手電筒、水瓶自製的消音器與配方。
- **修好動態背包升級的合成表**（玩家回報）。那個模組的 8 個配方名一直顯示英文，原因是它自己附的中文（含繁體）在 Build 42 掛不上去——連模組作者自己的翻譯都沒生效。我方以正確方式重新提供，就修好了。
- **死靈法術有三個儀式名一直是錯的，這次改對了。** 「枯萎凋零」其實是**伐木**儀式（一次放倒範圍內所有樹）、「鷹眼視域」其實是**亡者視域**（標記視線外的殭屍）、「電湧領域」其實是**電力領域**（像發電機一樣為附近建築供電）。另外把「魔法書」與「法術書」分開——前者是可以收錄法術的載體，後者是記載單一法術、可以抄進前者的書。
- **跟上 18 個模組的上游更新：補譯 77 個文字、修正 6 個過時譯文。** 大宗是 **Pack Mule** 的沙盒選項整組改版（52 個）與 **軍用工具組** 的雪曼戰車部件。同時清掉 30 條上游早已改名、已經用不到的舊翻譯。
- **PZLinux 的涵蓋範圍說明更正了。** 該模組的銀行餘額、契約與出售狀態提示、駭客訊息等文字是直接寫在程式裡的，任何翻譯包都改不了——支援清單上已標註，訂閱前就能知道。

### Added

- **Working Knowledge（`3717099183`）754 鍵原創翻譯**（issue #153）。ItemName 372（職場文件名）＋Tooltip 372（說明＋`Trains: 技能`）＋Sandbox 10。上游有完整簡中、無繁中且鍵形正確，故**簡中直取上游**（僅把全形標點正規化為本包慣例的半形，377 筆），CH 由 Workflow 八批分譯＋對抗複核產出。三項判讀：(a) `Trains: X` 的技能名以 **mod 的 Lua 實際給的技能**為準而非 EN 字面——`Running`→`Sprinting`「衝刺」、`Agriculture`→`Farming`「耕作」、`Animal Care`→`Husbandry`「畜牧」、`Welding`→`MetalWelding`「金工」、`Knapping`→`FlintKnapping`「石器」，31 個技能名跨八批一致；(b) EN 的句中軟換行在 CH 側比照上游 CN 合併掉、只留段落分隔，繁簡排版才一致；(c) 50 個 `WK_Doc_*` placeholder **不收**——`WK_LootReplace.lua` 在容器生成當下就 `container:AddItem` 換成真文件，玩家永遠看不到，其 `DisplayName` 一律是 `Document`。
- **Dead Magic（`3686883520`）383 鍵原創翻譯**（issue #154）。**As1 其實已收 97 鍵，但 attribution helper 歸不了屬、全落在 `sources/_unsorted`**，因此該 mod 從未有自己的目錄、也從未被 `gen-watchlist` 監看；本次建 own lane 目錄一併解除該盲區（97 鍵留在 `_unsorted` 不動，split 不變式）。實收＝`translate_en` 缺口 369 ＋ 14 個上游未建 ItemName 鍵的附魔標記物品（script `DisplayName`，module 為 `Base` 故鍵形是 `Base.DM_Enchant*Token`，已對 `vanilla_keys` 核實零碰撞）。`Mod.json` 2 鍵不收（`readModTranslation()` 只讀 mod 自己的檔，我方出貨對其零作用）；`lua_gettext` 的 `ContextMenu_Read`／`IGUI_ZombiePopulation_TeleportHere` 為本體鍵，依 vanilla 鐵律不收；2 條 `lua_literal` 是 `getText(K) or "fallback"` 形，翻譯鍵優先、不構成涵蓋缺口。
- **Improvised Silencers（`3779164273`）10 鍵原創翻譯**（issue #152）。有效分支僅 `common`（`42.0` 夾只有 `.keep` 佔位）。上游 12 個 `translate_en` 鍵的鍵形全部正確，簡中玩家原本就看得到，缺的只有繁中；CN 直取上游、僅正規化標點。**`Tooltip_Silencer` 與 `Tooltip_MetalPipeSilencer` 不收**——兩者是跨 mod 共用鍵（前者同屬 Firearms `2256623447` 與 Simple Silencers `3309896124`），且數值不一致（Simple 的金屬管消音器 50%、本 mod 60%），寫任一方的專屬全文都會砸掉另一方。
- **Dynamic Backpack Upgrades（`2996978365`）8 個 B42 配方顯示名**（issue #151）。上游 8 種語言的 `Recipes.json`（含它自帶的繁中）**全部只有 B41 的 `Recipe_X_Y` 前綴鍵**，B42 的配方顯示名鍵＝`craftRecipe` 原名無前綴（`Translator.getRecipeName()` 直查），故連上游自己的中文都不生效。我方補正確鍵形即修好；譯名依各配方 `outputs` 的產出物既有譯名定名。同型於 issue #125，屬 `RECIPE_COVERAGE_AUDIT.md` 的 Class B。
- **補譯 77 鍵、改譯 6 鍵**（issue #133–#150 十八張「可能過時」的實際缺口）：Pack Mule 沙盒選項重構 52、Military Tool Kit 戰車部件 7、TakeABathAndShower 8、Gore's SVU4 引擎零件分級 5、其餘 Herbalist／SimpleSilencers／RepairableWindows／ZVirusVaccine／ERS 各 1–2。

### Fixed

- **Dead Magic 三個儀式名誤譯**（As1 lane，CH 改 corpus ＋ CN 走 `cn_overrides` 帶錨點）。逐條以上游 EN 敘述複驗：`Ritual_Fell` 的 `Fell`＝伐倒樹木（"Brings down every tree in the ritual radius"／"A woodcutting rite"），原譯「枯萎凋零」把 fell 誤解為 fall/wither；`Ritual_GraveSight` 的 `Grave Sight`＝亡者（"Marks all zombies…reveals nearby dead in spectral outline"），原譯「鷹眼視域」屬增譯且與同 mod `Farsight`「千里眼」語意重疊；`Ritual_PowerField` 的 `Power Field`＝供電力場（"powers nearby structures like a generator"），原譯「電湧領域」是 power surge 的語意、錯置。
- **Grimoire 與 Spellbook 術語分流**。上游是兩種不同物品（前者可收錄法術、分學徒／中階／大師三階，後者記載單一法術且可銘刻進前者），原本都譯「法術書」會產生「可以銘刻進法術書的法術書」的句子。統一為 **Grimoire＝魔法書、Spellbook＝法術書**，連同兩個既有 As1 鍵一併調整。
- **PZK VLC 的侵權警告譯文跟上上游改寫**（issue #136）：上游把長版（含移除要求與法律行動威嚇）改為單句陳述，譯文同步縮短，不保留已被刪除的主張。
- **`Recipe_MakeLargeSheetMold` 改名後的新鍵補譯**（issue #140）：EN 短標 `Press Large Sheet Mold` 省略了 clay，但依 `outputs` 產出物 `Large Clay Sheet Mold (Unfired)` 補回「黏土」，與同族 `FireClayLargeSheetMold`「燒製大型黏土板模具」一致。
- **PZLinux 涵蓋範圍 note 更正**（issue #141）：原本只看了新增的 5 條 `lua_literal`（都在 admin 選單）就寫「玩家可見介面皆已涵蓋」，逐條複核有效分支全部 32 條後發現多數是一般玩家會看到的（銀行／錢包餘額、契約與出售服務狀態、駭客小遊戲訊息、連線提示），已移除該保證。
- **lint 棘轮命中逐條處置**：污→汙（4）、祕→秘（2）、批量→批次、信號→訊號、搜索→搜尋、數據→紀錄、應用→用法、未通過→未通過考核，共 12 處。「藥物交互作用」是台灣醫藥標準術語（衛福部藥品仿單與健保用藥指引通用），屬 `交(\s*)互` pattern 誤中，登記 `lint_exemptions` 帶 `ch_value` 錨點。
- **合併英文軟換行造成的標點沾黏**：移除 EN 句中折行後，「句號＋下一句」會黏成「機率.截跡」，102 筆受影響，已補做標點正規化（512 處）。

### Changed

- **汰除 30 個作廢鍵**（issue #143）：`own_translations` 中的 `Sandbox_Mule*` 30 鍵（2026-08-11 處理 #101 時補的）本輪已被上游全數改名，對現行有效鍵集命中 0。屬我方自有資料、不受 `split_sources` 不變式限制，連同 `ch_review_state` 對應登記一併移除；另有 32 個殭屍鍵落在 As1 衍生層，依不變式保留。
- **`ch_review_state` 清理與擴充**：移除 2 筆已從真相層完全消失的登記（`IGUI_perks_Metalworking`／`UI_B42MP`，2026-08-12 vanilla 三語聯集基準的殘留）；本版累計新增 1,271 筆、更新 3 筆、移除 32 筆（`git diff v42.20.2-1.15.0..HEAD -- sources/ch_review_state.json` 可複驗）。登記範圍除新譯與改譯外，也涵蓋「判定譯文仍成立」的 EN 錨點刷新（#137／#138）——後者同樣是一次裁決，漏登則日後 CN 漂移不受 verify `[11]` 監測而 gate 全綠。
- **`cn_overrides` 錨點複核**：`Stash_P4StealthCamoMap1_Text3` 的上游本次只是把「伸向了腰带」打成疊字「伸向了了腰带」、未修正語意，override 續留、錨點同步更新。
- **`gen-watchlist` 納管三個新 wid**，上游 EN 更新後會照常開「可能過時」issue；`manifest` 重生（485→488 個 MOD，三者皆帶〔原創翻譯〕徽章）。

### 已裁決不跟進

- **`Tooltip_Silencer`／`Tooltip_MetalPipeSilencer` 的數值差異**（issue #152）：跨 mod 共用鍵且兩個消音器 mod 的降噪數值不同（50% vs 60%），JSON 全域表做不到條件式生效，維持現行來自 As1 已收 mod 的譯文。要各自精確須走 `isModActive` Lua 覆寫或獨立子包。
- **PZLinux 的 32 條 `lua_literal`**（issue #141）：無翻譯鍵、JSON 蓋不掉，依現行方針不新增 `sources/lua/` 覆寫，改以支援清單的涵蓋範圍 note 揭露。
- **`HEADER_Sandbox_EN_81deloreanDMC12` 的「DMC-1」缺字**（issue #137）：`HEADER_` 前綴不在 `getTextInternal()` 路由表，玩家看不到，屬低優先資料清理，本輪不處理。

## [42.20.2-1.15.0] - 2026-08-13

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **新支援兩個模組、共 160 個文字。** **MRE Mod（即食口糧）** 112 個：1993 與 2026 兩種年份、合計 36 道菜的美軍即食口糧，連整盒包裝、拆封配方與生成率／營養值的沙盒設定都翻了。**[SVRP] 經典弓箭** 48 個：複合弓、獵弓、中世紀弓與多款十字弩，加上木質／金屬／碳製的箭矢與弩箭、戰術箭袋，以及打包與拆包配方。
- **弓弩的名字跟你可能已經在用的另一個弓箭模組完全一致。** 這個模組有 24 件物品的英文名與弓術中心（GaelGunStore）完全相同，我們逐字沿用既有譯名，不會出現同一把弓在兩個模組叫不同名字的情況。
- **補譯 Hepha 職業與特質、PZLinux、LockInteriors 共 54 個文字**，並清掉 6 張上游更新通知。占大宗的是 Hepha 的職業與特質敘述 42 條。
- **有一張翻譯申請查證後決定不收：LG Extended Plumbing。** 該模組作者已於 8/12 自行補上含繁體、簡體在內的 27 種語言，本包若跟著出貨反而會蓋掉作者自己寫的譯文。如果你看到的仍是英文，請更新該模組並重開遊戲。

### Added

- **MRE Mod（`3765409550`）112 鍵原創翻譯**（issue #123）。上游只出 EN、無任何中文，有效分支 `42/`。物品名 43 鍵的上游**沒有 EN `ItemName.json`**，鍵取自 `media/scripts` 的 item `DisplayName`，以裸 fullType `bdtmre.<item>` 落地（module 名須讀 script 實證，不可由 mod id 推測）。配方 7 鍵同樣無上游 EN 檔，鍵＝`craftRecipe` 裸區塊名，譯名依 `outputs` 的產出物定名。MRE 一律譯「即食口糧／即食口粮」，錨定本包 SapphCooking 既有譯法；43 個 Tooltip 統一為「\<盒\> 盒，\<年\> 年版第 N 號餐」句式。
- **[SVRP] ClassicBows（`3776949545`）48 鍵原創翻譯**（issue #124）。上游只出 EN／ES。**上游 EN 檔的 81 個鍵全是引擎死鍵、一個都不收**：`ItemName.json` 48 鍵是 B41 的 `ItemName_` 前綴形，`Recipes.json` 的 `Recipe_*` 21 與 `craftRecipe_*` 12 也都取不到。42.20.2 反編譯佐證：`Translator.java:597` 以裸 fullType 查物品名、`:675` 以裸名稱查配方名、`ScriptBucket.java:97` 只 trim 外側空白（故 9 個含空格的配方名如 `Craft Medieval Bow` 須原樣保留）。實收＝script `DisplayName` 推得的 27 個 `Base.SVRP_CB_*` ＋ 21 個 craftRecipe 裸區塊名。24 個物品名與 GaelGunStore（`3616176188`）的 `own_translations` 條目 EN 全同，**逐字沿用**避免同一件物品在兩個模組出現兩套名稱；Bow String Silencer／Arrow／Bolt 三鍵為新譯。該 mod 另有 4 處 `getText` 取本體鍵（`ContextMenu_Add/Remove_Weapon_Upgrade`、`IGUI_JobType_Load/UnloadBulletsIntoFirearm`），本體 CH/CN 皆有官方譯文，依 vanilla 鐵律不收。
- **補譯 54 鍵 / 7 檔**（issue #127–#132 六張「可能過時」的實際缺口）：ItemName 32、Recipes 8、IG_UI 8、Sandbox 3、Fluids／Tooltip／ContextMenu 各 1。issue 內文的增刪計數全部不可直接採信——`extractor_schema` 7→8 全量重抽與 CI 隔天用自己下載的包比對，加上上游改動版本夾，數字被路徑搬家灌爆；濾有效分支＋正規化後 #128／#131 實為零變動，#127 是上游把 B42 分支由 legacy `_EN.txt` 換成 `.json`（舊分支那 332 鍵從來沒生效過，談不上過時）。
- **`.github/workflows/tests.yml`（新檔）**：push／PR／手動觸發，跑 9 支純 repo 回歸測試＋`tracker.py self-test`＋`lint_ch.py` 棘輪。此前 repo 唯一的 workflow 只跑 tracker，`scripts/test_*.py` 全靠人工在收尾階段記得跑。`test_vanilla_no_override.py` 與 build/verify 全鏈**刻意不納入**：前者是對本機 PZ 安裝現況的端到端斷言且 fail-closed 無豁免旗標，後者的 verify `[8]` 需要 Steam 管理的 As1 快照樹，CI 上帶 `--allow-missing-as1` 的 PASS 等於沒驗 As1 端。

### Fixed

- **追蹤器刷新 EN 鏡像後會把 `SUPPORTED_MODS.md` 靜默改成過期**。「覆寫本體」欄由 `sources/en/<wid>.json` 對 `vanilla_keys.json` 算出，而 `sources/en/**` 正是排程每日刷新並 commit 的東西——刷了卻從不重跑 manifest，而 build／verify／lint 沒有任何一道驗生成物新鮮度。實例 `c8f5064`：Hepha 把 B42 分支換成 `.json`，三個撞本體的 `UI_prof_*` 首次進入有效集，該列本該從 `—` 變 `⚠️ ≥3` 卻錯了一整天而三道 gate 全綠。`cmd_run`／`cmd_issue` 現於 `_persist_state()` 後呼叫 `refresh_manifest()`，生成物與 state 併入**同一個 commit**；重生失敗不阻斷 state 推進（追蹤器停擺的代價更大且 state 自癒），改以非零退出碼讓 CI 轉紅。
- **`Base.OutcastBox` 譯名與同 mod 既有 Tooltip 自相矛盾**（codex 複核發現）：原譯「邊緣人便當盒」錨的是本體 `Base.Lunchbox`，但本鍵是該 mod 自有物品、且同 mod 的 `Tooltip_OutcastBox` 已作「復古午餐盒」。改為「邊緣人午餐盒」後，本包 CH 全庫的午餐盒 21 : 便當盒 1 矛盾歸零。

### Changed

- **`RECIPE_COVERAGE_AUDIT.md` 依 CI 追蹤器更新重算**：缺口 2,260 → 2,261（相異 2,124 → 2,125）；Class A 1,681→1,674 / 38→37 MOD、Class B 579→587 / 29→30 MOD。分類移動來自上游新增 EN `Recipes` 檔（Class A → B）。出貨內容零變動。
- **`tracker.py` 的 state commit pathspec 收斂為單一來源**：`cmd_run`／`cmd_issue` 原本各自 hardcode 一份，改走 `state_add_paths()`；self-test 情境 6b 一併改用同一函式並加驗 manifest 生成物確實在 pathspec 內。

### 已裁決不跟進

- **LG Extended Plumbing（`3779561845`）不收錄**（issue #126，已關閉）。上游 2026-08-12 的 v3.2.0 已自行補上含繁中／簡中在內的 27 種語言（更新紀錄：`27 languages. Nothing is hardcoded in English any more.`），現行版有效分支 `42.20/` 的 CH 三檔（ContextMenu 14／Sandbox 9／Mod 2）逐鍵齊全。PZ 把所有 mod 的 `Translate` 檔併進同一張全域表、後載入者勝，本包載入順序在一般 mod 之後，收錄等同蓋掉作者譯文。另 `Mod.json` 的 `name`／`description` **任何第三方翻譯包都補不了**——`Translator.readModTranslation()` 只讀該 mod 自己的 common／版本夾。
- **`coverage_survey.py` 對 SVRP ClassicBows 恆報 0%** 屬工具口徑、不修。該工具不做 `ItemName_` 前綴正規化（`tracker.py` 的 `_canon_key` 有做，self-test 情境 12），上游那 81 個死鍵全被算成缺口；權威口徑是 `tracker.py coverage` 的 `lua_gap`＝0。已記入該 mod 的 `metadata.json` note，避免日後被當成真缺口追。

## [42.20.2-1.14.0] - 2026-08-13

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **修掉 26 個「連沒裝任何模組也會被改掉」的原版官方文字——本版最重要的修正。** PZ 把所有模組的翻譯檔併進同一張表、後載入者勝，所以某些模組改寫原版譯文之後，本包跟著出貨就等於全域改掉官方文字。實際被改掉的包括：多人測試的歡迎與警告畫面被換成某模組作者的募款文案、原版「MSR700 彈匣」被改成特定槍械模組的專屬名稱（吊帶、機械瞄具、.223 彈藥等 7 項同類）、職業「竊賊」的說明被加上原版沒有的偷竊潛行能力、特質「體態優良」的說明被清空成一個空白。這類鍵現在一律不出貨，交還給遊戲本體。
- **製作頁面補上 164 個配方名。** 起因是玩家回報 More Traits 的製作頁面全是英文，查出來是一整類系統性漏收——模組定義了配方，但沒附英文配方檔（或上游自己也漏建鍵），我們的收錄流程就整組跳過，而且既有的覆蓋率統計完全看不出來。這一版先補完**一批常用模組**，另加 Jigga's Green Fire（大麻模組）68 個與 Pomp's Items（小馬模組）26 個。
- **Pomp's Items 的 8 隻小馬有中文名了**，連帶 24 個絨毛玩具與服裝的物品名。其中 Fancy Pants 採官方配音譯名「花俏公子」。
- **PompsItems 有 1,766 個文字先前完全沒被追蹤到。** 該模組的翻譯檔有多餘的逗號，PZ 自己讀得下去、我們的追蹤器讀不下去，於是整個檔案在我們眼中等於不存在——而所有檢查都是綠的。修好後其中 104 個玩家看得到、我們沒出貨的文字才浮現。
- **清償 14 張「可能過時」issue：新譯 81 鍵、修正 16 條過時譯文。** 比較有感的：Stealth 模組的「透明度」其實是不透明度（原譯讓 0 與 10 的刻度整個反過來）、竊賊→盜賊、隱身技能→潛行技能。
- **支援清單新增兩欄。** 「覆寫本體」讓你知道某個模組本身會動到幾個官方翻譯（目前 73 個模組有標記）；「涵蓋範圍」標註哪些模組有翻譯包補不了的英文——目前登記 Gore's SVU4 Core、Dynamic Trading、More Traits 三個。

### Added

- **`RECIPE_COVERAGE_AUDIT.md`（新檔）**：`craftRecipe` 配方顯示名的全庫覆蓋率稽核。B42 的配方顯示名鍵＝`craftRecipe` 原名（**含空格、無 `Recipe_` 前綴**，`Recipe_X_Y` 是 B41 形、在 B42 完全失效）：`ISRecipeScrollingListBox.lua:351` → `CraftRecipe.Load():362` → `Translator.getRecipeName():676` 的 `recipe.get(name)` 直查。`en_corpus_hashes`（schema 8）已記 `script_craftRecipe`，全庫可從版控資料直接算、不必下載 483 個 mod；方法以 8 個實際下載的 MOD 交叉驗證，逐一相符。**數字為上限**——MOD 可能自帶活的 `Translate/CH/Recipes.json`（追蹤器只記 EN，看不到），已實證 More Guitars 自帶 166 個活繁中配方名；反之只有 legacy `Recipes_CH.txt` 者仍算缺口（B42 只讀 `.json`）。
- **配方顯示名 164 鍵**，分三批：
  - **issue #125 More Traits（`1299328280`）16 鍵**。上游只附韓文 `Recipes.json`、沒有 EN 檔，As1 的 EN 驅動擷取整組漏收；該 MOD 五個 EN 檔都是 100%，覆蓋率統計完全看不出這個缺口。上游韓文檔用的是 B41 的 `Recipe_` 前綴形，在 B42 失效，未照抄其鍵名。
  - **51 個 runtime 鍵**（依一批實際啟用的模組清單交叉比對）。44 鍵沿用既有譯文——Beetle 23、M998 19 經 recipe body 逐一比對確認為上游把點號拿掉的真改名；M101A2 2 鍵**不是改名**，是上游 common EN JSON 的無點號鍵與實際 recipe 名不符、那個舊鍵本就取不到。7 鍵新譯，全部依 `outputs` 的產出物 DisplayName 定名。
  - **Jigga's Green Fire 68 鍵**，術語全部錨定本包既有的 240 個 `Greenfire.*` 物品名。語意不明者一律查 script 實證：`CutCannabis`（剪刀）／`TearCannabis`（徒手）／`GrindCannabis`（研磨器）產出同一個 `CannabisShake`，分別作剪碎／撕碎／研磨；`MakeFlyCure` 產出 `Base.GardeningSprayCigarettes` ＝本體「除蟲噴霧」。
  - **Pomp's Items 26 鍵**（見下）。
- **Pomp's Items 8 隻小馬定名 ＋ 24 個物品名**。本包既有 420 個小馬 Plushie 譯名中僅 3% 保留拉丁字母且多為縮寫，預設意譯。`Fancy Pants`→花俏公子／范西潘為**官方配音譯名**（兩地維基百科《彩虹小馬》角色列表次要角色節載明並附配音員資料）；`Sixer`→六號／六号 沿用同 mod 既有 `PINumberNine*`→九號／九号 的完全同型先例；`Mulberry Merlot`→桑椹梅洛／桑葚梅洛（Merlot 錨 `Fluid_Name_VFX_Merlot`「梅洛紅葡萄酒」，mulberry 為台灣桑椹／大陸桑葚的詞級分歧）。句型全部沿用既有 `PINumberNine*` 與 `PIVeenSundown*` 的物品／配方格式，未自創。
- **`SUPPORTED_MODS.md` 新增「覆寫本體」欄**，由 `vanilla_override_counts()` 計算而非人工登記：取「上游 EN 鏡像 ∪ 本包收錄的該 mod CN 譯文」聯集對 `scoped_keys` 取交集。仍是**下限**（上游自帶 CN/CH 檔我方無鏡像），故渲染為 `≥N`。目前 73 個 MOD 有標記，15 個標 `?`。
- **`SUPPORTED_MODS.md` 新增「涵蓋範圍」欄**：上游把文字放在 PZ 翻譯表取不到的位置時登記，讓玩家訂閱前就知道。頁首明寫這是**遇到才查證**的登記、非全庫普查。
- **清償 14 張「可能過時」issue（#109-#122）新譯 81 鍵**：#117 PZLinux 21、#122 MirageWardrobe 29、#111 PompsItems 9、#110 ThiefExpansion 8、#121 TABAS 6、#109 BetterSorting 4、#116 W900 2、#119 LegendaryBackpack 2。issue 內文的 1,565 筆宣稱變更經 `resolve_effective_branches()` ＋ `kind::檔名|鍵` 正規化後收斂為 180 筆真變更，其中 5 張零真變更。
- **`scripts/test_vanilla_no_override.py`**：不看快照、直接讀本機 PZ 安裝現況驗 dist 零覆蓋。**不認 `keep` 豁免、無降級旗標**——「因為讀不到本體所以通過」的綠燈正是這裡最該擋住的東西。

### Fixed

- **本體鍵基準改 `EN ∪ CH ∪ CN` 三語聯集，26 個被全域改寫的官方字串停止出貨**。`extract_vanilla_keys.py` 過去只從本體 **EN** 目錄擷取，漏掉本體**只在中文檔定義、EN 沒有**的 1,465 個鍵——而那正是我方 CH/CN 檔會直接覆寫掉的本體譯文（`Translator.java:353` 全域 `map.put()`、後載入者勝）。其他語言（PTBR/AR/…）只在該語言檔出現的鍵**刻意不納入**：我方只出貨 CH/CN，納入只會白白砍掉模組譯文（實例：`UI_CraftCat_*` 37 鍵僅存在於本體 PTBR 檔、本體 Lua 零引用，卻有多個模組實際在用）。副作用是 `verify [12]` 副閘門攔到 4 個 own 鍵，一律退役而非登記豁免。
- **上游 JSON 尾逗號改容錯解析，修掉「整檔翻譯鍵靜默消失」的盲區**。`_iter_translate_records` 遇 `JSONDecodeError` 只印一行 stderr 就跳過整檔；PZ 自己的解析器容忍結尾多餘逗號、Python 不容忍，於是那個檔的每一個翻譯鍵對追蹤器、`sources/en/` 鏡像、coverage／gap／survey **全部不存在，而所有 gate 都是綠的**。新增 `load_upstream_json`：只刪解析器自己停下位置的那一個逗號再重試，逐次收斂——**不可**改用全文 `re.sub` 替換，那會把字串值裡的 `"list is [x,] here"` 一起改掉＝靜默竄改上游原文。**行尾兩種都要處理**：CPython 對 LF 檔報 `Illegal trailing comma` 並停在逗號，對 CRLF 檔報 `Expecting property name` 並停在 `}`。`EXTRACTOR_SCHEMA` 7→8。
- **容錯解析的過度寬鬆缺陷**（codex review blocking）：`_drop_trailing_comma` 原本只確認「解析器停在逗號上」就刪，反例 `[1,,2]`→`[1,2]`、`{,"a":1}`→`{"a":1}` 等於偽造上游原文。改為候選逗號**後面接收尾括號、前面接一個完整的值**兩邊都檢查。另修 `_TRAILING_COMMA_LIMIT` 的 off-by-one。
- **零覆蓋 gate 的 fail-open**（codex review blocking）：`test_vanilla_no_override.py` 對不存在的 dist 目錄讀到空集合後仍判通過。改為先驗目錄存在、檔數與鍵數達量級門檻、兩側檔案集合一致。
- **`gen_steam_changelog` 把維護者向內容貼進 Workshop**：本 repo 的白話版集中在 `### 玩家摘要` 節，但腳本只剝 `>` 引用塊，於是三個技術節原封不動被貼上公開頁面（1.13.0 產出 6,200 位元組 21 條，含鍵名與行號引用）。修為：版本區塊內若有 `### 玩家摘要` 就收斂到該小節。產出 6,200 → 855 位元組。
- **譯文修正 12 鍵**：P4 Stash 5 鍵（EN 確有敘事事實變動）；`Tooltip_Silencer` 共用鍵改中性文案（同屬槍械擴充與簡易消音器兩個 owner，原譯採後者專屬數值對前者不成立）；字面反斜線 2 鍵改中文引號；`SoundVolumeStealingFumble_Tooltip` 補回「失手」條件；MirageWardrobe CN 的 Undo 3 鍵「撤回」→「撤销」。
- **16 鍵過時譯文**，只挑 EN 真的動到資訊者：`StealthAlpha_Name/_Tooltip`（EN `Transparency`→`Opacity`，原譯「透明度」與 0=完全透明/10=完全不透明的刻度自相矛盾）、`EasyToFind_Tooltip` 補兩項新資訊、`Stash_*Map1_Text3` 受詞改變、MirageWardrobe 分組重構、術語一致（竊賊→盜賊、隱身技能→潛行技能、全域開關→總開關）。
- **`3635333613` Dynamic Trading 的涵蓋範圍 note 補上寫死於程式碼的 139 句**：原 note 只寫了 UI／對話 533 句，漏掉管理員 debug 選單等 139 句連翻譯鍵都沒有。

### Changed

- **`keep` 豁免通道焊死**（使用者裁決 2026-08-12）：每次都要掃 MOD 的鍵有沒有跟本體 EN/CH/CN 衝突，撞到就取消該鍵出貨，**不得覆蓋本體任何一個 key**。`build_mod.load_vanilla_scoped()` 與 `verify_dist._load_vanilla_basis()` 改為只要 `keep` 非空就直接失敗；要處理個別鍵請走 `unshipped_keys.json`。
- **全庫 EN 鏡像重抽（schema 8）**：schema 演進後 467/468 份鏡像仍是舊 schema、數字不可信。`backfill-en --force` 全量重抽 468/468 零失敗，**全庫 75 個上游檔靠新的容錯才讀得到**。重算 coverage：上游 EN 鍵 72,391、缺口 1,086，其中確證玩家可見且可補的只有 11 個。
- **`ch_review_state.json` +151 筆**，含「EN 變動但譯文經核對仍成立」的裁決，以及 `Recipes.json|PIFrozenPizzaCheese` 沿用同族既有裁決的登記（hash 與三個同族鍵完全相同）。不登記則未來 CN 漂移不受 `verify [11]` 監測而 gate 全綠。
- **`test_manifest_fresh.py` 欄數合約 6/7 → 7/8**，並新增欄數齊一情境：前六組都是「生成器輸出 vs 生成物」比對，兩邊一起錯照樣綠。

### 已裁決不跟進

- **`UI_trait_lightdrink`／`UI_trait_harddrink`（＋desc）4 鍵不收**（codex 獨立 review 指出）：唯一 producer `MoreTraitsMainCreationMethods.lua:413-414` 位於該檔第 1 行 `--[[` 至第 426 行 `--]]` 的整檔註解內、永不執行，且 `ToadTraits.txt` 未以 `character_trait_definition` 補回，屬死鍵。**教訓：以 regex 掃 `getText(` 判定活引用時必須先排除 Lua 註解區塊。**
- **7 個 `tsarslib` 配方鍵不收**（codex 獨立 review 指出）：`common/` 與版本夾**不是取聯集，是相對路徑覆蓋**——`ZomboidFileSystem.loadMod()` 先掃 `common/` 以相對路徑為鍵寫 `activeFileMap`，再掃版本夾以同一個鍵覆寫（原始碼會印 `mod "X" overrides <rel>`），`ScriptManager` 再按相對路徑去重載入。該 mod 的 `ata2_items.txt` 在 `common/` 是空白形、在 `42.17/` 是底線形，runtime 只有後者存在。**`resolve_effective_branches()` / `is_effective()` 目前不處理這件事，影響所有 kind，已記入報表建議節待根治。**
- **More Guitars（`3410974338`）的 7 個 Flying V 配方鍵不補**：該 MOD 自帶 166 個活的繁中配方名，玩家看得到中文，屬版控估算的已知誤差。
- **Class A 的 1,681 鍵本版不動**：上游無 EN 可對照，須逐 MOD 下載讀 script 自 `outputs` 定名，另行分批。

## [42.20.2-1.13.0] - 2026-08-11

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **17 個模組跟上上游最新版，補進 50 條新的選項與訊息。** 大宗是 B42 Pack Mule 的沙盒選項（作者這次大改名，還多了口袋、護肩、眼鏡三個新槽位），其餘散在 Clean UI、每日報告日誌、沉浸式停電、撬門模組等。
- **Knox Drugs 有兩則物品說明本來顯示「NEEDTOBERENAMED」，現在有中文了。** 那是上游自己留的佔位符，這次它填上真文本，我們跟著補。
- **「保鮮盒 (菲圖奇尼寬麵)」裡面其實裝的是筆管麵。** Vanilla Foods Expanded 這兩個物品名一直是錯的，已修正。
- **修掉兩個老錯字：「番茄幹」→「番茄乾」、「香腸」→「西班牙辣香腸」。**

### Added

- **17 張「可能過時」issue（#92–#108）清償，補譯 50 鍵入 `own_translations.json`**：
  - **#101 B42PackMule 30 鍵**。上游做了一輪 sandbox 鍵改名，拆解後為 10 組改名（`MuleWrist`→`MuleAccessory`、`MuleEarProtection`→`MuleEarProtector`、`MuleLowerBack`→`MuleLooseBack`、`MulePocket`→`MuleWallet`、`MuleRifleCase`→`MuleOverShoulder`、`MuleWebbing{Large,LargeCrafted,Medium,Small,SmallCrafted}`→`MuleWebbing_{ALICE,Framepack,HikingBag,SchoolBag,CrudeBag}`）＋ 10 組真新增（口袋／護肩／眼鏡槽位、Auto-Pouch／Auto-Wallet）。改名者沿用舊譯並跟進 EN 增補處（`or suit heads`、`(Singleplayer only)`）；舊鍵仍在 As1 衍生層並繼續出貨，須待 As1 上游自己改名後隨快照重釘清除。
  - **#98 B42_PZLinux 的 `IGUI_PZLinux_Betting_BlackjackBetRange`**：placeholder 契約以 steamcmd 重抓的現行版查證 consumer——`PZLinuxFormatText()`（`shared/ISPZLinuxVariablesTables.lua:207`）走 `getText(key)` 取回譯文後**自行** `gsub`，`%s` 優先、`%N` 為 fallback，故譯文維持 `%s` 不轉編號。本機 Steam 訂閱副本是舊版、查無此鍵，未採信。
  - **#104 Daily Report Journal 的 tooltip 含 `<LINE>`**，標籤前保留 ASCII 空白：`ISRichTextPanel.lua` 以空白切 token，token 內同時含 `<` 與 `>` 即整個進 tag 分支，缺空白會讓前一整段文字不顯示。
  - 其餘：#92 P4TidyUpMeister 2、#95 PZKCarzoneWorkshop 1、#99 CleanUI 2、#100 BreakBigRocks 2、#103 STA_PryOpen 4、#105 ImmersiveBlackouts 2、#106 OCsPacking 1、#108 KnoxDrugs 3。CH／CN 逐鍵對照 EN 分別直寫，未經任何簡繁轉換器。

### Fixed

- **`Tooltip_KD_Grinder`／`Tooltip_KD_Syringe`（#108）**：上游原值是佔位符 `NEEDTOBERENAMED`、我方照樣出貨，這次上游填了真文本後跟進。該 mod 另有多個 tooltip 仍是上游未填的佔位符，維持原樣等上游。
- **`VFX.FoodStorageContainerPenne`／`VFX.MetalFoodStorageContainerPenne`（#102）**：誤譯為「菲圖奇尼寬麵」，實際物品是 Penne——上游把自己的 EN 由 `Container with Fettuccine` 修正為 `Container with Penne` 才讓錯誤浮現。
- **`VFX.JarSundriedTomatoesOpen`（#102）**：CH 為「番茄**幹**」，OpenCC 一簡對多繁誤轉的殘留，改為「番茄乾」。
- **`VFX.Chorizo`（#102）**：EN 由 `Sausage` 改為 `Chorizo`，原譯「香腸」既漏掉品項，也與同 mod `ItemName.json|VFX.Chorizo`「西班牙辣香腸」自相矛盾。
- 另修 `ContextMenu_EvolvedRecipe_VFX_GreekYogurtHomemade`（`Yogurt`→`Greek Yogurt`）、`VFX_OpenPizzaRollBox`（盒→袋，ItemName 側早已作「袋」）、`VFX_OpenPuddingBox`（盒→連包）、`Sandbox_DestroyBoulder_ToolUsesPerConditionLoss` 及其 tooltip（上游改寫並補上「與原版鎬／大錘同機制」的說明）。CH 改 `sources/ch/`、CN 走 `cn_overrides.json`（帶 `as1_value` 錨點）。

### Changed

- **`ch_review_state.json` +71 條**，其中 16 條是「上游 EN 變動但譯文經核對仍成立」的裁決。那同樣是一次裁決，不登記則日後 CN 漂移不受 `verify [11]` 監測，而 build／verify／lint 三道全綠——由 codex review 以 blocking 指出後補登。
- **`IGUI_CraftingCategories_Packing`（#108）裁決不收**：撞 `vanilla_keys.json` 的 `scoped_keys["IG_UI.json"]`。PZ 的翻譯表是全域的，出貨即等於改寫本體譯文、連沒裝該 mod 的玩家都會看到。
- **`Sandbox_MuleOverShoulder`／`Sandbox_MuleEarProtector_tooltip`／`Sandbox_MuleGlasses_tooltip` 用詞校正**（codex review 採納）：`Cloth Gun Case` 補回「布製／布制」修飾（本體作「布制槍箱」）；CH 的「全盔」改為「全罩式頭盔」（本體 CH 零命中「全盔」、用「頭盔」32 次）。同一輪駁回兩項——`Duffel Bag Slot` 要求繁簡分流成「圓筒包／行李袋」，但本包 CH 已有 211 處「行李袋」，單鍵改動只會製造局部矛盾（記為全庫術語議題）；「佩戴→配戴」，本包 CH 佩戴 41 : 配戴 2。

### 已裁決不跟進

- **VFE 上游去商標化改名**（`Cocoa Puffs`→`Choco-Roos`、`Wheaties`→`Wheat Flakes`、`Honey Oaty O's`→`Honey O's`、`Toaster Strudel`→`Pop Strudel`）：上游自身尚未一致（`Base.VFXCocoaPuffsBowlEvolved` 仍為舊名），跟進得連動 4 族十幾鍵才不矛盾，且玩家看到的品項未變。
- **VFE 演化食譜成分標籤的統一簡化**（`Apple Pie Filling`→`Apple`、`Mango Slices`→`Mango` 等）：我方譯文比新 EN 更具體，不致誤導。
- 兩項理由均已寫入 issue #102 的關閉留言，日後翻案有紀錄可循。

## [42.20.2-1.12.0] - 2026-08-11

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **954 個物品名第一次真的變成中文。** 這批譯文其實一直都在包裡，但用的是 B41 時代的舊鍵格式（`ItemName_模組.物品`），B42 的遊戲引擎根本不會去讀它——玩家看到的一直是英文。這次全數改成 B42 讀得到的寫法，涵蓋 3D 列印機、拾荒技能、進階醫療系統、Zomboid Storylines、True Music 隨身聽等模組的物品。
- **Barrels Expanded 的 41 則提示訊息救回來了——這個連英文版都是壞的。** 該模組把訊息放在 PZ 不會載入的檔案裡，所有語言的玩家看到的都是「UI_BarrEx_TransferRejection_BarrelEmpty」這種鍵名。我們把譯文放進正確的檔案就修好了，等於順手幫上游修了 bug。另外 Super Bulldozer 3 則、Last Cup Coffee 4 則也用同樣方式救回。
- **新增支援 2 個模組（481 → 483 個）**：Better Sorting（物品分類）與 Gore's SVU4 Core（車輛裝甲改裝，含 4 個子模組）。兩者都是玩家申請的——前者工作坊雖然寫著支援簡中，但那些中文檔是 B41 遺留、B42 完全讀不到；後者則是自帶的中文檔裡面全是英文。
- **繁中的「喪屍」全部統一成「殭屍」**（130 處）。殭屍是繁中正字，之前混用純屬歷史殘留。簡中維持大陸慣例不動。
- **支援清單現在會標註「這個模組我們補不了」。** 有些模組把文字放在遊戲翻譯機制取不到的地方，任何翻譯包都無能為力。與其讓玩家訂閱後才發現，不如先寫清楚——目前標註了 Dynamic Trading (w/ NPC) 與 Dynamic Emergency TV Channel 兩個。

### Added

- **收錄 #76 Better Sorting（`2313387159`）36 鍵、#77 Gore's SVU4 Core（`3730070661`）247 鍵**，均為 own lane 原創翻譯（`origin:"own"`）。
  - #76 上游中文檔失效原因雙重：檔案留在 **mod 根目錄 `media/`**（`loadMod()` 只搜 `common/` 與版本夾）且為 **legacy `_CH.txt` 格式**（`tryFillMapFromFile()` 路徑寫死 `.json`），兩者各自即足以致命；`42/` 分支只有 EN 80 鍵，故該 mod 在 B42 是全語言失效而非僅中文。80 鍵零 vanilla 碰撞，44 鍵本包既有覆蓋，補譯 36 鍵。
  - #77 單一 Workshop 項目含 4 個 mod，上游自帶 CH/CN 八檔逐一比對確認 **全為 EN 原文空殼**。排除 9 個 `Base.LightBulb*` vanilla 覆寫鍵，補 9 個上游未建鍵的 script `DisplayName` 物品。`Recipes.json` 裸鍵經 42.20.2 反編譯確證為活鍵（`CraftRecipe.java:362` → `Translator.getRecipeName()` → `recipe.get(name)` 裸鍵查表）。同系列 `3760377708`／`3742291546` 為純模型掛件包不收錄；前者另有 6 句寫死於自訂 UI 的英文，無鍵可譯、已裁決不加 Lua 覆寫。
- **`verify_dist [15]` ItemName 死鍵閘門**：`ItemName_<Module>.<Item>` 前綴形在 B42 完全不被讀取（`tryFillMapFromFile():362-366` 原封 `map.put`、`getItemNameFromFullType():601` 只查裸 `Module.Item`）。對不在 `itemname_dead_allowlist.json`、又非 vanilla 的死鍵判 FAIL。回歸測試 `scripts/test_itemname_dead_keys.py`。
- **`sources/unshipped_keys.json` 已裁決不出貨登記機制**：適用於「鍵落在 PZ 不載入的檔名、且找不到正確落點」者。真相層照樣保留（`_unsorted/CN` 是 As1 忠實鏡像，刪掉會讓 tracker layer-B 永遠報差異），抑制只在出貨那一步，與 vanilla 出貨抑制共用 `suppressed_pairs()`。`as1_value` 錨點在上游動過時出 warning ＝重查訊號。回歸測試 `scripts/test_unshipped_keys.py`。
- **`mod_names_zh.json` 選配 `note` 欄位**：標註「上游把文字放在 PZ 翻譯表取不到的位置、任何翻譯包都補不了」的涵蓋範圍例外，渲染於 SUPPORTED_MODS.md 摘要之後（慣例 ⚠️ 起頭）。只登記已查證到機制的個案，不拿覆蓋率比值反推。
- **`scripts/gen_steam_changelog.py`**：由 CHANGELOG 版本區塊生成 Workshop 更新註記；CHANGELOG 每版新增「玩家摘要」節作為其來源。
- **`own_translations.json` 條目支援選配 `_note`**，記該鍵的人工裁決理由（build 只驗 en/ch/cn 非空，底線開頭欄位忽略）。

### Fixed

- **954 個 `ItemName_` 前綴死鍵補上對應裸鍵**，分三輪落地並各自修正前一輪的錯誤判斷：
  - 首輪 101 鍵。module 名不可猜——靠 steamcmd 下載 11 個 mod、以大括號深度界定 `module X {` 逐檔解析，才發現 `3DPrinter`→`Printer3D`、`ScavengerSkill`→`ScavengingSkill`、`BetterSafehouse_X`→`BetterSafehouse.X` 三處猜錯。
  - 次輪 820 鍵。首輪宣稱「872 個 `Base.*` 死鍵是 vanilla 抑制副產物、死但無害」是**推論不是查證**且錯誤：以 `scoped_keys["ItemName.json"]` 核對，872 個中只有 29 個真是 vanilla，其餘 843 個是 MOD 往 `module Base` 加的物品（`Base.44Clip20` 是高容量彈匣、vanilla 只有 `Base.44Clip`）。真缺口是 1,034 而非 191。
  - 末輪 33 鍵。前輪把 118 個殘餘一律登記「查無來源」是**把工具限制當成事實**：DisplayName 抽取器寫壞（只抽到 255 筆、實際 4,298 筆）、沒去讀 mod 自帶的 `Translate/EN/ItemName.json`（且 PZ mod JSON 常帶尾逗號會讓 `json.loads` 拋錯後被 silent skip）、兩個 mod 的 wid 沒指認出來。
- **41 個 BarrEx 訊息從 PZ 不載入的檔名救回，順帶修掉上游自己的 bug**。Barrels Expanded（`3727387302`，Workshop 標題搜不到、須用搜尋端點查內部 id）把 40 個轉移失敗訊息定義在 `Translate/EN/TransferMessages.json`，但該檔名不在 `Translator.BY_NAME` 白名單、PZ 從不載入，而 `BarrEx_Main.lua:254` 用 `getText()` 消費它們——**這批訊息對所有語言（含英文）都是壞的**，玩家看到原始鍵名。我方把鍵放進自己的 `UI.json` 即修復。
- **Super Bulldozer 3 鍵、Last Cup Coffee 4 鍵救回**：先前判「mod 已下架」是搜尋方式錯誤，兩者都還在。
- **5 鍵 placeholder 契約修正**（`%s`/`%d` → `%1`）：以**上游現行 Lua** 證實契約已從 `string.format` 轉為 `getText` 帶參數，停在舊寫法會讓玩家看到字面佔位符。本機 Steam 副本可能是舊版，hash 不符時不可採信。另修 19 鍵過時簡中。
- **43 張「可能過時」issue 清償**：issue 內文的增刪改計數不可直接採信（record id 帶相對路徑，上游搬檔會被算成大量 added+removed），改由 git 歷史重建真實 diff；**必須先濾有效版本分支**，本次若略過此步會漏判 49 個鍵。
- **`verify [13]` 不再把「已由改名後繼者涵蓋」的死鍵報成缺陷**，並修正誤導的警告文字。
- **錨點漂移比對補套過度逸出還原**——6 條登記全是假警報。
- 修正兩處回歸：rich-text `<LINE>` 前後空白不可壓縮；共用鍵不得寫入單一 mod 的專屬全文。

### Changed

- **術語錨定基準修正（本次最大宗值變更，120 鍵）**：#77 首版譯文錨在**遊戲內建** CH/CN 檔，此為錯誤基準——玩家並用本體翻譯包 MinidoracatLangFor42 時，該包後載入覆寫全域字串表，內建值不是所見值。全面改對本體包定案：引擎蓋→引擎罩、制動器→煞車、懸掛→懸吊、座位→座椅、後車蓋→後備箱蓋、老舊/一般/性能→老式/普通/高階；技能名機械→技工、金屬加工→金工（後者尤重：CN「金属加工」在本體是 Metalworking 另一技能，會讓玩家找錯技能欄）。120 個車輛配方**逐部件建映射而非全域替換**——本體包 CN 對輪胎 `Old` 作「廉价」、煞車作「老式」，機械替換會抹平此差異。
- **CH 側 zombie 統一為「殭屍」**（106 鍵、130 處）。CN 欄刻意不動：大陸用 丧尸/僵尸 與繁中正字無關，本包 CN 現況的不一致源自 As1 自身，依規則跟隨個別 mod 錨點。
- **`terminology.json` re-vendor 至本體 `5ef995c`**（rules 171→176），`lint_ch [D]` 轉為同步 ✓。帶進 `喪屍→殭屍`（為此在本體新增，作防回歸棘輪）、`大米→白米`、`蒜蓉→蒜末`、`黃油→奶油`、`梁→樑` 五條；新規則在本包既有命中 15 鍵，只動 CH。
- **`IGUI_ItemCat_Misc` 改中性文案「其他」**：多 owner 共用鍵，Better Sorting 作一般雜項（實測其 `BaseCategories.lua` 指派 21 件雜物）、武器 mod 4 家作「武器配件雜項」。JSON 全域表無法條件式生效，取兩邊皆成立的寫法。
- **WolfBond 2 鍵停止出貨**：Workshop 端點搜尋、本機訂閱庫全掃、`en_corpus_hashes` 三處皆無此 mod，依裁決登記 `unshipped_keys.json`。
- **AmmoLootDrop 兩則 tooltip 標點改半形**，對齊 Sandbox corpus 慣例（3,172 半形 vs 106 全形）。
- 清理 12 條失效登記（dist 零變動實證，出貨不受影響）；補登 13 個已審鍵、還原 ETW en 錨點 provenance。
- `tracker` sync issue 內文的版本樹改由 `snapshot.json` 帶入，不再寫死。

### Notes

- **出貨鍵數 95,576 → 96,889（+1,313）**：ItemName 裸鍵補齊為主要來源，另含受困鍵救回與本次兩個新模組的 283 鍵。
- **支援 MOD 481 → 483 個。**
- **有效覆蓋率 70,449 / 71,155（99.0%）**，上版 98.9%。零覆蓋 mod 0 個。剩餘 706 個缺口中 406 個集中於單一 mod（`3414697768`，46.6%），為上游新增字串，列為下一輪補譯目標。
- 驗證：build 綠、`verify_dist` **14/14 PASS**（不帶 `--allow-missing-as1`）、冪等雙跑零 diff（173 檔）、`manifest --check` 同步、`lint_ch` 棘輪 [A][B][C][E][F] 全 0、`--cn-diff v42.20.2-1.11.0` 待複核 0、9 支回歸測試全過。
- **`scripts/test_*.py` 仍非自動 gate**：repo 無 CI 執行它們（唯一 workflow 只跑 `tracker.py`），全靠收尾驗證階段人工跑。要讓它真的攔得住漏跑，得另外接 CI——列為獨立工作包。

## [42.20.2-1.11.0] - 2026-08-10

### 玩家摘要

> 本節為 Workshop 更新註記用的白話版；以下各節為維護者向的技術細節。

- **修正：本包會擅自改掉「原版」物品名稱與介面文字。** 感謝玩家回報——即使沒有訂閱任何槍械替換 MOD，原版的 JS-2000 霰彈槍也會被改名成「雷明頓M870霰彈槍」。這類問題共 **328 處**，除了槍械，還包括原版的紅酒被寫成「夏多內白葡萄酒」、4 倍瞄準鏡被寫成「8 倍」、抗生素的說明被換成完全不同的內容。這些原版文字現在一律交還給遊戲本體的官方中文，本包不再插手。
- **請留意這個取捨**：如果你**有**訂閱 Firearms、Vanilla Firearms Expansion 這類會重製原版槍的 MOD，之後這些槍會顯示原版名稱（JS-2000），而不是 MOD 的真實槍名。遊戲的翻譯機制無法做到「裝了才生效」，兩者只能擇一；要兼顧的話得另外拆一個獨立子包，之後再評估。
- **上游停止支援的模組，本包繼續翻譯。** 這次同步時，如一漢化組移除了 Burd's Survival Journals、Printer3D、Hanksie's Musical Wonders 等模組的譯文，本包把這些譯文接手保留，玩家端沒有任何中文消失。支援模組數維持 **481 個**。
- **同步上游時擋下一批會讓數字變亂碼的寫法。** 上游這次調整了文字格式，若原樣採用，部分提示會把數字顯示成字面的「%1」（例如「攻擊速度: %1」）。本包已自動還原，玩家不會遇到。

### Fixed

- **本包會改掉遊戲原版的物品名與文字（328 鍵）—— 已全數停止出貨**。玩家回報：未安裝任何槍械替換 MOD，原版 JS-2000 霰彈槍卻顯示為「雷明頓M870霰彈槍」，移除本包即恢復（[Workshop 留言](https://steamcommunity.com/sharedfiles/filedetails/?id=3765907717)）。
  成因是 PZ 的 `Translator.tryFillMapFromFile()` 把**每個 mod 的 Translate 檔併進同一張全域字串表**、後載入者覆寫前者——沒有「只在某 MOD 啟用時生效」這回事。As1 上游收錄了 Firearms（`2256623447`）、Vanilla Firearms Expansion（`3611718925`）等**重製原版槍**的 MOD 譯文，這些 MOD 直接改寫 `ItemName.json|Base.Shotgun` 等本體鍵，於是全體玩家的原版物品跟著被改名。
  影響範圍不只槍械：槍械／彈藥／配件 66 鍵、食物酒類鞋襪 74 鍵、UI／Tooltip／ContextMenu／Fluids 等 188 鍵。其中對原版玩家明確有害者包括 `Base.Wine2`（Red Wine）→「夏多內**白**葡萄酒」、`Base.x4Scope`（x4）→「LVPO **8倍**」、`Tooltip_Antibiotics`（抗傷口感染、不能防變殭屍）→「用於製作抗生素.」。
  另有 10 鍵連來源 MOD 自己的現行英文都對不上（`Base.Shotgun` 上游現為 Mossberg 500、`Base.x4Scope` 現為 ACOG 4x32），即使裝了該 MOD 也是錯的。
- **這些原版字串現在改由遊戲本體／本體翻譯包提供**，本包不再插手。副作用：有裝上述槍械 MOD 的玩家會看到原版名稱而非 MOD 重製名——JSON 全域表無法做條件式生效，要兩邊兼顧只能拆成依賴該 MOD 的獨立翻譯子包，尚未實作。

### Added

- **`build_mod.suppress_vanilla()` 出貨抑制**：所有 gate 之後、寫出之前，把命中本體鍵名基準的 (檔,鍵) 自 CN/CH 對稱剔除。真相層不動——As1 CN 仍是 canonical import、`sources/ch` corpus 仍是人工真相，抑制只發生在出貨那一步。要刻意保留某個覆寫須登記 `vanilla_keys.json` 的 `keep`（帶出貨值錨點，值一改豁免即失效）。
- **`verify_dist [12]` 自 report-only 升為 blocking**：獨立重掃 dist CN/CH，殘留任何非 `keep` 的本體同名鍵即 FAIL。原本 As1 lane 只出 WARN、且其中 327 鍵全登記在 `as1_overlap_known` 裡當通行證（另 1 鍵走 own lane 的 `allowlist`），等於防線完全靜音——這正是問題存在近半年沒被攔下的原因。
- **`scripts/extract_vanilla_keys.py`**：自本機 PZ 安裝重生本體鍵名基準，新增**檔域**欄位 `scoped_keys`（`{檔名:[鍵]}`）。舊基準只有扁平裸鍵集，無法區分「同名鍵在不同檔案不互撞」，故無法拿來做精確抑制。**遊戲大版本更新後必跑。**
- **`scripts/test_vanilla_suppress.py`** 回歸測試 9 組：對稱剔除、`keep` 豁免與錨點漂移（build 與 oracle 各驗一次）、基準殘缺 fail-closed（含「整個 bucket 消失」與「同鍵灌水」兩種假 fail-closed）、dist 洩漏偵測、檔域語意不退化成跨檔比對、[13] 不把抑制鍵誤報成受困鍵。

### Changed

- 退役 `own_translations.json` 的 `IG_UI.json|IGUI_SearchMode_Categories_WildHerbs`（en/ch/cn 與官方逐字相同，抑制後永遠不會落地）及其 `allowlist` 豁免登記。
- `sources/vanilla_overlap_triage.json` 降為歷史紀錄：出貨抑制後，值層裁決不再決定「要不要出貨」。（該台帳本身也已被證實有誤——`Base.x4Scope` 的裁決是靠 hash 反推「Firearms 改名為 LVPO 系」，取得上游 EN 實文後確認實際是 `ACOG 4x32`。）

### Changed（As1 快照重釘 42.20）

- **`verify_dist [8] As1 來源漂移` 恢復可驗證**，連續兩次發布的盲區關閉。快照 `source_tree` 自 `42.19` 改為 `42.20`——Steam 於 2026-08-05 直接以 `42.20/` 覆蓋 `42.19/` 且 Workshop 不提供舊版下載，被釘的樹永久消失。上游 `42/` 與 `42.20/` 內容逐位元組相同、`version.txt` 同為 v3.11.0；釘 `42.20` 是因 PZ B42 只載入「≤ 遊戲版本的唯一最佳版本資料夾」。
- **同步差異：新增 1、值變更 2,010、移除 5,264，實質文字變更 0。** 2,010 筆值變更全是 `%` 逸出差異——613 筆與我方 sanitize 後等價，1,203 筆把已安全的 `%1`/`%s`/`%.2f` 又逸出一次，194 筆全域 `%`→`%%` 連合法字面 `%%` 都變成 `%%%%`。後兩類照收會讓佔位符變成字面文字（玩家看到「攻擊速度: %1」）。
- **改以機械反向正規化處理，而非 1,397 筆逐鍵登記**：新增 `build_mod.normalize_over_escape()`（`%%`+安全 token → `%`、`%%%%` → `%%`，迭代至定點），於合併後、registry 與錨點快照之前執行；`verify_dist.as1_expectation()` 為獨立實作。兩份實作對 As1 42.20 全量 64,541 值零分歧且冪等，還原後與現行出貨值對 2,010 筆變更全數逐字相同。安全性實證：我方 145,595 個正確值中 `%%` 緊接安全 token 起始者 0 筆、含 `%%%%` 者 0 筆。
- **上游移除的 5,264 鍵依「是否還在用」分流，支援清單零流失（維持 481 個 MOD）**：
  - 2,102 鍵屬 8 個被 As1 整包放棄的模組（Burd's Survival Journals 961、Printer3D 628、Hanksie's Musical Wonders 428、Fred's NVG、Forged by Combat、Military Ponchos 等）→ 改列 own lane 的 `sources/mods/<wid>/`（`origin:"own"`）。放這裡而非 `own_translations.json`，是為了保住 `SUPPORTED_MODS.md` 列名與 `gen-watchlist` 上游監看——只放後者會讓這 8 個模組從兩份清單同時消失。
  - 783 鍵為零星移除 → `own_translations.json`。
  - 2,375 鍵上游查無同名鍵（2,357 屬 `_unsorted`）→ 跟著刪，As1 是在清理作廢鍵。
  - 4 鍵值為 `'  '`（As1 的空白佔位）→ 不再出貨；玩家因此看到英文原文而非一片空白。
- 新增的 1 鍵為上游畸形資料（整行英文被當成鍵名），忠實鏡像進 corpus。
- 登記同步：`ch_review_state` 清 278 條陳舊條目、`as1_overlap_known` 重算為 325 條、`cn_overrides`／`placeholder_exceptions` 共 16 筆 `as1_value` 錨點重錨。`lint_ch` 改為排除出貨抑制鍵——其 [C] 以 dist CN 值查已審台帳，抑制鍵查不到會讓已裁決鍵全數退回待裁決而炸掉棘輪。

### Notes

- **本次為近期首次 `verify_dist` 13 項全 PASS、退出碼 0**（不帶 `--allow-missing-as1`）。build 冪等雙跑零 diff（181 檔）、`verify_mod` 10 PASS、`lint_ch` 棘輪 [A][B][C][E][F] 全 0、`--cn-diff v42.20.2-1.10.0` 待複核 0、6 支測試全過。
- **出貨鍵數 98,276 → 95,576（−2,700）**：vanilla 出貨抑制 321、上游作廢鍵清理 2,375、撞 vanilla 的 own 鍵 4。
- **有效覆蓋率 70,075 / 70,883（98.9%）**。824 個缺口中 **820 個在本次之前即存在**——1.10.0 宣告的 100% 是對當時快照而言，之後上游各模組新增了字串（最大宗：`3414697768` 502 鍵）。本次同步未造成覆蓋率回歸，該缺口列為下一輪補譯目標。
- **`lint_ch [D]` 提示 terminology vendor 與本體不同步**（本體 repo 已更新術語表）。不在棘輪內、不阻斷；重新 vendor 可能帶進新術語而觸發新的 [C] 待裁決，列為獨立工作包。

## [42.20.2-1.10.0] - 2026-08-08

### Added

- **有效翻譯覆蓋率 68.6% → 100%**（69,900 / 69,900 鍵、453 個 mod）。新增約 **29,000 個原創翻譯鍵**，涵蓋 Authentic Z、Sapph's Cooking、Guns93、Emergency TV Channel、PZLinux、Better Traps、BurdJournals 等大型模組的物品名、配方、UI、沙盒選項、電台台詞與劇情文本。所有原創譯文皆對照上游英文原文人工撰寫（繁中台灣用語 + 簡中），非機器轉換。
- **新度量：有效覆蓋率普查（`coverage_survey.py`）**。舊口徑問「這個鍵名我方收了嗎」，新口徑問「**這個鍵在遊戲裡會不會顯示成中文**」——套三道濾網：只算 PZ 實際載入的分支、鍵必須落在前綴路由對應的檔名、排除上游值為空字串的鍵。它揭露了「掛名支援但玩家全看英文」的模組，是本次補譯的選材依據。
- **`verify_dist` 新增兩項 gate**：`[13] 檔名可載入性`（有前綴路由的鍵不得只存在於 PZ 不會載入的檔案裡——放錯就永遠取不到，玩家看到鍵名）、`[14] own 層 CN 用字`（擋 `opencc` 抓不到的台灣字形殘留：助詞「著」須寫「着」、「牠」「妳」、直角引號）。
- **補譯管線三支腳本**：`prep_mod_strings.py`（多 mod 有效缺口抽取）、`apply_wf_result.py`（工作流產出落地，內建 null 與截斷兩道防護）、`reanchor_registries.py`（標點正規化後的登記簿錨點重算，非純標點變動一律拒絕重錨）。

### Fixed

- **管線根因：B42 有效分支解析**。PZ Build 42 只載入 `common/` 加上**唯一一個**最佳版本資料夾（`≥42000` 且 `≤` 遊戲版本），模組根目錄的 `media/` 完全不讀。先前的模型同時弄錯兩個方向（把不會載入的根目錄算進來、又漏掉一定會載入的 `common/`），導致選材與覆蓋率統計失真。修正後 `tracker.py` 與各度量腳本共用同一套判定。
- **簡中欄全庫用語稽核，595 鍵**。原創層的簡中欄有 81.2% 是拿繁中跑 `opencc t2s` 生成的，而 t2s **只換字形不換詞彙**——「字是簡體了，但詞還是台灣說法」。以官方遊戲自帶簡中（48,695 值）與 As1 簡中語料（48,874 值）雙重交叉驗證詞頻後，確認 48 條詞對需替換（洋装→连衣裙、连身→连体、运作→运行、烹煮→烹饪、点选→点击、后车厢→后备箱、针筒→注射器、抱著→抱着…），另 32 條判定為誤報（预设值 EN 實為 preset 非 default、弹夹 EN 實為 Clip 非 Magazine、安全帽為大陸國標用詞…）。
- **標點正規化**。判準是「有沒有跟隨上游」而非「該不該用半形」：繁中全形標點 1,551 鍵中 1,391 鍵跟隨上游故不動，只修我方偏離的 111 鍵 + 原創層 104 欄；半形標點後缺空格同理只修 8 鍵 + 原創層 373 欄。頓號「、」與省略號「…」依既有規則保留。
- **131 個從未生效的譯文歸位**。上游把鍵放在 PZ 不會載入的檔名（`UI_EN.json`、`Compendium.json` 等），我方忠實鏡像後那些譯文從未顯示過。
- **63 個 CI 新增鍵補譯**，並經 Claude 與 codex 雙邊獨立 review 修正詞級殘留與同模組用詞不一致。

### Changed

- **移除 395 個真孤兒鍵**（連 PZ 會載入的分支都沒出現）。過程中修正了「孤兒」的判準：上游沒有執行期英文定義**不代表**我方譯文無效——`Translator` 是按鍵查譯文的。若照原判準會誤刪 735 個正在生效的翻譯。
- **新增 report-only 偵測：上游改名遺留的作廢鍵**（1,550 鍵 / 36 個模組）。這些鍵落在正確檔名、卻已被上游改名，照樣出貨但玩家永遠看不到。不自動移除——清除須配合 As1 快照重釘。

### Notes

- **`versionMin` 維持 42.20.1**；PZ 版本標示跟進 42.20.2（本體翻譯包已確認 42.20.2 零缺鍵相容）。
- **`verify_dist [8] As1 來源漂移` 本次為 SKIP**，因 Steam 已用 `42.20` 覆蓋快照所釘的 `42.19` 資料夾（舊版無法重新下載）。該項的目的是偵測 As1 上游漂移，本次改以**人工逐鍵重算比對**替代並記錄結論：As1 `42.20` 樹相對我方現況為 **0 筆實質內容變動**、1,332 筆過度逸出（`%1`→`%%1`、`%s`→`%%s`，會使佔位符顯示成字面文字）、678 筆正確的裸 `%` 逸出（我方早已完成）、移除 6,069 鍵、另有 1 個格式損壞的鍵名。**結論：不予採納**，重釘會淨損覆蓋率並匯入損壞的佔位符。其餘 12 項 gate 全數 PASS。

## [42.20.1-1.9.0] - 2026-08-05

### Fixed

- **PZ 42.20.1 主選單黑畫面（崩潰級）**：42.20.1 起 `zombie.core.Translator` 於載入期對每個譯值跑 `formatFixer`（只認 `%%` 與 `%1`-`%9`），`getText` 再對結果強制跑 `String.formatted(args)` 且**僅捕捉 `MissingFormatArgumentException`**——文法外的 `%`（裸 `%`、`%i`、`%F`…）會拋 `UnknownFormatConversionException` 炸穿而使主選單黑畫面。本包 CH/CN 各 856 個值含此類序列（含 `Compendium`、`ContextMenu`、`IG_UI`、`Tooltip`、`UI` 等檔）。管線新增 `sanitize_format_tokens` 全量逸出，**dist 殘留歸零**。
- **`%N$s` 顯示損壞**：`formatFixer` 對 `%N` 一律補 `$s`，值裡若已寫 Java 完整位置參數會疊成 `%1$s$s`，輸出變成「值$s」。`$s` 不含 `%`，任何以 `%` 為起點的掃描都看不到它，故另設獨立檢查。`own_translations` 的 `UI_BurdJournals_BatchAlreadyClaimedSummary` 已改為 PZ 簡寫 `%1/%2`。
- **上游 EN 致死鍵 fallback 補洞 5 鍵**：第三方 mod 自帶 EN 若仍是裸 `%`（作者未更新），我方未收錄的鍵會 fallback 到 EN 而崩潰。補譯 ETW 草藥雜誌計數器 2 鍵、Somewhat Traits 變異性 2 鍵（新增出貨檔 `Sandbox_EN.json` 的原創層 entry）、Dead Man's Dossier `Tooltip_DMD_MilitaryPage1` 1 鍵（上游已將鍵名 `Lore_`→`Tooltip_`，沿用 As1 既有審定譯文）。**未覆蓋致死鍵歸零。**

### Added

- **`sanitize_format_tokens`（build 期，機械冪等）**：CN 真相為 As1 快照不可手改，故於合併後全量逸出；安全 token 為 `%%`／`%1`-`%9`／`%s`／`%d`／`%.Nf`／`%+.Nf`。**printf 刻意不轉編號**（與本體 repo 修法分歧）——第三方 mod 靠 Lua `string.format(getText(...))` 消費，轉編號會被 `formatFixer` 改寫成 `%N$s` 反而炸掉 mod 端。
- **format 安全 gate（build）**：CH corpus／`own_translations` 的 `ch`＋`cn`／`origin=own` 的 mod CN 三個人工真相層不受 build 期機轉保護，值須直寫安全形式，不安全即擋並附建議值。
- **`lint_ch.py` [F] 棘輪**：CH 真相層危險 `%` 序列雷達，基線 0，讓問題在翻譯工作流早期可見。
- **`scripts/test_format_tokens.py`**：sanitize 語意與冪等、builder／oracle／lint 三份獨立實作等價、verify [4] 必炸殘留與 `%N$` 殘留、multiset 的 `%%` 兩分法、build format gate 三真相層掃描域。

### Changed

- **`versionMin` 42.19.0 → 42.20.1（只支援最新穩定版）**：42.20.0 及更早無載入期 `formatFixer`，且**無參** `getText(desc)` 不跑 `.formatted()`，逸出後的 696 個純字面百分號值在舊版會顯示雙百分號。42.20.1 不修＝黑畫面完全不能玩，嚴重度不對等，故跟上最新版、不保留舊版相容分支。README／STEAM_DESCRIPTION／workshop.txt 的「支援版本」同步為 Build 42.20.1+。
- **verify [1] CN parity 改對 `sanitize(As1 原值/登記值)` 核對**；[4] dist 兩側殘留文法外 `%` 一律 FAIL。「有效 CN 值」口徑自此指 sanitize 後的出貨值（registry 背書 gate、`ch_review_state` hash、`--cn-diff` 皆同）。
- **token multiset 的 `%%` 兩分法**：獨立字面 `%%` 排除比對（容許「50%」譯成「百分之五十」）；**緊接佔位符的 `%%`（`%1%%`、`%.1f%%`）整體吸收為單一 token 並強制 CN/CH 配對**——它是數值的單位，CH 漏掉即「數值單位消失」而鍵集與 parity 全無感（現況 284 處全一致）。

### Notes

- **一次性遷移 967 值**：CH corpus 747、`own_translations` 的 ch/cn 218、`origin=own` 的 mod CN 2；`ch_review_state` 同步遷移 117 個 hash（口徑改為 sanitize 後出貨值）。全部值皆精確等於 `sanitize(舊值)`，零鍵集／結構／非目標欄位漂移。
- **反編譯確證**：修法依據取自 42.20.1 快照的 `Translator.formatFixer`／`reportMissingArgumentsFromPastAbuse`／`fixupArgs`，並逐字模擬其 regex 替換驗證推導；42.18／42.19／42.20.0 交叉比對確認 `formatFixer` 為 42.20.1 新增。
- **已知現象（非缺陷）**：42.20.1 對「無參 `getText` ＋ 值含 printf token」會記一行 Warning 後原文返還，這正是 mod 端 `string.format` 能運作的機制；逸出 printf 反而會炸掉消費端。
- gate 全綠：build 冪等雙跑零 diff（171 檔）、`lint_ch` [A]0 [B]0 [C]0 [E]0 [F]0、`cn-diff` 對 v42.19.0-1.8.0 待複核 0、dist 必炸殘留 0 ／ `%N$` 殘留 0。
- **`verify_dist` [1][8] 無法直跑**：`sources/snapshot.json` 釘定的 As1 42.19 本機樹已被 Steam 更新覆蓋（追蹤器 issue #30「待同步」）。改以版控中的 `sources/mods/*/CN` 建代理樹跑 [1] 完整比對邏輯（先驗 As1 lane 對 HEAD 零變更才成立），PASS：80 檔／69,804 鍵，與 snapshot 釘定的 `as1_filekeys` 一致。**代理不替代 [8] 的來源 provenance**，該盲區待 As1 同步後消除；其餘 [2][3][4][6][7][9][10][11][12] 全 PASS 零 WARN。
- Claude 四 lane 與 codex 六輪 review 獨立審查後收斂至 APPROVE。codex 抓出四項本地未見的缺陷：`%1$s` 三份實作共同漏檢、`\d` 為 Unicode-aware 使 `%.١f` 誤判為安全（JDK 拋 `UnknownFormatConversionException`）、sanitize 用全域 `re.sub` 會穿透字面 `%%`、以及**修了 sanitize 卻漏修 verify 殘留檢查**的同源第二落點。另修 positional regex 的 flags/width 重疊造成的 O(N²) 回溯（N=4000 由 0.162s 降至 0.0007s）。
- 順手清償：`SUPPORTED_MODS.md` 的 Better Safehouse 鍵數 116→121——`55e8608` 改了該 mod 的 CN 鍵數卻漏跑 `build_mod.py manifest`（AGENTS.md 列為「gate 管不到、漏做即靜默失守」的例行動作），本次重跑補正。
- 已知未關缺口：ETW／Somewhat Traits／Dead Man's Dossier 另有 103／127／60 個**非致死**缺翻譯鍵（顯示英文但不崩潰），屬獨立的覆蓋率補完任務。

## [42.19.0-1.8.0] - 2026-08-04

### Added

- **damnlib（that DAMN Library, 3171167894）script 物品名 196 鍵**——玩家回報「Small Modern Roofrack」在安裝選單與物品欄顯示英文、tooltip 直接顯示鍵名 `Tooltip_item_damnRoofrack`。根因是 damnlib 把物品名寫死在 script 的 `DisplayName`，自帶 `Translate/EN` 只有 Fluids/IG_UI/Recipes/Sandbox/Tooltip 五類、**沒有 ItemName.json**，As1 因此抓不到：208 個 script 物品僅覆蓋 9。配方名有翻是因為它走 `Recipes.json` 的另一個 map，故出現「配方有名字、物品沒名字」。譯名鍵為裸 `module.item`（`Translator.java` 的 JSON loader 不補 `ItemName_` 前綴，與 vanilla ItemName.json 5137 鍵格式一致）。略過 4 個明示不可生成的 dummy/debug。**連帶效果：本機 Workshop 有 49 個 mod 直接相依 damnlib 且全部引用這批 library 物品，修一次全部受惠。**
- **`Tooltip_item_damnRoofrack` 1 鍵**：上游 bug——script 宣告了此鍵但 damnlib 自己的 EN Tooltip.json（43 鍵）未定義，42.0／42.13 亦同，故任何語言都顯示原始鍵名。四種車頂行李架共用，本包定義 CH/CN 即生效；`en` 欄由本包擬定，tracker 會列為查無上游錨點的偵測盲區（report-only）。
- **三 MOD 上游追蹤缺口補譯 81 鍵**（追蹤器 issue #28／#29／#31 收尾）：AutoMechanics 11、WayMoreCars 57、myspatialrefuge 13。除 issue 報的 delta 外，一併清償同批 MOD 的既有覆蓋缺口（WayMoreCars 的 CarBomb 族、TireStack 族、`CraftVanillaVehicle*` 車窗／輪胎配方 33 鍵等）。
- **新增出貨檔 `RecipeGroups.json`**（CH/CN）：本包首次輸出該檔名，格式比照原版扁平物件。

### Fixed

- **標準／重型部件譯名相同致物品欄無法辨認**（codex review 抓出）：`80chevyCKseriesTire1/2`、`90chevyCKseriesTire1/2`、`86chevyCUCVTire1/2`、`85gmBbodyTire3/4`、`85gmBbodyWagonBumperRear1/2` 五組上游 DisplayName 本就相同，照譯即複製歧義；依各自配方（`製作雪佛蘭CUCV標準/重型輪胎` 等）正名，連帶修正 3 個既有鍵。
- **譯名未對齊該物品自己的既有配方名**：福特維多利亞皇冠→福特CVPI（語料 34:19）、旅行版→旅行車（93:9）、多用途→通用貨箱（4:0）、輪胎N型→N型輪胎、軍用水桶→軍用儲水桶、龐蒂亞克拉力I/II→Rally I/II、分體式→分離式（3:1）。CN 側另修 `后车厢盖`→`后备箱盖`（110:3）、`(100 入)`→`(100个装)`（「入」為台灣包裝用語）。
- **車窗物品名去歧義**：`CraftVanillaVehicle{Front,Rear}Window*` 12 個配方由「車前窗／車後窗」改為**前側車窗／後側車窗**。遊戲資料實證為側窗——`part WindowFrontLeft { area = SeatFrontLeft }`、`item FrontWindow1 { Icon = SideWindow }`（Windshield 用 `CarWindshield`）；避開「車前窗」被讀成擋風玻璃、「後車窗」在台灣車廠手冊常指後擋玻璃的雙重歧義，並符合公路局隔熱紙法規「前側窗／後側窗」分類。本體包 MinidoracatLangFor42 同批對齊（`Base.{Front,Rear}Window{1,2,3}`）。
- **`ExtractSteelFrom{LargePlus,VeryLarge}Item` 錨定錯誤**：原譯「從…中提取鋼材」錨到鐵製品族的 outlier，改為鋼製品族的「廢鋼熔鑄 (…)」。
- **AutoMechanics 沙盒選項標題去歧義**：`跳過無經驗部件`→`跳過不給經驗的部件`（原偏正結構易讀成「部件本身沒有經驗」）。
- **CH 真相層存量術語債清償 62 鍵**（新 gate 導入後首次全量清償）：異體字 9（污→汙、祕→秘）、select 逐鍵裁決 3 修 33 keep、replace 規則 13 修（點擊→點選、磁盤→磁碟、查看→檢視、信號→訊號 等），regex 誤中 4 鍵登記 `lint_exemptions`（含羈絆義的「聯繫」、「彩色光＋標記」）。

### Changed

- **`lint_ch.py` 棘輪涵蓋 `own_translations.json` 的 `ch` 欄**：原本只掃 `sources/ch` corpus，3,262 個原創翻譯值完全在 gate 之外。兩層 (檔名|鍵) 命名空間互斥（實測撞名 0），故 `lint_exemptions` 與 `ch_review_state` 的查找對兩層一致適用；撞名時 fail-loud。報告加 `[own]` 標記指明該回哪層修。
- **`lint_ch.py` 新增 [E] 掃 `terminology.json` 的 `mode=replace` 規則**：129 條已核准規則（literal 79＋regex 50）原本**兩個真相層都不掃**——[A] 掃的是 `opencc_fixes` 的 post_fixes、[C] 只掃 `mode=select` 且 literal 型。CH 凍結後本 repo 不跑 terminology 引擎，[E] 是這些規則唯一的落地檢查。誤中走 `lint_exemptions`（帶 `ch_value` 錨點），不吃 `ch_review_state`——replace 語意為一律替換，開放台帳 keep 等於留後門。

### Notes

- 兩道新 gate 於 damnlib 批次首次生效：[C] 擋下「極致性能車指南」，依規則 note「汽車性能；系統效能」判 keep 並登記台帳。
- gate 接線以注入真違規實測（非只看綠燈）：[A]/[B]/[C]/[E] 正向皆 exit 1、豁免生效不報、`ch_value` 錨點失效重新計入、未知 pattern 判 schema error、真相層重疊 fail-loud。過程中抓到 [E] 初版把類別加進「總計」顯示卻漏加進棘輪判定的靜默失守。
- gate 全綠：build 冪等雙跑零 diff（171 檔）、verify_dist 11/11 PASS（原創鍵 4,258）、lint_ch [A]0 [B]0 [C]0 [E]0、cn-diff 對 v42.19.0-1.7.0 待複核 0。
- Claude 與 codex 雙邊 review 獨立審查；codex 對 damnlib 批次判 REQUEST CHANGES 並抓出標準／重型同名缺陷，修正後全數落地（駁回 1 項：座椅骨架→框架，語料 3:2 與 `Tooltip_item_damnSeatFrame` 皆站骨架）。
- 已知未關缺口：全包尚有約 1,950 個 script `DisplayName` 未覆蓋（跨 60 個 mod，同 damnlib 根因），其中 199 個上游寫死的是簡體字、41 個為 SFX/debug、57 個 DisplayName 等於 item id。

## [42.19.0-1.7.0] - 2026-08-04

### Added

- **新增 6 個 MOD 的翻譯支援，合計 224 鍵**（玩家回報未翻譯字串後逐案核准收錄）：
  - **CleanUI**（3437629766）53 鍵〔原創翻譯〕：取代原版物品欄／戰利品面板的 UI mod，玩家回報的「Equipped Items」即出自此包。上游打包六個版本分支（鍵數 49/50/50/53/53/53），PZ 42.20 只載入 42.19，舊三分支僅有 legacy `UI_EN.txt` 不生效。
  - **Neat Crafting**（3502080466）69 鍵〔原創翻譯〕：取代整個製作視窗側欄，開製作介面即全螢幕英文。排除已由 As1 出貨的 `IGUI_XP_NC_SetPanelMinSize_tooltip` 不重複收。
  - **Mysterious Vehicle Claim Key**（3643840023）87 鍵〔原創翻譯〕：多人服車輛認領系統。claim/unclaim 定名「認領／取消認領」（收錄前 corpus 認領 72 : 登記 32，AVCS 為孤例；MVCK 實際建立所有權，「認領」較精確）。
  - **Nepenthe's Dismantle Any Car**（3428369137）11 鍵、**Craft Propane**（3634065654）3 鍵、**小型皮革合併**（3576417449）1 鍵〔皆原創翻譯〕。
- **既有支援 MOD 補譯 52 鍵**入 own_translations：
  - **KI5 車輛輪胎 32 鍵＋W900 配方 2 鍵**：`Convert_KI5Tire_To_Vanilla` 的所需物品欄依 `rSemiTruck_KI5_TireConvert.lua` 的 `Tire2`/`Offroad2` 規則做版本夾感知掃描，實為 32 個 fullType 全缺（來源 20 個 mod 皆已支援），非表面可見的 1～2 鍵。
  - **製作分類 16 鍵**：`IGUI_CraftCategory_*` 供 Neat 家族側欄（查找鏈 `UI_CraftCat_` → `IGUI_CraftCategory_` → `IGUI_perks_` → `ContextMenu_`）、`IGUI_CraftingCategories_*` 供原版製作 UI（`ISWidgetRecipeCategories.lua` 走 `getText` 無 fallback，查不到會顯示原始鍵名）。兩組譯名逐字一致，避免同一分類在兩種 UI 下顯示不同名稱。注意 `MetalWorking`（大寫 W）與本體 `Metalworking` 是不同鍵，其唯一 consumer 為 Craft Propane，故隨該 mod 走 own lane。
  - Bag Upgrade Plus 缺名 2 鍵（`SchoolbagPlus` 上游連 EN DisplayName 都未定義、`Fluid_Container_HydrationBackpackPlus` 上游無 `Fluids.json`）、School's Out 過膝襪 2 鍵。

### Fixed

- **繁中既有債 5 鍵**：`Base.SheetSlingBagPlus` 布**制**→布**製**（簡體殘留漏網）；Hydration 家族 4 鍵「水合背包」→「水袋背包」（原為 Hydration 直譯，與本體譯名不一致）。CN 側受 As1 逐字 parity gate 限制維持原文，語意類更新待上游同步帶入。
- **`IGUI_CraftingCategories_Mechanics` 錯置**：鍵名前綴與檔名不符（放在 `ContextMenu.json` 桶），搬回 `IG_UI.json`——原位置的鍵遊戲永遠查不到。

### Changed

- **製作分類 `UI_CraftCat_*` 譯名一律跟隨 Neat Building 自帶繁中**：本包載入順序在 mod 之後會覆蓋 mod 自帶值，若採本體 `IGUI_perks_*` 那套會造成 18 個分類名對玩家無預警變動（護甲→防具、金工→金屬加工、裁縫→縫紉，且 Survival/Survivalist 整組對調）。副作用：Neat 家族日後自行修訂繁中會被本包壓住，屬 JSON 全量共存模型的固有取捨。

### Notes

- 玩家回報以其伺服器設定檔的 `WorkshopItems` 為查證基準（本地訂閱清單含大量未上服 mod），相關 runbook 已補入 AGENTS.md。
- 回報中的鑰匙圈英文（`IGUI_KeyRingName`）為遊戲本體鍵，受 vanilla 覆寫鐵律限制不由本包處理，已於本體翻譯包解決。
- gate 全綠：build 冪等雙跑零 diff、verify_dist 11/11 PASS、lint_ch 0/0/0、cn-diff 對 v42.19.0-1.6.0 待複核 0。
- Claude 與 codex 雙邊 review-plus 獨立審查；codex 四輪複核後 APPROVE（期間修正 provenance lane 分流 1 處、metadata 事實記載 5 處）。

## [42.19.0-1.6.0] - 2026-08-03

### Added

- **ModernFirearmsSystem（3633421539）全量補譯 1,276 鍵**入 own_translations（含 BackpackSystem／BladesmithSystem 子 mod；IG_UI 110、ItemName 771、Tooltip 165、Sandbox 154、Recipes 55、UI 11、ContextMenu 10）；5 個 vanilla 碰撞鍵依收錄鐵律排除。

### Fixed

- **共用 IGUI 鍵三裁決**（Steam 玩家回報查證屬實）：`IGUI_Barrel` 燃料桶→槍管（9 owner 中 8 個槍械 mod 多數裁決）、`IGUI_Barrel_Shroud` 補「護木/护木」、`IGUI_Barrels`→個桶（GenPlus 計數量詞）、`IGUI_ItemCat_Stock` 高湯→武器配件-槍托。MFS 雙邊 review findings 全數修正：13 組品牌譯名 ItemName↔Sandbox 統一、16 筆 `_Large` 誤標修正、55 鍵全形標點半形化、術語對齊。
- **Tooltip 114 鍵 `<LINE>`→`<br>` 正規化**（本體側玩家回報藥品描述出現字面 `<LINE>`，未裝 EHR 亦可見——本包 Tooltip.json 全域載入）：上游譯文（As1＋EHR 自帶 CN）把僅 richText 面板認得的 `<LINE>` 用在物品欄純文字 tooltip；統一改為官方慣例 `<br>`（兩種消費端皆安全）。`<RGB:>` 標記分治：EHR 藥品 28 鍵刪除（純文字端原樣顯示）、CSR 躲藏系 8 鍵＋Inventions 1 鍵保留（richText 端）。CN 走 cn_overrides +114 條（含 as1_value 錨點）、CH 直改 corpus、ch_review_state 114 鍵背書。

### Notes

- 本次與本體 MOD `42.20.0-1.14.1` 同日發布（本體側同批修復：休息選單父項 Moveables 5 鍵、技能描述 tooltip、crafting entity 名稱等，詳見本體 CHANGELOG）。
- gate 全綠：build 冪等雙跑零 diff、verify_dist 11/11 PASS、lint_ch 0/0/0、cn-diff 對 v42.19.0-1.5.0 待複核 0。

## [42.19.0-1.5.0] - 2026-08-02

### Added

- **新增 4 個 MOD 的翻譯支援，合計 1,195 鍵**：
  - **Burd's Survival Journals**（3639628777）733 鍵：上游 7/30 改版後 As1 尚未跟上的詛咒日記、聖誕日記、Sandbox 選項與 lore 敘事文本。該 MOD 雖自帶 `CH` 目錄，實為簡體複製品（1,675 鍵中 1,311 鍵與 CN 逐字相同），繁中支援名存實亡；EN 依據以 tracker baseline 逐鍵核實（`translate_en` 5,205 筆零 diff）。
  - **Better Safehouse**（3634569678）116 鍵〔原創翻譯〕：SubOwner 副屋主、Expansion 擴建、PrimaryRespawn 主重生點、SidePanel 側邊面板等新功能。As1 已收 114 鍵但全落 `_unsorted`，這 116 鍵上游零翻譯，簡中亦為原創直寫。
  - **B42 Scavenging Skill**（3645462965）62 鍵〔原創翻譯，issue #27〕：技能名定名「拾荒」（本體二字體例；「搜尋」已被 B42 `PlantScavenging` 佔用）、0–10 級發現機率與額外戰利品沙盒選項、5 本雙關書名技能書（意譯保留趣味）。
  - **Mirage Wardrobe 幻裝衣櫥**（3770186452）284 鍵〔原創翻譯〕：多人連線換裝模組，CH 經四視角評審＋對抗覆核，40 筆鍵級覆寫（套用家族 21 鍵、`Worn/carried` 與 vertical panning 漏譯修復等）。
- **既有 MOD 補譯 419 鍵**：More Traits 整塊動態特徵沙盒選項 167 鍵（申請者回報查證屬實）、追蹤器「可能過時」issue 清償批 13 個 MOD 共 252 鍵（#10–#26，含 TchernoLib 版本目錄遮蔽的雙鍵、chevy 車輛部件）。
- **vanilla 覆寫治理**：As1 lane 與遊戲本體同名的 331 鍵全量裁決並建立逐鍵台帳（`sources/vanilla_overlap_triage.json`，含 verdict／值錨點／裁決理由），`verify_dist.py` 新增 [12] vanilla 鍵碰撞 gate——原創翻譯鍵不得撞本體鍵名（會影響未安裝該 MOD 的使用者）。
- **`sources/en/` 上游英文全文落地**：追蹤器偵測到變更時順手保存該 MOD 的完整 EN 語料，日後補譯不必再依賴 steamcmd 下載（該途徑有整日全面失敗的實例）。
- **品質防線**：`verify_dist.py --cn-diff <ref>` 出口匯流複核（列出 CN 值變動而繁中真相層未跟進、亦無審查背書的鍵）、`lint_ch.py` 零基線棘輪（品質單調劣化即非零退出）。

### Changed

- **CH 斷絕 OpenCC 機轉，遷移為人工真相 corpus**（架構級單向門）：繁中不再由簡中機器轉換再生，`sources/ch/`（83 檔 70,201 鍵）成為唯一真相，自現行輸出**零 diff 凍結**（dist 逐 byte 不變，僅更換生成機制）。build 降為純合併＋五道 gate（corpus 鍵集、同步 worklist、registry 背書、CH 值層、placeholder）；`ch_overrides.json` 退役（6,537 筆凍入 corpus）、`opencc_fixes.json` 降級為 lint 資料。
- **CN 修正層加上游值錨點**：`cn_overrides.json` 與 `placeholder_exceptions.json` 的登記須帶 `as1_value`，上游若已自行修正會列過時警告，避免 override 靜默永久壓過。
- **追蹤器偵測層強化**（extractor schema 4→5）：改掃全部 `media/scripts` 目錄（實測 99/324 個 MOD 有多目錄、長期部分失明）、物品區塊獨立抽取 `DisplayName`。
- **`ch_value_gate` 接回 build 主流程**：該防線（阻斷簡體專用字殘留與「CN 有文而 CH 空值」）自定義以來唯一呼叫者是單元測試，主流程從未呼叫——文件描述的 gate 實際斷開。斷絕 OpenCC 後 CH 轉為純人工維護，此防線正是為該風險而設。

### Fixed

- **譯名一致性債務清償 118 鍵**：技能名全面對齊遊戲本體面板顯示名 84 鍵（健身→體格、機械→技工、電氣技能→電工、裁縫→縫紉、長/短鈍器→長/短棍、金屬加工→金工，並保護「健身狂」等特質名與「機械師」等職業名不誤傷）；Absorb 語意族統一「領悟」18 鍵——該 MOD 的 Learn 與 Absorb 是不同動作，舊譯與「學習」撞名、「掌握」又與 already-known 撞名，同面板並存四種說法；深傷口、Tarp/Burlap 等統一。
- **審查債首批償還**：310 鍵逐項語境裁決，修正 34 鍵（質量→品質、計算機→電腦、型別→類型、運行→執行、添加→新增等），305 鍵登記已審台帳；合法語境（開罐頭、遠程武器、用戶端等）不誤殺。
- **vanilla 覆寫有害項 16 鍵**：繁中 11 鍵落 corpus（取消→否、彈匣誤譯雜誌、10倍→八倍鏡、雕刻蝙蝠→球棒等），簡中 16 筆走 `cn_overrides` 回填本體官方值。
- **全庫台灣用語 sweep**：四族用語 270 處逐項分類＋對抗覆核，46 筆語境例外覆寫；字典新增 9 條規則（擴充套件→擴展、全域性→全域、聯機→連線、只讀→唯讀、丟失→遺失等 s2twp 誤轉與在地化）。
- **上游機翻繼承的簡中錯譯**：Burd's 敘事文本 5 筆（crossed the lake→過馬路、red envelope→紅包、the notes→音符、three houses down→三棟房子）——根因是「簡中以上游為底逐字保留」的規則繼承了上游機翻缺陷，原創翻譯層不受 CN parity 限制，改依英文重譯；另修 4 筆 Sandbox 說明漏譯或多述不存在的「消耗」行為。
- **Cheat Menu Phoenix 誤譯 2 鍵**：`cheat`→「聊天」誤譯，重譯為「未找到套用作弊效果的物品」。
- **追蹤器每日狀態寫入失敗**：零 EN 落地日 `git add` pathspec 導致 rc=128，狀態 commit 寫了出不去；補 `.gitkeep` 佔位並加回歸測試。

### Notes

- **Better Safehouse 補上追蹤盲區**：該 MOD 的鍵因 attribution helper 無法歸屬而全落 `_unsorted`，導致它從未有 `sources/mods/` 目錄、也從未進入每日監看清單（`gen-watchlist` 只讀各 MOD 的 metadata，補跑無效）。本次建立 own-mod 目錄納管，watchlist 475→476。全庫盤點確認此為唯一真盲區——另有 98 個無 MOD 前綴的裸鍵（`Base.*`／`WaterPipes.*`）雖查無錨點，經 script 記錄反查其所屬 5 個 workshop id 均已在監看。

## [42.19.0-1.4.0] - 2026-07-30

### Added

- **`sources/cn_overrides.json` CN 人工修正層**（第五個人工真相檔）：用來修 As1 上游的 CN 錯字／疊字。schema `{"檔名|鍵": {"value", "reason"}}`；`build_mod.py` 在 **CH 再生之前**套用（故修正會一併帶到 CH），優先序低於 placeholder 例外（安全性最後把關）。與 placeholder 例外共用泛化後的 `apply_cn_registry()`。
- **`verify_dist.py` 支援 CN 修正層**：`check_cn_parity()` 的 CN 一致性判定從「**絕對等於 As1 快照**」改為「**除登記例外外等於**」——oracle 效力保留，但每一處偏離都必須逐案登記，未命中的登記會 WARN。在此之前 CN 完全不可修：直接改 `sources/mods/*/CN/` 會被 `split_sources` 從快照重生，而刪掉 parity 檢查等於丟掉一個有效的 oracle。

### Fixed

- **疊字誤植 11 鍵**（`sources/ch_overrides.json`，與本體 `698c262` 同期同流程）：`全身性感染期感染期`、`突然突然切換為疾跑`、`靠近飛飛鏢靶`、`在飛飛鏢靶旁`、`建造一個抽抽水機`、`多車連環連環相撞`、`蓮花花苞花苞`、`玩家每次每次倖存`、`木木吉他琴頸` 等。
- **CN 側疊字與錯字 49 鍵**（上游錯誤，CH 側早已正確）：`制作剑鞘剑鞘`、`启用强制强制兼容模式`、`沙皇福特野马野马车`、`则需要需要一根`、`过滤滤芯`（散在 9 個鍵／含 `*_EN.json`）、`弩箭箭杆`（5 鍵）、`乓乓球游戏光盘`→`乒乓球`（錯字）、`UNSC陆战队大腿护甲甲`、`拖车存储箱箱`、`转换为为`、`伸向了了腰带`、`你已拥有有血契眷属`、`简单单纯`、`每日刷新新阵营`，以及尾端殘留未清的英文碎片 `礼服夹克 (肯塔基州警警监)Dress`（3 鍵）。
- **CN 語意錯誤 4 鍵**（CH/CN 交叉稽核）：`HDF.StrainedSyrup` 原譯「一锅水煮甜菜根」是別的物品、`UI_BetLock_LockpickDoorBobbyPin` 原譯「带开锁工具的门」語意不符、`Sandbox_FruitTreeChop_AutoToGroundWhenHeavy` 與 `IGUI_UW_Radio_Awareness_03` 兩筆與 mod 自帶中文（`*_EN.json`）不一致。
- **逐字空格排版 431 筆**（`sources/ch_overrides.json` 的人工覆寫值，遊戲中字間有縫）：CN 與 `sources/` 來源端本來就 0 筆，故空格全來自 CH 覆寫層。只剝 CJK↔CJK 之間的空白，保留 `%1%`、`%s`、`<...>` 等標記；括號內側一併收緊（`半 紮 髮 髻 ( 黑 )` → `半紮髮髻 (黑)`）。刻意保留 2 筆刻意斷續的台詞（`噗 噼 噼 嗒噼`、`不 不 不…嗬 嗬 嗬`）。

### Changed

- **字典護欄同步本體**（`sources/opencc_fixes.json`）：`圖標→圖示` 加 lookbehind 防吃掉「地圖+標記/標籤」、`里面→裡面` 防吃掉人名「阿里+面前」，並新增預防性規則 `許可權→權限`（本包語料 0 筆命中）。

## [42.19.0-1.3.0] - 2026-07-27

### Added

- **原創翻譯機制（own-mod lane）**：As1 未收錄的 MOD 現可收錄原創翻譯——`origin:"own"` 標記目錄為人工真相，split 重跑保留、verify 以原創 CN 為 oracle 逐鍵核對、tracker 自動監控上游更新、支援清單標示「〔原創翻譯〕」。附負向回歸測試（6 案例）。
- **首個原創翻譯 MOD：Project Gurashi: Megurigaoka**（《學園孤島》地圖模組，Workshop 3318210146）：113 個 mod 自有鍵——日系食品（愛茶瓶裝綠茶、BOSS牌罐裝黑咖啡、奇巧特巧克力、普奇餅乾棒等）、日本文學與漫畫書名（台版譯名：航海王、影子籃球員、FAIRY TAIL 魔導少年、科學超電磁砲、獵人等）、沙盒選項、職業與出生點描述。SurvivorNames 與 vanilla 覆寫鍵依共存原則排除（不影響未安裝該 MOD 的使用者）。
- **MOD 翻譯申請流程**：GitHub issue 模板 `translation-request`——歡迎玩家申請將其他 MOD 加入翻譯（README 有入口與收錄原則）。

### Fixed

- **Evolving Traits World**（issue #6）：上游把 Axpert 特質家族改名 Axeman，沿用既有譯文補齊（斧頭專家家族）；`Blacksmith` 選項名跟上上游改為「鐵匠知識」（繁中；簡中待 As1 同步）。
- **Printer3D**（issue #7）：上游新增拆除功能 5 鍵補譯（拆除3D列印機／回收機、運轉中無法拆除等）。
- **76chevyKseries**（issue #8）：補譯車斗與車頂備胎零件名（貨箱備胎／車頂備胎，As1 未收錄）。

### Changed

- OpenCC 巡檢排除清單與本體字典同步（幹/髮/里 15 項），配合本體新增的跨專案字典一致性檢查。

## [42.19.0-1.2.2] - 2026-07-21

### Changed

- **同步本體泥作家族用語**：貼磚／壁紙 tooltip「抹灰的牆壁」→「已上灰泥的牆壁」（「抹灰」為大陸用語；本體 `PlasterTrowel` 依玩家反饋由「鏝刀」改回「抹刀」後，本包「需要抹刀」自然一致）。

### Fixed

- 「桌布膠」／「用於將桌布貼在牆上」→「**壁紙膠**」／「將**壁紙**貼在牆上」：wallpaper paste 誤譯——台灣「桌布」指桌巾或電腦桌面背景，非牆面壁紙。

## [42.19.0-1.2.1] - 2026-07-20

### Changed

- **manifest 反映 CHIMERA V11 下架**（2026-07-18 偵測）：458 支援／605 mod ID／13 已下架（翻譯保留）。
- **watchlist 重生成**：納入 42.19 同步新增的 8 個模組（464→472，補監看盲區）。
- Steam 描述模組數口徑更新 460+→470+（458 在架＋13 已下架的總翻譯數）。

### Fixed

- **Evolving Traits World（ETW）「Handy」技能需求提示跟上上游 v12.1.0**：繁中「維護+木工」→「木工+雕刻+維護+石工」（技能名採本體官方譯名；簡中依 CN parity 保留 As1 原文待上游同步）。

## [42.19.0-1.2.0] - 2026-07-20

### Added

- **As1 42.19 新包同步**（2026-07-17 快照）：+5,263 鍵／0 刪／0 改，支援模組覆蓋持續擴充。

### Changed

- **全量深度潤色**（一簡對多繁 62 組字表掃描＋6.8 萬鍵逐句審讀，6,900+ 條修正）：誤譯修正（播放器→玩家、倍頻器→出現倍率、砍樹掉落果實、生成地點警察局）、漫畫台版正名（鏈鋸人、死亡筆記本、給不滅的你、殺手阿一、Re:從零開始的異世界生活、哥布林殺手外傳二：鍔鳴的太刀、鋼彈、頑皮豹、魔鬼終結者、阿達一族、瑪利歐）、迴圈→循環（音樂／槍機語境）、字形統一（櫃臺→櫃檯、妖后／王后→後、復雜→複雜、回覆→回復 Recovery 系、糖醋薑、狗娘養的）。
- **118 詞對全域台灣化**（2,076 鍵）：後備箱→後車廂、軟盤→軟碟片、斯巴魯→速霸陸、雅馬哈→山葉、伯萊塔→貝瑞塔、懲教署→矯正署、米德縣→米德郡、鱷梨／牛油果→酪梨、金槍魚→鮪魚、三文魚→鮭魚、蛋黃醬→美乃滋、芝士→起司、酸奶→優酪乳、槍支→槍枝、閾值→門檻值、超時→逾時、貨箱→貨斗、說唱→饒舌、氯菊酯→百滅寧、朗姆酒→蘭姆酒、金酒→琴酒、赤霞珠→卡本內蘇維濃等（葡萄酒／食材／車輛／軟體用語全面在地化）。
- **同步本體術語字典** 50+ 條規則（含語境分岔紀錄：「手柄」因本包 handle 把手語境 13 處不同步、「外掛」譯「模組」）。

### Fixed

- 規則誤傷防護實證修正：「縫合並包扎」lookbehind、「車輛外掛背包」保留、「有限制作」個案；「一起搶劫→一樁」量詞、「計過時→計時過」語序、電腦／右鍵選單／分頁術語（PZLinux／TABAS／TrueMusic 系 MOD）。

## [42.19.0-1.1.0] - 2026-07-17

### Added

- **原創翻譯層**（`sources/own_translations.json`）：補翻上游自帶英文但 As1 未收錄的 640 鍵——「更多特質描述」「Mixology 調酒」「更詳細的特質說明」三模組從掛名支援變實質全翻，並修復 `Sandbox_ProxInv` 等 raw key 顯示問題。繁簡各自採在地用語（如 三用電表/万用表、通寧水/汤力水）。
- 追蹤器支援 B41 `.txt` 翻譯格式抽取（extractor_schema=4）＋schema 演進靜默重建守門，463 個支援模組監看**全覆蓋**（零盲區）。
- 下架處理：新下架自動開 `[已下架]` issue、`removed_at` 紀錄、`SUPPORTED_MODS.md` 已下架清單（重新上架自動復活）。
- `SUPPORTED_MODS.md` 獨立支援清單：463 個模組全數附中文名稱與一行摘要。

### Changed

- 上游追蹤排程改為每日（原每週）；Workshop 描述加入姊妹作互連與 GitHub 支援清單／問題回報連結。
- 主分支更名 `main`。

### Fixed

- steamcmd 匿名下載兩大失敗模式：workshop manifest（ACF）毒化與大型物品逾時——原地重試＋清 ACF 續傳。
- script 抽取器誤抓 craftRecipe 內文數量指令；`.txt` 同檔重複鍵取後者；「語料為空」模組改建帶標記空基準（止住每日重抓）。

## [42.19.0-1.0.0] - 2026-07-16

初始版本（Workshop `3765907717`）。

### Added

- 移植如一漢化組（As1）「[B42]統一模組漢化」（Workshop `3556540080`）並轉為繁體中文，保留簡體中文雙語。
- 建立 split → build → verify → tracker 管線與專案骨架。
- 雙上游追蹤器（As1 包「待同步」+ 原始 MOD「可能過時」）。

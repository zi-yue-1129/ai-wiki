---
translation_reviewed: 2026-10-28
related:
  - theory/paradigms/online/contextual-bandits
  - theory/paradigms/supervised/trees-and-ensembles
  - society/ethics
aliases:
  - 零售、行銷與電子商務
  - Retail
  - E-commerce
---

# 零售、行銷與電子商務

零售是最早以大規模機器學習分析顧客資料的產業之一。推薦、需求預測、定價與廣告，如今塑造了大多數線上購物，而生成式工具也開始撰寫商品描述與行銷內容。本頁說明 AI 在銷售與行銷產品及服務中的應用。

## 概況

| 領域 | 例子 |
|---|---|
| 推薦 | 依瀏覽與購買紀錄推薦商品 |
| 需求預測 | 預測銷量，用以規劃庫存與物流 |
| 定價與促銷 | 設定價格與折扣，有時採動態調整 |
| 顧客留存 | 預測哪些顧客可能流失 |
| 廣告 | 決定把哪支廣告展示給哪位使用者 |
| 內容生成 | 起草商品描述、電子郵件與行銷文案 |

## 推薦與需求

以項目為基礎的協同過濾是早期且廣泛使用的方法。它從使用者評分矩陣中找出項目之間的關係，再推薦與顧客已喜歡的項目相關的商品（Sarwar 等人，2001）。亞馬遜的項目對項目系統是知名的產業案例（Linden 等人，2003）。Ferreira 等人（2016）分析了某線上零售商的需求預測與價格最佳化。

### 缺貨造成需求設限

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學圖" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/retail-stockout-demand-censoring-still.svg" width="640" data-motion-src="../../assets/concept-animations/retail-stockout-demand-censoring-motion.svg" data-still-src="../../assets/concept-animations/retail-stockout-demand-censoring-still.svg" alt="同一組假設需求與累積銷量起初重合；時間 3 時三件庫存售罄，銷量停在三件，而潛在需求達六件。">
</div>

*原創教學動畫，CC BY-SA 4.0。* 在不補貨、不替代商品且不接受欠貨訂單的單一商品期間，記錄銷量為潛在需求與期初庫存中的較小值。假設六筆需求依序到達，每個時間單位一筆，但庫存僅有三件。第三筆需求前兩條曲線重合，之後記錄銷量不再增加，虛線表示原本無法觀測的需求。銷售紀錄為三件時，無法辨別需求恰為三件或更多。Ferreira 等人（2016）在預測需求前估計歷史流失銷量；此圖呈現資料問題，不是其估計演算法或實測結果。[^retail-lost-sales]

在 MkDocs 網站使用 **播放／暫停**，窄螢幕可水平捲動。GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/retail-stockout-demand-censoring-still.svg)。

## 顧客流失

預測哪些顧客會離開，是標準的監督式學習問題。裝袋與提升分類樹是其中一組用於此問題的方法（Lemmens & Croux，2006）。留存優惠接著需要鎖定對象，這使預測與「誰能拿到折扣」的決策相連。

### 流失風險與增量留存效果

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="可水平捲動的教學圖" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/retail-retention-uplift-still.svg" width="640" data-motion-src="../../assets/concept-animations/retail-retention-uplift-motion.svg" data-still-src="../../assets/concept-animations/retail-retention-uplift-still.svg" alt="A 群未提供優惠與提供優惠的流失機率分別為 80% 和 75%，下降 5 個百分點；B 群為 40% 和 15%，下降 25 個百分點。">
</div>

*原創教學動畫，CC BY-SA 4.0。* 流失風險模型可以依未介入時離開的機率排序顧客；增益模型（uplift model）則估計發送留存優惠所造成的變化。此合成案例中，A 群未提供優惠及提供優惠時的流失機率分別為 80% 與 75%（下降 5 個百分點），B 群則為 40% 與 15%（下降 25 個百分點）。在群組規模、顧客價值及優惠成本相同的假設下，B 群每位鎖定對象的預期留存效益較高。動畫依序顯示兩種群組層級估計值，並非個人的時間軌跡或已訓練模型的預測。Ascarza（2018）以隨機化實地實驗研究介入效果的異質性；僅以觀察資料比較時，仍須具備因果識別假設。實際優惠決策也應考量成本、顧客價值與不確定性。[^retail-retention]

在 MkDocs 網站使用 **播放／暫停**，窄螢幕可水平捲動。GitHub 提供[靜態 SVG 預覽](../../assets/concept-animations/retail-retention-uplift-still.svg)。

## 服務與生成式 AI

Huang & Rust（2018）討論 AI 如何改變服務工作。生成式工具現在產出許多行銷文案，這引發了品牌語氣、揭露與品質控管的問題。

## 關鍵方法

有三種方法最為相關。每個都連結到解釋它的頁面。

- [決策樹與集成方法](../../theory/paradigms/supervised/trees-and-ensembles/index.md)：顧客流失預測與許多預測系統背後的模型。
- [情境式強盜](../../theory/paradigms/online/contextual-bandits/index.md)：選擇要展示哪個優惠或廣告，並隨結果即時學習。
- [評估與驗證](../../theory/paradigms/supervised/evaluation-and-validation/index.md)：透過對照實驗，檢驗推薦或價格調整是否真的提高銷量。

## 風險

- **操弄。**個人化定價與推力設計可能利用顧客，各國對揭露的規定也不同。
- **隱私。**行為資料是這些系統的核心，因此同意與保存政策很重要。
- **回饋循環。**推薦可能縮小顧客看到的內容範圍，減少探索。

公平性與消費者保護的議題見[倫理與公平性](../../society/ethics/index.md)。

## 未解問題

- 推薦帶來的銷量成長，有多少是系統造成的，而不是原本就會購買的顧客？
- 個人化定價應如何揭露與限制？
- 無力建置同等資料系統的小型零售商會怎樣？

## 參考文獻

### 開創性論文

- Sarwar, B. et al. (2001). Item-based Collaborative Filtering Recommendation Algorithms. *WWW10*. https://archives.iw3c2.org/www10/cdrom/papers/519/sdm2.html — 以項目對項目的方法，從使用者評分矩陣找出項目之間的關係，進而產生推薦。
- Linden, G., Smith, B. & York, J. (2003). Amazon.com recommendations: item-to-item collaborative filtering. *IEEE Internet Computing*. https://doi.org/10.1109/MIC.2003.1167344 — 描述亞馬遜網站所用的項目對項目推薦方法。
- Ferreira, K. J., Lee, B. H. A. & Simchi-Levi, D. (2016). Analytics for an Online Retailer: Demand Forecasting and Price Optimization. *Manufacturing & Service Operations Management* 18(1). https://doi.org/10.1287/msom.2015.0561 — 線上零售商的需求預測與價格最佳化。
- Lemmens, A. & Croux, C. (2006). Bagging and Boosting Classification Trees to Predict Churn. *Journal of Marketing Research* 43(2). https://doi.org/10.1509/jmkr.43.2.276 — 以裝袋與提升分類樹預測顧客流失。

- Ascarza, E. (2018). Retention Futility: Targeting High-Risk Customers Might be Ineffective. *Journal of Marketing Research* 55(1). https://doi.org/10.1509/jmr.16.0163 — 以隨機化實地實驗比較流失風險排序與介入反應排序的留存策略。

### 教科書與綜述

- Huang, M.-H. & Rust, R. T. (2018). Artificial Intelligence in Service. *Journal of Service Research* 21(2). https://doi.org/10.1177/1094670517752459 — 討論 AI 如何改變服務工作與服務業。

[^retail-lost-sales]: Ferreira、Lee 與 Simchi-Levi（2016），[Analytics for an Online Retailer](https://doi.org/10.1287/msom.2015.0561) — 流失銷量估計與需求預測。
[^retail-retention]: Ascarza（2018），[Retention Futility](https://doi.org/10.1509/jmr.16.0163) — 依介入效果異質性而非基線流失風險選擇對象。

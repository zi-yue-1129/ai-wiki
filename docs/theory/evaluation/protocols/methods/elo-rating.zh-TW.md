---
translation_reviewed: 2026-11-13
related:
  - engineering/evaluation
  - theory/evaluation/protocols/index.md
tags:
  - evaluation
  - protocols
  - statistics
---

# Elo 評分與競技場

Elo 評分與競技場從成對結果為系統排名：評審（人類或模型）從兩個答案中挑出較好的一個，每次勝負都會改變評分。評分模型是 Bradley-Terry 模型，它根據一方擊敗另一方的機率，估計每個系統的強度（Bradley & Terry, 1952）。Chatbot Arena 把這套方法用於開放式提示上的人類偏好（Chiang et al., 2024）。

## 程序

每一次比較記錄勝者或平手。強度的擬合目標，是讓預測的勝率與觀察到的結果相符；Elo 尺度只是呈現方式之一。系統通常隨機配對，有時也會偏重勢均力敵的比賽，以有效運用資料。信賴區間可由重抽樣比較結果得到，這是 [配對自助法](paired-bootstrap.md) 所述自助法的一個例子。

### 動態示意

<div tabindex="0" role="region" aria-label="可用鍵盤聚焦與水平捲動的 Elo 分數更新示意圖" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/elo-online-update-still.svg" data-motion-src="../../../../assets/concept-animations/elo-online-update-motion.svg" data-still-src="../../../../assets/concept-animations/elo-online-update-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Elo 線上更新示意：A 擊敗 B 後，A 的分數由 1500 升至 1532，B 降至 1468，A 下次的預期勝率從 0.5 上升到約 0.591。">
</div>

*原創連續教學動畫，CC BY-SA 4.0。網站可用播放／暫停按鈕及 Enter／Space 操作。此為**線上 Elo 更新的人工示例**：兩者初始分數均為 1500，預期得分 0.5，並設 K=64。A 贏得一次比較後，依 R′ = R + K(S − E)，A 更新為 1532、B 為 1468；下一次 A 的預期勝率為 1/(1+10^((1468−1532)/400)) ≈ 0.591。**所有數值皆非競技場實測。** 以 Bradley–Terry 模型重新擬合排名，以及用 Bootstrap 估計信賴區間，都是不同的估計程序；本圖不暗示所有競技場都採逐局 Elo 更新。[GitHub 靜態預覽](../../../../assets/concept-animations/elo-online-update-still.svg)。*

### 線上 Elo：順序相依性

<div role="region" tabindex="0" aria-label="可用鍵盤聚焦並水平捲動的教學圖" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/elo-order-sensitivity-still.svg" data-motion-src="../../../../assets/concept-animations/elo-order-sensitivity-motion.svg" data-still-src="../../../../assets/concept-animations/elo-order-sensitivity-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="A 的兩條評分軌跡由 1500 開始，先勝後敗的結果為 1494.2，先敗後勝則為 1505.8。">
</div>

兩個系統的初始評分皆為 1500，使用相同固定的 $K=64$。將相同的兩次非平手結果以相反順序輸入。A 首次勝出後，A 的評分為 1532、B 為 1468；A 下一次的預期得分約為 0.591。A 接著落敗，最終評分為 $1532-64(0.591)\approx1494.2$。反轉順序則得到約 1505.8。移動標記沿兩條評分軌跡前進；中間位置只是圖表插值，不代表額外的比賽。相對地，固定強度的普通批次 Bradley–Terry 似然函數使用相同的結果多重集合，不受排列順序影響。數值均為人工示意，並非競技場實測。網站可用播放／暫停按鈕（Enter／Space）；窄螢幕可水平捲動。

[GitHub 靜態預覽](../../../../assets/concept-animations/elo-order-sensitivity-still.svg) · [完整動態 SVG](../../../../assets/concept-animations/elo-order-sensitivity-motion.svg)。*原創教學圖，CC BY-SA 4.0。*

### Bradley–Terry：比較圖的連通性

<div role="region" tabindex="0" aria-label="可用鍵盤聚焦並水平捲動的教學圖" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/elo-comparison-connectivity-still.svg" data-motion-src="../../../../assets/concept-animations/elo-comparison-connectivity-motion.svg" data-still-src="../../../../assets/concept-animations/elo-comparison-connectivity-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="兩組不連通的比較對在 C、D 同時平移後仍維持組內勝率；虛線橋接表示可能新增的跨組比較。">
</div>

針對非平手比較，令 $P(i\text{ 擊敗 }j)=\sigma(\theta_i-\theta_j)$，其中 $\theta$ 為對數強度。若只有 A–B 與 C–D 的比較，對 C、D 同時加上相同偏移量，兩組的組內勝率不變。綠色標記由 (C,D)=(1,0) 移至 (3,2)，而 (A,B) 固定為 (1,0)。兩組已觀察比較對的預測機率皆維持約 0.731，但未觀察的跨組預測 $P(A\text{ 擊敗 }C)$ 由 0.500 變成 0.119。因此，不連通的資料無法識別組間相對偏移量。虛線橋接代表可能新增的比較，而非模型擬合結果；跨組觀測可提供關於相對偏移量的資訊。僅有連通性不保證未正則化的最大似然估計為有限值（仍可能出現完全分離）。以上均為人工示意，不是競技場實測。網站可用播放／暫停按鈕（Enter／Space）；窄螢幕可水平捲動。

[GitHub 靜態預覽](../../../../assets/concept-animations/elo-comparison-connectivity-still.svg) · [完整動態 SVG](../../../../assets/concept-animations/elo-comparison-connectivity-motion.svg)。*原創教學圖，CC BY-SA 4.0。*

### Bradley–Terry：完全分離

<div role="region" tabindex="0" aria-label="可用鍵盤聚焦並水平捲動的教學圖" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/elo-bt-separation-still.svg" data-motion-src="../../../../assets/concept-animations/elo-bt-separation-motion.svg" data-still-src="../../../../assets/concept-animations/elo-bt-separation-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="機率標記沿三勝與兩勝一敗的似然曲線移動；只有混合勝負曲線在三分之二處有內部最大值。">
</div>

對兩個系統，令 $p=\sigma(\theta_A-\theta_B)$。三次非平手比較的固定順序結果，其似然在三勝時為 $L(p)=p^3$，在兩勝一敗時為 $L(p)=p^2(1-p)$。藍色曲線持續增加，當 $p$ 趨近 1 時達到上確界（對數強度差趨近正無窮）；綠色曲線在 $p=2/3$ 有有限最大值，對應 $\theta_A-\theta_B=\log 2$。動畫掃描至 0.99 後重設，這是參數掃描而非最佳化軌跡。因此，即使只有兩個節點且比較圖連通，未正則化的最大似然估計也可能沒有有限解。加入正則化或適當的先驗會改變估計問題。 以上為人工示例，並非競技場實測。網站可用播放／暫停按鈕（Enter／Space）；窄螢幕可水平捲動。

[GitHub 靜態預覽](../../../../assets/concept-animations/elo-bt-separation-still.svg) · [完整動態 SVG](../../../../assets/concept-animations/elo-bt-separation-motion.svg). *原創教學圖, CC BY-SA 4.0.*

### 平手的報告方式：兩種分母

<div role="region" tabindex="0" aria-label="可用鍵盤聚焦並水平捲動的教學圖" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/elo-tie-denominator-still.svg" data-motion-src="../../../../assets/concept-animations/elo-tie-denominator-motion.svg" data-still-src="../../../../assets/concept-animations/elo-tie-denominator-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="固定兩勝一敗，依序加入零、三與九次平手。非平手勝率維持 66.7%，平手計半分的得分降至 54.2%。">
</div>

固定 $W=2$、$L=1$，並令平手數 $T=0,3,9$。只計非平手的勝率 $W/(W+L)$ 始終為 $2/3$；平手計半分的得分 $(W+T/2)/(W+L+T)$ 則由 66.7% 降至 58.3% 與 54.2%，隨平手增加而趨近 50%。上方堆疊長條表示結果比例，下方長條共用 0–100% 尺度。兩者是描述統計量，不是擬合的 Bradley–Terry 機率，也不是明確的平手機率模型。若所有比較均為平手，非平手勝率無定義。應明確報告分母與平手處理方式。 以上為人工示例，並非競技場實測。網站可用播放／暫停按鈕（Enter／Space）；窄螢幕可水平捲動。

[GitHub 靜態預覽](../../../../assets/concept-animations/elo-tie-denominator-still.svg) · [完整動態 SVG](../../../../assets/concept-animations/elo-tie-denominator-motion.svg). *原創教學圖, CC BY-SA 4.0.*

## 報告

報告比較次數、配對的抽樣方式、評分模型、信賴區間，以及平手的處理方式。排名相差很小的系統，通常在統計上無法區分，因此區間比順序更重要。

## 限制

- **提示組合。** 排名反映的是被抽樣的提示，未必符合真正重要的用途。
- **評審偏誤。** 若評審是模型，它們的偏誤會延續到排名中（Zheng et al., 2023）。
- **模型更新。** 系統組合與評分尺度不斷變動，使舊的評分難以比較。

## 相關

- [LLM 作為評審](llm-as-judge.md) 提供許多競技場所使用的判定。
- [評估協定概述](../index.md) 列出其他協定方法。

## 參考文獻

### 開創性論文

- Bradley, R. A. & Terry, M. E. (1952). *Rank Analysis of Incomplete Block Designs: I. The Method of Paired Comparisons*. Biometrika. https://doi.org/10.2307/2334029 — 介紹從成對結果為每個項目給定強度的模型。
- Chiang, W.-L. et al. (2024). *Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference*. arXiv. https://arxiv.org/abs/2403.04132 — 從眾包的成對偏好為語言模型排名。

### 文章與文件

- Zheng, L. et al. (2023). *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*. arXiv. https://arxiv.org/abs/2306.05685 — 比較以模型為基礎的評審與人類偏好，並報告其偏誤。

### 補充來源

- Liang, P. et al. (2022). *Holistic Evaluation of Language Models*. arXiv. https://arxiv.org/abs/2211.09110 — 跨情境與指標評估模型，揭露其取捨。
- Raji, I. D. & Bender, E. M. et al. (2021). *AI and the Everything in the Whole Wide World Benchmark*. arXiv. https://arxiv.org/abs/2111.15366 — 探討構念效度，以及由基準推出廣泛結論的限制。

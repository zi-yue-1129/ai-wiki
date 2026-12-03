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

# 配對自助法

配對自助法估計兩個方法之間差異的不確定性，方式是對兩個方法共同測試過的範例進行重抽樣。由於兩個方法共享每個範例，重抽樣能保留這種配對並考慮分數間的共變異數；相較於獨立重抽樣，差異區間可能較窄，也可能較寬（Efron, 1992）。

## 程序

若測試集有 n 個範例，就記錄每個方法在每個範例上的分數。以放回方式抽出 n 個範例，計算重抽樣上的平均分數差，重複很多次，通常至少 1,000 次。中間 95% 的差異即為區間。若區間不包含零，這個差異就不太可能只是由測試集中恰好出現哪些範例所造成。

### 動態示意

<div tabindex="0" role="region" aria-label="可用鍵盤聚焦與水平捲動的配對自助法示意圖" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/paired-bootstrap-resampling-still.svg" data-motion-src="../../../../assets/concept-animations/paired-bootstrap-resampling-motion.svg" data-still-src="../../../../assets/concept-animations/paired-bootstrap-resampling-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="配對自助法示意：五筆 A 減 B 差值以整筆成對資料重抽樣，第 4 筆在同一輪出現兩次。">
</div>

*原創連續教學動畫，CC BY-SA 4.0。網站可用播放／暫停按鈕及 Enter／Space 操作。青綠色與橘色標記**一同移動**，代表 A、B 在同一筆樣本上保持配對。這輪人工抽樣的原始索引為（4、2、4、1、5），差值為（+0.5、−0.1、+0.5、+0.3、−0.2），均值 +0.20；原始五筆資料的差值均值為 +0.14。重複第 4 筆表示**有放回抽樣**。**以上數值純屬教學設定，不是模型實測。** 單次重抽樣不能構成信賴區間，必須經多輪抽樣並指定區間方法；有群聚相依時應以獨立群集為單位抽樣。[GitHub 靜態預覽](../../../../assets/concept-animations/paired-bootstrap-resampling-still.svg)。*

## 適用時機

重抽樣的單位必須與資料的相依方式一致。同一對話中的多輪，或同一份文件的多個問題，並非獨立範例，應一起重抽樣。SciPy 的自助法實作提供了一般的重抽樣機制（SciPy contributors）。

### 群集重抽樣：保留相依結構

<div role="region" tabindex="0" aria-label="可用鍵盤聚焦並水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/paired-bootstrap-cluster-spread-still.svg" data-motion-src="../../../../assets/concept-animations/paired-bootstrap-cluster-spread-motion.svg" data-still-src="../../../../assets/concept-animations/paired-bootstrap-cluster-spread-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="兩群各兩筆配對差值，逐筆抽樣和整群抽樣的平均差值分布及標準差不同。">
</div>

兩個等大的獨立群集各有兩筆配對差值：A 為 (+1, +1)，B 為 (−1, −1)。逐筆重抽四次時可拆散群集；整群重抽兩次時每次保留兩筆差值，例如 A 被選兩次。圖中長條是完整重抽樣分布（橫軸為平均差值，縱軸 P 為機率），不是單次抽樣的直方圖。逐筆抽樣的五個機率為 (1, 4, 6, 4, 1)/16，整群抽樣在 −1、0、1 的機率為 (1, 2, 1)/4；標準差分別為 0.500 與約 0.707。**數值純屬示意，不是模型實測或可信的信賴區間。** 兩群的極小樣本不足以可靠推論；不等群大小時須先釐清估計目標與權重。 網站支援鍵盤播放／暫停（Enter／Space）；窄螢幕可水平捲動。

[GitHub 靜態預覽](../../../../assets/concept-animations/paired-bootstrap-cluster-spread-still.svg) · [完整動態 SVG](../../../../assets/concept-animations/paired-bootstrap-cluster-spread-motion.svg). *原創教學視覺, CC BY-SA 4.0.*

### 配對與共變異數：相同邊際分布、不同不確定性

<div role="region" tabindex="0" aria-label="可用鍵盤聚焦並水平捲動的教學動畫" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/paired-bootstrap-pairing-variance-still.svg" data-motion-src="../../../../assets/concept-animations/paired-bootstrap-pairing-variance-motion.svg" data-still-src="../../../../assets/concept-animations/paired-bootstrap-pairing-variance-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="相同邊際分數的同向與反向配對，產生不同的精確自助法分布。">
</div>

兩組人工資料中，各模型的分數皆為（0、1），平均差值皆為 0。同向配對的差值為（0、0），反向配對的差值為（−1、+1）。以放回方式抽取兩筆配對觀測，共有四種等機率有序抽樣：11、12、21、22。右側直方圖逐步累積抽樣計數，在平均差值 −1、0、+1 處分別得到（1、2、1），機率為（1/4、1/2、1/4）；左側四次抽樣的平均差值皆為 0。精確自助法標準差分別為 0 及 √(1/2) ≈ 0.707。一般而言，Var(A−B) = Var(A) + Var(B) − 2 Cov(A,B)，正共變異數可能使配對重抽樣的不確定性小於獨立抽樣，負共變異數則可能使其增加。這是兩組假想資料，不代表可以重新排列真實配對觀測；兩筆資料也不足以可靠推論。數值純屬示意，並非基準測試實測。 網站支援鍵盤播放／暫停（Enter／Space）；窄螢幕可水平捲動。

[GitHub 靜態預覽](../../../../assets/concept-animations/paired-bootstrap-pairing-variance-still.svg) · [完整動態 SVG](../../../../assets/concept-animations/paired-bootstrap-pairing-variance-motion.svg). *原創教學視覺, CC BY-SA 4.0.*

## 報告

說明重抽樣次數、重抽樣單位、信賴水準與區間的計算方法，例如百分位法或偏誤校正法。差異應與區間一併報告，而不只是兩個分數。

## 限制

- **只涵蓋測試集的變異。** 自助法捕捉的是測試了哪些範例造成的變異，不包括訓練過程的變異。當主張依賴於此時，應以多個種子重複訓練。
- **樣本小。** 範例很少時，區間本身也不可靠。
- **相依性。** 忽略資料中的分群會使區間過窄。

## 相關

- [評估協定概述](../index.md) 說明為何必須報告不確定性。
- [交叉驗證](cross-validation.md) 從不同切分取得重複估計。

## 參考文獻

### 開創性論文

- Efron, B. (1992). *Bootstrap Methods: Another Look at the Jackknife*. In *Breakthroughs in Statistics*, Vol. 1. Springer. https://doi.org/10.1007/978-1-4612-4380-9_41 — 將自助法介紹為估計不確定性的一般方法，為 1979 年論文的重印。

### 文章與文件

- SciPy contributors. *scipy.stats.bootstrap*. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html — 描述自助法信賴區間與配對觀測的重抽樣選項。
- Recht, B. et al. (2019). *Do ImageNet Classifiers Generalize to ImageNet?* arXiv. https://arxiv.org/abs/1902.10811 — 顯示重新蒐集的測試集能揭露模型對原始蒐集方式的適配程度。

### 補充來源

- Liang, P. et al. (2022). *Holistic Evaluation of Language Models*. arXiv. https://arxiv.org/abs/2211.09110 — 跨情境與指標評估模型，因此差異需要區間。
- Raji, I. D. & Bender, E. M. et al. (2021). *AI and the Everything in the Whole Wide World Benchmark*. arXiv. https://arxiv.org/abs/2111.15366 — 探討構念效度，以及由基準推出廣泛結論的限制。

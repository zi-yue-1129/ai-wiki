---
translation_reviewed: 2026-11-04
---

# 可微分歸納邏輯程式設計

可微分歸納邏輯程式設計（∂ILP）透過以可微分的前向推理程序取代規則上的離散搜尋，從範例中學習邏輯規則，使規則能以梯度下降擬合。本頁是[神經符號 AI](index.md)的一部分。

## 概述

歸納邏輯程式設計（ILP）在背景知識之下，學習能解釋正例、排除反例的一組邏輯規則。傳統 ILP 在離散的規則上搜尋，這個搜尋是組合式的，而且對雜訊敏感，因為一個錯誤的範例就可能排除正確的規則。Evans 與 Grefenstette（2018）放寬了這個搜尋。原始方法對完整候選子句的配對配置權重，並以可微分方式計算其衍生結論。學成後可從權重讀出子句配對。

## 關鍵概念

- **歸納邏輯程式設計**：在背景知識之下，學習能解釋範例的規則。
- **前向推理**：反覆把規則套用到已知事實上，以導出新事實。
- **軟性子句配對選擇**：對每個內涵述詞的配對 logit 矩陣執行聯合 softmax，取得候選子句配對的權重。
- **模板**：限制允許的子句形狀，據此產生完整候選子句。

## 運作方式

此程序可概括為五個步驟。確切的表述請見原論文。

1. **模板**。對每個內涵述詞，根據兩個規則模板產生候選子句。
2. **軟性選擇**。對這兩組候選子句的笛卡兒積執行聯合 softmax，正規化配對 logit。
3. **可微分前向推理**。由目前的真值向量計算各子句的結論，在每個子句配對內逐元素取最大值，再依聯合權重混合配對輸出；以機率和合併衍生結論與上一輪真值，執行固定步數。
4. **訓練**。以交叉熵比較衍生真值和標籤，透過反向傳播調整 logit。
5. **抽取**。檢視權重最高的完整子句配對；離散抽取未必保留軟性預測。原始方法不要求溫度退火。

### 聯合子句配對混合

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ilp-clause-pair-mixture-still.svg" data-still-src="../../../../assets/concept-animations/ilp-clause-pair-mixture-still.svg" data-motion-src="../../../../assets/concept-animations/ilp-clause-pair-mixture-motion.svg" alt="四組子句配對先取兩個子句輸出的最大值，再乘上聯合 softmax 權重，最後加總為 0.72。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

MkDocs 網站可透過滑鼠或鍵盤使用**播放／暫停**；窄螢幕可聚焦圖表並水平捲動。減少動態效果模式與 GitHub 使用完整靜態圖。 [靜態預覽](../../../../assets/concept-animations/ilp-clause-pair-mixture-still.svg). 原創圖示，**CC BY-SA 4.0**.

對單一基底化結論原子，假設兩組候選子句輸出分別為 $(0.2,0.8)$ 與 $(0.4,0.6)$。依 Evans 與 Grefenstette（2018，第 4.3–4.4 節），每組配對先對兩個子句的結論逐元素取最大值。聯合 softmax 權重以列優先順序排列為 $(0.1,0.2,0.3,0.4)$，可由 logit $\log(1),\log(2),\log(3),\log(4)$ 得到。

$$
b_t=0.1(0.4)+0.2(0.6)+0.3(0.8)+0.4(0.8)=0.72.
$$

動畫先逐一呈現四項加權貢獻，再將其加總。這並非獨立選擇述詞位置，而是在完整子句配對上正規化。所有數值皆為示意，非模型實測結果。

### 合併連續推理步驟的真值

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ilp-valuation-amalgamation-still.svg" data-still-src="../../../../assets/concept-animations/ilp-valuation-amalgamation-still.svg" data-motion-src="../../../../assets/concept-animations/ilp-valuation-amalgamation-motion.svg" alt="固定衍生結論為 0.5 時，機率和使真值從 0 依序增加至 0.5、0.75、0.875，而最大值在第一步後維持 0.5。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

MkDocs 網站可透過滑鼠或鍵盤使用**播放／暫停**；窄螢幕可聚焦圖表並水平捲動。減少動態效果模式與 GitHub 使用完整靜態圖。 [靜態預覽](../../../../assets/concept-animations/ilp-valuation-amalgamation-still.svg). 原創圖示，**CC BY-SA 4.0**.

對單一原子，令前一輪真值為 $a_t$、衍生結論為 $b_t$，原始推理更新式為（第 4.4 節）

$$
a_{t+1}=a_t+b_t-a_tb_t.
$$

設定 $a_0=0$、固定 $b_t=0.5$，序列為 $0,0.5,0.75,0.875$；若改用最大值更新，則為 $0,0.5,0.5,0.5$。機率和允許重複的軟性結論累積，而最大值具冪等性。機率和的局部偏導數為 $1-b_t$ 與 $1-a_t$，在區間內部皆非零；實際參數梯度仍取決於 $b_t$ 的計算方式。重複結論不一定是獨立證據，真值也不是校準後的後驗機率。此固定結論算例只隔離更新運算，非模型實測訓練或推理軌跡。

### 基底化子句的結論計算

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ilp-grounding-max-product-still.svg" data-still-src="../../../../assets/concept-animations/ilp-grounding-max-product-still.svg" data-motion-src="../../../../assets/concept-animations/ilp-grounding-max-product-motion.svg" alt="三種基底化的乘積依序為 0.40、0.54、0.18，最後取最大值 0.54。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

MkDocs 網站可使用滑鼠或鍵盤播放／暫停，窄螢幕可聚焦並水平捲動圖表。減少動態效果模式與 GitHub 使用靜態圖。 [靜態預覽](../../../../assets/concept-animations/ilp-grounding-max-product-still.svg). 原創圖示, **CC BY-SA 4.0**.

考慮規則 $r(X,Y)\leftarrow p(X,Z),q(Z,Y)$ 與基底化結論 $r(a,b)$。Evans 與 Grefenstette（2018，第 4.5 節）利用預先建立的索引張量，擷取每種合法基底化的兩個子句本體原子真值，相乘後對基底化取最大值。假設 $Z=u,v,w$ 的乘積分別為 $0.8(0.5)=0.40$、$0.6(0.9)=0.54$、$0.9(0.2)=0.18$，且其他合法基底化的乘積皆為零。子句結論為 $0.54$，而非各乘積的總和。動畫逐一延伸乘積長條，再顯示最大值。索引建立是離散運算；乘積與最大值則作用於連續真值（最大值在平手處通常不可微）。數值為示意，非實測結果。

### 聯合子句配對權重的梯度

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ilp-pair-logit-gradient-still.svg" data-still-src="../../../../assets/concept-animations/ilp-pair-logit-gradient-still.svg" data-motion-src="../../../../assets/concept-animations/ilp-pair-logit-gradient-motion.svg" alt="四組子句配對的 logit 偏導數分別為負 0.032、負 0.024、正 0.024、正 0.032。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

MkDocs 網站可使用滑鼠或鍵盤播放／暫停，窄螢幕可聚焦並水平捲動圖表。減少動態效果模式與 GitHub 使用靜態圖。 [靜態預覽](../../../../assets/concept-animations/ilp-pair-logit-gradient-still.svg). 原創圖示, **CC BY-SA 4.0**.

固定四組子句配對的結論 $G_i$，令 $w_i=\operatorname{softmax}(W)_i$、$b=\sum_i w_iG_i$。對原論文第 4.3–4.4 節的混合運算微分可得

$
\frac{\partial b}{\partial W_i}=w_i(G_i-b).
$

沿用前述混合值 $b=0.72$，四項偏導數分別為 $(-0.032,-0.024,0.024,0.032)$。動畫從零點朝相反方向延伸正負長條。偏導數總和為零，因為所有 logit 同時加上相同常數不會改變 softmax。這些是結論的局部偏導數，而非損失梯度；後者還需乘上下游損失的偏導數，並考慮多步推理中經由真值傳遞的其他路徑。數值皆為示意，非訓練實測結果。

### 遞迴推理與有限步數

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ilp-recursive-horizon-still.svg" data-still-src="../../../../assets/concept-animations/ilp-recursive-horizon-still.svg" data-motion-src="../../../../assets/concept-animations/ilp-recursive-horizon-motion.svg" alt="從 a 的初始真值出發，三次同步更新依序推導 b、c、d；先前成立的原子維持為真。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

MkDocs 網站可使用滑鼠或鍵盤播放／暫停；窄螢幕可聚焦圖表並水平捲動。減少動態效果模式與 GitHub 使用完整靜態圖。 [靜態預覽](../../../../assets/concept-animations/ilp-recursive-horizon-still.svg). 原創圖示, **CC BY-SA 4.0**.

考慮固定遞迴規則 $\operatorname{reach}(Y)\leftarrow\operatorname{reach}(X),\operatorname{edge}(X,Y)$，且二元背景邊僅有 $a\to b\to c\to d$。從種子 $\operatorname{reach}(a)=1$ 已推導完成的時刻開始計步，其餘 reach 真值為零。為隔離 Evans 與 Grefenstette（2018，第 4.4 節）的遞迴更新，令選中的遞迴子句權重為 1，基礎子句只提供種子。單位權重代表離散選擇或 softmax 的極限，而非有限 logit 所得的 softmax。

每次同步更新都使用上一輪真值計算子句結論，再以機率和合併舊真值。二元特例即為一般單調前向推理。依 $(a,b,c,d)$ 排列的真值序列為 $(1,0,0,0)$、$(1,1,0,0)$、$(1,1,1,0)$、$(1,1,1,1)$。移動圓點標示新成立的推導，非實際物理訊號；其餘先前為真的原子仍被保留。若只再執行兩步，最後一個原子仍為假，本例需要三步才成立。這展示有限推理步數的影響，並不表示所有遞迴程式皆須逐一走訪每條圖邊。數值皆為示意。

### 軟性推理與離散規則抽取的差異

<div role="region" tabindex="0" aria-label="可水平捲動的概念圖" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ilp-extraction-gap-still.svg" data-still-src="../../../../assets/concept-animations/ilp-extraction-gap-still.svg" data-motion-src="../../../../assets/concept-animations/ilp-extraction-gap-motion.svg" alt="兩組子句配對權重為 0.6 與 0.4，軟性結論為 (0.6, 0.4)；僅保留最高權重的 P1 時則為 (1, 0)。" width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

MkDocs 網站可使用滑鼠或鍵盤播放／暫停；窄螢幕可聚焦圖表並水平捲動。減少動態效果模式與 GitHub 使用完整靜態圖。 [靜態預覽](../../../../assets/concept-animations/ilp-extraction-gap-still.svg). 原創圖示, **CC BY-SA 4.0**.

對某述詞的兩組候選子句配對，假設在固定真值向量下，兩個基底化結論原子 $p(a)$、$p(b)$ 的配對結論分別為 $G_1=(1,0)$ 與 $G_2=(0,1)$。聯合權重為 $0.6$、$0.4$ 時，混合結論為

$
b=0.6G_1+0.4G_2=(0.6,0.4).
$

若僅保留權重最高的配對，則得到 $G_1=(1,0)$。動畫先延伸軟性輸出的長條，再框選最高權重配對並呈現其輸出；長條增長只是視覺化呈現，並非額外推理步驟。若兩個結論原子的舊真值皆為零，這些輸出也就是下一輪真值。此反例由第 4.3–4.4 節的混合運算構造，非模型實測的規則抽取失敗案例。檢視最高權重配對有助於取得可讀規則，但其預測與表現須與軟性模型分開評估。

## 主要方法

- [馬可夫邏輯網路](markov-logic-networks.md)：為給定公式附上權重，並定義可能世界上的機率分布。公式是預先提供的，而非從範例中學得。
- [邏輯張量網路](logic-tensor-networks.md)：訓練落地以滿足事先給定的公理。∂ILP 則是學習規則本身。

## 與其他頁面的連結

- [知識圖譜](../knowledge-graphs/index.md)：在關係上學得的規則可用於補全圖譜。
- [神經符號 AI](index.md)提供把規則與學習結合的較廣脈絡。
- Garcez 與 Lamb（2023）討論神經模型的規則抽取，這是讓學得行為明確化的相關問題。

## 應用

- **關係學習**：從有雜訊的範例中學習關係上的規則，這是論文所評估的設定。
- **可解釋模型**：學得的規則可由人檢查與修正。
- **結合規則的神經感知**：把學得的感知模型與明確的規則結合，如神經符號綜述所述。

## 開放問題

- 模板仍由人工選擇，如何學習使用哪些模板是未解問題。
- 候選規則的數量隨述詞與常數增加而快速成長，限制了擴展性。
- 訓練時的軟性語意可能產生不完全成立的規則，而使其離散化的步驟可能改變其行為。

## 參考文獻

### 奠基性論文

- Evans, R. & Grefenstette, E. (2018). Learning explanatory rules from noisy data. *Journal of Artificial Intelligence Research* 61, 1–64. https://doi.org/10.1613/jair.5714 — 提出 ∂ILP，一種從有雜訊範例中學習規則的可微分方法。
- Manhaeve, R., Dumančić, S., Kimmig, A., Demeester, T. & De Raedt, L. (2018). DeepProbLog: neural probabilistic logic programming. arXiv:1805.10872. https://arxiv.org/abs/1805.10872 — 把神經述詞與機率邏輯程式語言結合，是結合規則與學習的另一種做法。
- Dong, H., Mao, J., Lin, T., Wang, C., Li, L. & Zhou, D. (2019). Neural logic machines. arXiv:1904.11694. https://arxiv.org/abs/1904.11694 — 以執行邏輯運算的神經模組學習關係規則。

### 綜述與教科書

- Garcez, A. d'A. & Lamb, L. C. (2023). Neurosymbolic AI: the 3rd wave. *Artificial Intelligence Review* 56(11), 12387–12406. https://doi.org/10.1007/s10462-023-10448-w — 神經符號系統中的規則學習與規則抽取綜述。
- Besold, T. R., d'Avila Garcez, A. S. & Bader, S. (2017). *Neural-Symbolic Learning and Reasoning: A Survey and Interpretation*. arXiv:1711.03902. https://arxiv.org/abs/1711.03902 — 綜述神經符號學習，包括規則歸納。

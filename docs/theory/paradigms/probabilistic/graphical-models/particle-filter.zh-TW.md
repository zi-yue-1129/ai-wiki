---
translation_reviewed: 2026-11-15
---

# 粒子濾波器

粒子濾波器（Particle filter）使用一群帶有權重的樣本近似序列貝氏濾波分布。與以單一高斯分布表示信念的[卡爾曼濾波器](kalman-filter.md)不同，粒子濾波可處理非高斯乃至多峰後驗，但會受到有限樣本誤差影響。經典的 Bootstrap filter／抽樣重要性重採樣（SIR）版本由 [Gordon 等人（1993）](https://doi.org/10.1049/ip-f-2.1993.0015)提出。

## 核心概念

對具有狀態轉移 $p(x_t\mid x_{t-1})$ 及觀測概似 $p(y_t\mid x_t)$ 的狀態空間模型，貝氏濾波先由前一時刻後驗預測，再利用最新量測更新權重。粒子近似可寫為：

$$
p(x_t\mid y_{1:t})\approx\sum_{i=1}^{N}w_t^{(i)}\delta(x_t-x_t^{(i)}),\qquad \sum_iw_t^{(i)}=1.
$$

對 Bootstrap proposal，每個粒子由轉移模型抽出，其未正規化的重要性權重就是觀測概似：

$$
\tilde w_t^{(i)}=p(y_t\mid x_t^{(i)}),\qquad
w_t^{(i)}=\frac{\tilde w_t^{(i)}}{\sum_j\tilde w_t^{(j)}}.
$$

接著進行**重採樣**：依權重比例選取祖先粒子，產生權重相等的新粒子群。重採樣不會憑空增加後驗資訊，只是重新分配有限的計算資源，保留更可能的狀態。

## 教學動畫：觀測加權與祖先重採樣

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="示意圖，可用左右方向鍵水平捲動">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-weight-resampling-still.svg" data-motion-src="../../../../assets/concept-animations/particle-weight-resampling-motion.svg" data-still-src="../../../../assets/concept-animations/particle-weight-resampling-still.svg" alt="粒子概似加權與系統性重採樣的祖先選擇" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*原創教學動畫，CC BY-SA 4.0。* [GitHub 可讀的最終靜態圖](../../../../assets/concept-animations/particle-weight-resampling-still.svg)。MkDocs 網站提供**播放／暫停**與鍵盤操作，偏好減少動態效果時顯示靜態粒子群；窄螢幕請水平捲動。

十個**人工設定**的一維預測粒子狀態為：

$$
x=(1.0,2.1,2.9,3.7,4.4,5.3,6.1,6.6,7.4,8.8).
$$

假設觀測 $y=6.6$、概似

$$
p(y\mid x)\propto\exp(-(x-y)^2/(2\cdot1.3^2))。
$$

將各粒子的概似值正規化後，得到圖中的權重長條。以固定起始偏移量執行**系統性重採樣**，門檻 $(0.045,0.145,\ldots,0.945)$ 選出**從 0 開始編號的祖先索引** $(4,5,6,6,6,7,7,8,8,9)$。

動畫把每個被選中的後代，由祖先所在位置移往下方；為了看清重複粒子，圖中加上一點水平位移，**純粹是畫面錯開，不是程序雜訊或粒子突變**。所有數值與抽樣結果都只是教學示意，**不代表實際觀測、實測後驗或模型運算軌跡**。

## 教學動畫：反覆重採樣造成的祖先譜系退化

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="教學圖；使用左右方向鍵捲動">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-ancestry-collapse-still.svg" data-motion-src="../../../../assets/concept-animations/particle-ancestry-collapse-motion.svg" data-still-src="../../../../assets/concept-animations/particle-ancestry-collapse-still.svg" width="640" height="360" alt="每欄四顆粒子以初始祖先標記；即使等權重，不同初始祖先數仍由四降為一。" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*原創 12 秒教學 SVG 動畫，CC BY-SA 4.0。* [GitHub 靜態預覽](../../../../assets/concept-animations/particle-ancestry-collapse-still.svg)。MkDocs 提供**播放／暫停**（Tab 與 Enter／空白鍵），減少動態效果偏好使用靜態回退。窄螢幕可聚焦圖形後按左右方向鍵水平捲動。

權重式 ESS 衡量的是**目前權重**的集中程度，而非祖先軌跡的多樣性。考慮四顆初始等權重粒子，標記為 A、B、C、D。連續三輪重採樣採用固定的零起始父節點索引 $(0,0,2,2)$、$(0,1,1,3)$ 與 $(1,1,2,2)$，每組索引皆指向前一欄。

逐步延伸的連線代表選出的父子關係。四欄繼承的初始祖先標記依序為 ABCD、AACC、AAAC、AAAA，不同初始祖先數為 $4,2,2,1$。然而重採樣後權重皆為 $w_i=1/4$，權重式 ESS 始終為 $1/\sum_i w_i^2=4$，初始等權重欄亦然。

反覆選取可能淘汰祖先軌跡，對軌跡平滑尤其重要。後續狀態轉移的雜訊可增加目前狀態的分散程度，卻無法在此固定譜系中恢復已淘汰的祖先路徑。縱向位置並非物理狀態；父節點索引只是可能選取結果的人工算例，並非實測退化率，也不代表每次重採樣必然退化（Kitagawa, 1996；Arulampalam 等人，2002）。

## 教學動畫：兩種重採樣方法的子代數變異數

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="教學圖；使用左右方向鍵水平捲動">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-resampling-count-variance-still.svg" data-motion-src="../../../../assets/concept-animations/particle-resampling-count-variance-motion.svg" data-still-src="../../../../assets/concept-animations/particle-resampling-count-variance-still.svg" width="640" height="360" alt="精確機率質量逐步累積至多項式與系統性重採樣的子代數直方圖；兩者期望數皆為 1.5，但變異數不同。" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*原創 10 秒教學 SVG 動畫，CC BY-SA 4.0。* [GitHub 可讀靜態預覽](../../../../assets/concept-animations/particle-resampling-count-variance-still.svg)。MkDocs 提供播放／暫停（Tab、Enter 或空白鍵），減少動態效果偏好使用靜態回退。窄螢幕可聚焦圖形並以方向鍵水平捲動。

令兩顆粒子 A、B 的正規化權重為 $(3/4,1/4)$，重採樣得到兩顆子代。令 $K$ 為 A 的複製數。多項式重採樣的兩次抽取相互獨立，因此 $K\sim\mathrm{Binomial}(2,3/4)$。

以 A、B 為順序的系統性重採樣使用單一隨機位移 $U\sim\mathrm{Uniform}[0,1/2)$，門檻為 $U,U+1/2$。第一個門檻必定選到 A；第二個在 $U<1/4$ 時選到 A，否則選到 B。因此複製數 $0,1,2$ 的精確機率質量為：

| 方法 | 0 | 1 | 2 | 變異數 |
| --- | ---: | ---: | ---: | ---: |
| 多項式 | 1/16 | 6/16 | 9/16 | 3/8 |
| 系統性 | 0 | 1/2 | 1/2 | 1/4 |

兩種方法均有 $\mathbb E[K]=3/2$。藍色長條累積四種有序結果 BB、BA、AB、AA；青綠色長條累積兩個位移區間的機率質量。中間長條是尚未完整正規化的累積機率質量，不是變動中的粒子權重或後驗分布。這是精確的有限合成算例，不是演算法實測效能，也不代表任意測試函數及粒子排列皆有相同的變異數排序。

## 教學動畫：Bootstrap 與觀測適應提議分布

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="教學圖；使用左右方向鍵水平捲動">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-adapted-proposal-still.svg" data-motion-src="../../../../assets/concept-animations/particle-adapted-proposal-motion.svg" data-still-src="../../../../assets/concept-animations/particle-adapted-proposal-still.svg" width="640" height="360" alt="兩種提議分布對 A、B 兩個狀態產生不同或相等的重要性權重，但重建相同的未正規化目標機率質量。" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*原創 10 秒教學 SVG 動畫，CC BY-SA 4.0。* [GitHub 靜態預覽](../../../../assets/concept-animations/particle-adapted-proposal-still.svg)。MkDocs 提供播放／暫停（Tab 聚焦，Enter 或空白鍵操作），減少動態效果偏好使用靜態回退。窄螢幕可聚焦圖形並以方向鍵水平捲動。

固定一個祖先粒子，假設兩狀態轉移機率為 $p=(0.8,0.2)$，給定觀測的概似為 $\ell=(0.25,1)$。未正規化目標機率質量為 $p\ell=(0.2,0.2)$，因此條件後驗為 $(0.5,0.5)$。若提議分布 $q$ 的支撐包含兩個狀態，增量重要性權重為

$$
w(x)=\frac{p(x\mid x_{t-1})p(y_t\mid x)}{q(x\mid x_{t-1},y_t)}.
$$

Bootstrap 提議 $q=p$ 的權重為 $(0.25,1)$；完全適應的條件提議 $q=p\ell/\sum_x p(x)\ell(x)$ 則產生固定權重 $(0.4,0.4)$。兩列的提議機率質量乘上權重，都重建相同的未正規化目標質量。動畫依序揭露權重與乘積；中間長條長度僅為視覺內插，不代表反覆抽樣。

在各自的提議分布下，增量權重的期望值皆為 0.4，Bootstrap 的變異數為 0.09，適應提議則為零。這是固定單一祖先條件下的精確有限算例；不同祖先仍可能具有不同的預測概似，且適應條件提議未必容易抽樣。條件增量權重相等不代表整體粒子濾波誤差為零。這些為示意數值，非實測效能（Arulampalam et al., 2002；Doucet, 2006）。

## 互動計算：概似、ESS 與系統性重採樣

調整人工**觀測值** $y$、概似標準差 $\sigma$，以及系統性重採樣偏移量 $u_0\in[0,0.1)$。逐步檢視預測樣本、概似權重、累積權重及所選後代。介面在重採樣前計算 $\mathrm{ESS}=1/\sum_i w_i^2$。改變 $u_0$ 可能改變祖先選擇，**卻不會改變正規化的重要性權重**；重複出現的後代只是複製祖先，並未加入新的轉移或雜訊。

**新增計算視覺：用累積權重反函數找出祖先。** 第二張 SVG 將 $[0,1]$ 切成寬度等於各粒子權重 $w_i$ 的區間，再以 $u_j=u_0+j/10$ 畫出十條等距門檻；每個門檻落入的累積區間決定祖先索引，第四階段才顯示選擇結果。調整 $u_0$ 只會移動門檻，不改變區間寬度或**重採樣前** ESS。下方 GitHub 回退圖使用人工預設值，並非實測重採樣效能。

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="示意圖，可用左右方向鍵水平捲動">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-cdf-thresholds-still.svg" alt="系統性重採樣門檻與粒子累積權重區間的 GitHub 靜態預覽" style="width:700px;min-width:700px;max-width:none;height:auto">
</div>

**預期與實際後代份額。** 第三張即時計算 SVG 比較 $Nw_i$ 與系統性重採樣**實際選出的整數祖先複本數**。藍色份額在加權階段顯示，橘色實際份額只在最後的重採樣階段出現。調整偏移量可能改變複本數與保留的祖先種類，卻不會改變權重或**重採樣前** ESS。兩種份額的總數都為 10；這些值不是模型實測或重複試驗的統計。

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="示意圖，可用左右方向鍵水平捲動">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-offspring-still.svg" alt="系統性重採樣下預期重要性權重後代份額與實際祖先複本" style="width:700px;min-width:700px;max-width:none;height:auto">
</div>

**新增互動計算：重採樣造成的平均值位移。** 第四張同步 SVG 比較重採樣前的加權平均值 $\bar x_w=\sum_iw_ix_i$ 與抽得後代的等權平均值 $\bar x_r=N^{-1}\sum_jx_{a_j}$。改變系統性偏移量可能改變這個**有限樣本有號差值**，卻不會改變原始權重或重採樣前 ESS。後代標記只在最後的重採樣階段出現。此確定性人工範例**不能視為濾波準確度提升或實測不確定性**。

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="示意圖，可用左右方向鍵水平捲動">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-mean-shift-still.svg" alt="粒子重採樣前的加權平均值與後代等權平均值在共同狀態軸上的比較" style="width:700px;min-width:700px;max-width:none;height:auto">
</div>

**新增互動計算：累積後代數與期望質量的偏差。** 系統性重採樣使用等間距門檻；新圖對每個祖先邊界 $i$ 重新計算「實際累積複本數」減去「依權重預期的累積後代數」：

$$
D_i=\sum_{j=1}^{i}N_j-N\sum_{j=1}^{i}w_j,\qquad |D_i|<1 \quad (u_0\in[0,1/N),\;i=1,\dots,N).
$$

這個嚴格界限來自同一個隨機平移的等間距門檻序列，**不是**假設各祖先獨立抽樣；它限制的是各個**累積前綴**的偏差，不表示每個祖先的絕對誤差總和小於一。只有重採樣階段才揭露偏差軌跡；調整 $u_0$ 可改變實際複本數，卻不改變原始權重與期望值。十粒子均屬可重現的人工教學數值，非效能實測。

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="示意圖，可用左右方向鍵水平捲動">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-systematic-discrepancy-still.svg" alt="系統性重採樣的累積實際後代數減去期望質量：GitHub 靜態回退預覽" style="width:700px;min-width:700px;max-width:none;height:auto">
</div>

**新增敏感度實驗：概似寬度如何影響權重退化。** 第五張計算 SVG 固定十個人工預測粒子位置與目前設定的觀測值 $y$，將概似標準差 $\sigma$ 從 $0.4$ 掃描至 $3.0$。每個位置都重新計算

$$
w_i(\sigma)\propto\exp(-(x_i-y)^2/(2\sigma^2))
$$

 與

$$
\mathrm{ESS}(\sigma)=1/\sum_iw_i(\sigma)^2；
$$

橘色點標出滑桿目前設定的寬度。當概似變窄，權重會集中，ESS 通常較低；在此固定粒子的一維高斯示例中，ESS 隨 $\sigma$ 增加而非遞減。曲線只在**概似加權後**出現，不依賴重採樣偏移 $u_0$。這是確定性的參數敏感度掃描，**不是濾波準確率或蒙地卡羅收斂的實測曲線**。

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="示意圖，可用左右方向鍵水平捲動">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-ess-sensitivity-still.svg" alt="固定人工粒子下概似標準差對重採樣前 ESS 的敏感度及目前滑桿位置" style="width:700px;min-width:700px;max-width:none;height:auto">
</div>

<div class="bayesian-filter-lab" data-lab="particle" data-lang="zh"><p class="bayesian-filter-fallback">互動數值實驗需要 JavaScript；上方靜態預覽與手算範例仍可閱讀。</p></div>

十個位置與觀測均屬於**人工教學數值**，不是實際估計結果。每個步驟是同一次更新的展示階段，不代表額外執行濾波迭代。

## 解讀與限制

- 高權重粒子在這次重採樣實例中得到更多後代；低權重祖先可能消失。整體分布仍是近似而非精確後驗。
- 常用有效樣本數 $\mathrm{ESS}=1/\sum_i(w_t^{(i)})^2$ 判斷是否需要重採樣；每一步都重採樣可能加重樣本貧化。
- 粒子數太少或初始覆蓋不佳，可能完全錯過重要分布模式；增加粒子數則提高運算成本。
- 重採樣之後，**下一次預測**才會根據轉移核產生新粒子。重採樣本身是有放回的選擇，不是擴散步驟。
- 當觀測比轉移模型提供更尖銳的限制時，Bootstrap proposal 的效率可能不佳；可考慮其他提議分布或輔助粒子濾波器。

## 參考文獻

### 奠基性論文

- Gordon, N. J., Salmond, D. J. & Smith, A. F. M. (1993). *Novel approach to nonlinear/non-Gaussian Bayesian state estimation*. IEE Proceedings F. https://doi.org/10.1049/ip-f-2.1993.0015 — 提出 Bootstrap 粒子濾波。
- Kitagawa, G. (1996). *Monte Carlo Filter and Smoother for Non-Gaussian Nonlinear State Space Models*. Journal of Computational and Graphical Statistics. https://doi.org/10.1080/10618600.1996.10474692 — 以蒙地卡羅方法進行非線性系統的濾波與平滑。

### 綜述與教科書

- Arulampalam, M. S., Maskell, S., Gordon, N. & Clapp, T. (2002). *A Tutorial on Particle Filters for Online Nonlinear/Non-Gaussian Bayesian Tracking*. IEEE Transactions on Signal Processing. https://doi.org/10.1109/78.978374 — 說明 SIS、SIR、退化現象與實務變體。
- Doucet, A. (2006). *Sequential Monte Carlo Methods*. Encyclopedia of Statistical Sciences. https://doi.org/10.1002/0471667196.ess5089 — 回顧序列重要性抽樣與重採樣。
- Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. https://github.com/probml/pml-book — 貝氏濾波與推論的入門教材。

此處概似直接作為未正規化權重，假設上一輪已重採樣為等權重；否則需再乘以上一輪權重。系統性重採樣採半開區間，選擇第一個嚴格大於閾值的累積權重，不加入人為容差。

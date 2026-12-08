---
related:
- theory/paradigms/transfer/fine-tuning-and-adaptation/index.md
- theory/paradigms/meta-learning/index.md
tags:
  - continual learning
  - progressive networks
  - network expansion
---

# 架構式持續學習

架構式方法在任務到達時調整網路本身：增加容量、分配固定網路的一部分，或依需求擴張。透過保護舊參數以及選擇相容的任務路徑與狀態，降低後續訓練造成的遺忘。

## 概覽

固定容量的方法分配參數子集給各任務，例如剪枝後重用釋出的權重。擴張方法則增加神經元或完整網路欄，並連接到先前的網路欄。兩類方法通常都需要知道任務識別資訊，或具備推論時的路由機制。

## 主要方法

- **[Progressive networks](progressive-networks.md)**：每個任務新增網路欄，透過側向連線重用先前凍結的特徵。
- **[PackNet](packnet.md)**：反覆剪枝及重新訓練，凍結保留權重，並用剩餘容量學習下一個任務；推論時套用任務專屬遮罩。
- **[Dynamically expandable networks](dynamically-expandable-networks.md)**：選擇性重新訓練既有特徵，損失超過門檻時擴張，並複製權重漂移過大的單元。

## 關聯

擴張式網路重用[微調](../../transfer/fine-tuning-and-adaptation/index.md)中的表徵遷移，也與[後設學習](../../meta-learning/index.md)的模組化概念相關。不同於[正規化方法](../regularisation-based/index.md)以懲罰項控制參數變化，參數隔離直接限制可更新的權重，但仍面臨容量與可塑性的取捨。

## 應用

逐步新增技能的機器人控制器、加入新功能的行動應用程式，以及需要支援新物件類別的視覺系統。

## 開放問題

擴張會增加記憶體與推論成本；固定容量的方法則可能耗盡可用權重。若推論時沒有任務識別資訊，如何路由仍是重要問題。

## References

- Mallya, A. & Lazebnik, S. (2018). *PackNet: Adding Multiple Tasks to a Single Network by Iterative Pruning*. CVPR. https://arxiv.org/abs/1711.05769 — 定義權重幅度剪枝、凍結及任務專屬遮罩。
- Rusu, A. A. et al. (2016). *Progressive Neural Networks*. https://arxiv.org/abs/1606.04671 — 提供新增任務專屬網路欄的容量擴張對照。
- Yoon, J. et al. (2018). *Lifelong Learning with Dynamically Expandable Networks*. ICLR. https://arxiv.org/abs/1708.01547 — 研究選擇性重新訓練及自適應容量擴張。
- Parisi, G. I. et al. (2019). *Continual Lifelong Learning with Neural Networks: A Review*. Neural Networks. https://arxiv.org/abs/1802.07569 — 綜述持續學習與結構可塑性。
- De Lange, M. et al. (2021). *A continual learning survey: Defying forgetting in classification tasks*. IEEE TPAMI. https://arxiv.org/abs/1909.08383 — 比較任務增量學習與資源取捨。

## Further reading

- Serra, Suris, Miron & Karatzoglou (2018), "Overcoming catastrophic forgetting with hard attention to the task", ICML. https://proceedings.mlr.press/v80/serra18a.html — 以任務專屬注意力遮罩保護先前重要的單元。

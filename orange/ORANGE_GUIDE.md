# Orange Data Mining — 咖啡 GC 品種分類（PCA / PLS-DA）

不寫程式，用拉的就能重現 Python 版結果。
資料檔：[`data/coffee_gc_orange.tab`](../data/coffee_gc_orange.tab)
（`sample`=meta、`variety`=class（Arabica/Robusta）、443 個滯留時間特徵 `rt1.7`…`rt46.0`）。

## 一、看資料
1. **File** → 開 `data/coffee_gc_orange.tab` → 接 **Data Table**（14 列、Arabica 8 / Robusta 6）。
2. **Preprocess** → 勾 **Normalize features**（標準化；各滯留時間尺度差很大，務必做）。

## 二、PCA 探索（非監督）
3. **Preprocess → PCA** → 看累積變異（PC1 ≈ 58%）。
4. **PCA → Scatter Plot**：x=`PC1`、y=`PC2`、**Color=`variety`** → 兩品種沿 PC1 分開。

## 三、PLS-DA 分類（Arabica vs Robusta）
5. **Select Columns**：確認 `variety` 是 **Target**（class）。
6. **PLS**（或 Logistic Regression）→ **Test &amp; Score**，**Sampling 選 Leave-one-out** → 看準確率（約 93%）。
7. **Test & Score → Confusion Matrix** → 看哪一品種被誤判。

## ⚠️ 小樣本注意
- 只有 **14 支咖啡**、卻有 **443 個特徵**（n ≪ p），極易過度配適。
- 驗證**一定要用 Leave-one-out**（不要隨機 70/30 分割，測試集會只剩 4 支）。
- 準確率高也別過度解讀，要當真需數十至上百支獨立樣本與保留測試集。

## 教學重點
- 標準化是前提；PCA 先看結構，再做監督分類。
- GC 指紋的少數滯留時間就帶有品種資訊（看 PLS-DA 係數）。

對應課程：[FTIR × 咖啡](https://tai-shengyeh.github.io/ftir-food-analysis/teaching.html)
｜[Benchtop NMR × 咖啡](https://tai-shengyeh.github.io/benchtop-nmr-coffee/teaching.html)
｜[咖啡化學成分 PCA/GMM](https://tai-shengyeh.github.io/coffee_pgmm_R_code/coffee_pgmm.html)

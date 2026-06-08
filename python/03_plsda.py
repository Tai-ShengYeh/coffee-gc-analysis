# -*- coding: utf-8 -*-
"""03 PLS-DA：用 GC 層析指紋分類 Arabica vs Robusta（真實標籤）。
n 只有 14，用留一交叉驗證(LOO)誠實評估。"""
import os, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from sklearn.cross_decomposition import PLSRegression
from sklearn.model_selection import LeaveOneOut, cross_val_predict
from sklearn.metrics import confusion_matrix, roc_auc_score
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FIG = os.path.join(HERE, "figures"); os.makedirs(FIG, exist_ok=True)
df = pd.read_csv(os.path.join(ROOT, "data", "coffee_gc.csv"))
feat = [c for c in df.columns if c.startswith("rt")]
rt = np.array([float(c[2:]) for c in feat])
X = df[feat].values
y = (df["variety"].values == "Robusta").astype(int)   # 1=Robusta, 0=Arabica
AR, RB = "#0E7C7B", "#E36414"

# 留一交叉驗證選潛在變數（n=14，成分要少）
accs = []
for k in range(1, 5):
    yp = cross_val_predict(PLSRegression(k), X, y.astype(float), cv=LeaveOneOut()).ravel()
    accs.append(((yp > 0.5).astype(int) == y).mean())
best = int(np.argmax(accs) + 1)

pls = PLSRegression(best).fit(X, y.astype(float))
ypcv = cross_val_predict(pls, X, y.astype(float), cv=LeaveOneOut()).ravel()
pred = (ypcv > 0.5).astype(int)
acc = (pred == y).mean(); auc = roc_auc_score(y, ypcv); cm = confusion_matrix(y, pred)
T = pls.x_scores_

plt.figure(figsize=(6.4, 5.4))
for v, c, lab in [(0, AR, "Arabica"), (1, RB, "Robusta")]:
    m = y == v; plt.scatter(T[m, 0], T[m, 1], c=c, label=lab, s=75, alpha=.85, edgecolor="white", lw=.7)
for i, s in enumerate(df["sample"].values):
    plt.annotate(s, (T[i, 0], T[i, 1]), fontsize=7, color="#666", xytext=(4, 4), textcoords="offset points")
plt.axhline(0, color="#ddd", lw=.8); plt.axvline(0, color="#ddd", lw=.8)
plt.xlabel("PLS LV1"); plt.ylabel("PLS LV2"); plt.title("PLS-DA latent space — Arabica vs Robusta"); plt.legend()
plt.tight_layout(); plt.savefig(os.path.join(FIG, "gc06_plsda_scores.png"), dpi=130); plt.close()

plt.figure(figsize=(4.6, 4.2)); plt.imshow(cm, cmap="Greens")
for i in range(2):
    for j in range(2): plt.text(j, i, cm[i, j], ha="center", va="center", fontsize=18, color="#111")
plt.xticks([0, 1], ["Arabica", "Robusta"]); plt.yticks([0, 1], ["Arabica", "Robusta"])
plt.xlabel("Predicted"); plt.ylabel("Actual"); plt.title(f"PLS-DA (LOO) — {best} LV\nacc={acc*100:.0f}%, AUC={auc:.2f}")
plt.tight_layout(); plt.savefig(os.path.join(FIG, "gc07_plsda_cm.png"), dpi=130); plt.close()

plt.figure(figsize=(11, 4))
plt.plot(rt, pls.coef_.ravel(), color="#0E7C7B", lw=1)
plt.axhline(0, color="#ccc", lw=.8)
plt.xlabel("Retention time (min)"); plt.ylabel("PLS-DA coefficient"); plt.title("PLS-DA coefficients — which retention times separate the varieties")
plt.tight_layout(); plt.savefig(os.path.join(FIG, "gc08_plsda_coef.png"), dpi=130); plt.close()
print(f"acc by LV: {np.round(accs,2)} -> best {best} LV")
print(f"PLS-DA (LOO): acc={acc*100:.1f}%  AUC={auc:.3f}  confusion=\n{cm}")
print("[OK] 03 plsda -> gc06/gc07/gc08")

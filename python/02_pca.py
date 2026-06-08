# -*- coding: utf-8 -*-
"""02 PCA：GC 層析(443 分箱)標準化後做 PCA，看 Arabica / Robusta 在主成分空間怎麼分。"""
import os, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FIG = os.path.join(HERE, "figures"); os.makedirs(FIG, exist_ok=True)
df = pd.read_csv(os.path.join(ROOT, "data", "coffee_gc.csv"))
feat = [c for c in df.columns if c.startswith("rt")]
rt = np.array([float(c[2:]) for c in feat])
var = df["variety"].values; AR, RB = "#0E7C7B", "#E36414"
X = StandardScaler().fit_transform(df[feat].values)
pca = PCA().fit(X); S = pca.transform(X); ev = pca.explained_variance_ratio_ * 100

n = min(8, len(ev))
plt.figure(figsize=(6, 4))
plt.bar(range(1, n + 1), ev[:n], color="#0E7C7B", alpha=.85, label="individual")
plt.plot(range(1, n + 1), np.cumsum(ev[:n]), "o-", color="#E36414", label="cumulative")
plt.xlabel("PC"); plt.ylabel("Variance %"); plt.title("PCA scree — coffee GC (443 bins)"); plt.legend()
plt.tight_layout(); plt.savefig(os.path.join(FIG, "gc03_scree.png"), dpi=130); plt.close()

plt.figure(figsize=(6.6, 5.6))
for g, c in [("Arabica", AR), ("Robusta", RB)]:
    m = var == g; plt.scatter(S[m, 0], S[m, 1], c=c, label=g, s=70, alpha=.85, edgecolor="white", lw=.7)
for i, s in enumerate(df["sample"].values):
    plt.annotate(s, (S[i, 0], S[i, 1]), fontsize=7, color="#666", xytext=(4, 4), textcoords="offset points")
plt.axhline(0, color="#ddd", lw=.8); plt.axvline(0, color="#ddd", lw=.8)
plt.xlabel(f"PC1 ({ev[0]:.1f}%)"); plt.ylabel(f"PC2 ({ev[1]:.1f}%)")
plt.title("PCA scores — Arabica vs Robusta"); plt.legend()
plt.tight_layout(); plt.savefig(os.path.join(FIG, "gc04_scores.png"), dpi=130); plt.close()

plt.figure(figsize=(11, 4))
plt.plot(rt, pca.components_[0], color="#0E7C7B", lw=1)
plt.axhline(0, color="#ccc", lw=.8)
plt.xlabel("Retention time (min)"); plt.ylabel("PC1 loading"); plt.title("PC1 loadings — which retention times drive separation")
plt.tight_layout(); plt.savefig(os.path.join(FIG, "gc05_loadings.png"), dpi=130); plt.close()
print("Variance %:", np.round(ev[:4], 1), "cum2:", round(ev[:2].sum(), 1))
print("[OK] 02 pca -> gc03/gc04/gc05")

"""
Moteur de génération des graphiques scientifiques style Origin.
"""
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import seaborn as sns
from matplotlib.figure import Figure
from scipy import stats
from scipy.optimize import curve_fit
import pandas as pd

matplotlib.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.titlesize": 14,
    "axes.labelsize": 12,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "legend.fontsize": 10,
    "figure.dpi": 100,
    "axes.grid": True,
    "grid.alpha": 0.3,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

ORIGIN_COLORS = [
    "#1f77b4", "#d62728", "#2ca02c", "#ff7f0e",
    "#9467bd", "#8c564b", "#e377c2", "#7f7f7f",
    "#bcbd22", "#17becf",
]


def _apply_style(ax, title: str, xlabel: str, ylabel: str, opts: dict):
    """Applique le style commun à tous les graphiques."""
    ax.set_title(title, fontsize=opts.get("title_size", 14), fontweight="bold", pad=12)
    ax.set_xlabel(xlabel, fontsize=opts.get("label_size", 12))
    ax.set_ylabel(ylabel, fontsize=opts.get("label_size", 12))
    if opts.get("xmin") is not None and opts.get("xmax") is not None:
        ax.set_xlim(opts["xmin"], opts["xmax"])
    if opts.get("ymin") is not None and opts.get("ymax") is not None:
        ax.set_ylim(opts["ymin"], opts["ymax"])
    if opts.get("legend", True):
        handles, labels = ax.get_legend_handles_labels()
        if labels:
            ax.legend(framealpha=0.8, edgecolor="#cccccc")
    ax.tick_params(direction="in", length=4)


def plot_line(df: pd.DataFrame, x_col: str, y_cols: list, opts: dict) -> Figure:
    """Graphique en ligne avec marqueurs."""
    fig, ax = plt.subplots(figsize=(8, 5), tight_layout=True)
    markers = ["o", "s", "^", "D", "v", "p", "*", "h"]
    for i, col in enumerate(y_cols):
        ax.plot(
            df[x_col], df[col],
            color=ORIGIN_COLORS[i % len(ORIGIN_COLORS)],
            marker=markers[i % len(markers)],
            markersize=opts.get("marker_size", 5),
            linewidth=opts.get("line_width", 1.8),
            label=col,
            markevery=max(1, len(df) // 20),
        )
        if opts.get("show_fit", False):
            _add_linear_fit(ax, df[x_col].values, df[col].values,
                            ORIGIN_COLORS[i % len(ORIGIN_COLORS)])
    _apply_style(ax, opts.get("title", "Graphique en ligne"),
                 x_col, opts.get("ylabel", "Valeurs"), opts)
    return fig


def plot_scatter(df: pd.DataFrame, x_col: str, y_col: str, opts: dict,
                 color_col: str = None) -> Figure:
    """Nuage de points avec régression optionnelle."""
    fig, ax = plt.subplots(figsize=(8, 5), tight_layout=True)
    c = df[color_col].values if color_col and color_col in df.columns else ORIGIN_COLORS[0]
    sc = ax.scatter(
        df[x_col], df[y_col],
        c=c, cmap="viridis" if color_col else None,
        s=opts.get("point_size", 40),
        alpha=0.75,
        edgecolors="white", linewidths=0.5,
        label=f"{x_col} vs {y_col}",
    )
    if color_col and color_col in df.columns:
        fig.colorbar(sc, ax=ax, label=color_col, shrink=0.8)
    if opts.get("show_fit", True):
        _add_linear_fit(ax, df[x_col].values, df[y_col].values, "#d62728")
    _apply_style(ax, opts.get("title", "Nuage de points"),
                 x_col, y_col, opts)
    return fig


def plot_bar(df: pd.DataFrame, x_col: str, y_cols: list, opts: dict,
             err_col: str = None) -> Figure:
    """Graphique en barres groupées avec barres d'erreur."""
    fig, ax = plt.subplots(figsize=(8, 5), tight_layout=True)
    n_groups = len(df[x_col])
    n_bars = len(y_cols)
    width = 0.8 / n_bars
    x = np.arange(n_groups)
    for i, col in enumerate(y_cols):
        yerr = df[err_col].values if err_col and err_col in df.columns and n_bars == 1 else None
        offset = (i - n_bars / 2 + 0.5) * width
        ax.bar(
            x + offset, df[col],
            width=width * 0.9,
            color=ORIGIN_COLORS[i % len(ORIGIN_COLORS)],
            yerr=yerr, capsize=4,
            label=col, edgecolor="white", linewidth=0.5,
            alpha=0.85,
        )
    ax.set_xticks(x)
    ax.set_xticklabels(df[x_col], rotation=opts.get("x_rotation", 0))
    _apply_style(ax, opts.get("title", "Graphique en barres"),
                 x_col, opts.get("ylabel", "Valeurs"), opts)
    return fig


def plot_histogram(df: pd.DataFrame, col: str, opts: dict) -> Figure:
    """Histogramme avec courbe de densité (KDE) et statistiques."""
    fig, ax = plt.subplots(figsize=(8, 5), tight_layout=True)
    data = df[col].dropna().values
    n_bins = opts.get("bins", "auto")
    ax.hist(data, bins=n_bins, color=ORIGIN_COLORS[0], edgecolor="white",
            linewidth=0.8, alpha=0.75, density=True, label="Distribution")
    if opts.get("show_kde", True):
        kde = stats.gaussian_kde(data)
        x_range = np.linspace(data.min(), data.max(), 300)
        ax.plot(x_range, kde(x_range), color=ORIGIN_COLORS[1],
                linewidth=2, label="KDE")
    if opts.get("show_normal", True):
        mu, sigma = data.mean(), data.std()
        x_range = np.linspace(data.min(), data.max(), 300)
        normal_pdf = stats.norm.pdf(x_range, mu, sigma)
        ax.plot(x_range, normal_pdf, color=ORIGIN_COLORS[2],
                linewidth=2, linestyle="--",
                label=f"Normale (μ={mu:.2f}, σ={sigma:.2f})")
    ax.axvline(data.mean(), color=ORIGIN_COLORS[3], linestyle=":",
               linewidth=1.5, label=f"Moyenne = {data.mean():.2f}")
    _apply_style(ax, opts.get("title", f"Histogramme — {col}"),
                 col, "Densité", opts)
    _add_stats_box(ax, data)
    return fig


def plot_box(df: pd.DataFrame, cols: list, opts: dict) -> Figure:
    """Boîte à moustaches (boxplot) style Origin."""
    fig, ax = plt.subplots(figsize=(8, 5), tight_layout=True)
    data = [df[c].dropna().values for c in cols]
    bp = ax.boxplot(
        data, labels=cols,
        patch_artist=True,
        notch=opts.get("notch", False),
        showfliers=True,
        flierprops=dict(marker="o", markersize=4, alpha=0.5),
        medianprops=dict(color="white", linewidth=2),
        whiskerprops=dict(linewidth=1.5),
        capprops=dict(linewidth=2),
    )
    for patch, color in zip(bp["boxes"], ORIGIN_COLORS):
        patch.set_facecolor(color)
        patch.set_alpha(0.75)
    if opts.get("show_points", True):
        for i, d in enumerate(data, 1):
            jitter = np.random.normal(0, 0.05, len(d))
            ax.scatter(i + jitter, d, alpha=0.3, s=15,
                       color=ORIGIN_COLORS[(i - 1) % len(ORIGIN_COLORS)], zorder=3)
    _apply_style(ax, opts.get("title", "Boîte à moustaches"),
                 "Groupes", opts.get("ylabel", "Valeurs"), opts)
    return fig


def plot_heatmap(df: pd.DataFrame, opts: dict) -> Figure:
    """Carte thermique (heatmap) avec annotations."""
    fig, ax = plt.subplots(figsize=(9, 7), tight_layout=True)
    numeric_df = df.select_dtypes(include=[np.number])
    cmap = opts.get("cmap", "RdYlBu_r")
    sns.heatmap(
        numeric_df,
        ax=ax,
        cmap=cmap,
        annot=opts.get("annotate", True),
        fmt=".2f",
        linewidths=0.5,
        linecolor="white",
        square=True,
        cbar_kws={"shrink": 0.8, "label": opts.get("cbar_label", "Valeur")},
    )
    ax.set_title(opts.get("title", "Carte thermique"),
                 fontsize=14, fontweight="bold", pad=12)
    return fig


def plot_area(df: pd.DataFrame, x_col: str, y_cols: list, opts: dict) -> Figure:
    """Graphique en aire (stacked area)."""
    fig, ax = plt.subplots(figsize=(8, 5), tight_layout=True)
    if opts.get("stacked", False):
        ys = [df[c].values for c in y_cols]
        ax.stackplot(df[x_col], *ys, labels=y_cols,
                     colors=ORIGIN_COLORS[:len(y_cols)], alpha=0.75)
    else:
        for i, col in enumerate(y_cols):
            ax.fill_between(df[x_col], df[col],
                            alpha=0.4, color=ORIGIN_COLORS[i % len(ORIGIN_COLORS)],
                            label=col)
            ax.plot(df[x_col], df[col], color=ORIGIN_COLORS[i % len(ORIGIN_COLORS)],
                    linewidth=1.5)
    _apply_style(ax, opts.get("title", "Graphique en aire"),
                 x_col, opts.get("ylabel", "Valeurs"), opts)
    return fig


def plot_surface_3d(df: pd.DataFrame, opts: dict) -> Figure:
    """Surface 3D."""
    from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
    fig = plt.figure(figsize=(9, 7))
    ax = fig.add_subplot(111, projection="3d")
    cols = df.select_dtypes(include=[np.number]).columns.tolist()
    n = min(len(cols), 30)
    Z = df[cols[:n]].values[:n]
    if Z.ndim == 1:
        Z = Z.reshape(1, -1)
    X, Y = np.meshgrid(range(Z.shape[1]), range(Z.shape[0]))
    surf = ax.plot_surface(X, Y, Z, cmap=opts.get("cmap", "viridis"),
                           edgecolor="none", alpha=0.9)
    fig.colorbar(surf, ax=ax, shrink=0.5, label="Valeur")
    ax.set_title(opts.get("title", "Surface 3D"), fontsize=14, fontweight="bold")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    return fig


def plot_correlation(df: pd.DataFrame, opts: dict) -> Figure:
    """Matrice de corrélation."""
    fig, ax = plt.subplots(figsize=(8, 7), tight_layout=True)
    numeric_df = df.select_dtypes(include=[np.number])
    corr = numeric_df.corr()
    mask = np.triu(np.ones_like(corr, dtype=bool))
    sns.heatmap(
        corr, ax=ax, mask=mask,
        cmap="coolwarm", center=0, vmin=-1, vmax=1,
        annot=True, fmt=".2f",
        square=True, linewidths=0.5,
        cbar_kws={"shrink": 0.8, "label": "Corrélation"},
    )
    ax.set_title(opts.get("title", "Matrice de corrélation"),
                 fontsize=14, fontweight="bold", pad=12)
    return fig


# ── Helpers ──────────────────────────────────────────────────────────────────

def _add_linear_fit(ax, x, y, color):
    """Ajoute une droite de régression linéaire avec équation et R²."""
    mask = np.isfinite(x) & np.isfinite(y)
    if mask.sum() < 2:
        return
    slope, intercept, r, p, se = stats.linregress(x[mask], y[mask])
    x_fit = np.linspace(x[mask].min(), x[mask].max(), 200)
    y_fit = slope * x_fit + intercept
    sign = "+" if intercept >= 0 else "-"
    label = f"y = {slope:.3f}x {sign} {abs(intercept):.3f}  (R²={r**2:.4f})"
    ax.plot(x_fit, y_fit, "--", color=color, linewidth=1.5,
            alpha=0.8, label=label)


def _add_stats_box(ax, data):
    """Ajoute une boîte de statistiques descriptives."""
    textstr = (
        f"N = {len(data)}\n"
        f"Moy = {data.mean():.3f}\n"
        f"Méd = {np.median(data):.3f}\n"
        f"σ = {data.std():.3f}\n"
        f"Min = {data.min():.3f}\n"
        f"Max = {data.max():.3f}"
    )
    props = dict(boxstyle="round", facecolor="lightyellow", alpha=0.8, edgecolor="#aaaaaa")
    ax.text(0.97, 0.97, textstr, transform=ax.transAxes,
            fontsize=9, verticalalignment="top", horizontalalignment="right",
            bbox=props)


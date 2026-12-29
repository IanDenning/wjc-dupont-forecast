"""retro_style.py — alternate cream-and-teal style for Ian Denning hockey analytics graphics.

Same functions, sizes and layout as ian_style.py, so charts swap between the two
by changing the import. Only the colors differ.

Usage:
    from style.retro_style import use_style, new_figure, add_titles, save_png, COLORS
    use_style()
    fig, ax = new_figure("landscape")

Rules for when to use it: STYLE.md, section 11.
"""

import matplotlib as mpl
import matplotlib.pyplot as plt

DPI = 150

COLORS = {
    "background": "#fbf3e4",
    "grid": "#e6dac3",
    "text": "#2b2b2b",
    "axis_text": "#5c5346",
    "muted": "#7a6f5f",
    "accent": "#00798c",
    "reference": "#94886f",
}

# darker than ian_style's versions, so they show up on cream
POSITION_COLORS = {"Forward": "#c8553d", "Defense": "#00798c"}
REGION_COLORS = {"Canada": "#c1121f", "USA": "#2a5caa", "Europe": "#c98a00"}
HIGHLIGHT_COLORS = {"pink": "#c9507a", "green": "#4f8a4f", "muted": "#d0c3ac"}
COUNTRY_COLORS = {
    "Canada": "#c1121f", "USA": "#2a5caa", "Sweden": "#c98a00", "Russia": "#4a4a4a",
    "Finland": "#3d93b8", "Czechia": "#c8642b", "Slovakia": "#4f8a4f",
    "Germany": "#7b4fa3", "Switzerland": "#c9507a", "Other": "#a39a86",
}

CREDIT = "By Ian Denning (@ian.n.denning)"

SIZES = {  # pixels
    "feed": (1080, 1350),       # Instagram 4:5 (default)
    "vertical": (1080, 1920),   # Reels / TikTok / Shorts 9:16
    "landscape": (1920, 1080),  # YouTube 16:9
}


def plasma(n):
    """n colors from plasma, begin=0, end=0.75 (the bright yellows vanish on cream)."""
    cmap = mpl.colormaps["plasma"]
    if n == 1:
        return [cmap(0.4)]
    return [cmap(i * 0.75 / (n - 1)) for i in range(n)]


def use_retro_style():
    """Apply the retro style globally."""
    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Roboto Condensed", "Arial Narrow", "Arial", "DejaVu Sans"],
        "font.size": 13,
        "figure.facecolor": COLORS["background"],
        "axes.facecolor": COLORS["background"],
        "savefig.facecolor": COLORS["background"],
        "axes.edgecolor": COLORS["background"],
        "axes.labelcolor": COLORS["text"],
        "axes.labelsize": 14,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "axes.axisbelow": True,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.spines.bottom": False,
        "grid.color": COLORS["grid"],
        "grid.linewidth": 0.8,
        "xtick.color": COLORS["axis_text"],
        "ytick.color": COLORS["axis_text"],
        "xtick.labelsize": 12,
        "ytick.labelsize": 12,
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "text.color": COLORS["text"],
        "legend.frameon": False,
        "legend.labelcolor": COLORS["text"],
        "axes.prop_cycle": mpl.cycler(color=plasma(6)),
    })


def new_figure(size="feed"):
    w, h = SIZES[size]
    fig, ax = plt.subplots(figsize=(w / DPI, h / DPI), dpi=DPI)
    fig.subplots_adjust(left=0.1, right=0.95, top=0.82, bottom=0.12)
    return fig, ax


def add_titles(fig, title, subtitle=None, scope=None):
    """Title, teal subtitle, and credit caption aligned to the full canvas."""
    fig.text(0.04, 0.955, title, fontsize=22, fontweight="bold",
             color=COLORS["text"], ha="left", va="top")
    if subtitle:
        fig.text(0.04, 0.905, subtitle, fontsize=15, fontweight="bold",
                 color=COLORS["accent"], ha="left", va="top")
    caption = f"{scope} | {CREDIT}" if scope else CREDIT
    fig.text(0.04, 0.02, caption, fontsize=9, color=COLORS["muted"],
             ha="left", va="bottom")


def save_png(fig, path):
    fig.savefig(path, dpi=DPI, facecolor=COLORS["background"])


use_style = use_retro_style   # same name in both style files, so charts can swap

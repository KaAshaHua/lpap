import numpy as np

__all__ = [
    "draw_line_chart",
    "draw_bar_chart",
    "draw_heat_map"
]

# ============================================
# ----------        Line Chart      ----------
# ============================================
def draw_line_chart(ax, title, x_label, y_label, x_data, y_data):
    if type(y_data) is not dict:
        raise TypeError(f"y_data must be a dict, not {type(y_data).__name__}")
    if type(x_data) is not list:
        raise TypeError(f"x_data must be a list, not {type(x_data).__name__}")
        
    for name, values in y_data.items():
        ax.plot(x_data, values, marker="o", linestyle="-", linewidth=2, label=name)
    ax.set(title=title, xlabel=x_label, ylabel=y_label)
    ax.grid(alpha=0.3)
    ax.legend()

# ============================================
# ----------        Bar Chart       ----------
# ============================================
def draw_bar_chart(ax, title, y_label, categories, series, total_width=0.8):
    if type(series) is not dict:
        raise TypeError(f"series must be a dict, not {type(series).__name__}")
    if type(categories) is not list:
        raise TypeError(f"categories must be a list, not {type(categories).__name__}")
    
    n = len(series)
    x = np.arange(len(categories))
    w = total_width / n

    for i, (name, values) in enumerate(series.items()):
        offset = (i - (n - 1) / 2) * w
        bars = ax.bar(x + offset, values, width=w, label=name)
        ax.bar_label(bars, fontsize=8)

    ax.set(title=title, ylabel=y_label)
    ax.set_xticks(x, categories)
    ax.legend()

# ============================================
# ----------        Heat Map        ----------
# ============================================
def draw_heat_map(ax, title, x_labels, y_labels, data, cmap="Blues", vmin=None, vmax=None, fmt="{:.0f}", colorbar=True):
    d = np.asarray(data)
    m, n = d.shape

    if len(y_labels) != m or len(x_labels) != n:
        raise ValueError(f"Size of lable is different from matrix, {d.shape} != ({len(x_labels)}, {len(y_labels)})")

    # Transform each number into a color
    im = ax.imshow(d, cmap=cmap, vmin=vmin, vmax=vmax, aspect="auto")

    # Assign label for each axis
    ax.set_xticks(np.arange(n), x_labels) 
    ax.set_yticks(np.arange(m), y_labels)
    ax.set_title(title)

    # Write numbers
    for i in range(m): # y
        for j in range(n): # x
            value = d[i, j]
            dark = im.norm(value) > 0.5
            ax.text(j, i, fmt.format(value), ha="center", va="center", color="white" if dark else "black")

    # Note colors
    if colorbar:
        ax.figure.colorbar(im, ax=ax)

    return im 

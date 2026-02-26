import numpy as np


def radar_chart(ax, categories, values, label=None, color=None, alpha=0.15):
    """Plot a single radar chart line on an existing polar axis."""
    values = list(values)
    if len(categories) != len(values):
        raise ValueError("Categories and values must be the same length.")

    angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=False).tolist()
    values += values[:1]
    angles += angles[:1]

    ax.plot(angles, values, label=label, color=color)
    ax.fill(angles, values, alpha=alpha, color=color)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories)
    ax.set_ylim(0, 1)

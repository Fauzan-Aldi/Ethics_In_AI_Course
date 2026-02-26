from pathlib import Path


def write_latex_table(df, path, column_format=None, float_format="%.3f"):
    """Write a LaTeX table fragment to disk."""
    latex = df.to_latex(
        index=False,
        escape=True,
        column_format=column_format,
        float_format=float_format,
    )
    Path(path).write_text(latex + "\n")

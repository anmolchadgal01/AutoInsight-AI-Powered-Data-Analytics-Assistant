import os
import matplotlib

matplotlib.use("Agg")

from sandbox.validator import validate


def execute(code, df):

    validate(code)

    # Create charts directory if it doesn't exist
    os.makedirs("charts", exist_ok=True)

    # Remove old chart if it exists
    chart_path = "charts/chart.png"
    if os.path.exists(chart_path):
        os.remove(chart_path)

    local_vars = {
        "df": df
    }

    exec(code, {}, local_vars)

    # If a chart was created, return its path
    if os.path.exists(chart_path):
        return {
            "type": "chart",
            "chart": chart_path
        }

    # Otherwise return the analysis result
    return {
        "type": "answer",
        "answer": local_vars.get("result")
    }
import os
import shutil
import uuid
import matplotlib

matplotlib.use("Agg")

from sandbox.validator import validate


def execute(code, df):

    # ============================================================
    # 1. Validate generated code
    # ============================================================

    validate(code)

    # ============================================================
    # 2. Make sure charts directory exists
    # ============================================================

    os.makedirs("charts", exist_ok=True)

    # ============================================================
    # 3. Temporary chart path
    # ============================================================

    temp_chart = "charts/chart.png"

    # Remove old chart if it exists
    if os.path.exists(temp_chart):
        os.remove(temp_chart)

    # ============================================================
    # 4. Variables available to generated code
    # ============================================================

    local_vars = {
        "df": df
    }

    # ============================================================
    # 5. Execute AI-generated code
    # ============================================================

    exec(code, {}, local_vars)

    # ============================================================
    # 6. Get analysis result
    # ============================================================

    result = local_vars.get("result")

    # ============================================================
    # 7. CHART RESULT
    # ============================================================

    if os.path.exists(temp_chart):

        # --------------------------------------------------------
        # Generate unique filename
        # --------------------------------------------------------

        unique_filename = (
            f"chart_{uuid.uuid4().hex}.png"
        )

        unique_path = os.path.join(
            "charts",
            unique_filename
        )

        # --------------------------------------------------------
        # Copy temporary chart
        # --------------------------------------------------------

        shutil.copy2(
            temp_chart,
            unique_path
        )

        # --------------------------------------------------------
        # Remove temporary chart
        # --------------------------------------------------------

        os.remove(temp_chart)

        # --------------------------------------------------------
        # IMPORTANT:
        # Return BOTH chart and analysis result.
        #
        # The result is required by Explainer so Gemini can
        # generate an insight from the CURRENT dataset.
        # --------------------------------------------------------

        return {
            "type": "chart",

            "chart": f"/charts/{unique_filename}",

            "answer": result,
        }

    # ============================================================
    # 8. NORMAL ANALYTICAL ANSWER
    # ============================================================

    return {
        "type": "answer",

        "answer": result,

        "chart": None,
    }
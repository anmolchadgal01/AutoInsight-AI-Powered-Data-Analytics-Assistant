from app.agent.planner import Planner
from app.agent.explainer import Explainer
from app.agent.executor import execute

from app.agent.llm_client import GeminiQuotaError

import numpy as np
import pandas as pd


# ============================================================
# CONSTANT MESSAGES
# ============================================================

AI_INSIGHT_UNAVAILABLE = (
    "AI insight is temporarily unavailable. "
    "Your analysis result is still available above."
)

AI_ANALYSIS_UNAVAILABLE = (
    "AI analysis is temporarily unavailable. "
    "Please try again later."
)


# ============================================================
# JSON SAFE CONVERTER
# ============================================================

def make_json_safe(value):
    """
    Recursively convert NumPy/Pandas values into
    normal Python values that FastAPI can serialize.
    """

    # --------------------------------------------------------
    # Dictionary
    # --------------------------------------------------------

    if isinstance(value, dict):
        return {
            str(key): make_json_safe(val)
            for key, val in value.items()
        }

    # --------------------------------------------------------
    # List / Tuple / Set
    # --------------------------------------------------------

    if isinstance(value, (list, tuple, set)):
        return [
            make_json_safe(item)
            for item in value
        ]

    # --------------------------------------------------------
    # NumPy Array
    # --------------------------------------------------------

    if isinstance(value, np.ndarray):
        return make_json_safe(
            value.tolist()
        )

    # --------------------------------------------------------
    # NumPy Integer
    # --------------------------------------------------------

    if isinstance(value, np.integer):
        return int(value)

    # --------------------------------------------------------
    # NumPy Float
    # --------------------------------------------------------

    if isinstance(value, np.floating):
        return float(value)

    # --------------------------------------------------------
    # NumPy Boolean
    # --------------------------------------------------------

    if isinstance(value, np.bool_):
        return bool(value)

    # --------------------------------------------------------
    # Pandas Series
    # --------------------------------------------------------

    if isinstance(value, pd.Series):
        return make_json_safe(
            value.to_dict()
        )

    # --------------------------------------------------------
    # Pandas DataFrame
    # --------------------------------------------------------

    if isinstance(value, pd.DataFrame):
        return make_json_safe(
            value.to_dict(
                orient="records"
            )
        )

    # --------------------------------------------------------
    # Pandas Index
    # --------------------------------------------------------

    if isinstance(value, pd.Index):
        return make_json_safe(
            value.tolist()
        )

    # --------------------------------------------------------
    # Pandas Timestamp
    # --------------------------------------------------------

    if isinstance(value, pd.Timestamp):
        return value.isoformat()

    # --------------------------------------------------------
    # Pandas NA
    # --------------------------------------------------------

    if value is pd.NA:
        return None

    # --------------------------------------------------------
    # Python float NaN
    # --------------------------------------------------------

    if isinstance(value, float):

        if np.isnan(value):
            return None

    # --------------------------------------------------------
    # Normal Python value
    # --------------------------------------------------------

    return value


# ============================================================
# EDA AGENT
# ============================================================

class EDAAgent:

    def __init__(self):

        self.planner = Planner()
        self.explainer = Explainer()
    

    # ========================================================
    # ASK
    # ========================================================

    def ask(self, question, dataframe):

        # ====================================================
        # 1. VALIDATE INPUT
        # ====================================================

        question = str(question).strip()

        if not question:

            return {
                "question": "",
                "generated_code": None,
                "type": "error",
                "answer": "Please enter a question.",
                "chart": None,
                "insight": None,
            }

        if dataframe is None:

            return {
                "question": question,
                "generated_code": None,
                "type": "error",
                "answer": "No dataset has been uploaded.",
                "chart": None,
                "insight": None,
            }

        if dataframe.empty:

            return {
                "question": question,
                "generated_code": None,
                "type": "error",
                "answer": "The uploaded dataset is empty.",
                "chart": None,
                "insight": None,
            }

        # ====================================================
        # 2. BUILD CURRENT DATASET PROFILE
        # ====================================================

        profile = {

            "columns": [
                str(column)
                for column in dataframe.columns
            ],

            "dtypes": {
                str(column): str(dtype)
                for column, dtype
                in dataframe.dtypes.items()
            },

            "rows": int(len(dataframe)),

            "numeric_columns": [
                str(column)
                for column in dataframe
                .select_dtypes(
                    include="number"
                )
                .columns
            ],

            "categorical_columns": [
                str(column)
                for column in dataframe
                .select_dtypes(
                    exclude="number"
                )
                .columns
            ],
        }

        # ====================================================
        # 3. GENERATE AI ANALYSIS CODE
        # ====================================================

        try:

            code = self.planner.generate_code(
                question,
                profile
            )

        except GeminiQuotaError:

            print(
                "Analysis code generation: "
                "Gemini quota exceeded"
            )

            return {
                "question": question,
                "generated_code": None,
                "type": "ai_unavailable",
                "answer": AI_ANALYSIS_UNAVAILABLE,
                "chart": None,
                "insight": None,
            }

        except Exception as error:

            print(
                "Analysis code generation error:",
                repr(error)
            )

            return {
                "question": question,
                "generated_code": None,
                "type": "error",
                "answer": (
                    "Unable to generate the analysis."
                ),
                "chart": None,
                "insight": None,
            }

        # ====================================================
        # 4. EXECUTE GENERATED ANALYSIS
        # ====================================================

        try:

            execution_result = execute(
                code,
                dataframe
            )

        except Exception as error:

            print(
                "Analysis execution error:",
                repr(error)
            )

            return {
                "question": question,
                "generated_code": code,
                "type": "error",
                "answer": (
                    "The generated analysis "
                    "could not be executed."
                ),
                "chart": None,
                "insight": None,
            }

        # ====================================================
        # 5. CONVERT EXECUTION RESULT TO JSON-SAFE
        # ====================================================

        execution_result = make_json_safe(
            execution_result
        )

        # ====================================================
        # 6. ENSURE EXECUTION RESULT IS A DICTIONARY
        # ====================================================

        if not isinstance(
            execution_result,
            dict
        ):

            execution_result = {
                "type": "answer",
                "answer": execution_result,
                "chart": None,
            }

        # ====================================================
        # 7. EXTRACT ANALYSIS RESULT
        # ====================================================

        result_type = execution_result.get(
            "type",
            "answer"
        )

        answer = execution_result.get(
            "answer"
        )

        chart = execution_result.get(
            "chart"
        )

        # ====================================================
        # 8. GENERATE BUSINESS INSIGHT
        # ====================================================

        final_result = None

        # ----------------------------------------------------
        # Do NOT generate insight when analysis failed.
        # ----------------------------------------------------

        if result_type in [
            "error",
            "ai_unavailable"
        ]:

            final_result = None

        # ----------------------------------------------------
        # Do NOT generate insight when there is no
        # actual answer and no chart.
        # ----------------------------------------------------

        elif answer is None and chart is None:

            final_result = None

        # ----------------------------------------------------
        # Analysis succeeded.
        # Now generate the business insight.
        # ----------------------------------------------------

        else:

            try:

                final_result = self.explainer.explain(
                    question,
                    execution_result
                )

            except GeminiQuotaError:

                print(
                    "Business insight: "
                    "Gemini quota exceeded"
                )

                final_result = (
                    AI_INSIGHT_UNAVAILABLE
                )

            except Exception as error:

                print(
                    "Business insight error:",
                    repr(error)
                )

                final_result = (
                    AI_INSIGHT_UNAVAILABLE
                )

        # ====================================================
        # 9. BUILD FINAL RESPONSE
        # ====================================================

        response = {

            "question": question,

            "generated_code": code,

            "type": result_type,

            "answer": answer,

            "chart": chart,

            "insight": final_result,
        }

        # ====================================================
        # 10. FINAL JSON SAFETY CONVERSION
        # ====================================================

        return make_json_safe(
            response
        )
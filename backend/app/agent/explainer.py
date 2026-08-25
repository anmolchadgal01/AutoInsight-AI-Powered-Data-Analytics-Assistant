from app.agent.llm_client import (
    generate_insight,
    GeminiQuotaError,
)

# ============================================================
# FALLBACK MESSAGE
# ============================================================

AI_INSIGHT_UNAVAILABLE = (
    "AI insight is temporarily unavailable. "
    "Your analysis result is still available above."
)


# ============================================================
# EXPLAINER
# ============================================================

class Explainer:

    def explain(self, question, execution_result):

        # ----------------------------------------------------
        # No execution result
        # ----------------------------------------------------

        if not execution_result:
            return AI_INSIGHT_UNAVAILABLE

        # ----------------------------------------------------
        # Generate AI insight
        # ----------------------------------------------------

        try:

            insight = generate_insight(
                question,
                execution_result
            )

        # ----------------------------------------------------
        # Actual Gemini quota error
        # ----------------------------------------------------

        except GeminiQuotaError:

            print("INSIGHT: Gemini quota exceeded")

            return AI_INSIGHT_UNAVAILABLE

        # ----------------------------------------------------
        # Any other error
        # ----------------------------------------------------

        except Exception as e:

            print("========================================")
            print("INSIGHT GENERATION ERROR")
            print("TYPE:", type(e).__name__)
            print("ERROR:", repr(e))
            print("========================================")

            return AI_INSIGHT_UNAVAILABLE

        # ----------------------------------------------------
        # Gemini returned nothing
        # ----------------------------------------------------

        if insight is None:
            print("INSIGHT ERROR: Gemini returned None")
            return AI_INSIGHT_UNAVAILABLE

        insight = str(insight).strip()

        if not insight:
            print("INSIGHT ERROR: Gemini returned empty response")
            return AI_INSIGHT_UNAVAILABLE

        # ----------------------------------------------------
        # Return valid insight
        # ----------------------------------------------------

        return insight
from app.agent.llm_client import generate_pandas_code

class Planner:

    def generate_code(
        self,
        question,
        profile
    ):

        return generate_pandas_code(
            question,
            profile
        )
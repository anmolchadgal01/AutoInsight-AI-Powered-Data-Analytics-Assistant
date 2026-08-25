from app.agent.llm_client import generate_pandas_code

profile = """
Columns:
PassengerId
Survived
Pclass
Age
Fare
Sex
"""

question = "Average fare"

code = generate_pandas_code(question, profile)

print(code)


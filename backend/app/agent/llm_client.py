import os

from dotenv import load_dotenv
from google import genai


# ============================================================
# ENVIRONMENT
# ============================================================

load_dotenv()


# ============================================================
# GEMINI CLIENT
# ============================================================

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY is not configured."
    )


client = genai.Client(
    api_key=API_KEY
)


MODEL_NAME = "gemini-3.6-flash"


# ============================================================
# CUSTOM EXCEPTION
# ============================================================

class GeminiQuotaError(Exception):
    """
    Raised ONLY when Gemini actually returns
    a quota / rate-limit error.
    """
    pass


# ============================================================
# GEMINI ERROR DETECTION
# ============================================================

def _is_quota_error(error):
    """
    Return True ONLY when the Gemini API reports
    an actual quota/rate-limit problem.
    """

    # --------------------------------------------------------
    # Check HTTP status code
    # --------------------------------------------------------

    status_code = getattr(error, "status_code", None)

    if status_code == 429:
        return True

    # --------------------------------------------------------
    # Check common Gemini error attributes
    # --------------------------------------------------------

    code = getattr(error, "code", None)

    if code == 429:
        return True

    # --------------------------------------------------------
    # Fallback: inspect error message
    # --------------------------------------------------------

    error_text = str(error).upper()

    quota_keywords = [
        "RESOURCE_EXHAUSTED",
        "QUOTA_EXCEEDED",
        "RATE LIMIT",
        "RATE_LIMIT",
        "TOO MANY REQUESTS",
    ]

    return any(
        keyword in error_text
        for keyword in quota_keywords
    )


# ============================================================
# GEMINI REQUEST HELPER
# ============================================================

def _generate_content(prompt):
    """
    Centralized Gemini API request.

    Important:
    - Actual quota errors -> GeminiQuotaError
    - Other errors -> RuntimeError
    - Never returns an API error message as normal text
    """

    try:

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
        )

    except Exception as error:

        # ----------------------------------------------------
        # ONLY classify genuine quota errors as quota errors
        # ----------------------------------------------------

        if _is_quota_error(error):

            raise GeminiQuotaError(
                "Gemini API quota is currently unavailable."
            ) from error

        # ----------------------------------------------------
        # Other Gemini errors
        # ----------------------------------------------------

        raise RuntimeError(
            "Gemini API request failed."
        ) from error

    # --------------------------------------------------------
    # Empty response
    # --------------------------------------------------------

    if not response:
        raise RuntimeError(
            "Gemini returned an empty response."
        )

    text = getattr(response, "text", None)

    if not text:
        raise RuntimeError(
            "Gemini returned an empty response."
        )

    return text.strip()


# ============================================================
# GENERATE PANDAS / MATPLOTLIB CODE
# ============================================================

def generate_pandas_code(question, dataset_profile):

    prompt = f"""
You are an expert Python Data Analyst.

The dataframe is already loaded as:

df

You MUST analyze ONLY the current dataframe.

============================================================
CURRENT DATASET PROFILE
============================================================

{dataset_profile}

============================================================
CURRENT USER QUESTION
============================================================

{question}

============================================================
GENERAL RULES
============================================================

1. Return ONLY executable Python code.

2. Do NOT return markdown.

3. Do NOT use ```python.

4. Do NOT explain anything.

5. Do NOT use print().

6. Do NOT import pandas.

7. Use ONLY the dataframe named df.

8. NEVER create another dataframe.

9. Use ONLY columns that actually exist in the Dataset Profile.

10. NEVER invent column names.

11. Column names are case-sensitive.

12. NEVER use information from previous questions.

13. NEVER use information from previous datasets.

14. The generated code must work with the CURRENT dataframe.

============================================================
ANALYTICAL QUESTIONS
============================================================

For normal analytical questions:

Perform the requested analysis.

Store the final answer in:

result

The result MUST contain only normal Python values.

Allowed:

- str
- int
- float
- bool
- None
- list
- dict

Do NOT leave result as:

- pandas Series
- pandas DataFrame
- numpy array
- numpy.int64
- numpy.float64
- pandas Index

Convert values into normal Python types.

============================================================
DISTRIBUTION / COUNT / FREQUENCY
============================================================

If the user asks for:

- distribution
- count
- frequency

use value_counts().

Example:

counts = df["gender"].value_counts()

result = {{
    str(k): int(v)
    for k, v in counts.items()
}}

Do NOT return:

result = df["gender"].value_counts()

============================================================
PERCENTAGE DISTRIBUTION
============================================================

Example:

counts = df["gender"].value_counts()

total = int(counts.sum())

result = {{
    str(k): round(float(v / total * 100), 2)
    for k, v in counts.items()
}}

============================================================
RATE / PERCENTAGE
============================================================

If the user asks for a rate or percentage,
calculate the actual percentage.

Example:

result = {{
    str(k): round(float(v * 100), 2)
    for k, v in df.groupby("Sex")["Survived"].mean().items()
}}

============================================================
AVERAGE
============================================================

Example:

result = float(df["Fare"].mean())

============================================================
TOTAL
============================================================

Example:

result = float(df["Fare"].sum())

============================================================
HOW MANY
============================================================

Example:

result = int(len(df))

============================================================
GROUPBY
============================================================

When using groupby(), convert the final result
into a normal Python dictionary.

Example:

grouped = df.groupby("gender")["Churn"].sum()

result = {{
    str(k): int(v)
    for k, v in grouped.items()
}}

============================================================
CATEGORY LABELS
============================================================

ALWAYS preserve the original category labels.

For example:

gender = Male / Female

must remain:

Male
Female

If:

Churn = Yes / No

must remain:

Yes
No

Do NOT replace category labels with:

0
1
2
3

unless those are the actual values in the dataframe.

============================================================
CHURN BY GENDER
============================================================

If the user asks:

"show churn by gender"

and the dataframe contains:

gender
Churn

use:

grouped = (
    df.groupby(["gender", "Churn"])
    .size()
    .unstack(fill_value=0)
)

result = {{
    str(index): {{
        str(column): int(value)
        for column, value in row.items()
    }}
    for index, row in grouped.iterrows()
}}

============================================================
CHART QUESTIONS
============================================================

If the user asks for:

- plot
- graph
- chart
- visualization
- histogram
- bar chart
- line chart
- scatter plot
- pie chart
- distribution
- box plot
- violin plot
- heatmap

generate a chart.

Use:

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

Always create:

plt.figure(figsize=(8, 5))

Add:

- meaningful title
- x-axis label
- y-axis label

Save EXACTLY to:

charts/chart.png

Use:

plt.tight_layout()

plt.savefig("charts/chart.png")

plt.close()

NEVER use:

plt.show()

============================================================
VERY IMPORTANT CHART RULE
============================================================

For chart questions:

YOU MUST ALSO CREATE A VARIABLE NAMED:

result

The chart itself is NOT the result.

The result must contain a SMALL summary of the
CURRENT dataframe that can be used to generate
a business insight.

Do NOT put the entire dataframe inside result.

Do NOT put a pandas Series inside result.

Do NOT put a pandas DataFrame inside result.

Do NOT put numpy values inside result.

Use normal Python values only.

============================================================
CHART EXAMPLE: CATEGORY DISTRIBUTION
============================================================

For a category distribution:

counts = df["type"].value_counts()

sns.countplot(
    data=df,
    x="type"
)

plt.title("Type Distribution")
plt.xlabel("Type")
plt.ylabel("Count")

plt.tight_layout()

plt.savefig("charts/chart.png")

plt.close()

result = {{
    "chart_title": "Type Distribution",
    "column": "type",
    "counts": {{
        str(k): int(v)
        for k, v in counts.items()
    }}
}}

============================================================
CHART EXAMPLE: CHURN BY GENDER
============================================================

grouped = (
    df.groupby(["gender", "Churn"])
    .size()
    .unstack(fill_value=0)
)

sns.countplot(
    data=df,
    x="gender",
    hue="Churn"
)

plt.title("Churn Distribution by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig("charts/chart.png")

plt.close()

result = {{
    "chart_title": "Churn Distribution by Gender",
    "distribution": {{
        str(index): {{
            str(column): int(value)
            for column, value in row.items()
        }}
        for index, row in grouped.iterrows()
    }}
}}

============================================================
CHART EXAMPLE: SALARY BY LEVEL
============================================================

If the dataframe contains:

Position
Level
Salary

and the user asks for a salary/level chart:

sns.lineplot(
    data=df,
    x="Level",
    y="Salary",
    marker="o"
)

plt.title("Salary by Position Level")
plt.xlabel("Position Level")
plt.ylabel("Salary")

plt.tight_layout()

plt.savefig("charts/chart.png")

plt.close()

highest_row = df.loc[df["Salary"].idxmax()]
lowest_row = df.loc[df["Salary"].idxmin()]

result = {{
    "chart_title": "Salary by Position Level",
    "x_column": "Level",
    "y_column": "Salary",
    "highest_level": int(highest_row["Level"]),
    "highest_salary": float(highest_row["Salary"]),
    "lowest_level": int(lowest_row["Level"]),
    "lowest_salary": float(lowest_row["Salary"])
}}

============================================================
CHART EXAMPLE: NUMERIC DISTRIBUTION
============================================================

For a numeric distribution:

sns.histplot(
    data=df,
    x="Age",
    kde=True
)

plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")

plt.tight_layout()

plt.savefig("charts/chart.png")

plt.close()

result = {{
    "chart_title": "Age Distribution",
    "column": "Age",
    "count": int(df["Age"].count()),
    "minimum": float(df["Age"].min()),
    "maximum": float(df["Age"].max()),
    "average": float(df["Age"].mean())
}}

============================================================
FINAL RULES
============================================================

Always inspect the Dataset Profile before generating code.

Use ONLY current dataset columns.

Never invent columns.

Never use information from another dataset.

For analytical questions:

    result = actual_analysis

For chart questions:

    generate chart
    +
    result = small_analysis_summary

The result MUST describe ONLY the CURRENT dataframe
and CURRENT user question.

Return ONLY executable Python code.

No markdown.

No explanation.

No print().

Now generate the code.
"""

    raw_code = _generate_content(prompt)

    # --------------------------------------------------------
    # Remove accidental markdown fences
    # --------------------------------------------------------

    code = raw_code.replace("```python", "")
    code = code.replace("```", "")

    return code.strip()


# ============================================================
# GENERATE BUSINESS INSIGHT
# ============================================================

# ============================================================
# GENERATE BUSINESS INSIGHT
# ============================================================

def generate_insight(question, execution_result):

    prompt = f"""
You are a senior business data analyst.

Generate ONE concise business insight based ONLY on the
CURRENT USER QUESTION and the CURRENT ANALYSIS RESULT.

============================================================
CURRENT USER QUESTION
============================================================

{question}

============================================================
CURRENT ANALYSIS RESULT
============================================================

{execution_result}

============================================================
STRICT RULES
============================================================

1. The analysis result belongs to the CURRENT user question
   and CURRENT dataset.

2. Use ONLY the information contained in the CURRENT
   ANALYSIS RESULT.

3. Do NOT use information from previous questions.

4. Do NOT use information from previous datasets.

5. Do NOT assume the dataset is about any particular industry.

6. Do NOT assume specific column names.

7. Do NOT assume specific categories.

8. Do NOT invent numbers.

9. Do NOT invent trends.

10. Do NOT invent relationships.

11. Do NOT assume causation.

12. If the result contains numbers, use the actual numbers
    when they help explain the key finding.

13. Identify the most important:
    - trend
    - difference
    - pattern
    - relationship
    - distribution
    - outlier
    - comparison

    depending on what is actually present in the result.

14. If the result contains category counts, explain the
    meaningful difference between the categories.

15. If the result contains percentages or rates, mention
    the important percentage or rate difference.

16. If the result contains minimum, maximum, or average
    values, mention the important comparison when relevant.

17. If the result contains chart-related summary data,
    describe the main pattern shown by that summary.

18. If the analysis result does not contain enough reliable
    information to produce an insight, return exactly:

AI insight is temporarily unavailable. Your analysis result is still available above.

19. Maximum 2 sentences.

20. Use simple, professional, business-friendly language.

21. Do NOT mention:
    - Python
    - Pandas
    - code
    - API
    - Gemini
    - quota
    - rate limits
    - implementation details

22. Do NOT provide recommendations unless the analysis
    result clearly supports them.

23. Return ONLY the business insight.

============================================================
IMPORTANT
============================================================

Treat every request independently.

The dataset can be ANY type of dataset.

The question can be ANY valid data-analysis question.

The columns, categories, numbers, and patterns can be
different for every request.

Therefore, NEVER assume a particular dataset structure.

Read the CURRENT ANALYSIS RESULT carefully and generate
the insight specifically for that result.

Now generate ONLY the business insight in Human Language Natural way.
"""

    return _generate_content(prompt)
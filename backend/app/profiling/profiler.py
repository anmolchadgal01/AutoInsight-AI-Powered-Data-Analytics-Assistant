import pandas as pd


class DataProfiler:

    def __init__(self, dataframe):
        self.df = dataframe

    # ----------------------------
    # Basic Dataset Information
    # ----------------------------
    def basic_info(self):
        return {
            "rows": len(self.df),
            "columns": len(self.df.columns),
            "column_names": list(self.df.columns),
            "dtypes": self.df.dtypes.astype(str).to_dict(),
            "duplicates": int(self.df.duplicated().sum())
        }

    # ----------------------------
    # Missing Values
    # ----------------------------
    def missing_values(self):
        return self.df.isnull().sum().to_dict()

    # ----------------------------
    # Numeric Columns
    # ----------------------------
    def numeric_columns(self):
        return list(
            self.df.select_dtypes(include="number").columns
        )

    # ----------------------------
    # Categorical Columns
    # ----------------------------
    def categorical_columns(self):
        return list(
            self.df.select_dtypes(exclude="number").columns
        )

    # ----------------------------
    # Statistical Summary
    # ----------------------------
    def statistics(self):
        return (
            self.df.describe(include="all")
            .fillna("")
            .to_dict()
        )

    # ----------------------------
    # Correlation Matrix
    # ----------------------------
    def correlation(self):

        numeric_df = self.df.select_dtypes(include="number")

        if numeric_df.empty:
            return {}

        return (
            numeric_df.corr()
            .round(2)
            .to_dict()
        )

    # ----------------------------
    # Unique Values
    # ----------------------------
    def unique_values(self):
        return {
            col: int(self.df[col].nunique())
            for col in self.df.columns
        }

    # ----------------------------
    # Memory Usage
    # ----------------------------
    def memory_usage(self):
        memory = self.df.memory_usage(deep=True).sum()

        return {
            "memory_mb": round(memory / (1024 * 1024), 2)
        }

    # ----------------------------
    # Outlier Detection (IQR Method)
    # ----------------------------
    def outliers(self):

        outlier_count = {}

        numeric_cols = self.df.select_dtypes(include="number").columns

        for col in numeric_cols:

            q1 = self.df[col].quantile(0.25)
            q3 = self.df[col].quantile(0.75)

            iqr = q3 - q1

            lower = q1 - (1.5 * iqr)
            upper = q3 + (1.5 * iqr)

            count = (
                (self.df[col] < lower) |
                (self.df[col] > upper)
            ).sum()

            outlier_count[col] = int(count)

        return outlier_count
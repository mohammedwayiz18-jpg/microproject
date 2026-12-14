
import pandas as pd


def calculate_summary(df):
    if df.empty:
        return {
            "income": 0,
            "expenses": 0,
            "balance": 0
        }

    income = df.loc[
        df["type"] == "Income", "amount"
    ].sum()

    expenses = df.loc[
        df["type"] == "Expense", "amount"
    ].sum()

    return {
        "income": income,
        "expenses": expenses,
        "balance": income - expenses
    }


def category_analysis(df):
    expense_df = df[df["type"] == "Expense"]

    return expense_df.groupby(
        "category"
    )["amount"].sum().sort_values(
        ascending=False
    )


def monthly_analysis(df):
    if df.empty:
        return pd.DataFrame()

    expense_df = df[df["type"] == "Expense"].copy()

    expense_df["month"] = (
        expense_df["date"].dt.to_period("M").astype(str)
    )

    return expense_df.groupby(
        "month"
    )["amount"].sum().reset_index()


import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

from modules.database import (
    initialize_database,
    load_transactions,
    add_transaction
)

from modules.analytics import (
    calculate_summary,
    category_analysis,
    monthly_analysis
)

from modules.validation import validate_transaction
from utils.helpers import format_currency


# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Smart Expense Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ----------------------------------
# CUSTOM CSS
# ----------------------------------

css_path = Path("assets/style.css")

if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True
    )


# ----------------------------------
# INITIALIZATION
# ----------------------------------

initialize_database()

df = load_transactions()

if not df.empty:
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["amount"] = pd.to_numeric(
        df["amount"], errors="coerce"
    ).fillna(0)


def money(value):
    return f"₹{value:,.2f}"


# ----------------------------------
# SIDEBAR
# ----------------------------------

with st.sidebar:

    st.markdown("## 💰 SmartFinance")

    st.caption("PERSONAL FINANCE MANAGEMENT")

    st.divider()

    page = st.radio(
        "MAIN MENU",
        [
            "Dashboard",
            "Add Transaction",
            "Transaction History",
            "Analytics"
        ],
        label_visibility="visible"
    )

    st.divider()

    st.caption("SMART EXPENSE TRACKER")
    st.caption("Version 1.0.0")


# ----------------------------------
# HEADER
# ----------------------------------

st.markdown(
    '<div class="main-title">Smart Expense Tracker</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Manage your finances. Understand your spending. '
    'Make better decisions.'
    '</div>',
    unsafe_allow_html=True
)


# ----------------------------------
# DASHBOARD
# ----------------------------------

if page == "Dashboard":

    st.markdown("### Financial Overview")

    summary = calculate_summary(df)

    transaction_count = len(df)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Income",
            money(summary["income"])
        )

    with col2:
        st.metric(
            "Total Expenses",
            money(summary["expenses"])
        )

    with col3:
        st.metric(
            "Available Balance",
            money(summary["balance"])
        )

    with col4:
        st.metric(
            "Transactions",
            transaction_count
        )

    st.divider()

    # Charts section

    left, right = st.columns(2)

    with left:

        st.markdown("### Expense Distribution")

        category_data = category_analysis(df)

        if not category_data.empty:

            fig = px.pie(
                names=category_data.index,
                values=category_data.values,
                hole=0.65
            )

            fig.update_traces(
                textinfo="percent",
                textfont_size=12
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(t=20, b=20, l=10, r=10),
                showlegend=True,
                legend=dict(
                    orientation="h",
                    y=-0.15
                )
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.info("No expense data available yet.")

    with right:

        st.markdown("### Monthly Spending Trend")

        monthly_data = monthly_analysis(df)

        if not monthly_data.empty:

            fig = px.bar(
                monthly_data,
                x="month",
                y="amount",
                text_auto=".2s"
            )

            fig.update_traces(
                marker_color="#10B981",
                marker_line_width=0
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                xaxis_title="Month",
                yaxis_title="Amount (₹)",
                margin=dict(t=20, b=20, l=10, r=10)
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.info("No monthly expense data available.")

    st.divider()

    # Recent transactions

    st.markdown("### Recent Transactions")

    if not df.empty:

        recent = df.sort_values(
            "date",
            ascending=False
        ).head(5).copy()

        recent["date"] = recent["date"].dt.strftime(
            "%d %b %Y"
        )

        recent["amount"] = recent["amount"].apply(money)

        st.dataframe(
            recent,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Start by adding your first transaction.")


# ----------------------------------
# ADD TRANSACTION
# ----------------------------------

elif page == "Add Transaction":

    st.markdown("### Add New Transaction")

    st.caption(
        "Record your income and expenses to maintain "
        "your financial history."
    )

    with st.container(border=True):

        with st.form("transaction_form"):

            col1, col2 = st.columns(2)

            with col1:

                transaction_date = st.date_input(
                    "Transaction Date"
                )

                transaction_type = st.selectbox(
                    "Transaction Type",
                    ["Income", "Expense"]
                )

            with col2:

                category_options = (
                    ["Salary", "Business", "Investment", "Other"]
                    if transaction_type == "Income"
                    else [
                        "Food", "Transport", "Education",
                        "Shopping", "Bills", "Healthcare", "Other"
                    ]
                )

                category = st.selectbox(
                    "Category",
                    category_options
                )

                amount = st.number_input(
                    "Amount (₹)",
                    min_value=0.0,
                    step=100.0,
                    format="%.2f"
                )

            description = st.text_input(
                "Description",
                placeholder="Enter transaction details"
            )

            submitted = st.form_submit_button(
                "Save Transaction",
                use_container_width=True
            )

            if submitted:

                valid, message = validate_transaction(
                    amount,
                    category,
                    description
                )

                if valid:

                    transaction = {
                        "date": transaction_date,
                        "type": transaction_type,
                        "category": category,
                        "amount": amount,
                        "description": description
                    }

                    add_transaction(transaction)

                    st.success(
                        "Transaction saved successfully!"
                    )

                    st.rerun()

                else:
                    st.error(message)


# ----------------------------------
# TRANSACTION HISTORY
# ----------------------------------

elif page == "Transaction History":

    st.markdown("### Transaction History")

    if not df.empty:

        search = st.text_input(
            "Search by description or category"
        )

        filtered = df.copy()

        if search:
            mask = (
                filtered["description"].astype(str).str.contains(
                    search, case=False, na=False
                )
                |
                filtered["category"].astype(str).str.contains(
                    search, case=False, na=False
                )
            )

            filtered = filtered[mask]

        st.caption(
            f"Showing {len(filtered)} of {len(df)} transactions"
        )

        display_df = filtered.copy()

        display_df["date"] = display_df["date"].dt.strftime(
            "%d %b %Y"
        )

        display_df["amount"] = display_df["amount"].apply(money)

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        csv_data = filtered.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "Download Transaction Report",
            data=csv_data,
            file_name="financial_report.csv",
            mime="text/csv"
        )

    else:
        st.info("No transactions found.")


# ----------------------------------
# ANALYTICS
# ----------------------------------

elif page == "Analytics":

    st.markdown("### Financial Analytics")

    if not df.empty:

        expense_df = df[
            df["type"] == "Expense"
        ].copy()

        income_df = df[
            df["type"] == "Income"
        ].copy()

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Total Income",
                money(income_df["amount"].sum())
            )

        with col2:

            st.metric(
                "Total Expenses",
                money(expense_df["amount"].sum())
            )

        st.divider()

        category_data = category_analysis(df)

        if not category_data.empty:

            st.markdown("#### Category-wise Analysis")

            category_table = category_data.reset_index()

            category_table.columns = [
                "Category", "Total Amount"
            ]

            category_table["Total Amount"] = (
                category_table["Total Amount"].apply(money)
            )

            st.dataframe(
                category_table,
                use_container_width=True,
                hide_index=True
            )

        monthly_data = monthly_analysis(df)

        if not monthly_data.empty:

            st.markdown("#### Monthly Expense Comparison")

            fig = px.line(
                monthly_data,
                x="month",
                y="amount",
                markers=True,
                title="Monthly Spending Pattern"
            )

            fig.update_traces(
                line_color="#10B981",
                line_width=3
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    else:
        st.info(
            "Add transactions to generate financial analytics."
        )


# ----------------------------------
# FOOTER
# ----------------------------------

st.divider()

st.caption(
    "Smart Expense Tracker | Personal Finance Analytics "
    "| Built with Python, Streamlit, Pandas and Plotly"
)

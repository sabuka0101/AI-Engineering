import streamlit as st

st.set_page_config(
    page_title="Budget App",
)
st.title("Budget App")
st.caption("Track your daily expenses")

name = st.text_input("Expense name", placeholder="e.g. Coffee, Lunch")
amount = st.number_input("Amount (₾)", min_value=0.0, step=1.0)
category = st.selectbox("Category", ["Food", "Transport", "Other"])

if "expenses" not in st.session_state:
    st.session_state.expenses = []

if st.button("Add expense"):
    if amount > 0:
        st.session_state.expenses.append(
            {"Name": name, "Amount": amount, "Category": category}
        )
        st.success(f"Added: {name} — {amount} ₾")
    else:
        st.error("Please enter an amount greater than 0")

if st.session_state.expenses:
    st.subheader("My expenses")
    st.table(st.session_state.expenses)

    total = sum(e["Amount"] for e in st.session_state.expenses)
    st.metric("Total spent", f"{total} ₾")

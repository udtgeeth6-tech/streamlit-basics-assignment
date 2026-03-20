import streamlit as st
import pandas as pd

# Title and description
st.title("Sales Dashboard")
st.subheader("View and analyze sales by category")

# Hardcoded dataset
data = {
    "Product": ["Laptop", "Shirt", "Mobile", "Jeans", "Tablet"],
    "Category": ["Electronics", "Clothing", "Electronics", "Clothing", "Electronics"],
    "Sales": [75000, 15000, 50000, 20000, 30000]
}

df = pd.DataFrame(data)

# Sidebar filter
st.sidebar.header("Filter Options")
categories = df["Category"].unique()
selected_category = st.sidebar.selectbox("Select Category", categories)

# Filtered data
filtered_df = df[df["Category"] == selected_category]

# Main content
st.write(f"### Sales Data for {selected_category}")
st.dataframe(filtered_df)

# Line chart
st.write("### Sales Trend")
st.line_chart(filtered_df.set_index("Product")["Sales"])
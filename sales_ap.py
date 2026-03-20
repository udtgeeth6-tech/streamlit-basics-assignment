import streamlit as st
import pandas as pd

# Title and subheader
st.title("Sales Dashboard")
st.subheader("Filter product sales by category")

# Hardcoded dataset
data = {
    "Product": ["Laptop", "Shirt", "Mobile", "Jeans", "Tablet"],
    "Category": ["Electronics", "Clothing", "Electronics", "Clothing", "Electronics"],
    "Sales": [75000, 15000, 50000, 20000, 30000]
}

df = pd.DataFrame(data)

# Dropdown for category filter
categories = df["Category"].unique()
selected_category = st.selectbox("Select Category", categories)

# Filter dataframe
filtered_df = df[df["Category"] == selected_category]

# Display filtered data
st.dataframe(filtered_df)
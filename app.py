import streamlit as st
import pandas as pd

# Load breach dataset
data = pd.read_csv("breaches.csv")

# Dashboard title
st.title("DarkWatch - Cyber Threat Intelligence Dashboard")

# User input
email = st.text_input("Enter Email Address")

# Search button
if st.button("Check Breach Status"):

    # Find matching email
    result = data[data["email"] == email]

    # If email found
    if not result.empty:

        st.error("Email Found in Breach Database!")

        # Show breach details
        for index, row in result.iterrows():

            st.write("Source:", row["source"])
            st.write("Leaked Password:", row["password"])

            # Risk level
            st.warning("Risk Level: HIGH")

    else:
        st.success("No Breach Found")
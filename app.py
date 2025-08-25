import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.title("Data Analysis from MDM Project")

# Read the dataset
df = pd.read_csv('heart_2022_with_nans.csv')

# Display a chart
st.subheader("Distribution of BMI")
fig, ax = plt.subplots()
sns.histplot(df['BMI'], bins=20, kde=True, ax=ax)
st.pyplot(fig)

# Show a sample of the data
st.subheader("Sample Data")
st.write(df.head())

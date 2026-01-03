import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="PFAS → Methylation & Immune Activation (Simulated)")

# -----------------------------
# Load dataset
# -----------------------------
df = pd.read_csv("pfas_dmr_data.csv")

st.title("PFAS Exposure → DNA Methylation & Immune Activation Modeling")

st.write("Dataset preview:")
st.dataframe(df.head())

# -----------------------------
# Required columns
# -----------------------------
feature_col = "pfas_exposure"
target_col = "meth.diff"
q_col = "q value"

required_cols = [feature_col, target_col, q_col]
for col in required_cols:
    if col not in df.columns:
        st.error(f"Required column '{col}' not found in dataset.")
        st.stop()

# -----------------------------
# Clean data
# -----------------------------
df_model = df[required_cols].dropna()

if len(df_model) < 2:
    st.error("Not enough data to train models.")
    st.stop()

X = df_model[[feature_col]]
y = df_model[target_col]

# =====================================================
# TOGGLE: SIMULATED IMMUNE PHENOTYPE
# =====================================================
use_simulated_phenotype = st.toggle(
    "Enable simulated immune activation index (method testing only)",
    value=False
)

if use_simulated_phenotype:
    st.warning(
        "Immune activation is SIMULATED using methylation effects. "
        "This is for pipeline validation only and does not represent real biology."
    )

# =====================================================
# SECTION 1: PREDICTIVE MODEL (PFAS → METHYLATION)
# =====================================================
st.header("Predictive Model: PFAS → DNA Methylation")

predictive_model = LinearRegression()
predictive_model.fit(X, y)

pfas_min = fl_

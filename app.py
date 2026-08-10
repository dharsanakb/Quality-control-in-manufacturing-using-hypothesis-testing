# ------------------------------------------------------------
# QUALITY CONTROL IN MANUFACTURING USING HYPOTHESIS TESTING
# Authors: Adith Kiran Kumar, Dharsana K B, Hampana S S
# ------------------------------------------------------------

import streamlit as st
import pandas as pd
import numpy as np
from scipy import stats
import seaborn as sns
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# PAGE SETUP
# ------------------------------------------------------------
st.set_page_config(page_title="Quality Control in Manufacturing", layout="wide")
st.title("🏭 Quality Control in Manufacturing using Hypothesis Testing")

st.markdown("""
This app evaluates whether machines produce bolts that meet *target specifications*  
using *One-Sample t-Tests* and provides interactive dashboards for engineers.
""")

# ------------------------------------------------------------
# SIDEBAR SETTINGS
# ------------------------------------------------------------
st.sidebar.header("⚙ Setup Parameters")
TARGET_MEAN = st.sidebar.number_input("🎯 Target Diameter (mm)", value=10.00, step=0.01)
TOLERANCE = st.sidebar.number_input("± Tolerance (mm)", value=0.05, step=0.01)
ALPHA = st.sidebar.slider("Significance Level (α)", 0.01, 0.10, 0.05)
num_machines = st.sidebar.slider("Number of Machines", 1, 5, 3)

# ------------------------------------------------------------
# DATA INPUT
# ------------------------------------------------------------
st.subheader("📦 Choose Data Input Method")
input_method = st.radio("How would you like to enter data?", ["Manual Entry", "Upload Dataset"])
data = []

# -------------------------
# Manual Entry
# -------------------------
if input_method == "Manual Entry":
    st.markdown("Enter bolt diameters for each machine (comma-separated).")
    for i in range(num_machines):
        machine_name = st.text_input(f"Machine {i+1} Name:", value=f"M{i+1}")
        n_bolts = st.number_input(f"Number of bolts inspected for {machine_name}:", 1, 100, 5, key=f"n_{i}")
        obs_text = st.text_area(f"Diameters for {machine_name} (comma-separated):", key=f"obs_{i}")
        if obs_text.strip():
            try:
                diameters = [float(x.strip()) for x in obs_text.split(",") if x.strip() != ""]
                if len(diameters) != n_bolts:
                    st.error(f"You entered {len(diameters)} values for {machine_name}, expected {n_bolts}.")
                else:
                    for j, d in enumerate(diameters, start=1):
                        bolt_id = f"{machine_name}_B{j}"
                        data.append({"Machine": machine_name, "BoltID": bolt_id, "Diameter_mm": d})
            except ValueError:
                st.error(f"Invalid input for {machine_name}. Please enter numeric values separated by commas.")

# -------------------------
# CSV / Excel Upload
# -------------------------
elif input_method == "Upload Dataset":
    st.markdown("Upload a CSV or Excel file with columns: Machine, BoltID, Diameter_mm")
    uploaded_file = st.file_uploader("Upload file", type=["csv", "xlsx"])
    if uploaded_file:
        try:
            if uploaded_file.name.endswith(".csv"):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            st.success("Dataset uploaded successfully!")
        except Exception as e:
            st.error(f"Error reading file: {e}")
    else:
        st.stop()

# Convert manual data to DataFrame
if input_method == "Manual Entry":
    if not data:
        st.warning("Please enter at least one machine's data.")
        st.stop()
    df = pd.DataFrame(data)
    st.success("✅ Data recorded successfully!")

# ------------------------------------------------------------
# TOLERANCE CHECK
# ------------------------------------------------------------
df["Deviation"] = df["Diameter_mm"] - TARGET_MEAN
df["Within_Tolerance"] = df["Diameter_mm"].between(TARGET_MEAN - TOLERANCE, TARGET_MEAN + TOLERANCE)
df["Status"] = np.where(df["Within_Tolerance"], "✅ OK", "❌ Out of Spec")

# ------------------------------------------------------------
# DATA PREVIEW
# ------------------------------------------------------------
st.subheader("📋 Inspection Results (Bolt Level)")
st.dataframe(df, use_container_width=True)

# ------------------------------------------------------------
# MACHINE-LEVEL SUMMARY
# ------------------------------------------------------------
st.subheader("📊 Machine Summary")
summary = df.groupby("Machine").agg(
    Sample_Size=("Diameter_mm", "count"),
    Mean=("Diameter_mm", "mean"),
    Std_Dev=("Diameter_mm", "std"),
    Out_of_Spec=("Within_Tolerance", lambda x: np.sum(~x)),
    Out_of_Spec_Rate=("Within_Tolerance", lambda x: round(np.mean(~x) * 100, 2))  # % Out of Spec
).reset_index()
summary.rename(columns={"Out_of_Spec_Rate": "% Out of Spec"}, inplace=True)
st.dataframe(summary.style.format(precision=4), use_container_width=True)

# ------------------------------------------------------------
# HYPOTHESIS TESTING
# ------------------------------------------------------------
st.subheader("🧪 Hypothesis Test per Machine")
results = []
for machine, group in df.groupby("Machine"):
    sample = group["Diameter_mm"]
    t_stat, p_val = stats.ttest_1samp(sample, popmean=TARGET_MEAN)
    decision = "✅ Fail to Reject H₀" if p_val >= ALPHA else "❌ Reject H₀"
    results.append([machine, len(sample), round(np.mean(sample), 4), round(np.std(sample, ddof=1), 4),
                    round(t_stat, 3), round(p_val, 4), decision])

results_df = pd.DataFrame(results, columns=["Machine", "Sample Size", "Mean", "Std Dev", "t-Stat", "p-Value", "Decision"])
st.dataframe(results_df, use_container_width=True)

# ------------------------------------------------------------
# DISTRIBUTION PLOTS
# ------------------------------------------------------------
st.subheader("📊 Distribution of Bolt Diameters")
fig, ax = plt.subplots(figsize=(10, 5))
sns.histplot(df, x="Diameter_mm", hue="Machine", multiple="stack", kde=True, palette="tab10", ax=ax)
ax.axvline(TARGET_MEAN, color="green", linestyle="--", label=f"Target = {TARGET_MEAN}")
ax.set_title("Diameter Distribution by Machine")
ax.set_xlabel("Diameter (mm)")
ax.set_ylabel("Count")
ax.legend()
st.pyplot(fig)

# ------------------------------------------------------------
# SCATTER PLOT BY MACHINE
# ------------------------------------------------------------
st.subheader("📈 Bolt Diameter Trend by Machine")
fig2, ax2 = plt.subplots(figsize=(10, 5))
sns.scatterplot(data=df, x="BoltID", y="Diameter_mm", hue="Machine", style="Status", s=100)
ax2.axhline(TARGET_MEAN, color="green", linestyle="--", label=f"Target = {TARGET_MEAN}")
ax2.set_xticklabels(df["BoltID"], rotation=45, ha="right")
ax2.set_ylabel("Diameter (mm)")
ax2.set_title("Bolt Diameters by Machine")
ax2.legend()
st.pyplot(fig2)

# ------------------------------------------------------------
# INTERPRETATION & CONCLUSION
# ------------------------------------------------------------
st.subheader("🧠 Summary Interpretation")
st.markdown(f"""
- *Target Mean:* {TARGET_MEAN} mm  
- *Tolerance:* ±{TOLERANCE} mm  
- *Significance Level (α):* {ALPHA}  

### Key Insights:
- Bolts outside tolerance are flagged ❌ in the table.  
- Machines with *p < α* are off-target → recalibration needed.  
- Machines with *p ≥ α* are in control → process stable.  
- % Out of Spec provides quick insight into production consistency.
""")

st.subheader("📘 Final Conclusion")
st.markdown("""
The app allows engineers to evaluate machine performance quickly using hypothesis testing and tolerance checks.  
Machines producing bolts outside the target mean or with high % Out of Spec should be monitored or recalibrated.  
This approach aligns with real-world Six Sigma and SPC practices in manufacturing.
""")
st.success("✅ Analysis complete — bolts checked, machines evaluated, results ready for quality log.")
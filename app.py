import streamlit as st
import pandas as pd

st.set_page_config(page_title="Employee Salary Dashboard", layout="wide")

st.markdown("""
<style>
.stApp { background-color: #000000 !important; }
h1 { color: #FF2E93 !important; text-align: center; font-size: 38px !important; }
h2, h3, p, label, span { color: white !important; }
div[data-testid="metric"] { background-color: #FF2E93 !important; padding: 10px !important; border-radius: 12px !important; }
div[data-testid="metric"] label, div[data-testid="metric"] div { color: white !important; font-size: 14px !important; }
section[data-testid="stSidebar"] { background-color: #1A1A1A !important; }
</style>
""", unsafe_allow_html=True)

st.title("✨ EMPLOYEE SALARY DASHBOARD ✨")

data = {
    'Employee': ['Ayesha','Ali','Sara','Ahmed','Fatima','Bilal','Hira','Usman','Maryam','Hassan','Zara','Danish','Sana','Umar','Noor','Hamza','Mahnoor','Arslan','Aiza','Saad'],
    'Gender': ['Female','Male','Female','Male','Female','Male','Female','Male','Female','Male','Female','Male','Female','Male','Female','Male','Female','Male','Female','Male'],
    'Education': ['Bachelor','Master','PhD','Bachelor','Master','Bachelor','Master','PhD','Bachelor','Master','Bachelor','PhD','Master','Bachelor','Bachelor','Master','PhD','Bachelor','Master','PhD'],
    'Department': ['IT','HR','IT','Finance','IT','Finance','HR','IT','Finance','IT','HR','IT','Finance','IT','HR','Finance','IT','HR','IT','Finance'],
    'Age': [25,30,35,28,40,32,27,33,29,38,26,31,34,36,24,39,28,30,32,37],
    'Experience_Years': [2,5,10,3,15,7,4,8,5,12,3,6,9,11,1,14,4,6,7,13],
    'Monthly_Salary': [40000,55000,80000,48000,110000,65000,52000,75000,60000,95000,45000,68000,82000,90000,38000,105000,54000,62000,70000,98000]
}
df = pd.DataFrame(data)

# AI - SIDE CORNER ME
st.sidebar.markdown("## 🤖 AI Salary Predictor")
a_age = st.sidebar.slider("Your Age", 20, 60, 30)
a_exp = st.sidebar.slider("Your Experience", 0, 20, 5)
a_dept = st.sidebar.selectbox("Your Department", ["IT","HR","Finance"])
a_edu = st.sidebar.selectbox("Your Education", ["Bachelor","Master","PhD"])
pred = 30000 + (a_age*500) + (a_exp*4000) + (15000 if a_dept=="IT" else 5000 if a_dept=="Finance" else 0) + (10000 if a_edu=="Master" else 20000 if a_edu=="PhD" else 0)
st.sidebar.success(f"AI Salary: {int(pred)} PKR")

# SMALL BOXES
c1,c2,c3,c4 = st.columns(4)
c1.metric("Total Employees", len(df))
c2.metric("Avg Salary", int(df['Monthly_Salary'].mean()))
c3.metric("Highest Salary", int(df['Monthly_Salary'].max()))
c4.metric("5+ Years", len(df[df['Experience_Years']>=5]))

col1, col2 = st.columns(2)
with col1:
    st.subheader("Salary by Department")
    st.bar_chart(df.groupby('Department')['Monthly_Salary'].mean())
with col2:
    st.subheader("Salary by Gender")
    st.bar_chart(df.groupby('Gender')['Monthly_Salary'].mean())

col3, col4 = st.columns(2)
with col3:
    st.subheader("Salary by Education")
    st.bar_chart(df.groupby('Education')['Monthly_Salary'].mean())
with col4:
    st.subheader("Experience vs Salary")
    st.line_chart(df.sort_values('Experience_Years')[['Experience_Years','Monthly_Salary']].set_index('Experience_Years'))

st.subheader("Full Employee Record - Colorful Sheet")

def color_row(row):
    if row.name % 2 == 0:
        return ['background-color: #FF2E93; color: white; font-weight: bold'] * len(row)
    else:
        return ['background-color: #FFE4F1; color: black; font-weight: bold'] * len(row)

styled = df.style.apply(color_row, axis=1).set_table_styles([
    {'selector': 'th', 'props': [('background-color', '#FF2E93'), ('color', 'white'), ('font-size', '16px')]}
])
st.dataframe(styled, use_container_width=True)
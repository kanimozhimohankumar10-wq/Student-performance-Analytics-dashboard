import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------
# Load Dataset
# ---------------------------------

df = pd.read_csv("student_data.csv")

# ---------------------------------
# Calculate Metrics
# ---------------------------------

df["Average"]=(

    df["Math"]+
    df["Science"]+
    df["English"]

)/3

def grade(avg):

    if avg>=90:
        return "A"

    elif avg>=80:
        return "B"

    elif avg>=70:
        return "C"

    elif avg>=60:
        return "D"

    else:
        return "F"

df["Grade"]=df["Average"].apply(
    grade
)

# ---------------------------------
# Dashboard Title
# ---------------------------------

st.title(
"Student Performance Analytics Dashboard"
)

st.subheader(
"Student Dataset"
)

st.dataframe(df)

# ---------------------------------
# Summary Statistics
# ---------------------------------

st.subheader(
"Performance Statistics"
)

st.write(
df.describe()
)

# ---------------------------------
# Top Performer
# ---------------------------------

top_student=df.loc[
df["Average"].idxmax()
]

st.subheader(
"Top Performer"
)

st.write(top_student)

# ---------------------------------
# Subject Average Chart
# ---------------------------------

st.subheader(
"Subject Wise Average"
)

subject_avg=[

df["Math"].mean(),

df["Science"].mean(),

df["English"].mean()

]

subjects=[

"Math",
"Science",
"English"

]

fig,ax=plt.subplots()

ax.bar(
subjects,
subject_avg
)

ax.set_ylabel(
"Average Marks"
)

st.pyplot(fig)

# ---------------------------------
# Student Performance Chart
# ---------------------------------

st.subheader(
"Student Average Marks"
)

fig2,ax2=plt.subplots()

ax2.plot(

df["Student"],
df["Average"],
marker="o"

)

plt.xticks(rotation=45)

ax2.set_ylabel(
"Average"
)

st.pyplot(fig2)

# ---------------------------------
# Grade Distribution
# ---------------------------------

st.subheader(
"Grade Distribution"
)

grade_counts=df[
"Grade"
].value_counts()

fig3,ax3=plt.subplots()

ax3.pie(

grade_counts,

labels=grade_counts.index,

autopct="%1.1f%%"

)

st.pyplot(fig3)

# ---------------------------------
# Student Search
# ---------------------------------

st.subheader(
"Search Student"
)

name=st.text_input(
"Enter Student Name"
)

if name:

    result=df[
df["Student"].str.lower()==name.lower()
]

    if len(result)>0:

        st.write(result)

    else:

        st.write(
        "Student Not Found"
        )
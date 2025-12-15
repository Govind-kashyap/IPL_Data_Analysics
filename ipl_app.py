import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="IPL Data Analysis",
    layout="wide"
)

st.title(" IPL Data Analysis Web Application")
st.markdown("Upload IPL CSV file and analyze team performance visually.")

# =========================
# FILE UPLOAD
# =========================
uploaded_file = st.file_uploader(" Upload IPL CSV File", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.success(" File Uploaded Successfully!")

    # =========================
    # DATA OVERVIEW
    # =========================
    st.subheader(" Dataset Overview")
    col1, col2 = st.columns(2)

    with col1:
        st.write("**Total Matches:**", len(df))
    with col2:
        st.write("**Total Columns:**", len(df.columns))

    st.dataframe(df.head())

    # =========================
    # DATA DESCRIPTION
    # =========================
    st.subheader(" Statistical Summary")
    st.write(df.describe())

    # =========================
    # TEAM PERFORMANCE
    # =========================
    st.subheader(" Team Performance Summary")
    team_summary = df.groupby("team")[["runs", "wickets"]].sum()
    st.dataframe(team_summary)

    # =========================
    # HIGHEST & LOWEST SCORE
    # =========================
    st.subheader(" Highest & ❄ Lowest Score")
    col3, col4 = st.columns(2)

    with col3:
        st.write("**Highest Score Match:**")
        st.write(df.loc[df["runs"].idxmax()])

    with col4:
        st.write("**Lowest Score Match:**")
        st.write(df.loc[df["runs"].idxmin()])

    # =========================
    # WINS ANALYSIS
    # =========================
    if "won" in df.columns:
        st.subheader(" Win Analysis")

        win_percent = (df["won"].value_counts()["Yes"] / len(df)) * 100
        st.write(f"**Win Percentage:** {win_percent:.2f}%")

        team_wins = df[df["won"] == "Yes"]["team"].value_counts()
        st.write("**Wins by Each Team:**")
        st.bar_chart(team_wins)

        best_team = team_wins.idxmax()
        st.success(f" Best Performing Team: {best_team}")
    else:
        st.warning(" 'won' column not found.")

    # =========================
    # VISUALIZATIONS
    # =========================
    st.subheader(" Visual Analysis")

    sns.set_style("whitegrid")

    col5, col6 = st.columns(2)

    with col5:
        st.write("### Runs by Team")
        fig1 = plt.figure(figsize=(6,4))
        sns.barplot(x=df["team"], y=df["runs"])
        plt.xticks(rotation=45)
        st.pyplot(fig1)

    with col6:
        st.write("### Wickets by Team")
        fig2 = plt.figure(figsize=(6,4))
        sns.barplot(x=df["team"], y=df["wickets"])
        plt.xticks(rotation=45)
        st.pyplot(fig2)

    if "won" in df.columns:
        st.write("### Win vs Loss")
        fig3 = plt.figure(figsize=(3,3))
        df["won"].value_counts().plot.pie(autopct="%0.01f%%")
        plt.ylabel("")
        st.pyplot(fig3) 

    st.write("### Runs vs Wickets")
    fig4 = plt.figure(figsize=(7,4))
    sns.scatterplot(data=df, x="runs", y="wickets", hue="team", s=100)
    st.pyplot(fig4)

else:
    st.info("⬆ Please upload a CSV file to start analysis.")

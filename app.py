import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# LOAD DATA
# =========================
df = pd.read_csv("movies_featured_final.csv")

st.set_page_config(layout="wide")

# =========================
# TITLE
# =========================
st.title("🎬 Movie Buzz & Performance Dashboard")

st.markdown("Analyze movie trends, buzz, and performance indicators.")

# =========================
# SIDEBAR FILTERS
# =========================
st.sidebar.header("Filters")

# Language filter
languages = st.sidebar.multiselect(
    "Select Language",
    options=df["language"].unique(),
    default=df["language"].unique()
)

# Month filter
months = st.sidebar.multiselect(
    "Select Release Month",
    options=sorted(df["release_month"].dropna().unique()),
    default=sorted(df["release_month"].dropna().unique())
)

# Apply filters
filtered_df = df[
    (df["language"].isin(languages)) &
    (df["release_month"].isin(months))
]

# =========================
# KEY METRICS
# =========================
col1, col2, col3 = st.columns(3)

col1.metric("Total Movies", len(filtered_df))
col2.metric("Avg Buzz Score", round(filtered_df["buzz_score"].mean(), 2))
col3.metric("Avg Rating", round(filtered_df["imdb_rating"].mean(), 2))

# =========================
# TOP MOVIES
# =========================
st.subheader("🔥 Top Trending Movies")

top_movies = filtered_df.sort_values("buzz_score", ascending=False).head(10)

st.dataframe(top_movies[[
    "movie_name", "buzz_score", "imdb_rating", "combined_star_power"
]])

# =========================
# GENRE ANALYSIS
# =========================
st.subheader("🎭 Genre Engagement")

df_genre = filtered_df.copy()
df_genre["genre_ids"] = df_genre["genre_ids"].astype(str).str.split(",")
df_genre = df_genre.explode("genre_ids")

genre_eng = df_genre.groupby("genre_ids")["engagement_rate"].mean().sort_values(ascending=False).head(10)

fig, ax = plt.subplots()
genre_eng.plot(kind="bar", ax=ax)
st.pyplot(fig)

# =========================
# MONTHLY BUZZ
# =========================
st.subheader("📅 Buzz by Month")

month_buzz = filtered_df.groupby("release_month")["buzz_score"].mean()

fig, ax = plt.subplots()
month_buzz.plot(kind="bar", ax=ax)
st.pyplot(fig)

# =========================
# STAR POWER VS BUZZ
# =========================
st.subheader("⭐ Star Power vs Buzz")

fig, ax = plt.subplots()
ax.scatter(filtered_df["combined_star_power"], filtered_df["buzz_score"])
ax.set_xlabel("Star Power")
ax.set_ylabel("Buzz Score")

st.pyplot(fig)

# =========================
# HYPE VS QUALITY
# =========================
st.subheader("⚖️ Hype vs Quality")

fig, ax = plt.subplots()
ax.scatter(filtered_df["buzz_score"], filtered_df["imdb_rating"])
ax.set_xlabel("Buzz Score")
ax.set_ylabel("IMDb Rating")

st.pyplot(fig)
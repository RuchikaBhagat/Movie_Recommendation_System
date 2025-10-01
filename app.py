import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import streamlit as st

# Load the data (inside the ml-latest-small folder)
movies = pd.read_csv("ml-latest-small/movies.csv")
ratings = pd.read_csv("ml-latest-small/ratings.csv")

# Create User-Movie Matrix
user_movie_matrix = ratings.pivot_table(index='userId', columns='movieId', values='rating')
user_movie_matrix = user_movie_matrix.fillna(0)

# Compute similarity between movies
movie_similarity = cosine_similarity(user_movie_matrix.T)
movie_similarity_df = pd.DataFrame(movie_similarity, 
                                   index=user_movie_matrix.columns, 
                                   columns=user_movie_matrix.columns)

# Recommendation function
def recommend_movies(movie_id, num_recommendations=5):
    similar_scores = movie_similarity_df[movie_id].sort_values(ascending=False)
    similar_movies = similar_scores.iloc[1:num_recommendations+1].index
    return movies[movies['movieId'].isin(similar_movies)][['movieId', 'title']]

# Streamlit UI
st.title("🎬 Movie Recommendation System")

movie_list = movies['title'].values
selected_movie = st.selectbox("Select a movie:", movie_list)

if st.button("Recommend"):
    movie_id = movies[movies['title'] == selected_movie]['movieId'].values[0]
    recs = recommend_movies(movie_id, 5)
    st.write("Recommended Movies:")
    st.table(recs[['title']])

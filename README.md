# Movie Recommendation System

## Overview
A **Movie Recommendation System** suggests movies to users based on their preferences using **Machine Learning (Collaborative Filtering)**.  
This mini-project demonstrates how similar users’ ratings can be used to recommend movies, just like Netflix, Amazon, or Spotify.

---

## Problem Statement
We aim to recommend movies to a user based on what other similar users liked.  
**Collaborative Filtering** is used here — if User A likes movies X and Y, and User B likes X, then we can recommend Y to User B.

**Example:**  
- User A likes *Toy Story* and *Finding Nemo*  
- User B likes *Toy Story*  
- Recommend *Finding Nemo* to User B  

---

## Dataset
We used the **MovieLens Dataset**, a popular dataset for movie recommendations:  

- **movies.csv** → contains movie IDs and titles  
- **ratings.csv** → contains user IDs, movie IDs, and ratings (1–5)  

Dataset Link: [MovieLens Dataset](https://grouplens.org/datasets/movielens/)

---

## Approach / Methodology
1. **Load Data** → Read movies.csv & ratings.csv  
2. **User-Movie Matrix** → Rows = users, Columns = movies, Values = ratings  
3. **Similarity Calculation** → Use cosine similarity to find how similar two movies are  
4. **Recommendation Function** → Given a movie, find the most similar movies  
5. **Web App (Streamlit)** → Interactive UI to select a movie and get recommendations  

---

## How to Run
1. Clone this repository:

git clone https://github.com/<your-username>/Movie_Recommendation_System.git

2. Navigate to the project folder:

cd Movie_Recommendation_System

3. Install required packages:

pip install -r requirements.txt

4. Run the Streamlit app:

streamlit run app.py

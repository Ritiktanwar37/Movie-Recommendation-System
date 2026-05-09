import streamlit as st
import pickle
import os

# Get current file directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Correct file paths
movies_path = os.path.join(BASE_DIR, "movies.pkl")
similarity_path = os.path.join(BASE_DIR, "similarity.pkl")

# Load data
new_df = pickle.load(open(movies_path, 'rb'))
similarity = pickle.load(open(similarity_path, 'rb'))

# Recommendation function
def recommend(movie):
    movie_index = new_df[new_df['title'] == movie].index[0]
    distance = similarity[movie_index]
    movies_list = sorted(list(enumerate(distance)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(new_df.iloc[i[0]].title)

    return recommended_movies


# UI
st.title("🎬 Movie Recommender System")

movie_name = st.selectbox(
    "Select a movie",
    new_df['title'].values
)

if st.button("Recommend"):
    results = recommend(movie_name)

    st.write("### Recommended Movies:")
    for movie in results:
        st.write(movie)
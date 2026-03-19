import streamlit as st
import pickle
import pandas as pd
import os
st.write("Current working directory:", os.getcwd())


movies_dict = pickle.load(open("movies_dict.pkl","rb"))
movies =pd.DataFrame(movies_dict)
new_df = pickle.load(open("movies.pkl","rb"))

similarity = pickle.load(open("similarity.pkl","rb"))

def recommend(movie):
    movie_index = new_df[new_df['title']== movie].index[0]
    distances = similarity[movie_index]
   

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]  

    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    
    return recommended_movies




st.title("Movie Recommender System")

with st.form("contact_form"):
    selected_movie_name = st.selectbox(
        "How would you like to be contacted?",
        movies['title'].values)
    
    submitted = st.form_submit_button("Recommend")
    if submitted :
        recommendations = recommend(selected_movie_name)
        for i in recommendations:
            st.write (i)




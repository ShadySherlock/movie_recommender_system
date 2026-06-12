import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import requests

# Set page configuration for a premium look
st.set_page_config(page_title="Movie Recommender System", layout="wide", page_icon="🎥")

# Apply some custom CSS for better aesthetics
st.markdown("""
<style>
    .reportview-container {
        background: #0E1117;
    }
    .stSelectbox label {
        font-size: 1.2rem !important;
        font-weight: 600 !important;
    }
    .poster-img {
        border-radius: 10px;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.5);
    }
</style>
""", unsafe_allow_html=True)

st.title("🍿 Movie Recommender System")
st.markdown("Discover your next favorite movie! Select a movie you love, and we'll suggest 5 similar movies based on genres, keywords, cast, and directors.")

# Get TMDB API Key from Streamlit Secrets
api_key = st.secrets.get("TMDB_API_KEY", "")

@st.cache_data
def fetch_poster(movie_id, api_key):
    if not api_key:
        return "https://via.placeholder.com/500x750.png?text=API+Key+Required"
    
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"
        response = requests.get(url)
        data = response.json()
        
        if 'poster_path' in data and data['poster_path']:
            poster_path = data['poster_path']
            full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
            return full_path
        else:
            return "https://via.placeholder.com/500x750.png?text=No+Poster+Available"
    except Exception as e:
        return "https://via.placeholder.com/500x750.png?text=Error"

# Load Data and Model
@st.cache_data
def load_data():
    url = 'https://raw.githubusercontent.com/rashida048/Datasets/master/movie_dataset.csv'
    df = pd.read_csv(url)
    
    features = ['genres', 'keywords', 'tagline', 'cast', 'director']
    for feature in features:
        df[feature] = df[feature].fillna('')
        
    def combine_features(row):
        return row['genres'] + ' ' + row['keywords'] + ' ' + row['tagline'] + ' ' + row['cast'] + ' ' + row['director']
        
    df['combined_features'] = df.apply(combine_features, axis=1)
    
    cv = CountVectorizer()
    count_matrix = cv.fit_transform(df['combined_features'])
    similarity = cosine_similarity(count_matrix)
    
    return df, similarity

# Loading state
with st.spinner('Loading movies data...'):
    df, similarity = load_data()

# Helper functions
def get_index_from_title(title):
    try:
        return df[df.title.str.lower() == title.lower()]["index"].values[0]
    except IndexError:
        return None

def recommend(movie_title):
    movie_index = get_index_from_title(movie_title)
    if movie_index is None:
        return [], []
        
    similar_movies = list(enumerate(similarity[movie_index]))
    sorted_similar_movies = sorted(similar_movies, key=lambda x: x[1], reverse=True)
    
    recommended_movies = []
    recommended_movies_posters = []
    
    # Get top 5
    count = 0
    for movie_tuple in sorted_similar_movies:
        if count == 0:  # Skip the selected movie itself
            count += 1
            continue
            
        index = movie_tuple[0]
        movie_id = df.iloc[index]['id']
        title = df.iloc[index]['title']
        
        recommended_movies.append(title)
        recommended_movies_posters.append(fetch_poster(movie_id, api_key))
        
        count += 1
        if count > 5:
            break
            
    return recommended_movies, recommended_movies_posters

# UI - Movie Selection
movie_list = df['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendations', type="primary"):
    with st.spinner('Fetching recommendations...'):
        names, posters = recommend(selected_movie)
        
        st.markdown("---")
        
        # Display selected movie poster alongside recommendations
        selected_movie_id = df[df['title'] == selected_movie]['id'].values[0]
        selected_poster = fetch_poster(selected_movie_id, api_key)
        
        st.subheader(f"Because you liked **{selected_movie}**")
        
        # Layout: 1 column for selected movie, 5 for recommendations
        col_main, col_spacing, col1, col2, col3, col4, col5 = st.columns([2, 0.5, 2, 2, 2, 2, 2])
        
        with col_main:
            st.markdown("### Selected Movie")
            st.image(selected_poster, use_container_width=True)
            
        with col1:
            st.markdown("### Rec 1")
            st.text(names[0])
            st.image(posters[0], use_container_width=True)
        with col2:
            st.markdown("### Rec 2")
            st.text(names[1])
            st.image(posters[1], use_container_width=True)
        with col3:
            st.markdown("### Rec 3")
            st.text(names[2])
            st.image(posters[2], use_container_width=True)
        with col4:
            st.markdown("### Rec 4")
            st.text(names[3])
            st.image(posters[3], use_container_width=True)
        with col5:
            st.markdown("### Rec 5")
            st.text(names[4])
            st.image(posters[4], use_container_width=True)

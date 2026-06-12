# 🍿 Movie Recommender System

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-url.streamlit.app)

A sleek, interactive, Content-Based Movie Recommendation System built with **Python**, **Scikit-Learn**, and **Streamlit**. 

This application allows users to search for their favorite movie and instantly receive 5 highly relevant movie recommendations. It fetches and displays high-quality movie posters dynamically using the **TMDB API**, providing a premium user experience.

![App Screenshot](https://via.placeholder.com/1000x500.png?text=Replace+this+with+a+screenshot+of+your+app)

---

## ✨ Features
- **Content-Based Filtering:** Recommends movies based on metadata similarities (Genres, Keywords, Taglines, Cast, and Director).
- **Cosine Similarity:** Uses advanced natural language processing (CountVectorizer) to mathematically calculate the similarity between over 4,800 movies.
- **Dynamic Posters:** Connects with the TMDB API to fetch real-time movie posters.
- **Lightning Fast:** Implements Streamlit caching (`@st.cache_data`) so the heavy machine learning matrix computations are only performed once, making the app blazingly fast on subsequent runs.
- **Interactive UI:** A dark-themed, modern, and responsive web interface.

---

## 🛠️ Tech Stack
- **Python:** Core programming language.
- **Pandas:** For data manipulation and cleaning.
- **Scikit-Learn:** For vectorizing text features and computing the Cosine Similarity matrix.
- **Streamlit:** For building the interactive web application interface.
- **Requests:** For handling API calls to TMDB.

---

## 🚀 Live Demo
You can try out the live application here: **[Insert Your Streamlit Cloud Link Here]**

*(Note: To view the movie posters in the live app, you may need to enter a free TMDB API key in the sidebar).*

---

## 💻 Local Installation

If you'd like to run this project locally on your own machine, follow these steps:

**1. Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/movie-recommender-system.git
cd movie-recommender-system
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the application**
```bash
streamlit run app.py
```

**4. View in Browser**
The app will automatically open in your browser at `http://localhost:8501`.

---

## 🧠 How it Works
1. **Data Preprocessing:** We combine important features of the movies (Genres, Keywords, Cast, Director, and Tagline) into a single "tags" string for every movie.
2. **Text Vectorization:** We use Scikit-Learn's `CountVectorizer` to convert these tags into mathematical vectors.
3. **Similarity Calculation:** We calculate the **Cosine Similarity** between these vectors. If two vectors have a small angle between them, they are considered highly similar!
4. **Ranking:** When a user selects a movie, we fetch its similarity scores against all other movies, sort them in descending order, and return the top 5 closest matches.

---

## 🎬 Acknowledgments
- Dataset provided by Kaggle / public GitHub repositories.
- Movie posters and metadata provided by [The Movie Database (TMDB) API](https://www.themoviedb.org/).

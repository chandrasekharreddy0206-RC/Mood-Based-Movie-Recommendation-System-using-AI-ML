from flask import Flask, render_template, request, redirect, session
import pandas as pd

app = Flask(__name__)
app.secret_key = "secret123"

# Load dataset
movies = pd.read_csv("movies.csv")
print("Loaded movies:", len(movies))
# Mood to Genre Mapping
mood_genre = {
    "happy": ["Comedy", "Animation"],
    "sad": ["Drama", "Romance"],
    "angry": ["Action", "Thriller"],
    "relaxed": ["Family", "Adventure", "Animation"],
    "romantic": ["Romance"],
    "excited": ["Action", "Sci-Fi"]
}

# ================= OVERVIEW PAGE =================
@app.route('/')
def overview():
    return render_template('overview.html')


# ================= LOGIN =================
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == "feelingflix" and password == "mood":
            session['user'] = username
            return redirect('/home')

    return render_template('login.html')


# ================= LOGOUT =================
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')


# ================= HOME (MOOD PAGE) =================
@app.route('/home')
def home():
    if 'user' not in session:
        return redirect('/login')
    return render_template('index.html')


# ================= RECOMMEND =================
@app.route('/recommend', methods=['POST'])
def recommend():
    mood = request.form['mood']
    genres = mood_genre.get(mood, [])

    filtered = movies[movies['genres'].isin(genres)]

    recommendations = filtered[['title', 'genres', 'overview', 'year']].head(6)

    return render_template(
        "result.html",
        movies=recommendations.to_dict(orient='records')
    )


if __name__ == '__main__':
    app.run(debug=True)

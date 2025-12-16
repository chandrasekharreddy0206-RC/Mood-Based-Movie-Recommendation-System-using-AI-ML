import pandas as pd
import random

telugu_titles = [
    "RRR", "Baahubali", "Pushpa", "Magadheera", "Ala Vaikunta Puramulo",
    "Arjun Reddy", "Eega", "Jersey", "Leader", "Sye",
    "Pokiri", "Athadu", "Khaleja", "Srimanthudu", "Rangasthalam",
    "Janatha Garage", "Saaho", "Vikramarkudu", "Gabbar Singh", "Temper"
]

hindi_titles = [
    "3 Idiots", "Dangal", "PK", "Lagaan", "Sholay",
    "Andhadhun", "Drishyam", "Pathaan", "Jawan", "Kabir Singh",
    "Kesari", "Chak De India", "Gully Boy", "Barfi", "Raees",
    "Bajrangi Bhaijaan", "Sultan", "Padmaavat", "War", "Don"
]

genres = [
    "Action", "Drama", "Romance", "Comedy",
    "Thriller", "Family", "Sci-Fi", "Musical"
]

overview_templates = [
    "A {genre} {lang} film that explores human emotions and personal struggles.",
    "A powerful {genre} story showcasing relationships, ambition, and growth.",
    "An engaging {genre} {lang} movie driven by intense performances and emotion.",
    "A heart-touching {genre} film focusing on love, sacrifice, and destiny.",
    "A gripping {genre} narrative filled with challenges and transformations."
]

movies = []
TOTAL = 10000

for i in range(TOTAL):
    language = random.choice(["Telugu", "Hindi"])
    base_title = random.choice(telugu_titles if language == "Telugu" else hindi_titles)
    genre = random.choice(genres)
    year = random.randint(1995, 2025)

    title = f"{base_title} ({language}) {i+1}"
    overview = random.choice(overview_templates).format(
        genre=genre.lower(),
        lang=language.lower()
    )

    movies.append([title, genre, overview, year, language])

df = pd.DataFrame(
    movies,
    columns=["title", "genres", "overview", "year", "language"]
)

df.to_csv("movies.csv", index=False)

print("✅ movies.csv created with 10,000 Telugu & Hindi movies")

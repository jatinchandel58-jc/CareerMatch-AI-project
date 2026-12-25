
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

resume = """
I know Python, Django, REST API, SQL and PostgreSQL.
"""

job = """
We need a Django developer with Python, REST API and PostgreSQL skills.
"""

documents = [resume, job]

vectorizer = TfidfVectorizer(stop_words="english")

vectors = vectorizer.fit_transform(documents)

similarity = cosine_similarity(vectors[0], vectors[1])

score = similarity[0][0] * 100

print("Job Match Score:", round(score, 2), "%")

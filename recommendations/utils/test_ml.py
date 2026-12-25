from sklearn.feature_extraction.text import TfidfVectorizer

documents = [
    "Python Django developer",
    "Python machine learning developer"
]

vectorizer = TfidfVectorizer()

vectors = vectorizer.fit_transform(documents)

print(vectorizer.get_feature_names_out())
print(vectors.toarray())


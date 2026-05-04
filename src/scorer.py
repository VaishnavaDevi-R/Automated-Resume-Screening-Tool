from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def compute_similarity(resumes, job_desc):
    docs = resumes + [job_desc]

    tfidf = TfidfVectorizer()
    vectors = tfidf.fit_transform(docs)

    sim = cosine_similarity(vectors[-1], vectors[:-1])
    return sim.flatten()


def calculate_score(similarity, skill_match, experience):
    exp_score = min(experience / 3, 1)  # normalize

    return (
        0.4 * similarity +
        0.4 * skill_match +
        0.2 * exp_score
    )
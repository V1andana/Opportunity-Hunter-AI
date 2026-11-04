# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity


# def calculate_match(profile, opportunity):

#     # Information about the student

#     student_text = " ".join([

#         profile.get("degree", ""),

#         profile.get("year", ""),

#         profile.get("skills", ""),

#         " ".join(profile.get("interests", []))

#     ])

#     # Information about the opportunity

#     opportunity_text = " ".join([

#         opportunity.get("title", ""),

#         opportunity.get("category", ""),

#         opportunity.get("description", ""),

#         " ".join(opportunity.get("skills", []))

#     ])

#     if not student_text.strip() or not opportunity_text.strip():

#         return 0

#     # Convert text into numerical vectors

#     vectorizer = TfidfVectorizer()

#     vectors = vectorizer.fit_transform([

#         student_text,

#         opportunity_text

#     ])

#     # Calculate cosine similarity

#     similarity = cosine_similarity(

#         vectors[0],

#         vectors[1]

#     )[0][0]

#     # Convert to percentage

#     score = round(similarity * 100)

#     return score


# def explain_match(profile, opportunity):

#     student_skills = set(

#         profile.get("skills", "").lower().replace(",", " ").split()

#     )

#     student_interests = set(

#         " ".join(profile.get("interests", [])).lower().split()

#     )

#     opportunity_skills = set(

#         " ".join(opportunity.get("skills", [])).lower().split()

#     )

#     common = student_skills.union(student_interests).intersection(
#         opportunity_skills
#     )

#     if common:

#         return "Matching keywords: " + ", ".join(sorted(common))

#     return "Some profile information is related to this opportunity. Review its requirements."


# def rank_opportunities(profile, opportunities):

#     results = []

#     for opportunity in opportunities:

#         score = calculate_match(profile, opportunity)

#         explanation = explain_match(profile, opportunity)

#         results.append({

#             "opportunity": opportunity,

#             "score": score,

#             "explanation": explanation

#         })

#     # Highest matching opportunities first

#     results.sort(

#         key=lambda item: item["score"],

#         reverse=True

#     )

#     return results

import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ==========================================
# 1. SKILL ALIASES
# ==========================================

SKILL_ALIASES = {
    "ml": "machine learning",
    "machine-learning": "machine learning",
    "ai": "artificial intelligence",
    "ai/ml": "artificial intelligence",
    "nlp": "natural language processing",
    "dl": "deep learning",
    "js": "javascript",
    "py": "python",
    "python programming": "python",
    "sql programming": "sql",
    "aws cloud": "aws",
}


# ==========================================
# 2. NORMALIZE SKILLS AND INTERESTS
# ==========================================

def normalize_items(value):

    if isinstance(value, str):
        items = re.split(r"[,;\n]", value)

    elif isinstance(value, (list, tuple, set)):
        items = list(value)

    else:
        items = []

    normalized = set()

    for item in items:

        item = str(item).strip().lower()

        if not item:
            continue

        item = re.sub(r"\s+", " ", item)

        canonical = SKILL_ALIASES.get(item, item)

        normalized.add(canonical)

    return normalized


# ==========================================
# 3. CALCULATE TEXT SIMILARITY
# ==========================================

def calculate_similarity(text1, text2):

    if not text1.strip() or not text2.strip():
        return 0.0

    try:

        vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            stop_words="english"
        )

        vectors = vectorizer.fit_transform([
            text1,
            text2
        ])

        similarity = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )[0][0]

        return float(similarity)

    except ValueError:

        return 0.0


# ==========================================
# 4. CALCULATE MATCH SCORE
# ==========================================

def calculate_match(profile, opportunity):

    # Student information

    student_skills = normalize_items(
        profile.get("skills", "")
    )

    student_interests = normalize_items(
        profile.get("interests", [])
    )

    # Opportunity information

    required_skills = normalize_items(
        opportunity.get("skills", [])
    )

    # --------------------------------------
    # A. SKILL MATCHING
    # --------------------------------------

    matched_skills = (
        student_skills.intersection(required_skills)
    )

    missing_skills = (
        required_skills - student_skills
    )

    if required_skills:

        skill_score = (
            len(matched_skills) /
            len(required_skills)
        ) * 100

    else:

        skill_score = 0

    # --------------------------------------
    # B. INTEREST MATCHING
    # --------------------------------------

    interest_text = " ".join(
        sorted(student_interests)
    )

    opportunity_text = " ".join([

        str(opportunity.get("title", "")),

        str(opportunity.get("category", "")),

        str(opportunity.get("description", "")),

        " ".join(sorted(required_skills))

    ])

    interest_score = calculate_similarity(
        interest_text,
        opportunity_text
    ) * 100

    # --------------------------------------
    # C. GENERAL TEXT MATCHING
    # --------------------------------------

    student_text = " ".join([

        str(profile.get("degree", "")),

        str(profile.get("year", "")),

        " ".join(sorted(student_skills)),

        " ".join(sorted(student_interests))

    ])

    text_score = calculate_similarity(
        student_text,
        opportunity_text
    ) * 100

    # --------------------------------------
    # D. WEIGHTED MATCH SCORE
    # --------------------------------------

    if required_skills:

        final_score = (

            skill_score * 0.65 +

            interest_score * 0.20 +

            text_score * 0.15

        )

    else:

        final_score = (

            interest_score * 0.60 +

            text_score * 0.40

        )

    return round(final_score)


# ==========================================
# 5. GENERATE MATCH EXPLANATION
# ==========================================

def explain_match(profile, opportunity):

    student_skills = normalize_items(
        profile.get("skills", "")
    )

    required_skills = normalize_items(
        opportunity.get("skills", [])
    )

    matched = student_skills.intersection(
        required_skills
    )

    missing = required_skills - student_skills

    if required_skills:

        skill_coverage = (
            len(matched) / len(required_skills)
        ) * 100

    else:

        skill_coverage = None

    explanation = []

    if matched:

        explanation.append(
            "Matching skills: " +
            ", ".join(sorted(matched))
        )

    else:

        explanation.append(
            "No exact matching skills were identified."
        )

    if missing:

        explanation.append(
            "Skills to develop: " +
            ", ".join(sorted(missing))
        )

    else:

        explanation.append(
            "All listed required skills match your profile."
        )

    if skill_coverage is not None:

        explanation.append(
            f"Skill coverage: {skill_coverage:.1f}%"
        )

    return "\n".join(explanation)


# ==========================================
# 6. RANK OPPORTUNITIES
# ==========================================

def rank_opportunities(profile, opportunities):

    results = []

    for opportunity in opportunities:

        score = calculate_match(
            profile,
            opportunity
        )

        explanation = explain_match(
            profile,
            opportunity
        )

        results.append({

            "opportunity": opportunity,

            "score": score,

            "explanation": explanation

        })

    # Highest match first

    results.sort(

        key=lambda item: item["score"],

        reverse=True

    )

    return results

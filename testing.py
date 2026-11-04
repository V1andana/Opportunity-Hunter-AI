
from matching_agent import (
    calculate_match,
    explain_match,
    rank_opportunities
)

profile = {
    "degree": "B.Tech",
    "year": "3rd Year",
    "skills": "Python, Machine Learning, SQL",
    "interests": [
        "Hackathons",
        "AI/ML",
        "Internships"
    ],
    "location": "Bengaluru"
}

opportunities = [

    {
        "title": "AI Innovation Hackathon",
        "category": "Hackathon",
        "description": "Build AI applications.",
        "skills": [
            "Python",
            "ML",
            "SQL"
        ]
    },

    {
        "title": "Python Developer Internship",
        "category": "Internship",
        "description": "Develop applications using Python and SQL.",
        "skills": [
            "Python",
            "SQL"
        ]
    },

    {
        "title": "Deep Learning Internship",
        "category": "Internship",
        "description": "Work on neural networks.",
        "skills": [
            "Python",
            "Deep Learning"
        ]
    },

    {
        "title": "Web Development Competition",
        "category": "Competition",
        "description": "Build frontend websites.",
        "skills": [
            "HTML",
            "CSS",
            "JavaScript"
        ]
    }
]

results = rank_opportunities(
    profile,
    opportunities
)

for result in results:

    print("\n-------------------------")

    print(
        "Opportunity:",
        result["opportunity"]["title"]
    )

    print(
        "Match Score:",
        result["score"],
        "%"
    )

    print(
        "Explanation:",
        result["explanation"]
    )

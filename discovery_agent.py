import feedparser
import hashlib

from urllib.parse import quote_plus, urlparse


# ----------------------------------
# RSS SEARCH QUERIES
# ----------------------------------

SEARCH_QUERIES = {

    "Hackathon": [
        "student hackathon India registration",
        "college AI hackathon India"
    ],

    "Internship": [
        "student internship India technology",
        "Python machine learning internship students India"
    ],

    "Scholarship": [
        "undergraduate student scholarship India application",
        "college scholarship India students"
    ],

    "Competition": [
        "student technology competition India",
        "student AI machine learning competition"
    ]

}


# ----------------------------------
# SKILL KEYWORDS
# ----------------------------------

SKILL_KEYWORDS = [

    "python",
    "java",
    "machine learning",
    "artificial intelligence",
    "sql",
    "data science",
    "web development",
    "javascript",
    "react",
    "cloud computing",
    "cybersecurity",
    "deep learning",
    "python programming",
    "research"

]


# ----------------------------------
# BUILD GOOGLE NEWS RSS URL
# ----------------------------------

def create_rss_url(query):

    encoded_query = quote_plus(query)

    return (

        "https://news.google.com/rss/search?q="

        + encoded_query

        + "&hl=en-IN&gl=IN&ceid=IN:en"

    )


# ----------------------------------
# EXTRACT SKILLS
# ----------------------------------

def extract_skills(text):

    text = text.lower()

    found = []

    for skill in SKILL_KEYWORDS:

        if skill in text:

            found.append(skill)

    return found


# ----------------------------------
# DISCOVER OPPORTUNITIES
# ----------------------------------

def discover_opportunities():

    discovered = []

    seen = set()

    for category, queries in SEARCH_QUERIES.items():

        for query in queries:

            rss_url = create_rss_url(query)

            try:

                feed = feedparser.parse(

                    rss_url,

                    request_headers={
                        "User-Agent": "OpportunityHunterAI/1.0"
                    }

                )

                for entry in feed.entries:

                    title = entry.get(
                        "title", "Untitled opportunity"
                    )

                    description = entry.get(
                        "summary", ""
                    )

                    link = entry.get("link", "")

                    if not link:

                        continue

                    # Avoid duplicate articles

                    unique_text = title.lower() + link.lower()

                    if unique_text in seen:

                        continue

                    seen.add(unique_text)

                    # Extract skills

                    full_text = title + " " + description

                    skills = extract_skills(full_text)

                    # Generate unique ID

                    unique_id = hashlib.sha256(

                        link.encode("utf-8")

                    ).hexdigest()[:16]

                    # Extract publisher domain

                    domain = urlparse(link).netloc

                    # Extract publication date

                    published = entry.get(
                        "published", ""
                    )

                    discovered.append({

                        "id": unique_id,

                        "title": title,

                        "category": category,

                        "description": description,

                        "skills": skills,

                        "eligibility": "Not specified",

                        "location": "Not specified",

                        "deadline": "",

                        "url": link,

                        "source": domain or "Google News RSS",

                        "published": published

                    })

            except Exception as error:

                print(
                    f"Discovery failed for {query}: {error}"
                )

    return discovered
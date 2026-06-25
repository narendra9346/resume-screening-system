SKILLS = [
    "python",
    "java",
    "sql",
    "flask",
    "django",
    "git",
    "docker",
    "aws",
    "machine learning",
    "data analysis"
]

def extract_skills(text):

    text = text.lower()

    skills_found = []

    for skill in SKILLS:
        if skill in text:
            skills_found.append(skill)

    return skills_found
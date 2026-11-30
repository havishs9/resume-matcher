import os
import sys

RESUME_FILE = "samples/resume.txt"
POSTING_FILE = "samples/posting.txt"

SKILLS = [
    "python", "java", "javascript", "typescript", "c++", "c#", "html", "css",
    "sql", "bash", "kotlin", "swift", "matlab",
    "git", "github", "linux", "docker", "kubernetes", "aws", "azure",
    "react", "node.js", "spring boot", "flask", "django",
    "postgresql", "mysql", "mongodb", "rest api", "json",
    "pandas", "numpy", "machine learning", "data structures", "algorithms",
    "unit testing", "junit", "agile", "scrum", "object-oriented programming",
    "debugging", "excel", "tableau", "communication", "teamwork"
]

# other ways people write the same skill, so "JS" counts as javascript
SYNONYMS = {
    "javascript": ["js"],
    "typescript": ["ts"],
    "c++": ["cpp"],
    "c#": ["c sharp", "csharp"],
    "kubernetes": ["k8s"],
    "aws": ["amazon web services"],
    "react": ["react.js", "reactjs"],
    "node.js": ["nodejs", "node js"],
    "spring boot": ["springboot"],
    "postgresql": ["postgres"],
    "mongodb": ["mongo"],
    "rest api": ["rest apis", "restful api", "restful apis"],
    "machine learning": ["ml"],
    "unit testing": ["unit tests"],
    "object-oriented programming": ["oop", "object oriented programming"],
}

# used to group the missing skills in the report
CATEGORIES = {
    "Languages": [
        "python", "java", "javascript", "typescript", "c++", "c#", "html",
        "css", "sql", "bash", "kotlin", "swift", "matlab"
    ],
    "Frameworks & libraries": [
        "react", "node.js", "spring boot", "flask", "django", "pandas",
        "numpy", "junit"
    ],
    "Tools & platforms": [
        "git", "github", "linux", "docker", "kubernetes", "aws", "azure",
        "excel", "tableau"
    ],
    "Databases": ["postgresql", "mysql", "mongodb"],
    "Concepts": [
        "rest api", "json", "machine learning", "data structures",
        "algorithms", "unit testing", "agile", "scrum",
        "object-oriented programming", "debugging"
    ],
    "Soft skills": ["communication", "teamwork"],
}


def read_file(path):
    if not os.path.exists(path):
        print("Error: could not find " + path)
        return None
    if os.path.isdir(path):
        print("Error: " + path + " is a folder, not a text file")
        return None

    try:
        file = open(path, "r", encoding="utf-8")
        text = file.read()
        file.close()
    except UnicodeDecodeError:
        # usually means a PDF or Word doc was passed in
        print("Error: " + path + " is not a plain text file (.txt)")
        return None
    except OSError:
        print("Error: could not read " + path)
        return None

    if text.strip() == "":
        print("Error: " + path + " is empty")
        return None

    return text


def clean_text(text):
    # swap punctuation for spaces so "Java," still counts as "java"
    # but keep + # . - since skills like c++, c#, node.js use them
    text = text.lower()
    cleaned = ""
    for ch in text:
        if ch.isalnum() or ch in "+#.-":
            cleaned = cleaned + ch
        else:
            cleaned = cleaned + " "

    # the padding lets every skill be checked as " skill " so that
    # "java" doesn't match inside "javascript"
    # (also drops periods at the end of sentences, like "Linux.")
    cleaned = " " + cleaned + " "
    return cleaned.replace(". ", " ")


def find_skills(text):
    text = clean_text(text)
    found = []
    for skill in SKILLS:
        names = [skill] + SYNONYMS.get(skill, [])
        for name in names:
            if " " + name + " " in text:
                found.append(skill)
                break
    return found


def compare_skills(resume_skills, posting_skills):
    matched = []
    missing = []
    for skill in posting_skills:
        if skill in resume_skills:
            matched.append(skill)
        else:
            missing.append(skill)
    return matched, missing


def match_percent(matched, posting_skills):
    if len(posting_skills) == 0:
        return 0
    return round(len(matched) / len(posting_skills) * 100)


def group_by_category(skills):
    groups = {}
    for skill in skills:
        # anything not listed in CATEGORIES still shows up under "Other"
        group = "Other"
        for category in CATEGORIES:
            if skill in CATEGORIES[category]:
                group = category
                break

        if group not in groups:
            groups[group] = []
        groups[group].append(skill)
    return groups


def print_report(percent, matched, missing):
    print("==============================")
    print("        RESUME MATCHER")
    print("==============================")
    print("Match: " + str(percent) + "%")
    print()

    print("Skills you have (" + str(len(matched)) + "):")
    for skill in matched:
        print("  + " + skill)
    print()

    print("Skills you're missing (" + str(len(missing)) + "):")
    if len(missing) == 0:
        print("  none, nice!")
    groups = group_by_category(missing)
    for category in groups:
        print("  " + category + ":")
        for skill in groups[category]:
            print("    - " + skill)


def main():
    # use the sample files unless both paths are given on the command line
    if len(sys.argv) == 3:
        resume_path = sys.argv[1]
        posting_path = sys.argv[2]
    elif len(sys.argv) == 1:
        resume_path = RESUME_FILE
        posting_path = POSTING_FILE
    else:
        print("Usage: python3 matcher.py [resume.txt posting.txt]")
        return

    resume = read_file(resume_path)
    posting = read_file(posting_path)
    if resume is None or posting is None:
        return

    resume_skills = find_skills(resume)
    posting_skills = find_skills(posting)

    if len(posting_skills) == 0:
        print("No known skills found in posting")
        return

    matched, missing = compare_skills(resume_skills, posting_skills)
    percent = match_percent(matched, posting_skills)
    print_report(percent, matched, missing)


main()
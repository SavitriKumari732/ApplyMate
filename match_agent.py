import json

my_skills = ["Python", "Machine Learning", "AI", "Java", "Streamlit"]


def load_opportunities(filename="opportunities.json"):
    with open(filename, "r") as f:
        data = json.load(f)
    return data


def calculate_match_score(opportunity, skills):
    text_to_check = (opportunity["title"] + " " + opportunity["eligibility"]).lower()

    matched_count = 0
    for skill in skills:
        if skill.lower() in text_to_check:
            matched_count = matched_count + 1

    total_skills = len(skills)
    score = (matched_count / total_skills) * 100
    return score


def show_matches(opportunities, skills):
    print("\n--- Match Scores ---")
    for opp in opportunities:
        score = calculate_match_score(opp, skills)
        print("Title :", opp["title"])
        print("Score :", round(score, 2), "%")
        print("-" * 30)


opportunities = load_opportunities()
show_matches(opportunities, my_skills)
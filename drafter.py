

import json

my_name = "Savitri Kumari"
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


def find_best_match(opportunities, skills):
    best_opportunity = opportunities[0]
    best_score = calculate_match_score(opportunities[0], skills)

    for opp in opportunities:
        score = calculate_match_score(opp, skills)
        if score > best_score:
            best_score = score
            best_opportunity = opp

    return best_opportunity, best_score


def draft_message(name, opportunity, skills):
    skills_text = ", ".join(skills)

    message = f"""
Subject: Application for {opportunity['title']}

Dear Hiring Team,

I am {name}, and I am writing to express my interest in {opportunity['title']}.
I have hands-on experience in {skills_text}, which I believe aligns well
with the requirements of this opportunity.

I would love the chance to contribute and learn further through this program.

Looking forward to hearing from you.

Best regards,
{name}
"""
    return message


opportunities = load_opportunities()
best_opp, best_score = find_best_match(opportunities, my_skills)

print("--- Best Match Found ---")
print("Title :", best_opp["title"])
print("Score :", round(best_score, 2), "%")

print("\n--- Drafted Application Message ---")
final_message = draft_message(my_name, best_opp, my_skills)
print(final_message)
import json

my_name = "Savitri Kumari"
my_skills = ["Python", "Machine Learning", "AI", "Java", "Streamlit"]


def scout_find_opportunities():
    opportunities = [
        {
            "title": "Amazon ML Summer School 2026",
            "deadline": "2026-07-15",
            "eligibility": "Students with Python and Machine Learning skills, basic AI knowledge required",
            "link": "https://amazon.jobs/ml-summer-school",
            "source": "Amazon"
        },
        {
            "title": "Google SWE Internship - Summer 2027",
            "deadline": "2026-08-01",
            "eligibility": "CS students with Java and Python programming experience",
            "link": "https://careers.google.com",
            "source": "Google Careers"
        },
        {
            "title": "AI Agent Hackathon 2026",
            "deadline": "2026-07-20",
            "eligibility": "Open to all with AI and Python skills, Streamlit experience is a plus",
            "link": "https://kaggle.com/hackathon",
            "source": "Kaggle"
        }
    ]
    return opportunities


def scout_save_to_json(opp_list, filename="opportunities.json"):
    with open(filename, "w") as f:
        json.dump(opp_list, f, indent=2)


def match_calculate_score(opportunity, skills):
    text_to_check = (opportunity["title"] + " " + opportunity["eligibility"]).lower()

    matched_count = 0
    for skill in skills:
        if skill.lower() in text_to_check:
            matched_count = matched_count + 1

    total_skills = len(skills)
    score = (matched_count / total_skills) * 100
    return score


def match_find_best(opportunities, skills):
    best_opportunity = opportunities[0]
    best_score = match_calculate_score(opportunities[0], skills)

    for opp in opportunities:
        score = match_calculate_score(opp, skills)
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


def run_applymate():
    print("=" * 50)
    print("APPLYMATE - Multi-Agent System Starting")
    print("=" * 50)

    print("\n[Scout Agent] Finding opportunities...")
    opportunities = scout_find_opportunities()
    scout_save_to_json(opportunities)
    print(f"[Scout Agent] Found {len(opportunities)} opportunities. Saved to opportunities.json")

    print("\n[Match Agent] Calculating match scores...")
    for opp in opportunities:
        score = match_calculate_score(opp, my_skills)
        print(f"  - {opp['title']}: {round(score, 2)}%")

    best_opp, best_score = match_find_best(opportunities, my_skills)
    print(f"[Match Agent] Best match: {best_opp['title']} ({round(best_score, 2)}%)")

    print("\n[Drafter Agent] Drafting application message...")
    final_message = draft_message(my_name, best_opp, my_skills)
    print("[Drafter Agent] Message ready!")

    print("\n" + "=" * 50)
    print("FINAL OUTPUT")
    print("=" * 50)
    print(final_message)


run_applymate()
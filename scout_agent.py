import json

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


def show_opportunities(opp_list):
    print("\n--- Opportunities Found ---")
    for opp in opp_list:
        print("Title      :", opp["title"])
        print("Deadline   :", opp["deadline"])
        print("Eligibility:", opp["eligibility"])
        print("Link       :", opp["link"])
        print("Source     :", opp["source"])
        print("-" * 30)


def save_to_json(opp_list, filename="opportunities.json"):
    with open(filename, "w") as f:
        json.dump(opp_list, f, indent=2)
    print(f"\nSaved {len(opp_list)} opportunities to {filename}")


show_opportunities(opportunities)
save_to_json(opportunities)
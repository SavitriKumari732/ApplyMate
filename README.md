<img width="360" height="273" alt="image" src="https://github.com/user-attachments/assets/21955564-b23a-486b-aafe-57eef4d3a1d6" /># ApplyMate - AI Multi-Agent System

ApplyMate is a multi-agent system that helps students discover, match, and apply
to hackathons and internships automatically.

## How it works

1. **Scout Agent** - Finds and collects opportunities (hackathons/internships)
2. **Match Agent** - Scores each opportunity based on skill match with the user's profile
3. **Drafter Agent** - Generates a ready-to-send application message for the best match

## Tech Stack
- Python
- JSON (as a simple data store between agents)

## Files
- `scout_agent.py` - Discovery agent
- `match_agent.py` - Scoring agent
- `drafter.py` - Message drafting agent
- `main.py` - Coordinator that runs all three agents together

## How to run

### 1. Clone the repository

```bash
git clone https://github.com/SavitriKumari732/ApplyMate.git
```

### 2. Open the project folder

```bash
cd ApplyMate
```

### 3. Run the project

```bash
python main.py
```

### 4. What happens?

- Scout Agent finds opportunities.
- Match Agent checks skill matching.
- Drafter Agent generates an application message.

# ApplyMate - AI Multi-Agent System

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
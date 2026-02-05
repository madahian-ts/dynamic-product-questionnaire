# Dynamic Product Questionnaire

A CrewAI-powered questionnaire generator for product reviews.

## Prerequisites

- Python 3.10 - 3.13
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- OpenRouter API key

## Quick Setup

```bash
# Install uv (if not installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
crewai install

# Configure environment
cp .env.example .env
# Edit .env and add your OPENROUTER_API_KEY
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `OPENROUTER_API_KEY` | Your OpenRouter API key (required) |

## Running the Crew

```bash
# Run the crew
crewai run

# Train the crew
crewai train <n_iterations> <output_file>

# Replay from a specific task
crewai replay <task_id>

# Test the crew
crewai test <n_iterations> <eval_llm>
```

## Alternative Setup (pip)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Project Structure

```
src/smart_questionnaire/
├── main.py          # Entry point
├── crew.py          # Crew orchestration
├── config/
│   ├── agents.yaml  # Agent definitions
│   └── tasks.yaml   # Task definitions
└── tools/           # Custom tools
```

## Resources

- [CrewAI Installation](https://docs.crewai.com/en/installation)
- [CrewAI Documentation](https://docs.crewai.com)
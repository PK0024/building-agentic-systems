# Building Agentic Systems

This repository contains my coursework for **Building Agentic Systems**, including a multi-agent sales analytics workflow.

## Project structure

- `Agentic_Systems-5.ipynb`: notebook submission
- `Pranesh_Kannan_Gowrishankar_Agentic_Systems_Final-4-3/`: runnable project
  - `main.py`: orchestration entrypoint
  - `agents/`: agent definitions
  - `tools/`: custom analysis tools
  - `data/`: input dataset(s)
  - `output/`: generated reports
  - `visualizations/`: generated plots (PNG)

## Running (project folder)

From the project directory:

```bash
cd Pranesh_Kannan_Gowrishankar_Agentic_Systems_Final-4-3
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install crewai
python main.py
```

## Notes

- Secrets are not committed. If you need an API key (e.g., for embeddings), use environment variables (e.g., `OPENAI_API_KEY`) in your shell.
- `.gitignore` excludes virtualenvs, caches, and notebook checkpoints.


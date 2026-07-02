# Internship Manager – CrewAI

Initial draft of an automated internship finder/manager built with [CrewAI](https://github.com/crewAIInc/crewAI) and Python. Upload a CV and the pipeline returns top-relevant internship results pulled from the internet.

> ⚠️ **Status:** Early draft. Single commit, no releases yet — expect rough edges.

## What it does

- Accepts a CV upload as input
- Runs a multi-agent CrewAI pipeline to search, filter, and rank internship listings from the web
- Surfaces the most relevant matches based on the CV's content

## Tech Stack

- **Python** (100%)
- **CrewAI** for multi-agent orchestration
- LLM backend — update this section with whichever model/provider the pipeline is actually calling (e.g. local Ollama model, OpenAI, Anthropic)

## Project Structure

```
.
├── files final/     # Core pipeline code — agents, tasks, tools
├── .gitignore
└── README.md
```

> The `files final` folder contains the working implementation. Add a proper breakdown here (e.g. `agents.py`, `tasks.py`, `main.py`, `tools/`) once the structure is finalized — a "files final" naming convention is a signal this repo could use a cleanup pass before anyone else tries to run it.

## Setup

```bash
git clone https://github.com/Vii-sai1919/Internship_manager_Crew_AI.git
cd Internship_manager_Crew_AI
pip install -r requirements.txt   # add this file if it doesn't exist yet
```

Configure any required API keys / local model settings (e.g. Ollama endpoint, search tool API keys) before running.

## Usage

```bash
python <entry_point>.py   # replace with actual entry script
```

Upload a CV when prompted / via the UI, and the crew will return ranked internship matches.

## Known Limitations

- Draft stage — pipeline stability, error handling, and output formatting are not finalized
- No tests, CI, or requirements file currently in the repo
- No license specified

## Roadmap / TODO

- [ ] Add `requirements.txt`
- [ ] Document actual entry point and CLI/UI usage
- [ ] Add example CV input and sample output
- [ ] Add license
- [ ] Rename `files final` to something that reflects the actual module structure

## License

Not yet specified.

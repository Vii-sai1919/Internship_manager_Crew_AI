import os
import yaml
from crewai import Agent, Task, Crew, Process
from crewai import LLM
from tools import search_tool, cv_reader_tool


# ══════════════════════════════════════════════
# Load YAML configs
# ══════════════════════════════════════════════
def load_yaml(filename: str) -> dict:
    config_path = os.path.join(os.path.dirname(__file__), filename)
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


agents_config = load_yaml("agents.yaml")
tasks_config  = load_yaml("tasks.yaml")


# ══════════════════════════════════════════════
# Ollama LLM Setup
# Make sure Ollama is running: ollama serve
# Pull the model first: ollama pull llama3.1
# ══════════════════════════════════════════════
OLLAMA = LLM(
    model="ollama/llama3.1:8b",       # Change to "llama3.2" or "mistral" if preferred
    base_url="http://localhost:11434",
    temperature=0.3,          # Lower = more focused, less creative
)


# ══════════════════════════════════════════════
# Build Agents from YAML
# ══════════════════════════════════════════════
internship_search_agent = Agent(
    **agents_config["internship_search_agent"],
    tools=[search_tool],
    llm=OLLAMA,
    verbose=True,
    max_iter=5,
)

company_research_agent = Agent(
    **agents_config["company_research_agent"],
    tools=[search_tool],
    llm=OLLAMA,
    verbose=True,
    max_iter=5,
)

fit_scoring_agent = Agent(
    **agents_config["fit_scoring_agent"],
    tools=[cv_reader_tool],
    llm=OLLAMA,
    verbose=True,
    max_iter=3,
)

opportunity_filter_agent = Agent(
    **agents_config["opportunity_filter_agent"],
    tools=[],
    llm=OLLAMA,
    verbose=True,
    max_iter=3,
)

outreach_decision_agent = Agent(
    **agents_config["outreach_decision_agent"],
    tools=[search_tool],
    llm=OLLAMA,
    verbose=True,
    max_iter=4,
)

cold_email_agent = Agent(
    **agents_config["cold_email_agent"],
    tools=[],
    llm=OLLAMA,
    verbose=True,
    max_iter=3,
)

report_agent = Agent(
    **agents_config["report_agent"],
    tools=[],
    llm=OLLAMA,
    verbose=True,
    max_iter=3,
)


# ══════════════════════════════════════════════
# Build Tasks from YAML
# ══════════════════════════════════════════════
internship_search_task = Task(
    **tasks_config["internship_search_task"],
    agent=internship_search_agent,
)

company_research_task = Task(
    **tasks_config["company_research_task"],
    agent=company_research_agent,
    context=[internship_search_task],
)

fit_scoring_task = Task(
    **tasks_config["fit_scoring_task"],
    agent=fit_scoring_agent,
    context=[internship_search_task, company_research_task],
)

opportunity_filter_task = Task(
    **tasks_config["opportunity_filter_task"],
    agent=opportunity_filter_agent,
    context=[fit_scoring_task],
)

outreach_decision_task = Task(
    **tasks_config["outreach_decision_task"],
    agent=outreach_decision_agent,
    context=[internship_search_task, company_research_task, opportunity_filter_task],
)

cold_email_task = Task(
    **tasks_config["cold_email_task"],
    agent=cold_email_agent,
    context=[company_research_task, opportunity_filter_task, outreach_decision_task],
)

report_task = Task(
    **tasks_config["report_task"],
    agent=report_agent,
    context=[
        internship_search_task,
        company_research_task,
        fit_scoring_task,
        opportunity_filter_task,
        outreach_decision_task,
        cold_email_task,
    ],
)


# ══════════════════════════════════════════════
# Assemble the Crew
# ══════════════════════════════════════════════
def build_crew() -> Crew:
    return Crew(
        agents=[
            internship_search_agent,
            company_research_agent,
            fit_scoring_agent,
            opportunity_filter_agent,
            outreach_decision_agent,
            cold_email_agent,
            report_agent,
        ],
        tasks=[
            internship_search_task,
            company_research_task,
            fit_scoring_task,
            opportunity_filter_task,
            outreach_decision_task,
            cold_email_task,
            report_task,
        ],
        process=Process.sequential,
        verbose=True,
    )

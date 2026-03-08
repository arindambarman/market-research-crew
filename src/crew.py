import yaml
from pathlib import Path
from crewai import Agent, Task, Crew, Process
from tools import PerplexitySearchTool

CONFIG_DIR = Path(__file__).parent.parent / "config"


def load_yaml(filename: str) -> dict:
    with open(CONFIG_DIR / filename, "r") as f:
        return yaml.safe_load(f)


def create_crew(topic: str) -> Crew:
    agents_config = load_yaml("agents.yaml")
    tasks_config = load_yaml("tasks.yaml")

    # Tools
    search_tool = PerplexitySearchTool()

    # --- Agents ---
    market_researcher = Agent(
        role=agents_config["market_researcher"]["role"],
        goal=agents_config["market_researcher"]["goal"].format(topic=topic),
        backstory=agents_config["market_researcher"]["backstory"],
        tools=[search_tool],
        verbose=True,
    )

    competitive_analyst = Agent(
        role=agents_config["competitive_analyst"]["role"],
        goal=agents_config["competitive_analyst"]["goal"].format(topic=topic),
        backstory=agents_config["competitive_analyst"]["backstory"],
        tools=[search_tool],
        verbose=True,
    )

    report_writer = Agent(
        role=agents_config["report_writer"]["role"],
        goal=agents_config["report_writer"]["goal"].format(topic=topic),
        backstory=agents_config["report_writer"]["backstory"],
        verbose=True,
    )

    report_reviewer = Agent(
        role=agents_config["report_reviewer"]["role"],
        goal=agents_config["report_reviewer"]["goal"].format(topic=topic),
        backstory=agents_config["report_reviewer"]["backstory"],
        tools=[search_tool],
        allow_delegation=True,
        verbose=True,
    )

    # --- Tasks ---
    market_research_task = Task(
        description=tasks_config["market_research_task"]["description"].format(topic=topic),
        expected_output=tasks_config["market_research_task"]["expected_output"],
        agent=market_researcher,
    )

    competitive_analysis_task = Task(
        description=tasks_config["competitive_analysis_task"]["description"].format(topic=topic),
        expected_output=tasks_config["competitive_analysis_task"]["expected_output"],
        agent=competitive_analyst,
    )

    report_writing_task = Task(
        description=tasks_config["report_writing_task"]["description"].format(topic=topic),
        expected_output=tasks_config["report_writing_task"]["expected_output"],
        agent=report_writer,
    )

    report_review_task = Task(
        description=tasks_config["report_review_task"]["description"].format(topic=topic),
        expected_output=tasks_config["report_review_task"]["expected_output"],
        output_file=tasks_config["report_review_task"]["output_file"],
        agent=report_reviewer,
    )

    # --- Crew ---
    crew = Crew(
        agents=[market_researcher, competitive_analyst, report_writer, report_reviewer],
        tasks=[market_research_task, competitive_analysis_task, report_writing_task, report_review_task],
        process=Process.sequential,
        verbose=True,
    )

    return crew

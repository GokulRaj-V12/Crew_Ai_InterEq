import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from crewai_playwright_export import ExportReportsTool

# Load credentials and LLM API keys from .env file
load_dotenv()

def main():
    print("Initializing CrewAI Agent and Task...")
    
    # 1. Instantiate your custom PyPI tool
    export_tool = ExportReportsTool()

    # 2. Instantiate the Gemini LLM (using the supported 2.5-flash model)
    gemini_llm = LLM(
        model="gemini/gemini-2.5-flash",
        api_key=os.getenv("GEMINI_API_KEY")
    )

    # 3. Define the Agent using Gemini LLM
    exporter_agent = Agent(
        role="Data Extraction Specialist",
        goal="Automate the login and export of tabular reports from portals.",
        backstory="An automated browser automation agent designed to access portal dashboards and safely retrieve files.",
        tools=[export_tool],
        verbose=True,
        llm=gemini_llm
    )

    # 4. Define the Task
    export_task = Task(
        description=(
            "Use the Export Reports Tool to login to the portal at {login_url} "
            "with the credentials: email={email} and password={password}. "
            "Navigate through the reports page and trigger the download of all CSV reports."
        ),
        expected_output="A text report showing the sequence log and the success status of each exported report file.",
        agent=exporter_agent,
    )

    # 5. Define the Crew
    crew = Crew(
        agents=[exporter_agent],
        tasks=[export_task],
        process=Process.sequential,
        verbose=True
    )

    # 6. Inputs for the task execution
    inputs = {
        "login_url": os.getenv("LOGIN_URL", "https://gokulraj-v12.github.io/InterEQ/"),
        "email": os.getenv("LOGIN_EMAIL", "test@example.com"),
        "password": os.getenv("LOGIN_PASSWORD", "test")
    }

    print("\nStarting the CrewAI Agent execution using Gemini 2.5...")
    result = crew.kickoff(inputs=inputs)
    
    print("\n" + "="*45)
    print("            CREW RUN SUMMARY")
    print("="*45)
    print(result)
    print("="*45)

if __name__ == "__main__":
    main()

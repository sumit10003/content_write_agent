from crewai import Crew, Process

def get_crew(agents, tasks, step_callback=None):
    return Crew(
        agents=agents,
        tasks=tasks,
        verbose=True,
        Process=Process.sequential,
        step_callback=step_callback
    )

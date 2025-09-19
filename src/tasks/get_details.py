from crewai import Task

def get_details_task(agent):
    return Task(
        description="Get latest, trending, interesting information and news about {topic}",
        expected_output="Latest news, interesting information and trivia about {topic}",
        agent=agent
    )

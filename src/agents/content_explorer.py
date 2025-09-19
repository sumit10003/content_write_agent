from crewai import Agent

def get_content_explorer(llm, today, search_tool):
    return Agent(
        role='content explorer',
        goal='Gather and provide latest information about the topic from internet',
        llm=llm,
        verbose=True,
        backstory=f'You are an expert researcher. Gather at least 10 information. Consider you are on: {today}',
        tools=[search_tool],
        cache=True,
        max_iter=5
    )

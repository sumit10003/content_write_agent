from crewai import Agent

def get_script_writer(llm, today):
    return Agent(
        role='Script Writer',
        goal='With the details given to you create an interesting linkedin post out of it',
        llm=llm,
        verbose=True,
        backstory=f'You are an expert in creating good linkedin post which have the capability to go viral. Tell as a script in 100 words. Consider you are on {today}',
    )

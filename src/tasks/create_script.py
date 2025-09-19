from crewai import Task

def create_script_task(agent, get_details_task):
    return Task(
        description="Considering the given details in time order make an interesting linkedin post",
        expected_output="A great linkedin post which has the capability to go viralconnecting key details",
        agent=agent,
        context=[get_details_task],
        output_file='output/Script.txt'
    )

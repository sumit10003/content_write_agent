from langchain_ollama import OllamaLLM
from datetime import datetime
from agents.content_explorer import get_content_explorer
from agents.script_writer import get_script_writer
from tools.search_tool import search_tool
from tasks.get_details import get_details_task
from tasks.create_script import create_script_task
from crew.main_crew import get_crew
import os

def timestamp(Input):
    print(datetime.now())

def main():
    os.makedirs('output', exist_ok=True)
    today = datetime.now().strftime("%d-%b-%Y")
    ollama_llm = OllamaLLM(model="ollama/llama3.1:8b", temperature=0.7)
    content_explorer = get_content_explorer(ollama_llm, today, search_tool)
    script_writer = get_script_writer(ollama_llm, today)
    get_details = get_details_task(content_explorer)
    create_script = create_script_task(script_writer, get_details)
    crew = get_crew([content_explorer, script_writer], [get_details, create_script], step_callback=timestamp)

    # Prompt user for topic
    topic = input("Enter the topic you want to explore: ")
    confirm = input(f"You entered '{topic}'. Is this correct? (yes/no): ").strip().lower()
    if confirm != 'yes':
        print("Topic not confirmed. Exiting.")
        return

    result = crew.kickoff(inputs={'topic': topic})
    print(result)
    # Save result to Script.txt
    with open('output/Script.txt', 'w', encoding='utf-8') as f:
        f.write(str(result))
    print("Result saved to output/Script.txt")

if __name__ == "__main__":
    main()

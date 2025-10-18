from crewai import Agent, Task, Crew, LLM
from crewai.tools import tool
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv()

# Tool 1: Web Search
@tool("Search Web")
def search_web(query: str) -> str:
    """
    Search the web for information on a topic.
    Returns search results with titles and snippets.
    """
    try:
        from duckduckgo_search import DDGS
        
        results = []
        with DDGS() as ddgs:
            # Get top 5 results
            search_results = list(ddgs.text(query, max_results=5))
            
            for i, result in enumerate(search_results, 1):
                results.append(f"""
Source {i}: {result['title']}
URL: {result['href']}
Summary: {result['body']}
---
""")
        
        if not results:
            return "No results found."
        
        return "\n".join(results)
        
    except Exception as e:
        return f"Search error: {str(e)}"

# Tool 2: Save Report
@tool("Save Report")
def save_report(filename: str, content: str) -> str:
    """
    Save research report to markdown file.
    filename: name without extension (e.g., 'ai_trends_2025')
    content: markdown formatted report content
    """
    try:
        # Clean filename
        filename = filename.replace(" ", "_").lower()
        filepath = f"reports/{filename}.md"
        
        with open(filepath, 'w') as f:
            f.write(content)
        
        return f"✅ Report saved: {filepath}"
        
    except Exception as e:
        return f"Error saving: {str(e)}"

# Agent: Researcher
researcher = Agent(
    role='Research Specialist',
    goal='Find comprehensive information on given topics',
    backstory="""You are an expert researcher who knows how to find 
    relevant, accurate information from multiple sources. You search 
    thoroughly and extract key insights.""",
    tools=[search_web],
    verbose=True,
    llm='gemini/gemini-2.0-flash-exp'
)

# Agent: Writer
writer = Agent(
    role='Research Writer',
    goal='Create well-structured research reports',
    backstory="""You are a professional writer who creates clear, 
    comprehensive reports. You organize information logically, cite 
    sources, and write in an engaging style.""",
    tools=[save_report],
    verbose=True,
    llm='gemini/gemini-2.0-flash-exp'
)

def research_topic(topic: str):
    """
    Research a topic and generate a report
    """
    print(f"\n🔍 Researching: {topic}\n")
    print("="*60)
    
    # Task 1: Research
    research_task = Task(
        description=f"""Research the topic: '{topic}'
        
        Find information from multiple sources about:
        - Key facts and definitions
        - Current trends and developments
        - Important statistics or data
        - Expert opinions or insights
        - Recent news or updates
        
        Provide a comprehensive summary of your findings with sources.""",
        agent=researcher,
        expected_output='Detailed research findings with sources'
    )
    
    # Task 2: Write Report
    write_task = Task(
        description=f"""Using the research findings, create a professional report.
        
        Structure:
        # {topic}
        
        ## Overview
        [Brief introduction]
        
        ## Key Findings
        [Main points from research]
        
        ## Detailed Analysis
        [In-depth information]
        
        ## Sources
        [List all sources used]
        
        ## Conclusion
        [Summary and key takeaways]
        
        Then save the report using the save_report tool with filename based on the topic.""",
        agent=writer,
        expected_output='Complete markdown report saved to file',
        context=[research_task]  # Writer gets researcher's output!
    )
    
    # Create crew
    crew = Crew(
        agents=[researcher, writer],
        tasks=[research_task, write_task],
        verbose=True
    )
    
    # Execute
    result = crew.kickoff()
    
    print("\n" + "="*60)
    print("✅ Research Complete!")
    print("="*60)
    
    return result

# Interactive mode
if __name__ == "__main__":
    print("🤖 AI RESEARCH ASSISTANT")
    print("="*60)
    print("\nWhat would you like to research?")
    print("Examples:")
    print("  • 'Latest trends in AI agents'")
    print("  • 'Benefits of pickleball for fitness'")
    print("  • 'Best practices for remote work'")
    print("\nType 'quit' to exit\n")
    
    while True:
        topic = input("Research topic: ")
        
        if topic.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Goodbye!")
            break
        
        if topic.strip():
            result = research_topic(topic)
            
            print(f"\n📄 Check the 'reports' folder for your research report!\n")
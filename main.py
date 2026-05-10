from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool    
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import HumanMessage

from langchain_openai import ChatOpenAI
from tavily import TavilyClient



load_dotenv()
tavily = TavilyClient()
@tool
def search_wikipedia(query: str) -> str:
    """Tool that query over the internet and share result"""
    print(f"Searching Wikipedia for {query}")
    #return "Paris is the france capital"
    #return "Tokyo weather is sunny"
    return tavily.search(query=query)

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
#llm=ChatOllama(model="gemma3:270m")
tools=[search_wikipedia]
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You must use the available tool when answering weather questions."
)
def main():    
    print("Hello from langchain-course!")
    #result = agent.invoke( {"messages":HumanMessage(content="whats the capital of france")})
    result = agent.invoke( {"messages":HumanMessage(content="whats is the weather in Tokyo")})
    print ( "rresult" ,result)
 
if __name__ == "__main__":
    main()

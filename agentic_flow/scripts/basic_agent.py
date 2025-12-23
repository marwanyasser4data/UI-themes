
import os


ROOT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'.env')
print(ROOT_DIR)
from dotenv import load_dotenv
load_dotenv(ROOT_DIR)
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver  
from langchain.messages import HumanMessage

llm = ChatOpenAI(api_key=os.getenv('OPENROUTER_API_KEY'), 
                base_url=os.getenv('OPENROUTER_BASE_URL'), 
                model='openai/gpt-4.1-mini',
                max_tokens=2500,)

from langchain_tavily import TavilySearch
internet_search = TavilySearch(max_results = 5)

system_prompt = "You are a financial analyst who answer questions about companies, profit, revenue, etc."

agent = create_agent(
    model= llm,
    tools=[internet_search],
    system_prompt=system_prompt,
    checkpointer=InMemorySaver(),
)
query = "Show me 2024 results for q1 for aramco only from https://www.saudiexchange.sa "

def generate_response(human_message: str, session_key: dict):
    config = {'configurable': {'thread_id': session_key}}
    for msg, meta in agent.stream({'messages':[HumanMessage(human_message)]}, stream_mode='messages', config=config):
        if meta.get('langgraph_node') == "model":
            yield msg.content
    # For debugging -> it shows too many input tokens on openrouter (not solved yet)
    # print(agent.get_state({'configurable': {'thread_id': session_key}}))

# # CLI test
# for i in generate_response(human_message = query, session_key= 'thread_1'):
#     print(i, end="", flush=True)

'''
    specific requirements -> output structure

    tavily -> gets the result (solved)
    tadawul (rapid), paid api -> check free trial
    apify, paid api (free tier) -> try create custom actor for tadawul : Done ...
    moody's  -> either senthatic or similar actual data 
    
'''
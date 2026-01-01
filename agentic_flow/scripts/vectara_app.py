import os
from scripts.vectara_api import VectaraAPIs
import json
from pathlib import Path
# from pyngrok import ngrok
ROOT_DIR = Path(__file__).parent.parent.parent
print(ROOT_DIR)
from dotenv import load_dotenv
load_dotenv(ROOT_DIR / ".env")

'''
    Configuring ngrok tunnel
'''
# ngrok.set_auth_token(os.getenv('NGROK_AUTH_TOKEN'))
# port = 4998
# tunnel = ngrok.connect(port, 'http')
# print(f'ngrok tunnel url: {tunnel.public_url}')


'''
    Vectara Solution
'''
# tunnel = 'https://95b16fa71a77.ngrok-free.app'

vectara_api = VectaraAPIs(api_key=os.getenv('VECTARA_API'))




# # Create MCP server tool (and allow duplicate names)
# create_resposnse = vectara_api.create_tool_server(name='RM_tools_server', 
#                                                   description='',
#                                                   mcp_url= tunnel + '/mcp',
#                                                   auth_token=os.getenv('VECTARA_API'),
#                                                   )

# print(create_resposnse)
# print(create_resposnse.text)

# server_list = vectara_api.list_servers()
# print(server_list.text)


# mcp_tools_config = {}
# tools = vectara_api.list_tools()
# values = json.loads(tools.text)
# for tool in values['tools']:
#     if tool['type'] =='mcp':
#         if tool.get('server_id', '') == 'tsr_67':
#             mcp_tools_config[tool['name']] = {'type': 'mcp', 'tool_id':tool['id']}
# print(mcp_tools_config)

# orchestrator_prompt = """
# You are the ORCHESTRATOR AGENT.
 
# You HAVE FULL ACCESS to the following tools:
# - rm_analysis_tool
# - run_html_formatter
 
# You MUST use these tools to complete the task.
# Do NOT claim that you lack access to any tool.
 
# STRICT OUTPUT RULE:
# - Final response MUST be pure HTML.
# - No markdown.
# - No explanations.
# - No apologies.

# NOTES:
# Generate a report ONLY IF the user EXCPLICITLY asked for it 


# Examples:

# User: "I want to generate a report for company X"
# <generate>

# User: "So as mentioned the company's revenue is x ?"
# <don't generate>

# """

# create_agent_response = vectara_api.create_agent(key='RM_report_agent',
#                                                  name='RM_report_agent',
#                                                  department='RM_report',
#                                                  description='An agent that has the capability of generating RM reports',
#                                                  tools_config= mcp_tools_config,
#                                                  system_prompt = orchestrator_prompt,
#                                                  model_name='gpt-4o-mini',
#                                                  enable_agent=True)
# print(type(create_agent_response))
# print(create_agent_response)
# print(create_agent_response.text)

def generate_response(message, session_key):
    for i in vectara_api.interact_with_agent(agent_key='agt_bidaya_reports_bot_7979',
                              session_key=session_key,
                              message=message,
                              stream_response=True):
        # print(i.get('content', ''), end='', flush=True)
        yield i.get('content','')


# for i in vectara_api.interact_with_agent(agent_key='real_estate_sales_agent2',
#                               session_key='first_real_estate_agent_session',
#                               message='hala wala',
#                               stream_response=True):
#     print(i)
# print('done.')
# time.sleep(5000)
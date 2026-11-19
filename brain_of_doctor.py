# import os
# from dotenv import load_dotenv
# from langchain.agents import create_agent

# load_dotenv()

# if not os.getenv('GROQ_API_KEY'):
#     raise ValueError("Groq is not found in .env file")


# agent = create_agent (
#     model='groq:openai/gpt-oss-120b',
#     tools=[],
#     system_prompt='You are a helpful AI skin care and dermatology assistant.'
# )


# response = agent.invoke({
#     "messages": [
#         {"role": "user", "content": "Hello, What can you help me with?"}
#     ]
# })


# print(response["messages"][-1].content)


import base64
import os
from dotenv import load_dotenv
from groq import Groq


folder = os.path.dirname(__file__)
env_path = os.path.join(folder, '.env')
load_dotenv(env_path)


api_key = os.environ['']

if not api_key:
    raise ValueError("Missing api in .env")


image_path = os.path.join(folder, 'sample.jpg')
with open(image_path, 'rb') as file:
    image_data = base64.b64encode(file.read()).decode('utf-8')


client = Groq(api_key=api_key)

response = client.chat.completions.create(
    model = os.environ.get['GROQ_MODEL', 'meta-llama/llama-4-scout-17b-16e-instruct'],
    max_completion_tokens=1000,
    messages=[
        {
            'role':'system',
            'content':'You are a helpful AI skin care and dermatology assistant'
        },
        {
            'role':'user',
            'content': [
                {
                    'type':'text',
                    'text':'What do you see in this images '
                }
            ]
        }
    ]
)
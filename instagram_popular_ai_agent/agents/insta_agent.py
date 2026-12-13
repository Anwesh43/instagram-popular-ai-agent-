from pydantic_ai import Agent 
from tools.insta_tools import getTools 
from prompts.insta_system_prompt import SYSTEM_PROMPT
from dotenv import load_dotenv 

load_dotenv()

agent = Agent(
    model = 'openai:gpt-5.2',
    system_prompt = SYSTEM_PROMPT,
    tools = getTools()
)

async def analyseInstaPopularPosts(prompt : str):
    async with agent.run_stream(prompt = prompt) as result:
        async for token in result.stream_text(delta=True):
            print(token, end = "")
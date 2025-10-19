from groq import AsyncGroq
import os, asyncio
from dotenv import load_dotenv
from utils.completions import llm_calls_api

load_dotenv()


async_client = AsyncGroq(
    api_key=os.getenv("GROQ_API_KEY")
)

generation_history = [
    {
        "role":"system",
        "content": "You are a Python developer. Based on user's query generate code following best software engineeing practices. If user provides with some critque then modify the code to improve the code, based on the critque. Only provide the final code block everytime."
    }
]

generation_history.append(
    {
        "role":"user",
        "content": "Please! help to generate code for linear regression from scratch using gradient descent."
    }
)


reflection_history = [
    {
        "role": "system",
        "content": "You are a Principal AI/ML Engineer at Google. You have been provided with some code snippet. Your task is to provide critque on the provided code and make sure that it follows software engineering principles. Also ensure code is correct in terms of AI/ML."
    }
]


async def getResponse(steps):
    critique=''
    for i in range(steps):
        code = await llm_calls_api(async_client, generation_history)

        generation_history.append(
            {
                "role": "assistant",
                "content": code
            }
        )

        reflection_history.append(
            {
                "role": "user",
                "content": code
            }
        )

        critique = await llm_calls_api(async_client, reflection_history)

        reflection_history.append(
            {
                "role":"assistant",
                "content": critique
            }
        )

        generation_history.append(
            {
                "role":"user",
                "content": critique
            }
        )
    return code


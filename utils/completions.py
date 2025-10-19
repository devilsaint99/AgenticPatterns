from groq import AsyncGroq
import os

async def llm_calls_api(client: AsyncGroq, messages:list, model:str='llama-3.1-8b-instant'):
    

    response = await client.chat.completions.create(
            messages=messages,
            model = model,
            temperature=0
    )

    return response.choices[0].message.content
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

import asyncio

async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command":"python",
                "args": ["mathserver.py"],
                "transport": "stdio",
        },
        "weather": {
                "url": "http://127.0.0.1:8000/mcp",
                "transport": "streamable-http", 
        },
        }
    )

    import os
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    tools= await client.get_tools()
    model=ChatGroq(model="openai/gpt-oss-20b")
    agent = create_agent(model=model, tools=tools)

    maths_query = await agent.ainvoke(
        {"messages":[{"role":"user","content":"What is (3+5) X by 12?"}]}

        )
    print("Maths Query Result:", maths_query["messages"][-1].content)

    weather_query = await agent.ainvoke(
        {"messages":[{"role":"user","content":"What is the current weather in New York?"}]})
    print("Weather Query Result:", weather_query["messages"][-1].content)


asyncio.run(main())
  
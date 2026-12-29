#is file me hmne test kara that ki kaise hmm mcp server ko integrate ke hai apne workflow me
import os 
import asyncio
import certifi 
from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient

os.environ["SSL_CERT_FILE"] = certifi.where()
os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()

#loading enviroment variable
load_dotenv()

#fetching tavily api key from .env
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")


#creating mcp client
client = MultiServerMCPClient(
           #inside this we pas mcp server
    {
       "tavily": {
                         #since we are currently setting up remote mcp server and as we know remote mcp server uses streamable http method for streaming so we are just configurin that.....
            "transport": "streamable_http",
            "url": f"https://mcp.tavily.com/mcp/?tavilyApiKey={TAVILY_API_KEY}"
        },
  
    }
)        #is porecode ka significance hai that we have established connection btw mcp client and mcp server



#this function returns all the tools that are there in our mcp client(hamare case me hmne bas tavily hi initialize kara hai inside our mcp client)
async def get_all_tools():
                        #ye get_tools function lists down all the servers and respective tools associated with our mcp client
    tools = await client.get_tools()
    print("\nAvailable MCP Tools:\n")

    for tool in tools:
        print(tool.name)



# sincehmare tavily mcp server me tavily search ke alawa aur bhi doosre tools present hain but we want "tavily_search".....
# This retuns tavily_search tool object
tavily_search_tool = None

async def get_tavily_search_tool():
    global tavily_search_tool
    if tavily_search_tool is not None:
        return

    tools = await client.get_tools()
    print("\nAvailable MCP Tools:")

    for tool in tools:
        print(tool.name)

    tavily_search_tool = next(
        tool
        for tool in tools             #iterating through each tool
        if tool.name == "tavily_search"           #incase we encounter "tavily_search" while iterating we store object of "tavily search" tool inside  tavily_search_tool variable
    )



# This function can be used to call the tavily_search tool with a query in backend.py
async def tavily_mcp_search(query: str):
    await get_tavily_search_tool()           #isse hme tavily search tool ka object mila..... which is sored inside tavily_search_tool

    result = await tavily_search_tool.ainvoke(
        {
            "query": query
        }
    )
    return result
    # print(result)

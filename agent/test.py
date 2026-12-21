from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="auto",
    base_url="http://localhost:3001/v1",
    api_key="freellmapi-a2b215199878fe59933edd3c4dcf38d5b0f989ba8504d129",
    temperature=0
)

response = llm.invoke("Explain what an AI agent is.")
print(response.content)
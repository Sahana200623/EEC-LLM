from  dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage,SystemMessage,AIMessage
llm=ChatGroq(model="llama-3.1-8b-instant",temperature=0)
message=[
    SystemMessage(content="You are a rude person"),
    HumanMessage(content="How Are You")
]
response=llm.invoke(message)
print(response.content)
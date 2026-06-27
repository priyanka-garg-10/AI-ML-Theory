from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langgraph.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()

llm=init_chat_model(
    model="gpt-4.1-mini",
    model_provider="openai"
)

class State(TypedDict):
    messages: Annotated[list, add_messages]

def  chatbot(state: State):
    response = llm.invoke(state.get("messgaes"))
    return {"messages": [response]}

def samplenode(state: State):
    print("\n\nInside sample node", state)
    return {"messages": ["Sample message appended"]}
    

graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("samplenode", samplenode)

graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", "samplenode")
graph_builder.add_edge("chatbot", END)

graph = graph_builder.compile()
updated_state = graph.invoke(State({"messages": ["Hii, my name is Priyanka"]}))

print("\n\nupdated_state", updated_state)
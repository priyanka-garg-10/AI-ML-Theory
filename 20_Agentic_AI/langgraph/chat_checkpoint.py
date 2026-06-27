from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.mongodb import MongoDBSaver
from dotenv import load_dotenv

load_dotenv()

llm=init_chat_model(
    model="gpt-4.1-mini",
    model_provider="openai"
)

class State(TypedDict):
    messages: Annotated[list, add_messages]

def  chatbot(state: State):
    response = llm.invoke(state.get("messages"))
    return {"messages": [response]}
    

graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)

graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

graph = graph_builder.compile()

def compile_graph_with_checkpoint(checkpointer):
    return graph_builder.compile(checkpointer=checkpointer)
    
DB_URL = "mongodb://admin:admin@localhost:27017"
with MongoDBSaver.from_conn_string(DB_URL) as checkpointer:
    graph_with_checkpointer = compile_graph_with_checkpoint(checkpointer=checkpointer)
    config = {
        "configurable": {
            "thread_id": "priyanka" #user id
        }
    }

    for chunk in graph_with_checkpointer.stream(
        State({"messages": ["What is my name?"]}), 
        config,
        stream_mode= "values"
        ):
            chunk["messages"][-1].pretty_print()


# checkpoint is used to store previous states 
# if i first tell llm that my name is priyanka and then stop llm and re run and ask que that what is my name 
# then the state is stored it can answer , without checkpoint it is not possible
# this  state is stored under priyanka config = My name is priyanka garg
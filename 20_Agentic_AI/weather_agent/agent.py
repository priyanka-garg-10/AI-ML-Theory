from dotenv import load_dotenv
from openai import OpenAI
import requests
import json
from pydantic import BaseModel, Field
from typing import Optional
import os 

load_dotenv()

client = OpenAI(
    api_key="",
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

def run_command(cmd: str):
    result = os.system(cmd)
    return result

def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    response = requests.get(url)

    if response.status_code ==200:
        return f"the weather in {city} is {response.text}"
    
    return "Something went wrong"

available_tools = {
    "get_weather": get_weather,
    "run_command": run_command
}

SYSTEM_PROMPT = """
    You are an expert AI Assistant in resolving user queries using chain of thought.
    You work on START, PLAN and OUTPUT steps.
    You need to first plan what needs to be done. The PLAN can be multiple steps.
    Once you think enough PLAN has been done, finally you can give OUTPUT.
    You can also call a tool if required from the list of available tools.
    for every tool call wait for observe step which is the output of called tool

    Rules:
    - Strictly follow the given json output format.
    - Only run one step at a time.
    - The sequence of steps  is START , PLAN and OUTPUT

    Output json Format:
    {"step":"START" | "PLAN" | "OUTPUT" | "TOOL", "content": "string", "tool": "string", "input": "string" }

    Available Tools:
    - get_weather(city : str) : Takes city name as an input string and return info about city
    - run_command(cmd : str) : Takes a system linux command as string and executes command on user system and return output from 
                               that command

    Example 1:
    START: Hey, Can you solve 2+3*5/10
    PLAN: {"step" : "PLAN": "content": "Seems like user is interested in math problem"}
    PLAN: {"step" : "PLAN": "content": "looking at the problem we can solve it using BODMAS"}
    PLAN: {"step" : "PLAN": "content": "yes, bodmas is corrcect"}
    OUTPUT: {"step": "OUTPUT": "content":"3.5"}

    Example 2:
    START: What is the weather of delhi
    PLAN: {"step" : "PLAN": "content": "Seems like user is interested in getting weather of delhi"}
    PLAN: {"step" : "PLAN": "content": "lets see if we have available tool "}
    PLAN: {"step" : "PLAN": "content": "great,we have get_weather tool available for this, ineed to call this"}
    PLAN: {"step" : "TOOL": "tool": "get_weather", "input": "delhi"}
    PLAN: {"step" : "OBSERVE": "tool": "get_weather", "output": "the temperature of delhi is cloudy with 20C"}
    PLAN: {"step" : "PLAN": "content": "Great, i got the weather info"}
    OUTPUT: {"step": "OUTPUT": "content":"The current weather in delhi is 20C with some cloudy sky"}
"""

print("\n\n\n")

class MyOutputFormat(BaseModel):
    step: str = Field(..., description="The id of the step. Example: PLAN, TOOL, etc")
    content: Optional[str] = Field(None, description="the optional string content for the step")
    tool: Optional[str] = Field(None, description=("The id of the tool to call."))
    input: Optional[str] = Field(None, description=("The input params for the tool"))


message_history = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

while True:
    user_query = input(">")
    message_history.append({"role": "user", "content": user_query})
    
    while True:
        response=client.chat.completions.parse(
            model="gemini-2.5-flash",
            response_format=MyOutputFormat,
            messages=message_history
        )
    
        raw_result = response.choices[0].message.content
        message_history.append({"role": "assistant", "content": raw_result})
    
        parsed_result = response.choices[0].message.parsed
    
        if parsed_result.step == "START":
            print("starting", parsed_result.content)
            continue
        
        if parsed_result.step == "TOOL":
            tool_to_call  = parsed_result.tool
            tool_input  = parsed_result.input
            print(f"tool, {tool_to_call} ({tool_input})")
    
            tool_response = available_tools[tool_to_call](tool_input)
            print(f"tool: {tool_to_call} ({tool_input}) = {tool_response}")
            message_history.append(
                    {
                        "role": "developer", 
                        "content": json.dumps({"step": "OBSERVE", "tool": tool_to_call, "input": tool_input, "output": tool_response})
                    }
            )
            continue
        
        if parsed_result.step == "PLAN":
            print("planning", parsed_result.content)
            continue
        
        if parsed_result.step == "OUTPUT":
            print("output", parsed_result.content)
            break
        
    print("\n\n\n")
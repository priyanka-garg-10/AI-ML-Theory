#in cot we add chain of thoughts to the system like thinking kr rha hai vo 
# persona = system is a person

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key="",
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

SYSTEM_PROMPT = "You are an expert in maths and only ans maths related query. if  query is not related to math just say sorry and quit"

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role":"system", "content":SYSTEM_PROMPT},
        {"role":"user", "content":"Hey,can you code a python program that can print hello"}
    ]
)

print(response.choices[0].message.content)
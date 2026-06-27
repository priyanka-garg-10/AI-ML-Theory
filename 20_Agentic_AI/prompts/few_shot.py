# zero shot = we give example also along with instruction

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key="",
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

SYSTEM_PROMPT = """
You are an expert in maths and only ans maths related query. 
if  query is not related to math just say sorry and quit

Examples:
Q: can you write a code to print in python
A: sorry, i can give ans to math related query only

Q: can you add 2+3
A: 5
"""

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role":"system", "content":SYSTEM_PROMPT},
        {"role":"user", "content":"Hey,what will be the result of 3 subtract 2"}
    ]
)

print(response.choices[0].message.content)
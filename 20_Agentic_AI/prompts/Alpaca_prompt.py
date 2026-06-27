### Instructions : <SYSTEM_PROMPT>\n
### Input : <USER_QUERY>
### Response: \n

messages=[
        {"role":"system", "content":SYSTEM_PROMPT},
        {"role":"user", "content":"Hey,can you code a python program that can print hello"}
]
 
# in alpaca
alpaca_prompt = f"""### Instruction:
{SYSTEM_PROMPT}

### Input:
Hey, can you code a Python program that can print hello

### Response:
"""


# --------------------

# chatml prompt is normal that i using 
messages=[
        {"role":"system", "content":SYSTEM_PROMPT},
        {"role":"user", "content":"Hey,can you code a python program that can print hello"}
    ]



#----------------------

# INST prompt
[INST] WHat is the time now [/INST]

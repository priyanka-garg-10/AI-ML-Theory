import tiktoken 

enc = tiktoken.encoding_for_model("gpt-4o")

text = "Hey i am priyanka"
tokens = enc.encode(text)

# [25216, 575, 939, 550, 3403, 14449]
print(tokens)

decoded = enc.decode([25216, 575, 939, 550, 3403, 14449])
print(decoded)
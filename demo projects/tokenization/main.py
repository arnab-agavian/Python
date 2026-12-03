import tiktoken
# from openai import OpenAI

encoding = tiktoken.get_encoding("gpt-4o")

text = "Hello, world! This is a test string to demonstrate tokenization."

tokens = encoding.encode(text)
print("Tokens:", tokens)

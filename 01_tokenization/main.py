import tiktoken

encoder = tiktoken.encoding_for_model("gpt-4o")

text = "Hello, my name is Strot Jain"

tokens = encoder.encode(text)

print(f"Text: {text}")
print(f"Tokens: {tokens}", len(tokens))

decoded_text = encoder.decode([13225, 11, 922, 1308, 382, 901, 8150, 163798])
print(f"Decoded Text: {decoded_text}")

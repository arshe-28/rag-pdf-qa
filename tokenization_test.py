import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")

text = "Artificial Intelligence is fascinating!"

tokens = encoding.encode(text)

print("Original text:", text)
print("Token IDs:", tokens)
print("Total tokens:", len(tokens))

print("\nIndividual tokens:")

for token in tokens:
    print(encoding.decode([token]))
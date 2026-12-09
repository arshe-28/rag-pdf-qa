from gemini_service import generate_answer

question = "What is artificial intelligence?"
context = """
Artificial intelligence is the ability of machines
to perform tasks that normally require human intelligence.
"""

answer = generate_answer(question, context)

print("Gemini Response:")
print(answer)
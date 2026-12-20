
from rag_chain import generate_answer

print("\n======================================")
print("  MERCHANDISING KNOWLEDGE RAG ADVISOR")
print("======================================")
print("Ask questions about retail policies,")
print("products, promotions and inventory.")
print("Type 'exit' to stop.\n")

while True:

    question = input("You: ").strip()

    if question.lower() in ["exit", "quit", "bye"]:
        print("Chatbot: Goodbye! Have a great day.")
        break

    if not question:
        print("Chatbot: Please enter a question.")
        continue

    try:
        answer = generate_answer(question)

        print("\nChatbot:", answer)
        print("\n" + "-" * 60 + "\n")

    except Exception as e:
        print("\nError:", str(e))
        print("Please try again.\n")

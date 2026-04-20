from llm_service import decide

print("🧠 AI Decision Maker")

while True:

    problem = input("\nEnter your problem (or 'exit'): ")

    if problem.lower() == "exit":
        break

    options = input("Enter options (comma separated): ")

    result = decide(problem, options)

    print("\n🤖 Decision:\n")
    print(result)
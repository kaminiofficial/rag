'''Main entry point for the HR assistant'''
# run with: python main.py

from hr_assistant.pipeline import build_agent, run_agent


def main():
    print("Building the HR policy assistant...")
    agent = build_agent()
    print("Assistant ready!\n")

    demo_questions = [
        "How many paid annual leave days do I get?",
        "What is the notice period during probation?",
        "Can I work from home every day?",
    ]

    for question in demo_questions:
        print("=" * 60)
        print("QUESTION:", question)
        print("-" * 60)
        answer = run_agent(agent, question)
        print("ANSWER:", answer)
        print("=" * 60)
        print()


if __name__ == "__main__":
    main()
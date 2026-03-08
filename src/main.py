import sys
from dotenv import load_dotenv

load_dotenv()

from crew import create_crew


def run():
    if len(sys.argv) > 1:
        topic = " ".join(sys.argv[1:])
    else:
        topic = input("Enter the market/topic to research: ").strip()
        if not topic:
            print("No topic provided. Exiting.")
            sys.exit(1)

    print(f"\nStarting market research on: {topic}\n")
    print("=" * 60)

    crew = create_crew(topic)
    result = crew.kickoff()

    print("\n" + "=" * 60)
    print("Market Research Complete!")
    print("Report saved to: output/market_research_report.md")
    print("=" * 60)
    print(f"\n{result}")


if __name__ == "__main__":
    run()
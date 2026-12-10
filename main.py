
from ultron.core import start_ultron, process_message


def main():
    start_ultron()

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() in ["exit", "quit"]:
            print("ULTRON: Shutting down.")
            break

        response = process_message(user_input)
        print("ULTRON:", response)


if __name__ == "__main__":
    main()

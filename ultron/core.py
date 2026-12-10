
# ULTRON Core Engine

from ultron.config import APP_NAME, APP_VERSION


def start_ultron():
    print("=" * 35)
    print(f"Welcome to {APP_NAME}")
    print(f"Version: {APP_VERSION}")
    print("=" * 35)


def process_message(message):
    message = message.strip()

    if not message:
        return "Please say something."

    return f"You said: {message}"

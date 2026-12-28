import random


def next_delay(attempt):
    return random.uniform(0, min(2 ** (attempt - 1), 300))


if __name__ == "__main__":
    for message in ["A", "B", "C", "D", "E"]:
        print("message", message, "-> retry in", next_delay(4), "seconds")

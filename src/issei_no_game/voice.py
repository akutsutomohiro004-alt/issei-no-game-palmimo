
"""Voice input and output interface."""

import random


class ConsoleVoice:
    """Console-based voice substitute for dry-run."""

    def say(self, text: str) -> None:
        """Display the text that Palmimo would speak."""
        print(f"Palmimo: {text}")

    def listen_number(self, maximum: int) -> int:
        """Read a number from the terminal."""
        while True:
            value = input(f"数字を宣言してください (0〜{maximum}): ").strip()
            try:
                number = int(value)
            except ValueError:
                print("数字を入力してください。")
                continue

            if 0 <= number <= maximum:
                return number

            print(f"0から{maximum}までの数字を入力してください。")

    def choose_palmimo_number(self, maximum: int) -> int:
        """Choose a random number for Palmimo."""
        return random.randint(0, maximum)

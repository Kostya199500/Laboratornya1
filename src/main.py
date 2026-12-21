import os

from src.calculator import add, multiply
from src.formatter import format_result


def main() -> None:
    version = os.getenv("BUILD_VERSION", "0.1.0")
    print(format_result("2 + 3", add(2, 3), version))
    print(format_result("4 * 5", multiply(4, 5), version))


if __name__ == "__main__":
    main()

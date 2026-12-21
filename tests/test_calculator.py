import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.calculator import add, multiply


def run_tests() -> None:
    assert add(2, 3) == 5, "Expected add(2, 3) == 5"
    assert multiply(4, 5) == 20, "Expected multiply(4, 5) == 20"
    print("All assert tests passed successfully.")


if __name__ == "__main__":
    run_tests()

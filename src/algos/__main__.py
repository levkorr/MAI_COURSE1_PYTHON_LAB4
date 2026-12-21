import sys

from .benchmark import run_benchmark
from .errors import AlgosError


def main() -> None:
    """ Запускает benchmark """
    run_benchmark()


if __name__ == "__main__":
    try:
        main()
        sys.exit(0)
    except AlgosError as e:
        print(f"Expected error: {e}")
        sys.exit(2)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(2)

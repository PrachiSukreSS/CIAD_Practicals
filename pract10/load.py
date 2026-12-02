"""Send concurrent CPU-work requests to demonstrate horizontal scaling."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from time import monotonic
from urllib.request import urlopen


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default="http://localhost:8084/burn")
    parser.add_argument("--seconds", type=int, default=30)
    args = parser.parse_args()
    if args.seconds < 1:
        parser.error("--seconds must be positive")

    deadline = monotonic() + args.seconds

    def request_until_deadline() -> None:
        while monotonic() < deadline:
            with urlopen(args.url, timeout=10) as response:
                response.read()

    with ThreadPoolExecutor(max_workers=12) as pool:
        futures = [pool.submit(request_until_deadline) for _ in range(12)]
        for future in futures:
            future.result()


if __name__ == "__main__":
    main()

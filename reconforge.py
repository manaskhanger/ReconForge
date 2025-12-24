#!/usr/bin/env python3

import argparse
from core.engine import ReconEngine
from core.logger import setup_logger


def main():
    parser = argparse.ArgumentParser(
        description="ReconForge - Automated Reconnaissance Framework"
    )

    parser.add_argument(
        "-t", "--target",
        required=True,
        help="Target domain or IP address"
    )

    parser.add_argument(
        "--passive",
        action="store_true",
        help="Run passive reconnaissance only"
    )

    parser.add_argument(
        "--active",
        action="store_true",
        help="Run active reconnaissance"
    )

    parser.add_argument(
        "--web",
        action="store_true",
        help="Run web reconnaissance"
    )

    parser.add_argument(
        "--full",
        action="store_true",
        help="Run full reconnaissance pipeline"
    )

    parser.add_argument(
        "-o", "--output",
        default="output",
        help="Directory to store output results"
    )

    args = parser.parse_args()

    logger = setup_logger()
    engine = ReconEngine(args, logger)
    engine.run()


if __name__ == "__main__":
    main()

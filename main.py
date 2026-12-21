
import argparse
import sys
import traceback
import logging

from agent.graph import agent


def main():
    logging.basicConfig(
        filename="log.log",
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        encoding="utf-8",
        force=True
    )

    logger = logging.getLogger(__name__)

    parser = argparse.ArgumentParser(description="Run engineering project planner")
    parser.add_argument(
        "--recursion-limit",
        "-r",
        type=int,
        default=100,
        help="Recursion limit for processing (default: 100)"
    )

    args = parser.parse_args()

    try:
        logger.info("CodePilotAI started")

        user_prompt = input("Enter your project prompt: ")

        logger.info("Starting project generation")

        result = agent.invoke(
            {"user_prompt": user_prompt},
            {"recursion_limit": args.recursion_limit}
        )

        logger.info("Project generation completed successfully")

        print("Final State:", result)

    except KeyboardInterrupt:
        logger.warning("Operation cancelled by user")
        print("\nOperation cancelled by user.")
        sys.exit(0)

    except Exception as e:
        logger.exception("An error occurred during project generation")
        traceback.print_exc()
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

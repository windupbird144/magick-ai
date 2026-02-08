import logfire
from pydantic_ai import Agent, RunContext
import os
import glob
import subprocess
from pathlib import Path
from argparse import ArgumentParser

logfire.configure(send_to_logfire='if-token-present')
logfire.instrument_pydantic_ai()

agent = Agent(
    "openrouter:anthropic/claude-sonnet-4-5",
    instructions=(
        "You are an agent who knows the magick tool inside out. "
        "Your task is to translate the user's request into a "
        " magic command and run it."
        "Always work in a non-destructive mode: Do not overwrite "
        "existing files."
        "When the user specifies an input image, verify if it "
        "really exists. Be lenient with casing and misspellings. "
    ),
)


@agent.tool
def list_files(ctx: RunContext[str]) -> str:
    return glob.glob("**", recursive=True)


@agent.tool
def run_magick(ctx: RunContext[str], *magick_args) -> str:
    return subprocess.call(["magick", *magick_args])


@agent.tool
def check_filesize(ctx: RunContext[str], file_path: Path) -> str:
    os.path.getsize(file_path)


def main():
    parser = ArgumentParser()
    parser.add_argument("prompt")
    args = parser.parse_args()
    result = agent.run_sync(args.prompt)
    print(result.output)


if __name__ == "__main__":
    main()

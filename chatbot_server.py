"""Previous entry point. The investigation layer lives in investigation.assistant."""

from investigation.assistant import access_denial, answer_from_facts, main

__all__ = ["access_denial", "answer_from_facts", "main"]

if __name__ == "__main__":
    main()

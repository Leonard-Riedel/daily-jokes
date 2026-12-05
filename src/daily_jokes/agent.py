import json

from anthropic import beta_tool

from daily_jokes.clients import get_anthropic_client
from daily_jokes import db
from daily_jokes.config import MODEL, SYSTEM_PROMPT, USER_PROMPT

@beta_tool
def get_jokes(status: db.Status):
    """
    Get all jokes from the database with the given status.

    Args:
        status: the status of the jokes to fetch.
    """

    return json.dumps(db.read_jokes(status), default=str, ensure_ascii=False)


@beta_tool
def write_joke(joke: str):
    """
    Insert a new joke into the database. It will be stored with status 'review'.

    Args:
        joke: the joke text, without quotes or explanation.
    """

    joke_id = db.insert_joke(joke)
    return f"Joke saved with id {joke_id}."


def generate_joke() -> bool:
    """Runs the agent once; returns True if exactly one new joke landed in review."""
    jokes_in_review_before = db.count_jokes(db.Status.REVIEW)

    final_message = get_anthropic_client().beta.messages.tool_runner(
        model=MODEL,
        max_tokens=10024,
        tools=[get_jokes, write_joke],
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": USER_PROMPT}],
    ).until_done()

    new_jokes = db.count_jokes(db.Status.REVIEW) - jokes_in_review_before

    if final_message.stop_reason != "end_turn" or new_jokes != 1:
        return False
    
    return True

def generate_jokes(count: int) -> str:
    db.init_db()

    failed_runs = 0

    for _ in range(count):    
        try:
            if not generate_joke():
                failed_runs += 1 
        except Exception:
            failed_runs += 1

    return f"Generated {count - failed_runs} of {count} jokes."


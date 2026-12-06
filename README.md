# Daily Jokes

An LLM agent that generates German low puns ("Kalauer") and learns from feedback on
earlier jokes.

This is a stripped-down version of a private project that runs in production and emails
one joke to a group of friends every day.
This repo contains only the core piece: the agent that writes the jokes.
It is meant as a showcase and is not production-ready as is: there are only basic tests for the database layer, no logging and no retries for failed runs.

## How it works

1. **Seed.** On first run, a SQLite database is created and filled with hand-picked example
   jokes ([seed_jokes.json](src/daily_jokes/seed_jokes.json)), all marked `accepted`.
2. **Agent loop.** Claude runs with two tools via the Anthropic SDK's tool runner:
   - `get_jokes(status)` – reads accepted or declined jokes, so the agent can learn what
     works, what doesn't, and avoid duplicates.
   - `write_joke(joke)` – stores a new candidate with status `review`.
3. **Self-critique.** The [system prompt](src/daily_jokes/system_prompt.md) has the model
   brainstorm wordplay candidates, rate its own joke from 1–10 and discard anything below 9
   before saving.
4. **Validation.** A run only counts as successful if the model finished normally _and_
   exactly one new joke ended up in review.

In the full version, jokes in `review` are approved or rejected by a human, and approved
jokes are sent out by a daily scheduled job. That review decision feeds back into step 2,
so the agent's taste improves over time. Review UI, scheduling and email delivery are not
part of this repo.

### Why the prompts are in German

The jokes are German puns, so the system and user prompts are written in German to keep
the model in the right language and register. Code, identifiers and docs are in English.

## Project structure

```
.
├── src/daily_jokes/
│   ├── __init__.py         # CLI entry point
│   ├── agent.py            # tool definitions + agent loop
│   ├── db.py               # database
│   ├── clients.py          # Anthropic client
│   ├── config.py           # paths, variable LLM settings
│   ├── system_prompt.md    # style guide, hard limits, task (German)
│   └── seed_jokes.json     # positive examples used to seed the DB
└── tests/
    └── test_db.py          # tests for the database layer
```

## Getting started

Requirements: Python 3.14, [uv](https://docs.astral.sh/uv/), an Anthropic API key.

```bash
export ANTHROPIC_API_KEY=sk-ant-...
uv run daily-jokes 3      # generate 3 new jokes
```

Output: `Generated 3 of 3 jokes.`

Set `DB_PATH` to use a different database file.

### Running tests

```bash
uv run pytest
```

## Tech stack

- Python 3.14, uv
- Anthropic Python SDK (`beta.messages.tool_runner`, `@beta_tool`)
- SQLite
- pytest

## License

The code in this repository is licensed under the [MIT License](LICENSE).

The example jokes in [seed_jokes.json](src/daily_jokes/seed_jokes.json) are mostly
well-known puns that have been passed around for years. They were not written by me, and
I make no claim to them. The MIT License does not cover them.

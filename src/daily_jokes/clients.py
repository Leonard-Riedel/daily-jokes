from functools import cache

import anthropic

@cache
def get_anthropic_client() -> anthropic.Anthropic:
    return anthropic.Anthropic()


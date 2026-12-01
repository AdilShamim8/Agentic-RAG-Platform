"""Short-term memory: message formatting for the LLM context window."""


class _Msg:
    def __init__(self, role, content):
        self.role = role
        self.content = content


def test_formatting():
    from src.memory.short_term import to_context_window

    out = to_context_window([_Msg("user", "hi"), _Msg("assistant", "hello [1]")])
    assert out == "USER: hi\n\nASSISTANT: hello [1]"


def test_empty():
    from src.memory.short_term import to_context_window

    assert to_context_window([]) == ""

import pytest

from algorithms.structures import Stack


def test_empty_stack():
    stack = Stack()
    assert len(stack) == 0
    assert not stack


def test_stack_lifo():
    stack = Stack()
    stack.push(10)
    stack.push("hello")
    stack.push(None)

    assert len(stack) == 3
    assert bool(stack)
    assert stack.peek() is None
    assert len(stack) == 3
    assert stack.pop() is None
    assert stack.pop() == "hello"
    assert stack.pop() == 10
    assert len(stack) == 0
    assert not stack


@pytest.mark.parametrize("method", ["pop", "peek"])
def test_empty_stack_error(method):
    stack = Stack()
    with pytest.raises(IndexError):
        getattr(stack, method)()

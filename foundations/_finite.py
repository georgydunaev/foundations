"""Shared helpers for finite executable illustrations."""

from typing import Callable, Iterable, TypeVar

T = TypeVar("T")


def witnesses_up_to_two(predicate: Callable[[T], bool], domain: Iterable[T]) -> list[T]:
    """Return at most two distinct witnesses using equality, not hashability.

    Repeated entries in a carrier enumerate the same object. Once two distinct
    witnesses exist, existence-and-uniqueness has already been decided.
    """
    witnesses: list[T] = []
    for value in domain:
        if predicate(value) and (not witnesses or value != witnesses[0]):
            witnesses.append(value)
            if len(witnesses) == 2:
                break
    return witnesses

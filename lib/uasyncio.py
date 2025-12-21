"""Compatibility shim mapping MicroPython's uasyncio API to CPython asyncio.

This keeps development and host-side testing workable without the real
uasyncio package present, while remaining transparent on MicroPython
where the built-in module takes precedence.
"""

import asyncio as _asyncio

__all__ = [
    "run",
    "create_task",
    "gather",
    "sleep",
    "start_server",
    "StreamReader",
    "StreamWriter",
]

StreamReader = _asyncio.StreamReader
StreamWriter = _asyncio.StreamWriter


def run(coro):
    """Run a coroutine to completion.

    Mirrors ``uasyncio.run`` using CPython's :func:`asyncio.run`.
    """

    return _asyncio.run(coro)


def create_task(coro):
    return _asyncio.create_task(coro)


def gather(*coros):
    return _asyncio.gather(*coros)


def sleep(delay):
    return _asyncio.sleep(delay)


def start_server(client_connected_cb, host=None, port=None, **kwargs):
    return _asyncio.start_server(client_connected_cb, host, port, **kwargs)

"""Checks that remain active under Python optimization. Author: Anonymous. MIT."""


def require(condition, message):
    if not condition:
        raise RuntimeError(message)

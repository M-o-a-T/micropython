# Test BaseExceptionGroup.split() with mixed exception types.

try:
    import asyncio

    asyncio.BaseExceptionGroup
except (ImportError, AttributeError):
    print("SKIP")
    raise SystemExit


def show(g):
    return None if g is None else [type(e).__name__ for e in g.exceptions]


g = asyncio.BaseExceptionGroup("x", [ValueError(1), KeyError(2), asyncio.CancelledError()])
for typ in (ValueError, asyncio.CancelledError, (ValueError, KeyError), TypeError):
    a, b = g.split(typ)
    print(show(a), show(b))

a, b = g.split(lambda e: isinstance(e, KeyError))
print(show(a), show(b))

g = asyncio.ExceptionGroup("x", [ValueError(1), KeyError(2)])
a, b = g.split(KeyError)
print(type(a).__name__, show(a), show(b))

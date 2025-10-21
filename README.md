# Context managers

Context managers roughly are equivalent to:

```python
manager = SomeContextManager()
obj = manager.__enter__()
try:
    # do something with obj
finally:
    manager.__exit__()
```

Once we understand it, some conclusions can be drawn:
- we have available whatever is returned by `__enter__` method
- if we write additional methods for our context manager, we can just return `self` from `__enter__` method and then use those methods inside the `with` block
- `__exit__` is ALWAYS called when leaving a `with` block – whether you exit normally, by exception, or even by return/break/continue
- Once an exception occurs inside the with block, no further code in that block executes – the exception immediately transfers control to __exit__.
- depending which boolean value we return from `__exit__` method, we can either suppress the exception (returning True) or propagate it (returning False)
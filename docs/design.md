# Design: Library Lending

- `src/library/lending.py` holds the `Library` class, which tracks members, books, and active loans in memory.
- Rules are constants at the top of the module so they're easy to change.
- Errors use a single `LendingError` type.
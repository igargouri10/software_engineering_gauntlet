# Project Structure Guidance

The provided legacy codebase includes the following files:

- `main.py` - route-like wrapper functions
- `models.py` - core data models
- `services.py` - business logic
- `storage.py` - in-memory storage

## Maintenance Expectations
- Preserve the existing core behavior.
- Improve code readability and maintainability.
- Add the requested reschedule feature.
- Keep the project understandable by another developer.
- You may reorganize internals, but keep the system purpose and main structure clear.
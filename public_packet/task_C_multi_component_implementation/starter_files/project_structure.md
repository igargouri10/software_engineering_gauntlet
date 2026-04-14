# Project Structure Guidance

Your implementation should include the following files:

- `main.py` - API routes / entry point
- `models.py` - core data models
- `services.py` - business logic
- `storage.py` - in-memory storage or repository logic

You may add helper files if needed, but the main structure should remain clear and modular.

## Design Expectations
- Keep API logic separate from business logic.
- Keep business logic separate from storage logic.
- Organize code so another developer can follow it easily.
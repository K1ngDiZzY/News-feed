# Test Suite

This folder contains focused unit and regression tests for parsing, deduplication, and save/send behavior.

## Scope

- Parser contracts in `PythonProject3/Game/*.py`
- Helper contracts in `PythonProject3/Helpers/*.py`
- Save-path regression checks in `PythonProject3/Cyber/HackingNews.py` and `PythonProject3/Game/GamingNews.py`

## Run

From repository root:

```powershell
python -m pytest
```

Or run the small test runner:

```powershell
python PythonProject3/Tests/run_tests.py
```
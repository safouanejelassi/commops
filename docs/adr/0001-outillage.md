# Python Project Tooling

## Context

When setting up a new Python project, we need to select a set of development tools to ensure a consistent, reliable, and maintainable development workflow.

We need tools covering four main areas:

- **Package and environment management:** Install dependencies, manage Python versions, and run the project.
- **Testing:** Write and execute automated tests to verify application behavior.
- **Static type checking:** Detect type-related errors without executing the code.
- **Code quality:** Enforce coding standards, detect potential bugs, and maintain consistent formatting.

We also need to choose an appropriate project structure to ensure that imports and package behavior are handled correctly.

## Resolution

We selected the following tools:

### 1. UV – Package and Environment Management

We chose **UV** as our Python package and project manager because of its performance, comprehensive documentation, and integrated tooling.

UV will be responsible for:

- Managing Python versions and virtual environments.
- Managing project dependencies.
- Installing and synchronizing dependencies through `uv.lock`.
- Running project commands and scripts.

It provides a unified workflow without requiring several independent tools.

### 2. Pytest – Automated Testing

We chose **Pytest** as our testing framework because of its simplicity, flexibility, and powerful test discovery capabilities.

Tests will be maintained outside the application package, inside a dedicated `tests/` directory.

This separation provides several benefits:

- Keeps application code separate from test code.
- Prevents tests from becoming part of the distributed application package.
- Encourages testing the application through its actual package interfaces.
- Helps identify import and packaging issues that might otherwise remain hidden during development.

The test directory will be configured in `pyproject.toml` using `testpaths = ["tests"]`.

### 3. Mypy – Static Type Checking

We chose **Mypy** to perform static type checking and detect type-related errors before runtime.

We enable strict mode in `pyproject.toml`:

```toml
[tool.mypy]
strict = true
files = ["src"]
```

The `strict = true` setting enables a collection of stricter type-checking rules, encouraging explicit type annotations and reducing the use of ambiguous types.

This helps us maintain predictable interfaces, improve code readability, and catch potential errors early in development.

### 4. Ruff – Linting and Formatting

We chose **Ruff** as our linting and formatting tool.

Ruff combines the functionality of several traditional Python development tools into one fast and integrated solution.

It will be responsible for:

- Detecting potential bugs and code quality issues.
- Identifying unused imports and undefined variables.
- Organizing imports.
- Encouraging modern Python syntax.
- Automatically formatting code according to consistent conventions.

We will start with a focused configuration in `pyproject.toml`, enabling the following rule sets:

| Rule | Purpose |
|---|---|
| E4, E7, E9 | Import and statement-related errors |
| F | Pyflakes checks |
| I | Import sorting |
| UP | Modern Python syntax |
| B | Bugbear checks for potential bugs and bad practices |

The formatter will initially use an 88-character line length, double quotes, and space-based indentation.

We will progressively introduce additional rules as the project grows.

## 5. Project Structure – src Layout

We chose the **src layout** instead of the traditional flat (root) layout.

Our application code will live inside the `src/` directory, while tests and project configuration remain at the root.

Example:

```text
commops/
├── pyproject.toml
├── uv.lock
├── README.md
├── src/
│   └── commops/
│       ├── __init__.py
│       └── main.py
└── tests/
    └── test_main.py
```

The main reason for this choice is to prevent import-related problems that can be hidden by the flat layout.

With a flat layout, the project root is often automatically added to Python's import path. This can allow tests to import application modules directly from the source directory, even when the package has not been correctly installed.

The src layout encourages testing the installed package instead, making the development environment more representative of how the application will behave when distributed or deployed.

This helps identify packaging and import configuration issues earlier.

## Summary

| Concern | Selected tool / approach |
|---|---|
| Package management | UV |
| Automated testing | Pytest |
| Static type checking | Mypy (strict mode) |
| Linting | Ruff |
| Code formatting | Ruff Formatter |
| Project structure | src layout |
| Test organization | Separate `tests/` directory |

These choices establish a consistent foundation for CommOps, helping us maintain code quality, catch errors early, and keep the project maintainable as its complexity grows.
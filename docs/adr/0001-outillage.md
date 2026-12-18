Context: 
In order to setup a new python project we need to choose a package manager, a tool to test out python code another tool for type checking to ensure that our code is well typed and a code quality tool

Resolution:
we choose UV for package managing because of its fastness and its well documented 
pytest for tests with tests outside the package layout to prevent imports problems and to test the code in test environment 
mypy for static type checking. we assign true to strict parameter in pyproject.toml file to strict checks of typings. 
ruff for linting and formating we will start by the default configuration.

also we've use the /src layout because it helps us to find problems releates to imports which can be hidden with root layouts
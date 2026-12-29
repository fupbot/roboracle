# 002: Use a src layout for the Python package

**Status:** accepted (2026-12-29)

## Context
The code needs a package structure. FastAPI tutorials often use a flat `app/` folder at the repo root.

## Options
- **Flat `app/`**: simplest, but `app` is a generic name that can clash with other packages. Tests can also accidentally import the code from the working directory instead of the installed package.
- **`src/roboracle/`**: the package lives under `src/`, so it can only be imported once it is installed.

## Decision
Use `src/roboracle/`, with imports written as `from roboracle.x import y`.

## Consequences
- Tests run against the installed package, which catches packaging mistakes (missing files, wrong metadata) early.
- The package has a unique name, so it could be published or reused later.
- One extra folder level.

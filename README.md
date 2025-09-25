# ai-mcp

Lightweight example showing how to register a system-info tool into an MCP service and run it over cline.

## Overview

This project creates a minimal MCP service that exposes a tool returning basic system information (OS, OS version, Python version, etc.). It is intended as a small reference for wiring a function into an MCP FastMCP instance and running it via standard input/output.

## Files

- `main.py` — entrypoint: creates and runs the MCP instance.
- `tools.py` — implements `get_system_info`.
- `pyproject.toml` — project metadata and dependencies.
- `.python-version` — recommended Python version (3.12).

## Requirements

- Python 3.12
- Recommended: use a virtual environment

## Install

From the project root:

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
# or
source .venv/bin/activate  # macOS / Linux

pip install -e .
```

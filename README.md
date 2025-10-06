# Agent POC Python Target

A vulnerable Python Flask application for testing the Guardian Agent security remediation system.

## Description

This is a deliberately vulnerable web application built with Flask. It contains:
- Outdated dependencies with known vulnerabilities
- Code-level security issues (SQL injection, command injection, etc.)
- Multiple endpoints demonstrating various vulnerability patterns

**⚠️ WARNING**: This application is intentionally insecure. DO NOT deploy to production!

## Features

- User management system
- File upload/download functionality
- API endpoints for data queries
- Configuration management
- Logging system
- Report generation

## Installation

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

## Usage

Navigate to `http://localhost:5000` in your browser.

## Testing with Guardian Agent

This repository is designed to be scanned and remediated by the Guardian Agent:

```bash
node agent.js /path/to/agent-poc-python-target
```

"""Auto-Fixer Agent — reads code, creates a branch, fixes issues, and opens a PR.

Given a task or issue description, this agent navigates the codebase,
creates a fix branch, writes or updates files, and opens a pull request
with the changes — like Claude's GitHub agent.

Run standalone:  python -m src.agents.auto_fixer
"""


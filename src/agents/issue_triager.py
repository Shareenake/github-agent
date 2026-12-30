"""Issue Triager Agent — triages GitHub issues like CodeRabbit.

Reads an issue, searches the codebase to identify affected files and
root cause, then posts a triage comment with severity, affected area,
and suggested next steps.

Run standalone:  python -m src.agents.issue_triager
"""


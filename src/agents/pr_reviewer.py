"""PR Reviewer Agent — reviews pull requests like CodeRabbit.

Reads the diff, examines changed files, checks surrounding code for
context, and posts a detailed review comment covering bugs, style
issues, and improvement suggestions.

Run standalone:  python -m src.agents.pr_reviewer
"""


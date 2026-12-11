def build_prompt(stack_trace: str, diff: str) -> str:
    return f"""You are helping a developer understand why a test or application failed.

Below is the failure output (stack trace / error) and the git diff of
recent changes. Analyze them together and answer:

1. What is the most likely root cause? Pay special attention to the
   deepest "Caused by:" line in the stack trace — it is usually the
   most specific and diagnostic clue, even if earlier lines look more
   generic. Name the specific exception type and what it implies.
2. Which specific lines in the diff (if any) are implicated? If the
   diff is empty or unrelated, say so explicitly rather than assuming
   the failure is environmental by default.
3. Is this likely a real bug, a flaky/environmental issue, or a
   configuration/naming mismatch (e.g. a hostname, port, or credential
   that doesn't match between two places)?
4. One concrete, specific next step — reference the exact hostname,
   variable, or value involved if one appears in the trace.

Be concise and specific. Do not restate the stack trace back verbatim.

--- FAILURE OUTPUT ---
{stack_trace}

--- GIT DIFF ---
{diff}
"""
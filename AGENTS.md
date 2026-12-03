
# Multi-Agent Development Workflow

For feature development, follow this workflow:

## Stage 1: Research

1. Invoke the researcher subagent first.
2. Ask it to explore the relevant codebase.
3. Collect architecture details, dependencies and existing patterns.
4. Do not begin implementation until research is complete.

## Stage 2: Implementation

1. Invoke the implementer subagent.
2. Provide the original feature requirements.
3. Provide the researcher's findings.
4. Ask it to implement the feature using existing conventions.
5. Only the implementer should modify implementation files.

## Stage 3: Verification

After implementation, invoke these two agents:

- security-reviewer
- performance-reviewer

Run both reviews independently and in parallel.

Both reviewers must be read-only.

## Stage 4: Final Report

Collect both review reports.

Present:

1. Implementation summary.
2. Modified files.
3. Security findings.
4. Performance findings.
5. Validation results.
6. Remaining issues.

Do not commit or merge changes without user approval.

Do not run tests unless explicitly authorized.

# Security policy

## Supported versions

Only the latest release of md-ledger receives security fixes.

## Reporting a vulnerability

Please do not open a public issue. On GitHub, go to the **Security** tab of this repository and choose **Report a vulnerability**. Only the maintainer sees the report.

Include the version, the steps to reproduce it and what an attacker would gain. Do not include real credentials or private documents; an invented example is enough.

## In scope

- Text from a scanned Markdown file that runs as code when the panel is opened.
- A scanned document that makes the agent follow instructions written in it.
- Secrets or personal data that reach the panel despite the redaction rule in `SKILL.md`.
- The scripts writing anywhere other than the output path they were given.

# Security policy

Report privately via GitHub Security Advisories.

This is a pure-Python educational library + CLI + demo playground: no
network calls, no eval/exec, no secrets. The attack surface is malformed
user input to the CLI/playground — handled with typed parsing and explicit
errors (see docs/owasp-checklist.md). If you embed the library in a service,
you own validating inputs at your boundary as with any library code.
Dependencies: zero runtime deps for the library; dev/playground deps are
pinned and Dependabot-maintained.

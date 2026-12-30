# Contributing

Use [the local checks](docs/harness/TASK-BOARD.md) before submitting a change.
Keep Python code in the existing modules. Explain any new dependency, its
license and its offline behavior. Update the tool reference and its runnable
examples whenever an input schema changes.

Generate synthetic fixtures in temporary directories. Avoid personal names,
real filenames, contact details and identifiable images in code, commit
messages, issue reports and test output. Never attach a real review ledger,
operator configuration or installation directory. Use the private reporting
channel of the repository host for sensitive reports, when available.

The optional operator tests in `tests/handoff/` model the protocol with
injected in-memory storage. They have no deployable endpoint. The portable
plugin omits these tests and requires a separately authorized service for
operator features.

Before committing, check both author and committer details. Use a suitable
public alias and your GitHub no-reply address. The source and history checks
allow `users.noreply.github.com`, `example.invalid` and the GitHub service
address `noreply@github.com`.
Run the history check in a full clone before pushing. CI runs after upload.

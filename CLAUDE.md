# PALS standard repository

This repository holds the text of the Particle Accelerator Language Standard (PALS), written
in MyST Markdown under `source/` and built with Sphinx, plus example PALS files under
`examples/`. It contains no parser; parsers live in their own repositories.

Build the docs with:

```bash
make html
```

## Reviewing and changing the standard

A change to the standard is a change to what every PALS file and parser must do, so keep each
pull request to the question it says it answers (usually an issue, or an item of one).

- Report and fix only problems within the pull request's stated scope. A gap or question that is
  outside it goes to the issue as an open question, not into the pull request.
- Do not add new normative rules (a new "must", "is an error", or obligation on parsers or
  writers) to fix a review finding unless the pull request is about that rule. Prefer fixing a
  finding by correcting or clarifying the text that is already there.
- Edge cases that the standard leaves open are not, by themselves, defects in a pull request.
  Raise them on the issue when they matter.
- Stop when the remaining findings are wording or style points; one round of fixes is normally
  enough.

## Examples

- Every file under `examples/unit_tests/` is valid input; there are no deliberately malformed
  documents there (see `examples/unit_tests/README.md`). Tests of invalid input belong in the
  parser repositories.

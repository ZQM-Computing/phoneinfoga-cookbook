# Installation and runtime prerequisites

## Offline pattern

The bundled PhoneInfoga result fixture is flattened using Python's standard library. It does not require PhoneInfoga, a phone number, credentials, or network access:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional PhoneInfoga tool

The README identifies PhoneInfoga in historical fleet tooling but does not pin a version. PhoneInfoga has changed implementation and release packaging over time; follow the official [PhoneInfoga project](https://github.com/sundowndev/phoneinfoga), select a specific release and OS/architecture asset, verify its checksum/signature where provided, and record the exact version. Do not infer the current install method from an old fleet note.

Phone-number research can reveal sensitive personal information. Query only numbers you own or are explicitly authorized to research, use passive/public sources only within their terms, and do not attempt account access, contact, or location tracking. No live lookup is part of installation verification.

**Status: offline fixture runnable; PhoneInfoga release installation and live source behavior remain unverified.**

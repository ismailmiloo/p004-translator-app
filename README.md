# P004 — translator-app

Finite English/Spanish travel translation: needs, negation, ASCII single given names, four objects and three locations. Unsupported sentences return status unsupported with translation null. Not unrestricted or neural translation; author-supplied phrase references are not independent human adequacy scores.

## Run locally

Use an existing Python 3.14 runtime; standard library only. No installs, network, models, accounts or keys are required. Run from this folder:

```text
python translator.py "Omar does not need a ticket."
python -B -m unittest test_translate test_portable -v
```

API: translator.translate(text, source="en", target="es"). CLI emits JSON. API invalid arguments raise ValueError; the unchanged Python CLI may expose a traceback (nonzero exit), not a polished error envelope.

## Provenance and acceptance

Original source/test files are vendored byte-identically from Agent Learning Lab/language-tools. Tests contain synthetic educational phrases only; no external corpus or fixtures are needed.

Original acceptance: language-unit, translate-example, translate-reverse. Original methods and assertions are unchanged. Additional test_portable cases characterize existing behavior, not new features or evidence of training. SOURCE-PROVENANCE.json is the exact artifact/source allowlist. Fresh local test receipts are kept outside the portable package. No new general-purpose AI model or custom UI is claimed.

## Rights and publication

The source README declares "New code is MIT; owned illustrative FAQ/phrases may be reused under CC0" but no full instrument was present, so the standing house instrument is written verbatim from that declaration in `LICENSE`. Scope and per-file grants are in [docs/NOTICE.md](docs/NOTICE.md). Published as a public repository.

See [license scope and provenance](docs/NOTICE.md).

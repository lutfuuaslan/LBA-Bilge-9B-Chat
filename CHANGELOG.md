# Changelog

**Türkçe:** [CHANGELOG_tr.md](CHANGELOG_tr.md)

## v3 (in progress)

Being measured; not released yet.

- Targets the weak areas of v2: answering from supplied documents with a citation, and the general-knowledge gap against
  Bilge-9B-base.
- Wider evaluation: the standard BİLGEM prompt format, a judged chat test across 13 categories and a long-context test.
- Planned files: BF16 safetensors and GGUF BF16, Q8_0, Q4_K_M, Q4_K_S, IQ4_XS.

## v2 (December 2026)

First public release.

- Identity fixed: v1 answered "I am DeepSeek"; v2 gives its own name and origin.
- Answers are a third shorter than in v1.
- Files: BF16 safetensors and GGUF BF16, Q8_0, Q4_K_M, Q4_K_S, IQ4_XS.
- No F16 GGUF: the conversion is lossy for this model (KLD 0.097 against BF16).

## v1 (December 2026, not released)

First chat version. Unlike the base model, it finishes its answers and keeps them short. It answered "I am DeepSeek" to
identity questions.

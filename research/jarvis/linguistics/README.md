# JARVIS Linguistics & Verbatim Evidence v0.1
2026-11-29 | Additive research prototype, draft review branch.

## Files
- `corpus.schema.json`: versioned record schema for exact text, normalized text, translations, language spans, timecodes, rights and linguistic/acoustic variables.
- `synthetic_demo.jsonl`: nine original generated examples, three each in English, Spanish and Latin. Draft labels and Latin translations require expert review. Demo split only; not a representative training/evaluation set.
- `source_audit.json`: reference-only records for four supplied videos. No copyrighted lyrics copied into this repository.

## Proposed specialist agents (specifications, not deployed)
- LNG-01 Corpus Provenance: verify source and reuse permissions; preserve exact authorized source text, retrieval date, version, caption type and immutable content hash in a private authorized store.
- LNG-02 Multilingual Linguist: annotate morphology, syntax, semantics, pragmatics, code-switching, register and speech acts; preserve raw and normalized text separately.
- LNG-03 Speech and Music Analyst: measure alignment, pitch, rhythm, pauses, phonetic features and tempo only from authorized media; label absent measurements null.
- LNG-04 Forensic Linguistics Auditor: review transcription errors, competing interpretations, uncertainty, annotation agreement, source-group leakage and false-positive rates; no identity or private-intention inference from voice or song.

## Ingestion and validation
1. Resolve the video ID and capture source metadata. Obtain available captions through authorized tools; record track language, type, timing precision, provider and access status. Public captions are not necessarily verbatim audio.
2. Before retaining full text/audio or allowing training, document source-specific permissions and provider terms. Keep restricted/unknown rights material as references only. Do not bypass caption access restrictions or upload third-party lyrics to a public repo. Never commit tokens, API keys or personal identifiers.
3. Preserve authorized raw bytes separately from normalization, translation and paraphrase. Use SHA-256 for byte integrity, versioning and review logs; a hash does not prove accuracy.
4. Annotate tokens, lemmas, POS, dependencies, named entities, IPA (where supported), language spans, speech acts, metaphor and register. Add measured audio variables (F0, intensity, duration, tempo) only when valid. Treat artistic narration and sentiment labels as interpretations, not evidence of actual relationships, genetics, beliefs or intent.
5. Assess word/character error rate against a human-verified reference, timing error, language ID macro-F1, and inter-annotator agreement. Split by independent source groups (including covers/near duplicates) to avoid leakage; never use this demo as a benchmark.
6. Evaluate open corpora individually for source-level license, provenance, consent, domain and language coverage. Candidate resources: Universal Dependencies, Mozilla Common Voice, FLORES, OPUS, Latin treebanks and public-domain texts. Verify licenses and terms before ingestion.

## API status
The existing vidIQ connector successfully returned Spanish captions for aFWjV_H4LUc (18 timestamped lines, 0:11 to 5:03). Caption type and alignment accuracy are unknown. This is a functioning connector, not a separately configured JARVIS API. Research official vidIQ integration options and YouTube Data API caption authorization; no fallback may bypass permissions. Keep credentials in an approved secret store. No fine-tuning or autonomous agent deployment has occurred.

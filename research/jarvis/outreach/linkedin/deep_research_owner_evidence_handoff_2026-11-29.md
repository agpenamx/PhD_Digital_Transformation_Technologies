# Deep Research follow-up: owner-identified LinkedIn profile and personal safety audit
**Version:** 0.2 | **Date:** 2026-11-29 | **Status:** Source-backed research handoff, NOT appended to a completed external Deep Research report.

## User-confirmed addition
The user provided **https://www.linkedin.com/in/agpenamxio/** plus screenshots of their LinkedIn account view and iOS Contacts card. These independently matching *owner-supplied artifacts* establish a strong self-attestation of the preferred profile link but **do not** prove authenticated LinkedIn account ownership, current public-profile visibility, or that another URL is a confirmed alias.

**Important:** Those screenshots contain private addresses, multiple phone and email fields, and third-party contacts. Raw screenshots, complete contact values and their image content are excluded from this public handoff. The iOS card's private entries are NOT proof that the same details appear on LinkedIn.

The user-facing LinkedIn dashboard screenshot shows profile-viewer and post-impression counts, but with **no stated measurement period**. Treat them only as a private snapshot; no trend or gender inference.

## Corrections to earlier report
1. Replace previous unresolved contact identity lookup with the exact owner-supplied professional URL and provenance label USER_ATTESTED_SCREENSHOT_MATCH.
2. Treat the alternate URL in the private contact card as UNVERIFIED. Do not merge two identities without redirect/account evidence.
3. Review the public headline's phrase "Quantum Computing Engineer (in progress)" and PhD expected completion year for possible ambiguity; prefer descriptions explicitly naming ongoing study and verified certificates.
4. Distinguish LinkedIn public-profile Settings from contact fields stored privately on iOS.
5. Continue separate workstreams: xAI initial Gmail draft is NOT SENT, JARVIS project is AI-assisted prototype research, AGI/ASI are not claimed deployed.
6. Keep no-spend preference, private-IP control, exact-recipient approvals, and no LinkedIn automation.

## Research questions to extend
- What currently appears on the **public vs 1st-degree** profile Contact Info, and what is controllable in Settings > Visibility > Email visibility? What fields are shown by search engines?
- Are a passkey, authenticator-based 2FA, and active-session review enabled? **Status unknown** until user checks directly.
- Which listed degree/credential titles are independently verifiable and which are incomplete?
- How can genuine, source-backed industrial-AI + AI-safety portfolio evidence improve professionally relevant responses without mass connection attempts?
- Which parts of JARVIS GitHub review-branch gate should be moved to CI (synthetic PII leak tests, manual approval, immutability of quoted evidence, anti-impersonation)?
- What is the least-privilege Dot custom rule and plugin scope if Dots are available? No local-computer access by default, no outbound messages, no paid tooling, no personal screenshot ingestion.

## Validated reference sources
- Owner-reported profile: https://www.linkedin.com/in/agpenamxio/
- LinkedIn Contact Info: https://www.linkedin.com/help/linkedin/answer/a570132/editing-the-contact-info-section-of-your-profile
- LinkedIn email visibility: https://www.linkedin.com/help/linkedin/answer/a523134/visibility-of-your-email-address
- Public-profile visibility: https://www.linkedin.com/help/linkedin/answer/a528138/control-your-public-linkedin-profile
- Account sessions: https://www.linkedin.com/help/linkedin/answer/a1342354
- 2FA: https://www.linkedin.com/help/linkedin/answer/a1381088
- Passkeys: https://www.linkedin.com/help/linkedin/answer/a1621596
- LinkedIn automation restrictions: https://www.linkedin.com/help/linkedin/answer/a1341543
- OpenAI Dot safety and privacy: https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs

## Implementation evidence
- Policy: `research/jarvis/outreach/linkedin/ale_safety_protocol_v0_2.md`
- Owner profile evidence register: `research/jarvis/outreach/linkedin/profile_identity_audit_2026-11-29.json`
- Correction: `research/jarvis/outreach/linkedin/strategy_identity_correction_v0_2.md`
- Prototype permission gate: `tools/jarvis_ale_outbound_guard_v0_2.mjs`
- Regression suite: `tests/test_jarvis_ale_outbound_guard_v0_2.mjs`
- Synthetic safety tests passed **22/22** in the assistant's JS orchestration environment; Node script committed but not executed in CI. Regexes are imperfect, human review remains essential.
- No LinkedIn profile settings changed, no Dot instantiated, no LinkedIn post/message sent, no draft xAI outreach sent, no spending incurred.

**External Deep Research status:** The earlier report had completed before these screenshots were provided; this handoff does not retroactively modify that finished report. No new paid research run was started.

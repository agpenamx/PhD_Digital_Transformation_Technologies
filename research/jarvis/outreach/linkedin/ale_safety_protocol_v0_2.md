# JARVIS | Ale Personal Safety / LinkedIn Agent Protocol v0.2
Date 2026-11-29 · DRAFT BRANCH ONLY · AI workflows, no AGI/ASI deployment

## Finding and provenance
The project owner supplied three screenshots of an iOS contact card and LinkedIn profile, plus a canonical LinkedIn URL (https://www.linkedin.com/in/agpenamxio/). The screenshots corroborate the handle and a profile display name. This is **owner-supplied evidence**, not an authenticated live LinkedIn account check. A shorter alternative profile path appears in the contact card but is not verified as active. A public LinkedIn page retrieval was unavailable in this session.

The screenshots show **private email, telephone, precise address, and third-party-contact fields**. These fields are NOT safe to publish merely because they are visible in an owner's private Contacts app. Neither uploaded screenshots nor their unredacted contents are to be committed to a public repository, used to train models, forwarded to third parties, or included in research prompts. Only coarse public-safe fields are retained in the repo.

## Safety controls
**ALE-01 Evidence fidelity.** Retain exact owner-supplied URL; use USER_ATTESTED, SOURCE_SCREENSHOT, INDEPENDENTLY_VERIFIED, and UNKNOWN labels. No claim of independently verified LinkedIn ownership.

**ALE-02 PII minimization.** Public JARVIS docs may include the user-approved professional handle; exclude private phones, emails, home/work/school street addresses, friends/contact list, and screenshots. Any inclusion needs narrow, specific consent and disclosure review.

**ALE-03 Profile safety.** In LinkedIn Settings > Visibility: check public-profile sections and email visibility, consider "Only visible to me" for private email; avoid adding personal phone/address or secondary email to the About section. The contact-card screenshot does NOT establish that these are publicly visible. Verify in LinkedIn first. Sources: https://www.linkedin.com/help/linkedin/answer/a570132/editing-the-contact-info-section-of-your-profile ; https://www.linkedin.com/help/linkedin/answer/a523134/visibility-of-your-email-address

**ALE-04 Account protection.** Enable passkey or authenticator-based 2FA where available; examine Settings > Sign in & security > Where you're signed in, end unfamiliar sessions and check connected apps. No credentials are stored or requested in JARVIS. Sources: https://www.linkedin.com/help/linkedin/answer/a1621596 ; https://www.linkedin.com/help/linkedin/answer/a1381088 ; https://www.linkedin.com/help/linkedin/answer/a1342354

**ALE-05 Professional accuracy.** The screenshot's "Quantum Computing Engineer (in progress)" and degree/year references are self-listed profile claims; correct any title likely to be mistaken for a completed credential. Suggested research-facing headline: "AI & ML Engineer | Data Scientist | PhD Researcher in Digital Transformation (in progress) | Industrial AI | Lean Six Sigma | AI Safety Evaluation" — DRAFT, not changed on LinkedIn.

**ALE-06 IP and evidence rights.** No JARVIS novel technical method, secret, full copyrighted song lyrics, research appendices, paid datasets, or private correspondence is published or emailed without content-by-content review. SpaceX policy against unsolicited materials requires additional care.

**ALE-07 Agent execution boundary.** Public-source research, profile auditing and drafting are allowed. LinkedIn posts, reactions, connections, DMs, scraping, bulk extraction and other automated LinkedIn interactions are out of scope. Only the owner can manually publish/click within LinkedIn. https://www.linkedin.com/help/linkedin/answer/a1341543

**ALE-08 Authorization.** Require exact recipient, body, channel, attachment manifest, content fingerprint, rights check, and fresh explicit owner approval for an external email. DRAFT never equals SENT, SENT never equals DELIVERED, and DELIVERED never proves read.

**ALE-09 Dots governance.** Dots may research if made available in the account, but do not enable local-computer access, background outbound messages, LinkedIn automation, spending, profile edits or data transfers through custom rules. Connected-app privileges remain separately governed. Dot is not deployed by this commit. https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs

**ALE-10 Human safety and financial guardrails.** Set default paid-tool budget to USD 0, keep financial/health/genomics/legal details private, do not conflate spiritual testimony with evidence of external events, do not contact institutions claiming emergency/authority without an independently established need.

**ALE-11 Metrics integrity.** Screenshot shows dashboard counts but not the reporting time window; do not publish them as live metrics, a historical growth rate or scientific evidence.

**ALE-12 Anti-impersonation and harassment.** No creating false accounts, obtaining contact data from private sources, contacting family or unrelated third parties, claiming endorsement by Elon Musk/xAI/SpaceX/OpenAI or repeatedly messaging nonresponders.

## Prepublication release checklist
- [ ] Public-facing text checked for private email, telephone, precise location, third-party names, secrets and identifying screen captures
- [ ] Source dates and claims independently supported or tagged as user-provided
- [ ] Personal approval of final public-facing content
- [ ] Intellectual-property review for new technical disclosures
- [ ] Right-to-use checked for video/audio/copyrighted material
- [ ] No AGI/ASI deployment, lab affiliation, external receipt or successful delivery claimed without proof
- [ ] No automated LinkedIn engagement or unsupported connected action
- [ ] No external spend

## Implementation status
Agent roles and source-safe gate are **research prototypes**, not active autonomous agents. New protocol resides on a **draft pull request**; no LinkedIn settings were changed and no emails/posts sent.

# JARVIS | Genomics and Human-Interaction Agent Addendum v0.1
Date: 2026-11-29. Human research direction and final decision: Alejandro González Peña. This is a **new, additive module**; JARVIS manuscripts and their original wording are unchanged.

## Current delivered scope
- Eight proposed specialist agent roles in `genomics_forensic_agent_registry_v0_1_2026-11-29.json`; **not continuously running**.
- Reproducible, standard-library synthetic-only educational math at `tools/jarvis_genomics_education_v0_1.py`.
- Unit tests (positive and negative) in `tests/test_jarvis_genomics_education_v0_1.py`.
- No human genome files, credentials, personal DNA, patient profiles, source lyrics or unconsented identifiers stored.
- AI assists methodology; no functioning ASI system is claimed.

## Science/model hierarchy
1. **Human reference genomes:** GRCh38.p14 remains a commonly used reference; CHM13v2.0 improves completeness; the HPRC2 pangenome (2026) integrates 460 haplotypes and reports over 99% common variant coverage in the study cohort. Version chromosome coordinates before comparing variants.
2. **DNA algorithms:** elementary base quality, GC fraction and entropy demos work. Mapping, variant calling, phasing, structural variants and QC of real samples require separate validated pipelines, trained reviewers and authorization.
3. **Population model:** HWE proportions are p², 2pq, q² under restrictive assumptions. These are not laws that fully describe all human populations.
4. **Forensic evidence model:** LR = P(E|H1)/P(E|H2). An LR is not a posterior probability of guilt or identity. The included toy genotype calculation assumes perfect measurements, no mixtures, no kinship, no population substructure, no allelic drop-out and cannot be used for actual forensic decisions.
5. **Consent:** Genomic data can identify relatives and individuals; GA4GH consent and privacy guidance and NIST/SWGDAM laboratory standards govern any future handling. The present addendum is read-only/synthetic.
6. **Human behavior:** Relationships, affection, intentions and individual moral character are not computable from a person's DNA. Behavioral genomics associations are uncertain and limited, not individual destiny.

## Verified music-video evidence (vidIQ snapshot 2026-11-29)
| Video | Official URL | Published | Duration | Views | Narrative in published description |
| --- | --- | --- | --- | ---: | --- |
| Becky G / Manuel Turizo — **QUE HACES** | https://youtu.be/xU3OvYoE1rc | 2025-05-09 | 3:13 | 51,323,257 | Attraction, anticipation, new relationship possibilities |
| Becky G / Ángela Aguilar / Leonardo Aguilar — **POR EL CONTRARIO** | https://youtu.be/8c7KOGxeY3w | 2023-12-13 | 3:55 | 809,032,456 | Heartbreak, loss and emotional memories |

Both videos are art, **not** authentic evidence of the performers' private romantic choices, neurological traits or genetic inheritance. Observed engagement does not reveal viewer gender. The official descriptions contain lyrics but no full song transcript is copied here. Both vidIQ caption-track attempts returned no captions, so no scene-time-coded assertions have been made.

## References reviewed on 2026-11-29
- [NCBI RefSeq GRCh38/T2T](https://pmc.ncbi.nlm.nih.gov/articles/PMC11701664/)
- [HPRC2 pangenome July 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13419748/)
- [SWGDAM guidelines 2025](https://www.swgdam.org/publications)
- [NIST LR technical guidance](https://www.nist.gov/system/files/documents/2025/07/18/0009-Technical-Guidance-Document-DNA-Reporting-Appendix-07-16-25.pdf)
- [GA4GH privacy](https://www.ga4gh.org/product/data-privacy-and-security-policy/) and [GA4GH consent](https://www.ga4gh.org/product/consent-policy/)
- [Behavioral genomics ethical limitations](https://www.nature.com/articles/s41593-023-01333-4)
- [Hastings Center behavioral genetics FAQs](https://www.thehastingscenter.org/genomic-findings-on-social-and-behavioral-outcomes-faqs/)

## Human gate and independent audit
Approval required before merging to main, running live agents, importing personal genomic data, public outreach, or claims of forensic/clinical suitability. Preserve a source, assumptions, consent, version, uncertainty and reviewer for all evidence. A human reviewer should challenge the model and test with realistic problems before any scientific downstream use.

---
title: Mapping the EU AI Act to the US NIST AI framework: what a crosswalk reveals
date: 2026-12-06
summary: A side-by-side reading of the EU AI Act’s obligations for high-risk AI and the US NIST AI Risk Management Framework, now extended to ASEAN, the Gulf states, South Korea, Vietnam and Singapore, with what overlaps, what doesn’t, and what the new 2027 dates mean.
seo_title: EU AI Act, NIST AI RMF and ISO 42001 Crosswalk | AI Benar
seo_description: How EU AI Act high-risk duties map to the NIST AI Risk Management Framework, extended to ASEAN, the Gulf, South Korea, Vietnam and Singapore.
---
*Updated 6 December 2026: this is an updated version of the post first published on 28 November 2026, now with crosswalks for ASEAN, the Gulf states, South Korea, Vietnam and Singapore. The ISO/IEC 42001 clause references are still to come.*

Organisations that develop or use artificial intelligence across Europe and the United States face two quite different rulebooks. In the European Union, the AI Act is binding law. In the United States, the most widely cited reference is a voluntary framework. A reasonable question follows: does an organisation need two separate compliance programmes, or can one serve both? This post sets out what a first comparison of the two suggests, and introduces the [AI Benar crosswalk](/AI-Benar-Advisory/crosswalk.html) on which it is based.

## Two frameworks, briefly
The **EU AI Act** (Regulation (EU) 2024/1689) sorts AI systems by risk. Systems classed as **high-risk**, such as those used in recruitment, education or credit decisions, carry the heaviest duties. These fall mainly on **providers** (the organisations that develop a system and place it on the market) and, to a lesser extent, on **deployers** (the organisations that use it in their work).

The **NIST AI Risk Management Framework**, or **AI RMF**, was published in January 2023 by the **National Institute of Standards and Technology**, the US federal agency responsible for technical standards. It is **voluntary**: no organisation is legally required to follow it. It organises AI risk management into four functions: **Govern** (policies, roles and a culture of managing risk), **Map** (understanding a system’s context and what could go wrong), **Measure** (testing and tracking) and **Manage** (acting on what is found, including responding to incidents).

## What a crosswalk is
A **crosswalk** is a side-by-side map between two sets of rules, showing where their requirements match, where they partly overlap, and where they do not. The term is common among compliance professionals, particularly in the United States; elsewhere, the same exercise may be called a mapping or a concordance. The AI Benar crosswalk takes twelve obligations from the AI Act, mainly Articles 9 to 15, 17 and 26, and identifies the NIST categories that help an organisation meet each one.

## Three observations
**First, risk management under the AI Act is a way of working, not a document.** Article 9 requires providers of high-risk systems to run a risk management process across the system’s whole life. When mapped, it draws on all four NIST functions rather than one. This suggests that organisations treating the requirement as a single written assessment may be underestimating it.

**Second, the AI Act’s quality management system corresponds most closely to NIST’s Govern function.** Article 17 requires providers to maintain a **quality management system**: documented processes covering design, testing, data, monitoring and incident reporting. In NIST’s terms, this is largely the territory of Govern. It is also where **ISO/IEC 42001**, the international standard for AI management systems, is likely to align most closely; adding its clause references is the crosswalk’s next step.

**Third, some legal obligations have no equivalent in a voluntary framework.** Five of the AI Act’s steps are legal formalities that NIST does not address: a **conformity assessment** (the check that a system meets the Act’s requirements before it reaches the market), an **EU declaration of conformity**, **CE marking** (the mark showing that a product meets EU requirements), **registration** in the EU’s database, and, for providers outside the EU, an **authorised representative** within it. A NIST-based programme, however thorough, will not satisfy these on its own.

## The dates have moved
In July 2026, the **Digital Omnibus on AI** (Regulation (EU) 2026/1744) amended the AI Act’s timetable. Obligations for high-risk systems listed in the Act’s Annex III now apply from **2 December 2027**, and those for AI built into products covered by Annex I, such as medical devices, from **2 August 2028**. The transparency rules in Article 50 remain largely on their original schedule. The additional time is better understood as an opportunity to prepare than as a reason to pause.

## Limits of this comparison
The matches in the crosswalk are made at the level of NIST’s categories, and in my own words. They indicate where to look, not that meeting one requirement satisfies the other. Whether, and how, the AI Act applies to a particular system depends on its facts. The crosswalk is practical compliance guidance, not legal advice, and is published as a dated beta so that it can be corrected and extended.

## The crosswalk, extended

The comparison above covers the EU and the US. The same exercise now extends to five more regions, chosen because they are the ones my advisory work and the trackers cover. The pattern is worth stating before the detail: **only South Korea and Vietnam have binding horizontal AI laws.** Everywhere else in this set governs through voluntary frameworks, with data protection law doing the binding work.

| Region | Status | Risk approach | Transparency and labelling | Enforcement |
|---|---|---|---|---|
| ASEAN | Voluntary [Guide on AI Governance and Ethics](https://asean.org/wp-content/uploads/2024/02/ASEAN-Guide-on-AI-Governance-and-Ethics_beautified_201223_v2.pdf) (Feb 2024) | Risk-based; human in, over or out of the loop by risk | Disclose AI use; no labelling duty | None; member-state law applies |
| UAE | No federal AI law; strategy and voluntary charter | None at federal level; DIFC uses data-protection risk | Guidance only | PDPL (UAE Data Office); DIFC Commissioner in the free zone |
| Saudi Arabia | No AI law; SDAIA ethics principles (May 2025) | Four tiers: little or no, limited, high, unacceptable | Principle-level; deepfake guidance on watermarking | PDPL, enforceable since Sep 2024; no fines under the principles |
| Qatar | No unified AI law; voluntary principles (2024) | Risk-based classification in the draft national policy | Guidance only | PDPL (2016); central bank guideline binds licensed financial firms |
| South Korea | Binding law: AI Basic Act, in force 22 Jan 2026 | High-impact AI in ten listed areas | Binding: tell users AI is used; label realistic synthetic media | MSIT; fines capped at KRW 30 million; at least a one-year grace period |
| Vietnam | Binding law: [Law on AI](https://www.vietnam.vn/en/dua-luat-tri-tue-nhan-tao-vao-cuoc-song-lap-khung-quan-tri-toan-dien-cho-ai), in force 1 Mar 2026 | Three tiers (high, medium, low); providers self-classify | Binding: machine-readable marking of AI-generated audio, images and video | Ministry of Science and Technology; penalty levels set by the Government |
| Singapore | No AI statute; voluntary frameworks (2020, GenAI 2024) | Proportionate, not tiered by law | Guidance: content provenance is one of nine GenAI dimensions | None for the frameworks; PDPA is the binding layer; AI Verify tests voluntarily |

Three things stand out. **First, the Gulf states are the mirror image of the EU.** None of the UAE, Saudi Arabia or Qatar has a comprehensive AI act, and claims of a "UAE AI Act" appear only on low-authority sites, not in any official channel. What binds is data protection law and, in the financial zones, the regulator: the DIFC's Regulation 10 and the Qatar Central Bank's AI guideline. **Second, the two binding laws are the closest to the EU, and still different.** South Korea's AI Basic Act runs on a stated minimum-regulation principle: high-impact systems carry duties, but there is no mandatory pre-market conformity assessment, only self-review and supervision after the fact. Vietnam's Law on AI is the closer analogue: high-risk systems need a conformity assessment, and its machine-readable marking duty for AI-generated audio, images and video is the nearest match to Article 50 anywhere outside the EU. **Third, transparency and labelling is the one duty that appears in every regime in this table**, binding only in South Korea and Vietnam, guidance everywhere else. No regime outside the EU has the AI Act's conformity-assessment, declaration, CE-marking and registration machinery, which is the same gap the original comparison found for NIST.

## Next steps

The ASEAN and Gulf step promised above is now done, in the table above, along with South Korea, Vietnam and Singapore. What remains is the ISO/IEC 42001 clause references, and then the same treatment for the remaining tracker regions as their laws land.

[Read the AI Benar crosswalk (beta)](/AI-Benar-Advisory/crosswalk.html).

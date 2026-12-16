# Lab 04: Digital Evidence Hashing & Chain-of-Custody Verifier

**Course:** Cyber Laws and Intellectual Property Rights (CLIPR) ([Course Page](https://learn.epochzero.net/learn/cyber-law-and-ipr))
**Author:** Ashish Revar (Assistant Professor, SITAICS, RRU | EpochZero)
**Repository:** `ashishrevar/ez-clipr-04-digital-evidence-chain`

Generate tamper-evident SHA-256 evidence manifests and verify integrity for digital forensics and electronic evidence documentation.

> **Educational & Safe Use Notice:** All datasets, scripts, and training samples in this repository are strictly for classroom and self-study use. No proprietary eBooks, exam question banks, or answer keys are published here. Full course lessons, interactive answer verification, and certificate exams live on [EZ Learn](https://learn.epochzero.net).

## What Is Inside

- `tools/evidence_chain.py`: SHA-256 manifest generator and tamper detector
- `samples/evidence/`: Sample benign log artifacts
- `tests/test_evidence.py`: Unit tests

## Quick Start

```bash
python tools/evidence_chain.py --dir samples/evidence --custodian "Ashish Lab"
python -m unittest discover -s tests
```

## Related Video Lessons (YouTube)

- [EpochZero YouTube Channel](https://www.youtube.com/@EpochZeroNet)
- [SAJAG Cyber Safety Portal](https://sajag.epochzero.net)

## Verify Answers & Earn a Free Certificate

- **Interactive Labs Hub:** [https://learn.epochzero.net/games/lab](https://learn.epochzero.net/games/lab)
- **Full Course Modules:** [https://learn.epochzero.net/learn/cyber-law-and-ipr](https://learn.epochzero.net/learn/cyber-law-and-ipr)
- **Free Proctored Certificate Exam:** [https://learn.epochzero.net/tests](https://learn.epochzero.net/tests)

## Continue on EpochZero (Free Portals & Certificates)

All labs in this repository are open for students, self-learners, and university faculty to download, run, and adapt.

1. **Practice & Submit Answers on EZ Learn:** [https://learn.epochzero.net](https://learn.epochzero.net)
2. **Earn a Free Verifiable Certificate (EZ Exams):** Take the free online unit and comprehensive assessments at [https://learn.epochzero.net/tests](https://learn.epochzero.net/tests) (score 60% or above to receive a verifiable PDF certificate).
3. **Watch Video Explanations on YouTube:** Subscribe at [https://www.youtube.com/@EpochZeroNet](https://www.youtube.com/@EpochZeroNet) and browse lessons at [https://learn.epochzero.net/videos](https://learn.epochzero.net/videos).
4. **Explore the EpochZero Ecosystem:**
   - **EZ Learn (Courses, Labs, Exams, EZ Arena):** [https://learn.epochzero.net](https://learn.epochzero.net)
   - **SAJAG (Cyber Safety & Hygiene for Everyone):** [https://sajag.epochzero.net](https://sajag.epochzero.net)
   - **DRISHTI (Free Static Malware Analysis Workbench):** [https://drishti.epochzero.net](https://drishti.epochzero.net)
   - **EpochZero Home:** [https://epochzero.net](https://epochzero.net)

## Author & Faculty Credit

- **Ashish Revar**, Assistant Professor (SITAICS, Rashtriya Raksha University) and Founder of EpochZero
- GitHub: [https://github.com/ashishrevar](https://github.com/ashishrevar) | About: [https://learn.epochzero.net/about](https://learn.epochzero.net/about)

If this lab helped your learning or teaching, please **Star** this repository and share it with your class!

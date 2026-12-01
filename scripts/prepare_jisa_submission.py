#!/usr/bin/env python3
"""Build a JISA initial-submission package from the audited English draft.

This script deliberately performs only deterministic editorial packaging: it
adds author metadata supplied by the author team, converts frozen citation keys
to JISA-style numerical citations, appends the frozen bibliography, and adds
submission declarations that still require author confirmation where a fact
cannot be inferred from the repository.
"""
from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "manuscript" / "article-en.md"
OUT = ROOT / "submission" / "jisa"

TITLE = "From Classical to Post-Quantum: An Empirical Study of TLS Migration Paths, Performance Overhead, and Compatibility"
AFFILIATION = "Department of Computer Engineering, Faculty of Electrical and Computer Engineering, Hakim Sabzevari University, Sabzevar, Iran"

REFERENCES = """[1] E. Rescorla, The Transport Layer Security (TLS) Protocol Version 1.3, RFC 9846, Internet Engineering Task Force, July 2026. https://doi.org/10.17487/RFC9846.

[2] National Institute of Standards and Technology, Module-Lattice-Based Key-Encapsulation Mechanism Standard, FIPS 203, August 2024. https://doi.org/10.6028/NIST.FIPS.203.

[3] National Institute of Standards and Technology, Module-Lattice-Based Digital Signature Standard, FIPS 204, August 2024. https://doi.org/10.6028/NIST.FIPS.204.

[4] G. Alagic, E. Barker, L. Chen, D. Moody, A. Robinson, H. Silberg, and N. Waller, Recommendations for Key-Encapsulation Mechanisms, NIST SP 800-227, September 2025. https://doi.org/10.6028/NIST.SP.800-227.

[5] R. Housley, Guidelines for Cryptographic Algorithm Agility and Selecting Mandatory-to-Implement Algorithms, RFC 7696, Internet Engineering Task Force, November 2015. https://doi.org/10.17487/RFC7696.

[6] K. Kwiatkowski, P. Kampanakis, B. E. Westerbaan, and D. Stebila, Post-Quantum Traditional (PQ/T) Hybrid Key Agreement Mechanisms for TLS 1.3, RFC 10024, Internet Engineering Task Force, August 2026. https://doi.org/10.17487/RFC10024.

[7] D. Stebila, S. Fluhrer, and S. Gueron, Hybrid Key Exchange in TLS 1.3, RFC 9954, Internet Engineering Task Force, July 2026. https://doi.org/10.17487/RFC9954.

[8] J. W. Bos, C. Costello, M. Naehrig, and D. Stebila, Post-Quantum Key Exchange for the TLS Protocol from the Ring Learning with Errors Problem, in: 2015 IEEE Symposium on Security and Privacy, 2015, pp. 553-570. https://doi.org/10.1109/SP.2015.40.

[9] D. Sikeridis, P. Kampanakis, and M. Devetsikiotis, Post-Quantum Authentication in TLS 1.3: A Performance Study, in: Network and Distributed System Security Symposium, 2020. https://doi.org/10.14722/ndss.2020.24203.

[10] C. Paquin, D. Stebila, and G. Tamvada, Benchmarking Post-Quantum Cryptography in TLS, in: Post-Quantum Cryptography, LNCS 12100, 2020, pp. 72-91. https://doi.org/10.1007/978-3-030-44223-1_5.

[11] R. Doring and M. Geitz, Post-Quantum Cryptography in Use: Empirical Analysis of the TLS Handshake Performance, in: 2022 IEEE/IFIP Network Operations and Management Symposium, 2022, pp. 1-5. https://doi.org/10.1109/NOMS54207.2022.9789913.

[12] M. Sosnowski, F. Wiedner, E. Hauser, L. Steger, D. Schoinianakis, S. Gallenm\u00fcller, and G. Carle, The Performance of Post-Quantum TLS 1.3, in: Companion of the 19th International Conference on Emerging Networking EXperiments and Technologies, 2023, pp. 19-27. https://doi.org/10.1145/3624354.3630585.

[13] J. A. Montenegro, R. Rios, and J. L\u00f3pez-Cerezo, A Performance Evaluation Framework for Post-Quantum TLS, Future Generation Computer Systems 175 (2026) 108062. https://doi.org/10.1016/j.future.2025.108062.

[14] V. Dubetskyy and M.-D. Cano, A Systems-Level Performance Study of Post-Quantum TLS with ML-KEM and ML-DSA in Modern OpenSSL, Information 17 (11) (2026) 1098. https://doi.org/10.3390/info17111098.

[15] E. D. Demir, I. Gorgulu, and M. C. Onba\u015fli, Micro and Transport Layer Security Benchmarking of Post-Quantum Versus Classical Cryptography, IEEE Access 14 (2026) 56099-56111. https://doi.org/10.1109/ACCESS.2026.3682760.
"""

CITATIONS = {
    "[@TLS9846]": "[1]",
    "[@NISTFIPS203]": "[2]",
    "[@NISTFIPS204]": "[3]",
    "[@NISTSP800227]": "[4]",
    "[@RFC7696]": "[5]",
    "[@RFC10024]": "[6]",
    "[@RFC9954]": "[7]",
    "[@Bos2015]": "[8]",
    "[@Sikeridis2020]": "[9]",
    "[@Paquin2020]": "[10]",
    "[@DoringGeitz2022]": "[11]",
    "[@Sosnowski2023]": "[12]",
    "[@Montenegro2026]": "[13]",
    "[@DubetskyyCano2026]": "[14]",
    "[@Demir2026]": "[15]",
}


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8")
    body, _references = text.split("\n## References\n", 1)
    for authoring_key, numeric in CITATIONS.items():
        body = body.replace(authoring_key, numeric)
    if "[@" in body:
        raise SystemExit("unconverted authoring citation key found")

    old_title = f"# {TITLE}\n"
    if not body.startswith(old_title):
        raise SystemExit("unexpected manuscript title")

    front_matter = f"""# {TITLE}

Amirreza Rezaee^a,*, Peyman Neamatollahi^a

^a {AFFILIATION}

*Corresponding author: LeDerouxe@gmail.com

"""
    body = front_matter + body[len(old_title):].lstrip()
    declarations = """
## Funding

This research did not receive any specific grant from funding agencies in the
public, commercial, or not-for-profit sectors.

## Declaration of competing interest

The authors declare that they have no known competing financial interests or
personal relationships that could have appeared to influence the work reported
in this paper.

## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During preparation of this work, the authors used OpenAI Codex for manuscript
organization, language refinement, and research-code debugging. The authors
reviewed the output and take full responsibility for the final content.

"""
    output = body + declarations + "## References\n\n" + REFERENCES
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "jisa-submission-manuscript-en.md").write_text(output, encoding="utf-8")

    readme = f"""# JISA initial-submission package

## Manuscript identity

- Journal: *Journal of Information Security and Applications* (JISA)
- Article type: Research article
- Corresponding author: Amirreza Rezaee (`LeDerouxe@gmail.com`)
- Authors: Amirreza Rezaee; Peyman Neamatollahi
- Affiliation: {AFFILIATION}

## Included files

- `jisa-submission-manuscript-en.md`: the English manuscript packaged for JISA,
  with numerical citations and a numbered reference list.
- `cover-letter.md`: editable cover-letter draft.
- `submission-readiness.md`: the final author-confirmation and upload checklist.

## Important boundary

This package is an editorially prepared source package for conversion into the
single manuscript file accepted by JISA's initial-submission workflow. The
author team must complete any declarations required by the journal at the time
of submission.
"""
    (OUT / "README.md").write_text(readme, encoding="utf-8")

    cover = f"""Dear Editor,

Please consider our manuscript, \"{TITLE},\" for publication as a research
article in the *Journal of Information Security and Applications*.

The manuscript reports a controlled and reproducible empirical case study of
four TLS 1.3 migration configurations in native OpenSSL 3.5.9. It separates
configuration-level fresh-handshake behavior from migration-path compatibility
and controlled network sensitivity. The primary campaign uses randomized
batches and retained raw artifacts; separate compatibility, Windows, and
fixed-delay follow-ups are reported without pooling their measurements.

We believe the manuscript fits JISA because it addresses practical information
security and cryptographic protection in a deployed protocol context, combining
TLS configuration, implementation evidence, empirical evaluation, and
reproducibility artifacts.

The manuscript is original, has not been published previously, and is not under
consideration by another journal. All authors have approved the manuscript and
agree to its submission. [Replace this paragraph only after both authors have
personally confirmed these statements.]

The analysis code, versioned configurations, non-sensitive raw campaign data,
metadata, integrity records, figures, and manuscript source are maintained at:
https://github.com/LeDerouxe/Classical-to-Post-Quantum-Empirical-Study-of-Migration-Paths
The repository is public and contains the non-sensitive artifacts needed to
reproduce the reported analyses. A release tag identifying the exact
submission revision will be created before submission.

Sincerely,

Amirreza Rezaee
Department of Computer Engineering, Faculty of Electrical and Computer
Engineering, Hakim Sabzevari University, Sabzevar, Iran
LeDerouxe@gmail.com
"""
    (OUT / "cover-letter.md").write_text(cover, encoding="utf-8")

    checklist = """# Final author-confirmation and upload checklist

Before submission, both authors must personally confirm each item below.

- [ ] The author order, spelling, affiliation, and corresponding-author email are correct.
- [ ] Each author meets the journal's authorship criteria and approves the final manuscript.
- [ ] Funding information is accurate; if there was no funding, that fact is stated explicitly.
- [ ] The competing-interest declaration is accurate.
- [ ] Any authorship-contribution and generative-AI declarations required by the journal are accurate and approved by both authors.
- [ ] The manuscript is original, is not under review elsewhere, and contains no third-party copyrighted material without permission.
- [ ] The public-repository availability statement is accurate, and the exact submission revision has a release tag.
- [ ] All figures, tables, captions, references, and supplementary material have been visually checked in the final PDF or Word manuscript.
- [ ] The final manuscript contains no bracketed instructions or "Author confirmation required" text.

## Upload set for JISA initial submission

1. One complete English manuscript file, including title page, abstract,
   keywords, figures, tables, declarations, and references.
2. Cover letter.
3. Supplementary material, if selected for public publication or confidential
   reviewer/editor access.
4. Any files requested by the Editorial Manager workflow at the time of upload.
"""
    (OUT / "submission-readiness.md").write_text(checklist, encoding="utf-8")
    print("JISA source package created")


if __name__ == "__main__":
    main()

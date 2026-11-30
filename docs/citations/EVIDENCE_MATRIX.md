# Citation Evidence Matrix

This is the pre-insertion evidence record for manuscript citations.  A source
may be cited in prose only for one of the claim forms recorded below.  It is
not a general bibliography and it does not license broader claims.

**Verification date:** 2026-11-30
**Verification basis:** primary standards, publisher records, and checked supporting passages.
**Scope:** normative TLS/PQC terminology, migration framing, and related work.
Each empirical source below is used only to characterize the scope of the
prior study, never to transfer its numerical findings to this study.

## Approved sources and claim bounds

| ID | Complete bibliographic record | Stable identifier | Exact supporting location | Claim wording approved for this manuscript | Status / caveat |
| --- | --- | --- | --- | --- | --- |
| TLS-9846 | E. Rescorla, *The Transport Layer Security (TLS) Protocol Version 1.3*, RFC 9846, IETF, July 2026. | DOI: [10.17487/RFC9846](https://doi.org/10.17487/RFC9846) | Abstract; §§1, 1.2, and 2. | “TLS 1.3 establishes a secure channel through a handshake that negotiates cryptographic parameters, authenticates peers, and establishes shared keying material.” | **Approved.** RFC 9846 is the current TLS 1.3 specification and obsoletes RFC 8446. Do not cite RFC 8446 as the current normative TLS source. |
| NIST-203 | National Institute of Standards and Technology, *Module-Lattice-Based Key-Encapsulation Mechanism Standard*, FIPS 203, August 2024. | DOI: [10.6028/NIST.FIPS.203](https://doi.org/10.6028/NIST.FIPS.203) | Abstract; parameter-set statement. | “FIPS 203 specifies ML-KEM, including ML-KEM-512, ML-KEM-768, and ML-KEM-1024.” | **Approved.** NIST lists a future errata/update notice; do not claim that no errata exist. The allowed statement is unaffected by that notice. |
| NIST-204 | National Institute of Standards and Technology, *Module-Lattice-Based Digital Signature Standard*, FIPS 204, August 2024. | DOI: [10.6028/NIST.FIPS.204](https://doi.org/10.6028/NIST.FIPS.204) | Abstract. | “FIPS 204 specifies ML-DSA for digital-signature generation and verification.” | **Approved.** NIST lists potential future minor corrections; do not make claims about the absence of errata. |
| NIST-227 | G. Alagic, E. Barker, L. Chen, D. Moody, A. Robinson, H. Silberg, and N. Waller, *Recommendations for Key-Encapsulation Mechanisms*, NIST SP 800-227, September 2025. | DOI: [10.6028/NIST.SP.800-227](https://doi.org/10.6028/NIST.SP.800-227) | Abstract; §4.6 when hybrid-combiner details are needed. | “NIST SP 800-227 provides recommendations for the secure implementation and use of KEMs.” | **Approved.** Use only for KEM design/use guidance; it is not evidence of measured TLS performance. |
| RFC-7696 | R. Housley, *Guidelines for Cryptographic Algorithm Agility and Selecting Mandatory-to-Implement Algorithms*, RFC 7696, IETF, November 2015. | DOI: [10.17487/RFC7696](https://doi.org/10.17487/RFC7696) | Abstract; §§2.3–2.6. | “Algorithm-agility guidance treats common algorithm support, transition mechanisms, and interoperability as distinct design concerns.” | **Approved.** General migration framing only; it is not TLS-1.3-specific performance evidence. |
| RFC-10024 | K. Kwiatkowski, P. Kampanakis, B. E. Westerbaan, and D. Stebila, *Post-Quantum Traditional (PQ/T) Hybrid Key Agreement Mechanisms for TLS 1.3*, RFC 10024, IETF, August 2026. | DOI: [10.17487/RFC10024](https://doi.org/10.17487/RFC10024) | Abstract; §§1–4; §7.1. | “RFC 10024 standardizes X25519MLKEM768 as a TLS 1.3 hybrid key-agreement group combining X25519 ECDHE and ML-KEM-768.” | **Approved.** This supports the label and standardization status of S2/S3’s group. It must not be used to describe S4 as standardized or hybrid. |
| RFC-9954 | D. Stebila, S. Fluhrer, and S. Gueron, *Hybrid Key Exchange in TLS 1.3*, RFC 9954, IETF, July 2026. | DOI: [10.17487/RFC9954](https://doi.org/10.17487/RFC9954) | Abstract; §§1–3. | “RFC 9954 describes a general construction for hybrid key exchange in TLS 1.3.” | **Approved.** Informational RFC; do not describe it as a standards-track algorithm assignment. |
| BOS-2015 | J. W. Bos, C. Costello, M. Naehrig, and D. Stebila, “Post-Quantum Key Exchange for the TLS Protocol from the Ring Learning with Errors Problem,” *IEEE Symposium on Security and Privacy*, 2015. | DOI: [10.1109/SP.2015.40](https://doi.org/10.1109/SP.2015.40) | Abstract; publisher record. | “Early prototype work demonstrated that post-quantum key exchange could be integrated into TLS.” | **Approved.** Historical prototype context only; no performance transfer. |
| SIKERIDIS-2020 | D. Sikeridis, P. Kampanakis, and M. Devetsikiotis, “Post-Quantum Authentication in TLS 1.3: A Performance Study,” *Network and Distributed System Security Symposium (NDSS)*, 2020. | DOI: [10.14722/ndss.2020.24203](https://doi.org/10.14722/ndss.2020.24203) | Abstract; performance-evaluation description; NDSS paper record. | “Prior work has evaluated the latency and throughput implications of post-quantum authentication in TLS 1.3 under realistic network conditions.” | **Approved.** This is evidence of the study’s scope, not a transferable magnitude or ranking for the present study. |
| PAQUIN-2020 | C. Paquin, D. Stebila, and G. Tamvada, “Benchmarking Post-Quantum Cryptography in TLS,” *Post-Quantum Cryptography*, LNCS 12100, 2020, pp. 72–91. | DOI: [10.1007/978-3-030-44223-1_5](https://doi.org/10.1007/978-3-030-44223-1_5) | Abstract; publisher record. | “Prior work benchmarked post-quantum cryptography in TLS, providing an earlier comparative foundation for protocol-level evaluation.” | **Approved.** Background scope only; no numerical comparison. |
| DORING-GEITZ-2022 | R. Doring and M. Geitz, “Post-Quantum Cryptography in Use: Empirical Analysis of the TLS Handshake Performance,” *IEEE/IFIP NOMS*, 2022. | DOI: [10.1109/NOMS54207.2022.9789913](https://doi.org/10.1109/NOMS54207.2022.9789913) | Abstract; IEEE publisher record. | “Prior work empirically examined TLS-handshake performance with post-quantum cryptography.” | **Approved.** Scope only; no assertion about algorithm ranking or magnitude. |
| SOSNOWSKI-2023 | M. Sosnowski, F. Wiedner, E. Hauser, L. Steger, D. Schoinianakis, S. Gallenmüller, and G. Carle, “The Performance of Post-Quantum TLS 1.3,” in *Companion of the 19th International Conference on emerging Networking EXperiments and Technologies (CoNEXT Companion ’23)*, 2023, pp. 19–27. | DOI: [10.1145/3624354.3630585](https://doi.org/10.1145/3624354.3630585) | Abstract; §§1–3; reproducibility-artifact record. | “Prior work has jointly examined post-quantum key-agreement and signature choices in TLS 1.3, including end-to-end latency, transmitted volume, and constrained-network conditions.” | **Approved.** The paper used its own algorithms, implementation and measurement design. Do not compare its numerical results directly with ours. |
| MONTENEGRO-2026 | J. A. Montenegro, R. Rios, and J. López-Cerezo, “A Performance Evaluation Framework for Post-Quantum TLS,” *Future Generation Computer Systems*, vol. 175, Art. 108062, 2026. | DOI: [10.1016/j.future.2025.108062](https://doi.org/10.1016/j.future.2025.108062) | Abstract; §§1–2. | “Recent work provides an OpenSSL/OQS-based framework for comparing classical, hybrid and post-quantum TLS configurations across controlled and scenario-based conditions.” | **Approved.** It uses an OpenSSL/OQS integration; do not represent it as evidence about native OpenSSL 3.5.9 behavior. |
| DUBETSKYY-CANO-2026 | V. Dubetskyy and M.-D. Cano, “A Systems-Level Performance Study of Post-Quantum TLS with ML-KEM and ML-DSA in Modern OpenSSL,” *Information*, vol. 17, no. 11, Art. 1098, 2026. | DOI: [10.3390/info17111098](https://doi.org/10.3390/info17111098) | Abstract; §§3–4; publisher record. | “Recent work studied native OpenSSL configurations with ML-KEM and ML-DSA using microbenchmarks, TLS handshakes, HTTP time to first byte, network impairment, packetization, and concurrency.” | **Approved.** Scope only; the implementation and experimental design differ from this study. |
| DEMIR-2026 | E. D. Demir, I. Gorgulu, and M. C. Onbaşli, “Micro and Transport Layer Security Benchmarking of Post-Quantum Versus Classical Cryptography,” *IEEE Access*, vol. 14, 2026, pp. 56099–56111. | DOI: [10.1109/ACCESS.2026.3682760](https://doi.org/10.1109/ACCESS.2026.3682760) | Abstract; IEEE publisher record. | “Recent work compared classical and post-quantum cryptography at both microbenchmark and TLS-handshake layers.” | **Approved.** Scope only; do not import its numerical results or generalize its experimental findings. |

## Manuscript insertion rules

1. Citation labels above are provisional authoring keys, not final IEEE
   reference numbers. Numbering is assigned only after the final bibliography
   is frozen.
2. Every prose claim that goes beyond an approved wording requires a new row
   with a verified supporting passage. In particular, do not infer deployment
   prevalence, production interoperability, security guarantees beyond the
   standard's own wording, or measured overhead from these sources.
3. The terminology in the current methodology is intentionally exact:
   `X25519MLKEM768` may be called an RFC 10024 hybrid group; `MLKEM768` in S4
   is described only as implementation-supported in the pinned OpenSSL build.
4. Vendor documentation may document the pinned OpenSSL implementation, but
   cannot substantiate protocol-standard or research-performance claims.

## Evidence still required before finalizing related work

- Sources for migration/crypto-agility framing, with claim-level evidence.
- OpenSSL 3.5.9 release/API evidence only where the manuscript needs an
  implementation-specific fact beyond what the reproducibility artifacts show.


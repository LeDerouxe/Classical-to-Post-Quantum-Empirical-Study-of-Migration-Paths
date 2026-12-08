Peyman Neamatollahi

Corresponding author, Hakim Sabzevari University
p.neamatollahi@hsu.ac.ir

6 December 2026

Editors
*Journal of Information Security and Applications*

Dear Editors,

Please consider the manuscript, “From Classical to Post-Quantum: An Empirical
Study of TLS Migration Paths, Performance Overhead, and Compatibility,” for
publication as a research article in the *Journal of Information Security and
Applications*.

The manuscript examines practical choices involved in introducing
post-quantum cryptography into TLS 1.3. It separates the effect of changing
key establishment from the effect of changing authentication and evaluates four
native OpenSSL 3.5.9 configurations. A randomized Ubuntu campaign measures
fresh-handshake latency and communication and resource descriptors; separate
studies examine local compatibility, the direction of contrasts on Windows on
the same hardware, and sensitivity to fixed network delay.

The results show that hybrid key establishment with ECDSA authentication had
the smallest median latency increase relative to the classical baseline. The
ML-DSA configurations exchanged more payload bytes and had larger latency
contrasts. In the local compatibility matrix, a dual-capable profile completed
verified connections with all four tested profiles, whereas strict
post-quantum profiles could not negotiate with peers limited to classical or
hybrid groups. At higher fixed delays, the ML-DSA configurations exhibited
median contrasts close to one configured round trip.

We believe the work fits JISA because it addresses applied information
security in a widely deployed protocol, combines implementation-level TLS
evidence with controlled empirical evaluation, and makes the underlying
non-sensitive data, metadata, analysis code, and documentation publicly
available for audit and reproduction.

The manuscript is original, has not been published previously, and is not
under consideration by another journal. All authors have approved the
manuscript and agree to its submission.

The supporting repository is publicly available at:
<https://github.com/LeDerouxe/Classical-to-Post-Quantum-Empirical-Study-of-Migration-Paths>.
A release tag identifying the exact submission revision will be created before
submission.

Sincerely,

Peyman Neamatollahi
Corresponding author on behalf of all authors

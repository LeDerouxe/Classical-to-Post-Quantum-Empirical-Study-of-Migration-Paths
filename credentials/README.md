# Local TLS test credentials

This directory is intentionally excluded from version control except for this
README. It may contain locally generated certificates, private keys, and trust
bundles used only by the controlled research workflows. It must never contain
production credentials, personal certificates, secrets, or any file that is
required for a reader to evaluate the reported results.

## Expected local layouts

- `credentials/ecdsa.cert.pem` and `credentials/ecdsa.key.pem`: the local
  ECDSA credential pair used by the Ubuntu primary and network workflows.
- `credentials/mldsa.cert.pem` and `credentials/mldsa.key.pem`: the local
  ML-DSA credential pair used by the Ubuntu primary and network workflows.
- `credentials/windows-validation/`: local ECDSA and ML-DSA pairs for the
  separately reported Windows direction-validation workflow.
- `credentials/compat-v1/`: local ECDSA and ML-DSA pairs plus the combined
  trust bundle for the compatibility gate and matrix.

The runners validate the certificate/key relationship, current certificate
validity, expected public-key type, SAN hostname, and—where applicable—the
combined trust bundle before collection. They record public certificate hashes
and validation outcomes in the retained evidence, but never print or commit
private-key material.

## Reproduction and safety

Use only newly generated, local test credentials. Do not copy the files from
one host to another, reuse them for any service, or place real hostnames or
identifying subject data in them. Follow the workflow-specific instructions in
`scripts/final/README.md`, `scripts/windows/README.md`,
`scripts/network/README.md`, and `scripts/compatibility/v1/README.md`.

Before committing, confirm that `git status --ignored` lists credential files
as ignored and that this README is the only tracked file under `credentials/`.

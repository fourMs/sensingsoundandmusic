# Sensing Sound and Music: Zenodo deposit

This folder prepares the deposit of the open textbook Sensing Sound and Music as one Zenodo concept record with three versions.

Creators: Alexander Refsum Jensenius (ORCID 0000-0001-6171-8743) and the co-teachers credited in each edition
Publisher: fourMs Lab, University of Oslo
Licence: CC BY 4.0 for text, figures and audio; GPL-3.0-or-later for code

## 1. Versions, in upload order

- 1.0.3: edition 1.0, autumn 2025 edition, tagged commit of 2025-12-23.
- 2.0.0: edition 2.0, autumn 2026 edition, tagged commit of 2026-08-12.
- 2.1.0: edition 2.1, autumn 2026 edition before the exam, tagged commit of 2026-11-18.

## 2. Files per version

Each folder named after a tag holds .zenodo.json (the metadata), README.md (uploaded with the archive), SHA256SUMS.txt and the source archive made with git archive. The archives are not tracked in git.

## 3. Rebuild and upload

build_deposit.py regenerates every file from the facts it holds. upload_drafts.py creates drafts only and never publishes; its default is a dry run. See HANDOVER.md for the commands.

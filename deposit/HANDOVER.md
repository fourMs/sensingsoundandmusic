# Handover: Zenodo deposit of Sensing Sound and Music

Prepared 5 December 2026. Nothing has been uploaded, published or posted. The NVA side is in `~/UiO Dropbox/alexanje@uio.no/Aktiv/nva/` (not git).

## What is here

- `build_deposit.py` holds every fact and regenerates the rest; `--check` fails if a written file differs from a rebuild.
- `v1.0.3/`, `v2.0.0/`, `v2.1.0/`, each with `.zenodo.json`, `README.md`, `SHA256SUMS.txt` and the `git archive` source zip (about 125, 134 and 149 MB; not tracked, see `.gitignore`).
- `upload_drafts.py`: dry run by default, drafts only, token from the environment variable `ZENODO_TOKEN` (`ZENODO_SANDBOX_TOKEN` with `--sandbox`). Written but not run against the live API; rehearse on the sandbox first.
- `../CITATION.cff`: created in the repository root and not committed, since it touches the main branch. Add the concept DOI to it after publishing.
- No PDF: the repository removed its PDF exports (commit 31e6d4e1, "Remove PDF exports for book and chapters"), the three GitHub releases carry no assets, and no old version was rebuilt.

## Metadata choices

- One concept record, three versions in order 1.0.3, 2.0.0, 2.1.0 (the tags behind the releases 1.0, 2.0 and 2.1). Zenodo allows a new version only from a published one, so the upload runs in three stages and each draft is published by hand before the next stage.
- upload_type publication, publication_type book, title "Sensing Sound and Music" for every version, language eng, licence cc-by-4.0, publisher "fourMs Lab, University of Oslo" as `imprint_publisher`.
- Creators are the people credited in the README of that tag, with Alexander first, with ORCID and the name as the ORCID profile spells it: 1.0.3 four people, 2.0.0 five, 2.1.0 seven.
- Dates are the dates of the tagged commits (2025-12-23, 2026-08-12, 2026-11-18), not of the GitHub release pages, since 1.0.3 and 2.0.0 were both published retrospectively on 2026-08-12.
- related_identifiers: isSupplementTo the GitHub release of the tag; for 2.1.0 also isVariantFormOf the online book.
- The description and each README are generated from the same facts, third person, no tables, no version narrative.

## Questions

[Publisher: keep "fourMs Lab, University of Oslo", since the repository sits in the fourMs organisation and the contract names it; change to "Department of Musicology, University of Oslo" if you regard the book as the department's course material.]

[Licence of 1.0.3 and 2.0.0: deposit all three as CC BY 4.0, as book/myst.yml declared from the start. The LICENSE file at those two tags is the GNU GPL version 2 (corrected on 2026-11-08), and the descriptions say so. Confirm that you hold the rights, including the co-teachers' material.]

[Creators: list everyone credited in the README of each edition, Alexander first, as done. The alternative is Alexander alone as editor (the intro says "Alexander Refsum Jensenius (ed.)") with the others as contributors of type Other.]

[Anna-Maria Christodoulou has no ORCID that could be confirmed; she is listed without one. Add hers to `PEOPLE` in build_deposit.py if you have it.]

[Affiliations: only Alexander carries one (University of Oslo). Add the others if you know them.]

[Version labels: 1.0.3, 2.0.0 and 2.1.0 match the tags. Use 1.0, 2.0 and 2.1 instead if you prefer the edition names; change `version` in build_deposit.py.]

[Online book: the relation to https://fourms.github.io/sensingsoundandmusic/ is on 2.1.0 only, since the site shows the current state, which has moved past 2.1 (commits of 3 December). Say if you want it on all three.]

[GitHub to Zenodo integration: do not switch it on. It cannot attach to a concept record made by hand, so the next release would start a second concept and split the versions. Make each future edition a new version of this record, with the same script (add an entry to `EDITIONS` and a stage to `TAGS`) or with the Zenodo "New version" button. If you want the automation anyway, the clean route is to create the whole series through the integration from the start, which means re-publishing the three releases in order; that is fiddlier than three manual versions a year.]

## Commands

    cd ~/github/sensingsoundandmusic/deposit
    .venv/bin/python build_deposit.py --check              # everything consistent
    .venv/bin/python upload_drafts.py --stage 1            # dry run, all three stages can be dry-run
    export ZENODO_TOKEN='...'                              # your token, deposit:write
    .venv/bin/python upload_drafts.py --stage 1 --run      # draft of 1.0.3; open the printed link, check, press Publish
    .venv/bin/python upload_drafts.py --stage 2 --run      # draft of 2.0.0 as a new version; check, Publish
    .venv/bin/python upload_drafts.py --stage 3 --run      # draft of 2.1.0; check, Publish

Rehearse with `--sandbox` and `ZENODO_SANDBOX_TOKEN` first. If you edit a description by hand, the next stage keeps the live description.

After publishing: put the concept DOI in `CITATION.cff`, in the README of the repository, and in `BOOK_DOI` in `Aktiv/nva/build_teaching.py`, then:

    cd ~/UiO\ Dropbox/alexanje@uio.no/Aktiv/nva
    python3 build_teaching.py
    python3 post.py --records records_teaching.json        # dry run
    python3 post.py --create --records records_teaching.json   # with NVA_TOKEN, or through send.sh as usual

## NVA (Aktiv/nva)

`build_teaching.py` writes `records_teaching.json` and `teaching-drafts.md`; rows are also added to `drafts.md` and a paragraph to `README.md`. Dry run of 5 December 2026: the book blocked (no DOI yet), Music Moves blocked (launch month), Motion Capture and Pupillometry would be created.

[Book type: Textbook (Lærebok) in the context Book, publisher channel Zenodo, one record for all editions dated 2026-11-18 (edition 2.1), revision Revised. This follows the procedure note, where a Zenodo concept DOI gives one record for every version. Separate records per edition are the alternative; say if you want them.]

[Book projects: RITMO only, as instructed. The link is thin, since the repository does not mention RITMO beyond the introduction saying the course feeds back into its projects; drop it if you prefer. MishMash and AMBIENT are not linked: the credits and acknowledgements name neither.]

[MOOC type: MovingPicture with subtype "Online course (MOOC)" released on FutureLearn. NVA has no learning-resource category (0 hits, checked on the live search). Alternatives are a Lecture or an OtherPresentation, which fit worse. Change `moocs_record` if you pick another.]

[Music Moves: no project, since RITMO did not exist in 2015, and the affiliation is the Department of Musicology. It is blocked until you give the launch month and day of the first run.]

[Motion Capture and Pupillometry: the release date is the first of the launch month (December 2021, December 2022, from RITMO's annual reports), because the sources give no day. The creators are the educators on the FutureLearn pages saved on 4 October 2026, in page order, so Alexander is last on Pupillometry. Everyone except Alexander and Laura Bishop is entered by name only and needs checking in the form.]

[Book co-creators carry their Cristin person ids and ORCIDs from the final report's people list but no affiliation; add them in the form if wanted.]

## Left undone

Nothing uploaded or posted; the Zenodo script was dry-run and compiled but not run against the live API; the repository's CITATION.cff and the generated `deposit/` folder are the only changes to the book repository, and only the metadata files are committed.

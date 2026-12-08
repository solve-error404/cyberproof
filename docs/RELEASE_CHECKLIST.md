# Release checklist

Use this checklist before publishing any CyberProof release.

## Before tagging

- [ ] Confirm the version in `pyproject.toml` matches the intended release.
- [ ] Update `CHANGELOG.md` with verified changes only.
- [ ] Update `docs/STATUS.md` and README feature/limitation statements.
- [ ] Run `python -m pip install -e .` in a clean virtual environment.
- [ ] Run `pytest -q` locally.
- [ ] Confirm every supported Python CI matrix job has passed.
- [ ] Review dependencies and notices.
- [ ] Check the diff for secrets, credentials, personal data, and accidental generated files.
- [ ] Confirm All Rights Reserved notices are present.

## Publish

- [ ] Create a version tag matching the package version (for example, `v0.1.0`).
- [ ] Create a GitHub Release from that tag.
- [ ] Use `docs/RELEASE_NOTES_v0.1.0.md` as the initial release description, updating it if the shipped contents differ.
- [ ] Attach only verified, reproducible release artifacts if needed.

## After publishing

- [ ] Verify the release page and tag.
- [ ] Confirm installation instructions match the published artifact.
- [ ] Record the release URL in the README or changelog.

## Package publication policy

The project is marked **All Rights Reserved**. Do not publish it to a public package registry unless the copyright holder explicitly decides to do so and has reviewed the registry's distribution terms. A GitHub source release is sufficient for the current MVP.

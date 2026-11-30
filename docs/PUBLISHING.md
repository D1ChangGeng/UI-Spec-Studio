# Versioned release procedure

The distribution source is `D1ChangGeng/UI-Spec-Studio`. The **public
`ui-spec-studio` npm package** (initially v1.20.3) is the official
version-independent installer, resolved with `npx --yes ui-spec-studio@latest`.
GitHub Releases also distribute a separately verified
`ui-spec-installer.tgz` as an **immutable, version-pinned fallback** without
cloning the multi-GB source repository. The first npm package registration has
succeeded and was independently verified against GitHub's release archive.
Automated publication through the npm account owner's configured GitHub Actions
OIDC Trusted Publisher has now been independently validated by the successful
`ui-spec-studio@1.20.5` release.

## Prepare the version

Update VERSION, SKILL.md metadata, CHANGELOG, fixed-version install examples and
`docs/releases/v<version>.md` together. Review the runtime references and public
wrappers using [the writing standard](WRITING.md). Preserve the source and approved
scope of the change in an ordinary Git commit.

```bash
python tools/validate_package.py
python -m unittest discover -s tests -v
python tools/package.py
```

The build produces a full source ZIP, standalone 42-file skill ZIP,
portable zero-Python npm installer tarball, per-file inventory and SHA-256 checksums in `dist/`.
The installer tarball uses sorted fixed-metadata gzip/tar entries with an internal
SHA-256 file manifest. ZIP entries use fixed timestamps,
permissions, order and stored bytes; `.gitattributes` keeps source line endings
consistent across platforms.

## Capability-continuity review

Before deleting, condensing or relocating agent-facing professional guidance,
compare the actual earlier tagged source with the installed Skill using
[the content integrity procedure](CONTENT-INTEGRITY.md). Preserve distinct
conditions, decisions, actions, failures and verification obligations. Record
material continuity judgments and justified removals in the version review
and lineage. No shared-byte budget limits the eight required references;
choose better organization or conditional specialist reading instead.
A passing unit test certifies its checks, not semantic or model-behavior parity.

## Automated publication

A main-branch push changing VERSION runs validation, installation, publication-render
and the product, asset, content and temporal scenario checks.
Before browser dependency installation, the two Ubuntu browser jobs replace an
existing Azure Ubuntu archive URI with `archive.ubuntu.com`. The precise replacement
supports `.list`, `.sources` and the runner's `/etc/apt/apt-mirrors.txt`, retaining
suites, components, keyrings and other repositories. APT continues to download
and verify packages normally; see
[Ubuntu archive verification](https://documentation.ubuntu.com/security/software-integrity/archive-verification/).
The release job has repository-content write permission; ordinary validation jobs
have read-only permissions. External Actions are pinned to reviewed commit SHAs.

After gates pass, the release tool:

1. Checks a clean checkout, repository identity, exact remote commit and tag safety.
2. Validates source, reruns unit tests and builds release assets.
3. Creates a draft release for the exact commit, or inspects an existing release.
4. Downloads every expected asset and compares SHA-256 with the built files.
5. Publishes the verified draft and reads its resulting tag/status/URL.

An existing published release is accepted only when its tag and assets match.
Conflicting tags or assets remain preserved for inspection. Changes to released
source use a new version. A failed operation reports its error and leaves the
actual remote state available to inspect.

The workflow can also be dispatched from main with `publish_release` enabled.
Ordinary commits that leave VERSION unchanged still run validation and installation.
A correction to an unpublished version can complete its release after every gate
passes: a missing version tag activates publication. Existing published tags and
assets retain the release tool's identity and checksum protections.

## First OIDC activation recovery

A successful `v1.20.4` GitHub Release did not complete npm publishing: its
GitHub Actions publish job failed in the preflight before `npm publish` was
called. The initial npm CLI lookup could return a nonempty value without proving
a public version existed. The v1.20.5 release fixes this by probing the exact
registry version over HTTPS and allowing a first publish only on HTTP 404. It
also avoids the placeholder `_authToken` from setup-node, which can suppress
OIDC. The immutable v1.20.4 tag remains unchanged. The first real
OIDC publication succeeded for v1.20.5 on 2026-11-02, with signed provenance,
public SHA-512 and `latest` verified. An immediate npm CLI read temporarily saw
an older `latest`; the second run passed the full `npx` migration and restore
smoke without publishing a duplicate version.

## Official npm registry release

`ui-spec-studio@1.20.3` has been publicly published. The npm candidate
workflow has verified SHA-512 equality with the immutable GitHub release,
actually executed the `npx --yes ui-spec-studio@latest` CLI, installed the
37-file Skill and Codex roles, migrated an unmanaged installation and restored
the original on uninstall. Changes to the bootstrap script now handle registry
replication delays and refuse duplicate publishes of a matching version.

After a successful main-branch `Validate and release` workflow for a new
version, `npm-publish.yml` publishes through the already validated GitHub OIDC
**Trusted Publisher**. The first new-version OIDC publication was `1.20.5`,
with verified signed provenance and the official npm-named CLI, not a manual
owner login or long-lived npm token. Registry propagation may temporarily make
ordinary npm CLI `@latest` resolution stale after the registry's immutable
version and tag endpoints are already correct. The public CLI smoke now retries
only these transient readings with a fresh isolated npm cache, without
republishing an accepted version. See [the npm distribution procedure](NPM-DISTRIBUTION.md).

## Manual publication from an authorized checkout

Use Git and an authenticated GitHub CLI with access to the existing repository.
Credentials stay with GitHub CLI or its configured environment.

```bash
python tools/publish.py
python tools/publish.py --owner D1ChangGeng --name UI-Spec-Studio --execute
```

The default prints the plan. `--execute` performs the release steps above; commit
and push the intended source beforehand. Inspect a partial draft or conflicting
existing release before retrying.

## Verify what users receive

```bash
npx --yes https://github.com/D1ChangGeng/UI-Spec-Studio/releases/download/v1.23.0/ui-spec-installer.tgz install --agent codex
npx --yes https://github.com/D1ChangGeng/UI-Spec-Studio/releases/download/v1.23.0/ui-spec-installer.tgz install --agent antigravity --global
npx skills add https://github.com/D1ChangGeng/UI-Spec-Studio/releases/download/v1.23.0/ui-spec-1.23.0.zip --skill ui-spec -a codex
```

Read back the repository commit, tag, Actions result and release assets. Keep
installation success distinct from host-agent invocation and product UI quality.
The content inventory and checksums support byte-level inspection of each release.

## Publication assets

Regenerate original README artwork with `python tools/readme_art.py` and verify
it with `--check`. The local preview is an explicitly identified approximation;
main-push CI also opens the actual GitHub rendering for the source commit. Download
the publication-evidence Actions artifact to inspect the recorded frames. Keep
these browser conditions separate from package and installation claims.

## Resource catalog consistency

Edit `skills/ui-spec/assets/resource-catalog.json` as the maintained source, then
regenerate its readable map with `python tools/catalog_docs.py`. The test suite
checks its exact correspondence and installed lookup. Preserve historical research
dates; append scoped new observations when independently rechecked.

The product-intent job executes the authored scenario through local HTTP, stores
its captures and report, and verifies real browser local storage. Its result is
a required release gate alongside the existing tests and publication checks.

The scenario gate also runs the asset-review fixture. Keep asset evidence scoped
to actual files, viewing conditions and input paths. Public bundles carry only
approved-to-distribute source and outputs; project-specific restricted masters
remain in their authorized destinations.

The content-review fixture additionally exercises both locales, real browser-local
read/write/delete boundaries, draft continuity, accessible state/focus behavior,
failure recovery, content growth and text-spacing adaptation. The gate requires
real persistence. A routed in-memory preview is recorded as limited and remains
ineligible for the real-storage release gate.

The temporal-review fixture captures meaningful interaction episodes and stores
ordered visual evidence with source identity and event/capture timing. The scenario
gate checks its declared state and continuity contracts. Reviewers open the relevant
frames or clips and record visual findings separately. Preserve natural-time and
controlled-time evidence labels; source presence, a completed capture or a successful
assertion does not by itself establish motion quality.

## Evidence-model release boundary

Keep the content-preservation record, opt-in helper checks and experimental
status with the release. A prepared three-arm comparison is not a completed
trial; do not relabel older independent applications as tests of the new skill.
Inspect changed README rendering from actual captures separately from browser
assertions, and preserve scope of viewed frames. Package/installation assurance
and empirical design effectiveness are distinct publication claims.

# Semantic Core

**Connect files and records that refer to the same thing.** Semantic Core records identity, relationships, and evidence locally, independent of where files live.

[![Latest release](https://img.shields.io/github/v/release/zachshallbetter/semantic-core?label=release&color=4da3ff)](https://github.com/zachshallbetter/semantic-core/releases/latest) [![citation](https://img.shields.io/badge/citation-CITATION.cff-007ec6)](CITATION.cff) [![CI](https://github.com/zachshallbetter/semantic-core/actions/workflows/ci.yml/badge.svg)](https://github.com/zachshallbetter/semantic-core/actions/workflows/ci.yml) <br>
[![license](https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-007ec6)](#license) [![workspace](https://img.shields.io/badge/workspace-0.1.0-1bb39c)](Cargo.toml)

> Stage 1 covers the Rust and Swift stores. Live Spotlight registration is Stage 2.

**Files have locations. Information has identity. Things have relationships.**

A receipt, a warranty, a manual and a service record can all refer to the same dishwasher while living in unrelated folders. Moving a file does not sever a justified relationship. Copying a file does not create the same instance. Identical bytes do not prove identical meaning. Semantic Core keeps those distinctions as data, with provenance and a reversible history, independently of any application, renderer or model.

## How a record refers to a thing

The interchange test connects a receipt to a thing and checks that the link retains its evidence.

![How a record refers to a thing. The interchange test connects a receipt to a thing and checks that the link retains its evidence.](docs/diagrams/document-links/overview-dark.png)

[Source and refresh command](docs/diagrams/document-links/README.md) · [GitHub Next Projections](https://github.com/githubnext/projections)

## Status

Stage 1 Rust core implemented and tested: `sc-envelope`, `sc-vocab`, `sc-core` and `sc-cli` pass their fixtures under `cargo test --workspace`, and the Reflective Rust golden vector reproduces. `sc-ffi` (C ABI) and the Swift package `swift/SemanticCore` are implemented and tested: the golden vector reproduces through the FFI and independently in Swift, CryptoKit verifies the signed vector, and the Stage 1 demonstration runs through the Swift store. A Spotlight indexed-entity spike is done; live Spotlight registration needs an app bundle and is Stage 2. Nothing in this repository is a conformance claim for any external protocol.

- [Definition v0.2.2](docs/semantic-core-definition-v0.2.2.md) is the architecture of record: ontology, decision boundaries, protocol responsibilities, macOS integration, security, stage plan, fixtures, and the nine answered design decisions.
- [Roadmap](docs/ROADMAP.md) is the stage plan and task order.

## Shape

```text
crates/
  sc-envelope   sc-event-0.1 envelope: JCS canonical JSON, sha256 identity, Ed25519, access projection, freshness
  sc-vocab      sc-vocab-1 predicate registry: class constraints, inverses, unknown predicates kept as values
  sc-core       things, artifacts, revisions, instances, presentations, relationships, assertions,
                observations, hash-chained event log, SQLite materialization, resolver
  sc-cli        sc: init, add-thing, add-file, link, accept, move-resolve, gone, inspect, why, history,
                retract, export, import, verify
  sc-ffi        C ABI for the Swift package
swift/SemanticCore  Swift package over sc-ffi: Envelope, Signature, Hash, JCS, Store; golden vector both ways
fixtures/           moves, copies, edits, deletes, ambiguous, containers, access, vectors
```

## Verification

The commands CI runs (`.github/workflows/ci.yml`). The Rust workspace needs Rust 1.80 or later; the Swift checks need macOS with Swift and the `aarch64-apple-darwin` and `x86_64-apple-darwin` Rust targets.

```sh
cargo build --workspace
cargo test --workspace                          # envelope, vocabulary, core, CLI and the fixtures
scripts/build-ffi.sh                            # the sc-ffi static library
swift test --package-path swift/SemanticCore    # Swift package, including the golden vector
scripts/package-swift.sh                        # the standalone Swift distribution
scripts/test-swift-distribution.sh              # a separate Git dependency consumer
```

## Try it

Build the CLI and run the Stage 1 proof by hand (Rust 1.80 or later). Commands print the ids you pass to the next one; `--db` or `SC_DB` names the library file.

```sh
cargo build -p sc-cli                    # binary: target/debug/sc
export SC_DB=$PWD/library.db
sc init --owner zach
sc add-file a.txt                        # prints artifact, revision and instance ids
sc add-file b.txt
sc link <artifact-a> DOCUMENTS <artifact-b>
mv a.txt moved.txt
sc move-resolve moved.txt                # resolves by within-volume key; prints the evidence
sc inspect <artifact-a>
sc retract <assertion-id> --reason "mistaken link"
sc history <artifact-a>
sc verify                                # checks the hash chain
```

`sc` has no install step or published release yet; run it from `target/`. The full command list is in `crates/sc-cli/src/main.rs`.

## Stage 1 proof

Link two files, move one, resolve and inspect the relationship, retract it, inspect the history. Offline, with no model, no server, and no Finder extension. Stage 1 is complete when the nine proofs in the definition and the fixture list pass in CI; see the [roadmap](docs/ROADMAP.md).

## Principles that do not move

- Object identity is opaque and never derived from a path, a hash, a device or a signing key.
- Observations are not assertions. Assertions are not accepted truth. Qualification is not promotion.
- Verdicts attach to commitments, never to relationships.
- Access is enforced before traversal, counting, search, export and surface participation.
- History is append-only. Undo is a compensating event.
- The graph outlives every consumer. Finder, assistants, editors and renderers read it; none of them own it.

## License

MIT OR Apache-2.0, at your option.

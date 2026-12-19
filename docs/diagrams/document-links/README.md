# How a record refers to a thing

The interchange test connects a receipt to a thing and checks that the link retains its evidence.

This diagram uses a source-linked model of the implementation. Update the projection when these source paths change.

- [crates/sc-core/tests/interchange.rs](../../../crates/sc-core/tests/interchange.rs)

From the repository root, run [GitHub Next Projections](https://github.com/githubnext/projections) 0.8.0 with an unused output path, then replace the checked-in image.

```sh
projections show -p document-links --trust --theme dark --fit --max-width 720 --max-height 480 --png /tmp/document-links.png
```

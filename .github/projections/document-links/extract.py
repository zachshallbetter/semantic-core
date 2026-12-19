"""Describe the source paths that support the README diagram."""

from projections import result

entities = [
    {
        "id": "artifact",
        "kind": "record",
        "label": "Receipt artifact",
        "evidence": [
            {
                "kind": "file",
                "source": "crates/sc-core/tests/interchange.rs"
            }
        ]
    },
    {
        "id": "link",
        "kind": "relationship",
        "label": "DOCUMENTS relationship",
        "evidence": [
            {
                "kind": "file",
                "source": "crates/sc-core/tests/interchange.rs"
            }
        ]
    },
    {
        "id": "thing",
        "kind": "entity",
        "label": "Thing",
        "evidence": [
            {
                "kind": "file",
                "source": "crates/sc-core/tests/interchange.rs"
            }
        ]
    },
    {
        "id": "evidence",
        "kind": "provenance",
        "label": "Evidence note",
        "evidence": [
            {
                "kind": "file",
                "source": "crates/sc-core/tests/interchange.rs"
            }
        ]
    }
]

relationships = [
    {
        "id": "artifact-link",
        "kind": "source",
        "from": "artifact",
        "to": "link"
    },
    {
        "id": "link-thing",
        "kind": "target",
        "from": "link",
        "to": "thing"
    },
    {
        "id": "link-evidence",
        "kind": "supported by",
        "from": "link",
        "to": "evidence"
    }
]

result(schema="dag/v0", entities=entities, relationships=relationships)

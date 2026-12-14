"""Long-horizon scholarly authoring harness."""

from .models import (
    ArgumentUnitState,
    DocumentIndex,
    DocumentNode,
    NodeKind,
)
from .tex_structure import index_tex_document

__all__ = [
    "ArgumentUnitState",
    "DocumentIndex",
    "DocumentNode",
    "NodeKind",
    "index_tex_document",
]


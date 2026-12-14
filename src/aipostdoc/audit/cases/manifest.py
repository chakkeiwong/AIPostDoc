from __future__ import annotations

from aipostdoc.audit.adapters.manifest import adapter_for_stage
from aipostdoc.audit.domain import WorkflowStage
from aipostdoc.audit.recipe import MANIFEST_PLUGIN_ID, PaperMetadata, ResearchRecipe


class ManifestRecipePlugin:
    plugin_id = MANIFEST_PLUGIN_ID

    def __init__(self, paper: PaperMetadata, recipe: ResearchRecipe) -> None:
        if paper.paper_id != recipe.paper_id:
            raise ValueError("manifest_plugin_paper_recipe_mismatch")
        self.paper_id = paper.paper_id
        self.paper_title = paper.title
        self.paper = paper
        self.recipe = recipe
        self.evidence_contract = recipe.evidence_contract

    def adapter_for(self, stage: WorkflowStage):
        return adapter_for_stage(self.recipe, stage)

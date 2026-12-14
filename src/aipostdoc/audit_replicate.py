"""Compatibility facade for the decomposed Audit-Replicate controller.

Implementation lives under :mod:`aipostdoc.audit.legacy`. New code should
import the owning module; this facade preserves historical public imports.
"""

import os
import sys
from types import ModuleType

from aipostdoc.audit.legacy import *
from aipostdoc.audit.legacy import frontier as _frontier
from aipostdoc.audit.legacy import initialization as _initialization
from aipostdoc.audit.legacy import migration as _migration
from aipostdoc.audit.legacy import scheduler as _scheduler
from aipostdoc.audit.legacy import storage as _storage
from aipostdoc.audit.legacy import writers as _writers
from aipostdoc.audit_replicate_profiles import (
    AuditReplicateProfile,
    ResolvedRunIdentity,
    legacy_bgs_forbidden_addition_errors,
    profile_by_id,
    resolve_initialization_profile,
    resolve_run_profile,
    run_has_explicit_profile_marker,
    run_looks_like_legacy_bgs,
)


_PRIVATE_PATCH_OWNERS = {
    "_append_scheduler_heartbeat": _scheduler,
    "_atomic_write_bytes": _storage,
    "_check_audit_replicate_stop_locked": _frontier,
    "_close_audit_replicate_frontier_node_locked": _frontier,
    "_finalize_scheduler_operation": _scheduler,
    "_frontier_mutation_lock": _storage,
    "_fsync_directory": _storage,
    "_initialize_generic_audit_replicate_run_locked": _initialization,
    "_migrate_audit_replicate_frontier_v39_locked": _migration,
    "_replace_migration_target": _migration,
    "_run_audit_replicate_scheduler_once_locked": _scheduler,
    "_write_json": _storage,
    "_write_state_machine_locked": _writers,
    "_write_text": _storage,
}


class _CompatibilityFacade(ModuleType):
    def __setattr__(self, name, value):
        owner = _PRIVATE_PATCH_OWNERS.get(name)
        if owner is not None:
            setattr(owner, name, value)
        super().__setattr__(name, value)


sys.modules[__name__].__class__ = _CompatibilityFacade

from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from dataclasses import asdict
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Iterator

from .models import (
    ArgumentUnitState,
    DocumentContract,
    DocumentIndex,
    DocumentState,
    EquationState,
    NodeKind,
    PartState,
    SCHEMA_VERSION,
)


STORE_SCHEMA_VERSION = "dynaremcp.scholarly_harness.store.v1"


def _now() -> str:
    return datetime.now(UTC).isoformat()


def _json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


class StoreError(RuntimeError):
    """Raised when a requested state transition violates the harness contract."""


class HarnessStore:
    def __init__(self, path: Path):
        self.path = path.expanduser().resolve()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(self.path)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute("PRAGMA foreign_keys = ON")
        self.connection.execute("PRAGMA journal_mode = WAL")

    def close(self) -> None:
        self.connection.close()

    def __enter__(self) -> HarnessStore:
        return self

    def __exit__(self, exc_type: object, exc: object, traceback: object) -> None:
        self.close()

    @contextmanager
    def transaction(self) -> Iterator[sqlite3.Connection]:
        with self.connection:
            yield self.connection

    def initialize(self, index: DocumentIndex, contract: DocumentContract) -> None:
        contract_errors = contract.validate()
        if contract_errors:
            raise StoreError("; ".join(contract_errors))
        self._create_schema()
        existing = self.get_metadata("document_source_hash")
        if existing is not None:
            if existing != index.source_hash:
                raise StoreError("store is already bound to a different document hash")
            stored_contract = self.get_metadata("contract")
            if stored_contract != _json(asdict(contract)):
                raise StoreError("store is already bound to a different document contract")
            return
        with self.transaction() as conn:
            metadata = {
                "store_schema_version": STORE_SCHEMA_VERSION,
                "model_schema_version": SCHEMA_VERSION,
                "entry_path": index.entry_path,
                "source_root": str(Path(index.entry_path).resolve().parent),
                "document_source_hash": index.source_hash,
                "document_state": DocumentState.INDEXED.value,
                "contract": _json(asdict(contract)),
                "created_at": _now(),
            }
            conn.executemany("INSERT INTO metadata(key, value) VALUES (?, ?)", metadata.items())
            for node in index.nodes:
                conn.execute(
                    """
                    INSERT INTO nodes(
                        node_id, kind, title, ordinal, parent_id, source_path,
                        start_line, end_line, source_hash, label, page_start,
                        page_end, metadata_json
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        node.node_id,
                        node.kind.value,
                        node.title,
                        node.ordinal,
                        node.parent_id,
                        node.source_path,
                        node.start_line,
                        node.end_line,
                        node.source_hash,
                        node.label,
                        node.page_span.start if node.page_span else None,
                        node.page_span.end if node.page_span else None,
                        _json(node.metadata),
                    ),
                )
                state = self._initial_state(node.kind)
                conn.execute(
                    "INSERT INTO node_states(node_id, state, updated_at) VALUES (?, ?, ?)",
                    (node.node_id, state, _now()),
                )
            self._event(conn, "store_initialized", "document", None, DocumentState.INDEXED.value, index.to_dict())

    def _create_schema(self) -> None:
        self.connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS metadata(
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS nodes(
                node_id TEXT PRIMARY KEY,
                kind TEXT NOT NULL,
                title TEXT NOT NULL,
                ordinal INTEGER NOT NULL UNIQUE,
                parent_id TEXT REFERENCES nodes(node_id),
                source_path TEXT NOT NULL,
                start_line INTEGER NOT NULL,
                end_line INTEGER NOT NULL,
                source_hash TEXT NOT NULL,
                label TEXT,
                page_start INTEGER,
                page_end INTEGER,
                metadata_json TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS node_states(
                node_id TEXT PRIMARY KEY REFERENCES nodes(node_id),
                state TEXT NOT NULL,
                source_hash TEXT,
                pdf_hash TEXT,
                updated_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS parent_obligations(
                child_id TEXT PRIMARY KEY REFERENCES nodes(node_id),
                parent_id TEXT NOT NULL REFERENCES nodes(node_id),
                obligation TEXT NOT NULL,
                evidence_anchor TEXT,
                status TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS equation_roles(
                node_id TEXT PRIMARY KEY REFERENCES nodes(node_id),
                classification TEXT NOT NULL,
                payload_json TEXT NOT NULL,
                status TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS anti_local_tests(
                node_id TEXT PRIMARY KEY REFERENCES nodes(node_id),
                payload_json TEXT NOT NULL,
                status TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS content_dispositions(
                node_id TEXT PRIMARY KEY REFERENCES nodes(node_id),
                classification TEXT NOT NULL,
                retained_location TEXT,
                preservation_hash TEXT,
                status TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS scholarly_facts(
                kind TEXT NOT NULL,
                fact_id TEXT NOT NULL,
                node_id TEXT REFERENCES nodes(node_id),
                payload_json TEXT NOT NULL,
                status TEXT NOT NULL,
                PRIMARY KEY(kind, fact_id)
            );
            CREATE TABLE IF NOT EXISTS work_items(
                work_id INTEGER PRIMARY KEY AUTOINCREMENT,
                node_id TEXT NOT NULL REFERENCES nodes(node_id),
                status TEXT NOT NULL,
                packet_hash TEXT,
                baseline_source_hash TEXT,
                baseline_pdf_hash TEXT,
                candidate_source_hash TEXT,
                candidate_pdf_hash TEXT,
                allowed_anchors_json TEXT NOT NULL,
                attempts INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );
            CREATE UNIQUE INDEX IF NOT EXISTS one_active_work_item
                ON work_items(status) WHERE status = 'active';
            CREATE TABLE IF NOT EXISTS regressions(
                regression_id INTEGER PRIMARY KEY AUTOINCREMENT,
                scope TEXT NOT NULL,
                scope_id TEXT NOT NULL,
                source_hash TEXT NOT NULL,
                pdf_hash TEXT NOT NULL,
                status TEXT NOT NULL,
                payload_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS verifications(
                verification_id INTEGER PRIMARY KEY AUTOINCREMENT,
                node_id TEXT NOT NULL REFERENCES nodes(node_id),
                source_hash TEXT NOT NULL,
                pdf_hash TEXT NOT NULL,
                verifier_condition TEXT NOT NULL,
                status TEXT NOT NULL,
                payload_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS events(
                event_id INTEGER PRIMARY KEY AUTOINCREMENT,
                occurred_at TEXT NOT NULL,
                event_type TEXT NOT NULL,
                entity_id TEXT NOT NULL,
                before_state TEXT,
                after_state TEXT,
                payload_json TEXT NOT NULL
            );
            """
        )

    @staticmethod
    def _initial_state(kind: NodeKind) -> str:
        if kind in {NodeKind.SECTION, NodeKind.SUBSECTION}:
            return ArgumentUnitState.INDEXED.value
        if kind == NodeKind.EQUATION:
            return EquationState.INDEXED.value
        if kind == NodeKind.PART:
            return PartState.INDEXED.value
        return DocumentState.INDEXED.value

    def get_metadata(self, key: str) -> str | None:
        row = self.connection.execute("SELECT value FROM metadata WHERE key = ?", (key,)).fetchone()
        return str(row["value"]) if row else None

    def set_metadata(self, key: str, value: str) -> None:
        with self.transaction() as conn:
            conn.execute(
                "INSERT INTO metadata(key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                (key, value),
            )

    def node_rows(self, *, kind: NodeKind | None = None) -> list[dict[str, Any]]:
        sql = "SELECT n.*, s.state, s.source_hash AS state_source_hash, s.pdf_hash AS state_pdf_hash FROM nodes n JOIN node_states s USING(node_id)"
        params: tuple[Any, ...] = ()
        if kind is not None:
            sql += " WHERE n.kind = ?"
            params = (kind.value,)
        sql += " ORDER BY n.ordinal"
        return [dict(row) for row in self.connection.execute(sql, params)]

    def state(self, node_id: str) -> str:
        row = self.connection.execute("SELECT state FROM node_states WHERE node_id = ?", (node_id,)).fetchone()
        if row is None:
            raise StoreError(f"unknown node {node_id}")
        return str(row["state"])

    def set_state(
        self,
        node_id: str,
        state: str,
        *,
        source_hash: str | None = None,
        pdf_hash: str | None = None,
        event_type: str = "state_transition",
        payload: dict[str, Any] | None = None,
    ) -> None:
        before = self.state(node_id)
        with self.transaction() as conn:
            conn.execute(
                "UPDATE node_states SET state=?, source_hash=COALESCE(?, source_hash), pdf_hash=COALESCE(?, pdf_hash), updated_at=? WHERE node_id=?",
                (state, source_hash, pdf_hash, _now(), node_id),
            )
            self._event(conn, event_type, node_id, before, state, payload or {})

    def next_unaccepted_unit(self) -> dict[str, Any] | None:
        active = self.connection.execute("SELECT * FROM work_items WHERE status='active'").fetchone()
        if active:
            node = self.connection.execute("SELECT * FROM nodes WHERE node_id=?", (active["node_id"],)).fetchone()
            return {**dict(node), "work_id": active["work_id"], "work_status": "active"}
        row = self.connection.execute(
            """
            SELECT n.*, s.state FROM nodes n JOIN node_states s USING(node_id)
            WHERE n.kind IN ('section', 'subsection') AND s.state != ?
            ORDER BY n.ordinal LIMIT 1
            """,
            (ArgumentUnitState.UNIT_ACCEPTED.value,),
        ).fetchone()
        if row is None:
            return None
        candidate = dict(row)
        part_id = self.containing_part(str(candidate["node_id"]))
        if part_id is not None:
            earlier_parts = [
                part
                for part in self.node_rows(kind=NodeKind.PART)
                if int(part["ordinal"]) < int(self.node(part_id)["ordinal"])
            ]
            if any(part["state"] != PartState.DOCUMENT_CONTRIBUTION_VERIFIED.value for part in earlier_parts):
                return None
            accepted_count = len(earlier_parts)
            if accepted_count and accepted_count % 2 == 0 and not self.regression_current(
                "cumulative", f"through-part-{accepted_count:03d}"
            ):
                return None
        return candidate

    def begin_work(self, node_id: str, *, allowed_anchors: list[str]) -> int:
        next_unit = self.next_unaccepted_unit()
        if next_unit is None:
            raise StoreError("no unaccepted argument unit remains")
        if next_unit["node_id"] != node_id:
            raise StoreError(f"frontier lock requires {next_unit['node_id']} before {node_id}")
        if next_unit.get("work_status") == "active":
            return int(next_unit["work_id"])
        with self.transaction() as conn:
            now = _now()
            cursor = conn.execute(
                "INSERT INTO work_items(node_id,status,allowed_anchors_json,created_at,updated_at) VALUES (?, 'active', ?, ?, ?)",
                (node_id, _json(allowed_anchors), now, now),
            )
            before = self.state(node_id)
            conn.execute(
                "UPDATE node_states SET state=?, updated_at=? WHERE node_id=?",
                (ArgumentUnitState.BASELINE_RENDER_REQUIRED.value, now, node_id),
            )
            self._event(
                conn,
                "frontier_selected",
                node_id,
                before,
                ArgumentUnitState.BASELINE_RENDER_REQUIRED.value,
                {"allowed_anchors": allowed_anchors},
            )
            return int(cursor.lastrowid)

    def node(self, node_id: str) -> dict[str, Any]:
        row = self.connection.execute(
            "SELECT n.*, s.state, s.source_hash AS state_source_hash, s.pdf_hash AS state_pdf_hash "
            "FROM nodes n JOIN node_states s USING(node_id) WHERE node_id=?",
            (node_id,),
        ).fetchone()
        if row is None:
            raise StoreError(f"unknown node {node_id}")
        return dict(row)

    def descendants(self, node_id: str) -> list[dict[str, Any]]:
        rows = self.connection.execute(
            """
            WITH RECURSIVE tree(node_id) AS (
                SELECT node_id FROM nodes WHERE parent_id=?
                UNION ALL
                SELECT n.node_id FROM nodes n JOIN tree t ON n.parent_id=t.node_id
            )
            SELECT n.*, s.state, s.source_hash AS state_source_hash,
                   s.pdf_hash AS state_pdf_hash
            FROM tree JOIN nodes n USING(node_id) JOIN node_states s USING(node_id)
            ORDER BY n.ordinal
            """,
            (node_id,),
        )
        return [dict(row) for row in rows]

    def containing_part(self, node_id: str) -> str | None:
        current = self.node(node_id)
        while current["kind"] != NodeKind.PART.value:
            parent_id = current["parent_id"]
            if parent_id is None or parent_id == "document":
                return None
            current = self.node(str(parent_id))
        return str(current["node_id"])

    def record_regression(
        self,
        *,
        scope: str,
        scope_id: str,
        source_hash: str,
        pdf_hash: str,
        status: str,
        payload: dict[str, Any],
    ) -> int:
        with self.transaction() as conn:
            conn.execute(
                "UPDATE regressions SET status='stale' WHERE scope=? AND scope_id=? AND status='current'",
                (scope, scope_id),
            )
            cursor = conn.execute(
                "INSERT INTO regressions(scope,scope_id,source_hash,pdf_hash,status,payload_json,created_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (scope, scope_id, source_hash, pdf_hash, status, _json(payload), _now()),
            )
            self._event(
                conn,
                "regression_recorded",
                f"{scope}:{scope_id}",
                None,
                status,
                {"source_hash": source_hash, "pdf_hash": pdf_hash},
            )
            return int(cursor.lastrowid)

    def regression_current(
        self,
        scope: str,
        scope_id: str,
        *,
        source_hash: str | None = None,
        pdf_hash: str | None = None,
    ) -> bool:
        sql = "SELECT 1 FROM regressions WHERE scope=? AND scope_id=? AND status='current'"
        params: list[Any] = [scope, scope_id]
        if source_hash is not None:
            sql += " AND source_hash=?"
            params.append(source_hash)
        if pdf_hash is not None:
            sql += " AND pdf_hash=?"
            params.append(pdf_hash)
        sql += " ORDER BY regression_id DESC LIMIT 1"
        return self.connection.execute(sql, tuple(params)).fetchone() is not None

    def invalidate_aggregate_evidence(self, *, reason: str, changed_node_ids: list[str]) -> None:
        with self.transaction() as conn:
            conn.execute("UPDATE regressions SET status='stale' WHERE status='current'")
            conn.execute(
                "UPDATE node_states SET state=?, updated_at=? WHERE node_id IN "
                "(SELECT node_id FROM nodes WHERE kind='part')",
                (PartState.OBLIGATION_FROZEN.value, _now()),
            )
            conn.execute(
                "UPDATE node_states SET state=?, updated_at=? WHERE node_id='document'",
                (DocumentState.SPINE_AND_MOTIVATION_FROZEN.value, _now()),
            )
            conn.execute(
                "INSERT INTO metadata(key,value) VALUES ('document_state', ?) "
                "ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                (DocumentState.SPINE_AND_MOTIVATION_FROZEN.value,),
            )
            for node_id in changed_node_ids:
                node = conn.execute("SELECT kind FROM nodes WHERE node_id=?", (node_id,)).fetchone()
                if node and node["kind"] in {NodeKind.SECTION.value, NodeKind.SUBSECTION.value}:
                    conn.execute(
                        "UPDATE node_states SET state=?, source_hash=NULL, pdf_hash=NULL, updated_at=? WHERE node_id=?",
                        (ArgumentUnitState.INDEXED.value, _now(), node_id),
                    )
                    conn.execute("UPDATE parent_obligations SET status='frozen', evidence_anchor=NULL WHERE child_id=?", (node_id,))
                    conn.execute("UPDATE anti_local_tests SET status='stale' WHERE node_id=?", (node_id,))
                    conn.execute("UPDATE content_dispositions SET status='stale' WHERE node_id=?", (node_id,))
                    descendant_ids = [str(row["node_id"]) for row in self.descendants(node_id)]
                    if descendant_ids:
                        placeholders = ",".join("?" for _ in descendant_ids)
                        conn.execute(
                            f"UPDATE equation_roles SET status='stale' WHERE node_id IN ({placeholders})",
                            descendant_ids,
                        )
                        conn.execute(
                            f"UPDATE node_states SET state=?, updated_at=? WHERE node_id IN ({placeholders}) AND node_id IN (SELECT node_id FROM nodes WHERE kind='equation')",
                            [EquationState.INDEXED.value, _now(), *descendant_ids],
                        )
            self._event(
                conn,
                "aggregate_evidence_invalidated",
                "document",
                None,
                DocumentState.SPINE_AND_MOTIVATION_FROZEN.value,
                {"reason": reason, "changed_node_ids": changed_node_ids},
            )

    def active_work(self) -> dict[str, Any] | None:
        row = self.connection.execute("SELECT * FROM work_items WHERE status='active'").fetchone()
        return dict(row) if row else None

    def record_parent_obligation(self, child_id: str, obligation: str) -> None:
        parent = self.connection.execute("SELECT parent_id FROM nodes WHERE node_id=?", (child_id,)).fetchone()
        if not parent or not parent["parent_id"]:
            raise StoreError(f"node {child_id} has no parent obligation target")
        with self.transaction() as conn:
            conn.execute(
                """
                INSERT INTO parent_obligations(child_id,parent_id,obligation,status)
                VALUES (?, ?, ?, 'frozen')
                ON CONFLICT(child_id) DO UPDATE SET obligation=excluded.obligation, status='frozen'
                """,
                (child_id, parent["parent_id"], obligation.strip()),
            )

    def record_event(self, event_type: str, entity_id: str, payload: dict[str, Any]) -> None:
        with self.transaction() as conn:
            self._event(conn, event_type, entity_id, None, None, payload)

    def events(self) -> list[dict[str, Any]]:
        return [dict(row) for row in self.connection.execute("SELECT * FROM events ORDER BY event_id")]

    def snapshot(self) -> dict[str, Any]:
        contract_raw = self.get_metadata("contract")
        return {
            "schema_version": STORE_SCHEMA_VERSION,
            "store_path": str(self.path),
            "entry_path": self.get_metadata("entry_path"),
            "document_source_hash": self.get_metadata("document_source_hash"),
            "document_state": self.get_metadata("document_state"),
            "contract": json.loads(contract_raw) if contract_raw else None,
            "active_work": self.active_work(),
            "nodes": self.node_rows(),
            "event_count": self.connection.execute("SELECT COUNT(*) FROM events").fetchone()[0],
        }

    @staticmethod
    def _event(
        conn: sqlite3.Connection,
        event_type: str,
        entity_id: str,
        before_state: str | None,
        after_state: str | None,
        payload: dict[str, Any],
    ) -> None:
        conn.execute(
            "INSERT INTO events(occurred_at,event_type,entity_id,before_state,after_state,payload_json) VALUES (?, ?, ?, ?, ?, ?)",
            (_now(), event_type, entity_id, before_state, after_state, _json(payload)),
        )

# Optional Work Coordination Store

A work coordination store is an operational surface for running one delivery arc with multiple agents: self-contained tasks, dependency edges, claims, and review findings, legible to concurrent workers. [Beans](https://github.com/henriquebastos/beans) is one example. Ariad is repository-local project memory and method guidance. They can coexist only while the authority boundary stays explicit.

A store belongs to the orchestration layer — typically an orchestration skill or runtime — not to the project. Adopting Ariad does not adopt a store. A project may run delivery arcs with a store, with a different coordination surface, or entirely within the session. All three are valid Ariad delivery.

## Authority Boundary

Ariad remains authoritative for a repository's vision, explorations, decisions, design principles, delivery state, and delivery history. Those meanings belong in the repository's focused documents, project-owned external work surfaces, and Git history.

A work coordination store holds the operational state of an active arc: which tasks exist, who claimed them, what blocks what, and what a reviewer told an implementer to fix. It is inspectable operational state in the same sense as the working tree and index — useful while the arc runs, never the durable owner of project meaning. It does not establish current project truth, satisfy verification, or replace [Memory Closure](../method/memory-closure.md).

Do not mirror Ariad's corpus into the store. Task charters may point to Ariad artifacts by repository-relative path and source revision; they must not become a second copy of the story, decision, or specification they implement.

## Behavior Contract

| Store state | Ariad behavior |
| --- | --- |
| Present and in use | Continue the normal Ariad flow. Active work state lives in the store while the arc runs. Lifecycle closure and Memory Closure still promote durable meaning into Ariad owners; a record in the store never satisfies promotion. |
| Absent | Continue the same flow. Coordinate within the session or through another project-chosen surface. Do not request installation or create a substitute store. |
| Installed but unavailable | Ignore store failure for Ariad purposes. Do not block orientation, implementation, validation, closure, history, or context release. Re-establish arc state from Ariad records and Git. |

## Arc Closure

When the arc closes, its store content faces the [Promotion Test](../method/memory-closure.md#promotion-test), and the outcome forks:

- an outcome that changed project truth is promoted into its Ariad owner — worklog milestone, decision, debt item, or exploration;
- a horizontal lesson independently useful outside the repository may go to an optional [personal memory companion](ai-memory.md) with a pointer back;
- everything else — claims, sequencing, superseded task states, fixed review findings — is conversational residue and is discarded with the arc.

After promotion the closed arc's records are prunable without loss. A store that accumulates closed arcs indefinitely becomes an unowned competing history; disposal is part of the contract, not an optimization.

## Review Findings Are Not Project Findings

Three different meanings share the word "finding". Keep them apart by owner and audience, not by renaming:

- a **review finding** in the store is addressed by a reviewer to an implementer within the same arc, and dies with the arc once fixed;
- a project-level discovery — debt to carry, a decision to record, a signal to explore — is never left as a store record; it graduates into its Ariad owner at closure or immediately when it must outlive the arc;
- a horizontal lesson belongs to personal memory under that integration's own boundary.

A review finding that keeps mattering after the arc has, by definition, stopped being a review finding. Promote it; do not let it linger in the store as a substitute for a debt item or decision.

## Out of Scope

Ariad ships no store, CLI invocation, schema, daemon, or availability probe, and names no required store implementation. The safe boundary excludes treating the store as shared project memory, requiring a store for any Ariad work area, syncing store content into the repository automatically, and using store records as delivery history or verification evidence. The repository's own documents, work surfaces, and Git history remain the only durable owners.

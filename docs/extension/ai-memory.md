# Optional Personal Memory: AI Memory

[AI Memory](https://github.com/akitaonrails/ai-memory) is a personal, horizontal memory system. Ariad is repository-local project memory and method guidance. They can coexist only while that authority boundary stays explicit.

## Authority Boundary

Ariad remains authoritative for a repository's vision, explorations, decisions, design principles, tasks, delivery state, and delivery history. Those meanings belong in the repository's focused documents, project-owned external work surfaces, and Git history.

AI Memory may preserve an individual's learning across repositories, machines, clients, and repository-free research. Its recall can suggest a question, connection, or repository pointer. It does not establish current project truth, override project instructions or Navigator direction, satisfy verification, or replace Memory Closure.

Do not mirror Ariad's corpus into AI Memory. A shared database or automatic synchronization would create a competing authority and is outside Ariad's integration boundary.

## Behavior Contract

| AI Memory state | Ariad behavior |
| --- | --- |
| Present and reachable | Continue the normal Ariad flow. Treat recalled material as advisory and verify it against current repository state before acting. Runtime-managed capture may proceed under its own reviewed privacy policy. |
| Absent | Continue the same flow using the installed `using-ariad` skill, project documents, project-owned work surfaces, and Git. Do not request installation or create substitute memory. |
| Installed but unavailable | Ignore capture or recall failure for Ariad purposes. Do not block or weaken orientation, implementation, validation, closure, history, or context release. |

Ariad ships no AI Memory hook, CLI invocation, database, MCP configuration, or availability probe. This is deliberate: fail-open lifecycle behavior belongs to the agent/AI Memory adapter, while Ariad owns the repository method. Any future adapter that invokes AI Memory must handle a missing executable, timeout, nonzero exit, unreachable service, authentication failure, and unsupported or malformed response without changing Ariad's result.

## Compatibility with AI Memory v1.29.0

AI Memory [v1.29.0 lifecycle capture](https://github.com/akitaonrails/ai-memory/blob/v1.29.0/README.md#key-features) is intentionally narrower than a transcript. Its supported adapters retain sanitized and bounded observations such as user prompts and session boundaries; supported tool adapters may retain policy-reduced tool observations. Assistant-final capture is narrowly opt-in for Claude Code rather than general assistant-turn capture. Sanitization is pattern-based and must not be treated as complete data-loss prevention.

The [v1.29.0 support matrix](https://github.com/akitaonrails/ai-memory/blob/v1.29.0/README.md#support-matrix) has no first-class Amp agent kind, installer profile, or Amp-aware capture-policy adapter. An Amp pilot must therefore describe only what its own integration actually captures. A prompt-and-session-boundary adapter must not claim full transcripts, tool capture, or assistant-final capture.

Adding a first-class Amp lifecycle adapter and Amp-specific capture policy belongs in Amp or AI Memory, not Ariad.

## Repository Attribution

AI Memory's [`.ai-memory.toml` marker](https://github.com/akitaonrails/ai-memory/blob/v1.29.0/docs/marker-file.md) can stabilize its workspace and project routing. It is AI Memory configuration, not an Ariad authority marker.

The Ariad adopter does not create or modify `.ai-memory.toml`. An operator or project may add one deliberately after reviewing routing, privacy, and capture policy. If committed, record it as an explicit integration choice under project constraints and environment. Its presence does not make AI Memory shared project memory, and changing it does not move existing AI Memory content automatically.

## Provenance Back to Ariad

AI Memory v1.29.0 has no first-class typed provenance record for external repository artifacts. When a horizontal lesson usefully points back to Ariad, include a compact conventional pointer:

```text
repository: <canonical repository identity>
ariad_artifact: <repository-relative path or stable ID>
source_revision: <Git commit>
```

The personal-memory item should contain only the independently useful horizontal lesson and this pointer, not a copy of the authoritative artifact. On recall, resolve the repository, read the artifact at the current revision, compare the recorded source revision when staleness matters, and follow current project truth.

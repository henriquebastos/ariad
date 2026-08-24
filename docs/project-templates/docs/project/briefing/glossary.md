# Glossary

This is the current owner for accepted project-specific domain language whose ambiguity affects reasoning, behavior, boundaries, validation, or product meaning. It is not a history file, worklog, specification replacement, or decision ledger.

Keep tentative terminology in `docs/project/exploration/`. Add or redefine canonical terminology here only after Navigator acceptance, and update this glossary in the same work cycle as accepted changes in code, specifications, or project documentation. Surface conflicts among those sources instead of silently choosing one.

Store each definition once. Link here from briefing, specifications, decisions, and work records; link from an entry to a detailed owning specification when one exists. Let Git preserve ordinary definition history. Use a decision record only when consequential terminology rationale must remain independently discoverable.

## Entry form

Use the canonical term as the heading. Include the definition and both boundaries. Add the other lines only when relevant; remove unused lines rather than leaving empty fields.

```markdown
## Canonical term

Direct definition.

- Use when: boundary where this term applies.
- Do not use for: nearby concept this term excludes.
- Avoid: competing term, when naming it prevents ambiguity.
- Example: concrete example or counterexample that clarifies the boundary.
- Detail: [Owning specification](../../specifications/example.md)
```

# Designing MCP tools

- **Name tools as verb_object** (`get_order`, `search_policies`, `create_return_label`). The model picks tools by name and description first.
- **Descriptions say when to use the tool and when not to,** and what the important parameters mean. One or two sentences.
- **Bound every input:** string length, enums for fixed choices, numeric ranges, page size limits. Reject before calling the system.
- **Split read and write.** Reads can be broad; writes are narrow, require confirmation and are idempotent (accept a client request ID).
- **Return structured, small results** with stable IDs. Include a `next_page` token rather than everything.
- **Make errors actionable** for the model: what was wrong and what to try.
- **Authenticate as the user** where the system allows delegated access; use a service account only with a written reason and minimal scopes.
- **Log every call** with tool name, caller, duration and outcome, without logging sensitive arguments.
- **Version the server** and keep a changelog; tool changes can change agent behaviour.

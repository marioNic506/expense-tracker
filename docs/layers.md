# Layer diagram

Dependencies point inward only.

```mermaid
flowchart TB
  I["infrastructure: CLI, SQLite repository, composition root"] --> A["adapters: controller, presenters, in-memory repository"]
  A --> U["application: use cases, DTOs, repository interface"]
  U --> D["domain: entities and business rules"]
```

# Architecture

## Pipeline

```mermaid
flowchart TD
    A["Input"] --> B["Detection"]
    B --> C["Parser"]
    C --> D["Extraction"]
    D --> E["Normalization"]
    E --> F["Validation"]
    F --> G["Simulation"]
    G --> H["Audit"]
    H --> I["Report"]
```

## Components

- Input layer: receives synthetic message data.
- Detection layer: identifies supported message format.
- Parser layer: parses message syntax.
- Extraction layer: extracts candidate data.
- Normalization layer: produces internal representation.
- Validation layer: performs basic checks.
- Simulation layer: simulates processing.
- Audit layer: records local events.
- Report layer: presents results.

## Sequence

```mermaid
sequenceDiagram
    participant I as Input
    participant P as Parser
    participant N as Normalizer
    participant V as Validator
    participant S as Simulator
    participant A as Audit

    I->>P: Synthetic message
    P->>N: Extracted values
    N->>V: Normalized object
    V->>S: Validation status
    S->>A: Simulation event
    A-->>I: Result
```

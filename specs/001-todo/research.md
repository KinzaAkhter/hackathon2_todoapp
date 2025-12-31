# Research Summary: In-Memory CLI Todo Application

**Date**: 2025-12-31  
**Feature**: 001-todo

## Decisions and Rationale

### 1. CLI Framework Decision
- **Decision**: Use Python's built-in input()/print() functions instead of typer
- **Rationale**: The constitution emphasizes minimal dependencies and allows typer only if it "significantly improves CLI polish". For a basic console application, the standard input/output functions are sufficient and align with the minimal dependencies constraint.
- **Alternatives considered**: 
  - typer: More polished but adds dependency
  - click: Similar to typer but also adds dependency

### 2. Command Parsing Approach
- **Decision**: Use simple string splitting and conditional logic
- **Rationale**: Avoids external dependencies while providing the required functionality. The commands are simple enough that a full parsing library is unnecessary.
- **Alternatives considered**:
  - argparse: More complex than needed for this use case
  - Regular expressions: Overkill for simple command parsing

### 3. Data Storage Implementation
- **Decision**: Use a simple list of Task objects in memory
- **Rationale**: Aligns with the specification requirement for in-memory storage only, with no persistent storage.
- **Alternatives considered**: 
  - Dictionary with ID as key: More complex than needed
  - Custom data structure: Unnecessary complexity

### 4. ID Management
- **Decision**: Auto-incrementing integer starting at 1, managed by TodoManager
- **Rationale**: Matches the specification requirement for auto-incrementing IDs starting from 1.
- **Alternatives considered**: 
  - UUIDs: Not required by specification and more complex
  - Random IDs: Would not be sequential as specified

### 5. Output Formatting
- **Decision**: Use string formatting to create a table-like display
- **Rationale**: Achieves the required visual presentation without external dependencies.
- **Alternatives considered**:
  - tabulate library: Would add an external dependency
  - Custom table class: Unnecessary complexity for this use case
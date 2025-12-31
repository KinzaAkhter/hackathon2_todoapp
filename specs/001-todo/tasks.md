---

description: "Task list for In-Memory CLI Todo Application"
---

# Tasks: In-Memory CLI Todo Application

**Input**: Design documents from `/specs/001-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The example tests below are included as the specification requires comprehensive unit tests covering core functionality.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan with src/evolution_todo/ directory
- [X] T002 Create pyproject.toml with UV configuration and a 'start' script that runs src/evolution_todo/main.py
- [X] T003 [P] Create the src/evolution_todo directory with an empty __init__.py file
- [X] T004 [P] Create the tests directory with an empty __init__.py file

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 Implement the Task dataclass in src/evolution_todo/models.py with id, title, description, and completed attributes
- [X] T006 Add validation methods to the Task class to ensure title is not empty
- [X] T007 Implement the TodoManager class in src/evolution_todo/todo_manager.py with an empty task list and auto-incrementing ID counter
- [X] T008 Add comprehensive docstrings to all modules, classes, and functions
- [X] T009 Add type hints to all function signatures and variable declarations

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks with a required title and optional description so that they can keep track of things they need to do.

**Independent Test**: Can be fully tested by adding a task and verifying it appears in the task list.

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T010 [P] [US1] Write tests for adding tasks with title and optional description in tests/test_todo.py
- [X] T011 [P] [US1] Write tests for validation when adding tasks without title in tests/test_todo.py

### Implementation for User Story 1

- [X] T012 [US1] Add the add_task method to TodoManager that creates and stores a new task
- [X] T013 [US1] Implement the CLI command parsing in main.py to handle add command
- [X] T014 [US1] Connect the add CLI command to the add_task method in TodoManager
- [X] T015 [US1] Add error handling for invalid add commands in main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - List Tasks (Priority: P1)

**Goal**: Enable users to view all their tasks so that they can see what they need to do and track their progress.

**Independent Test**: Can be fully tested by adding tasks and then listing them to verify they appear correctly.

### Tests for User Story 2

- [X] T016 [P] [US2] Write tests for listing tasks with proper formatting in tests/test_todo.py
- [X] T017 [P] [US2] Write tests for listing when no tasks exist in tests/test_todo.py

### Implementation for User Story 2

- [X] T018 [P] [US2] Add the list_tasks method to TodoManager that returns all tasks
- [X] T019 [US2] Implement the CLI command parsing in main.py to handle list command
- [X] T020 [US2] Format the task list output as a readable table in the list command
- [X] T021 [US2] Connect the list CLI command to the list_tasks method in TodoManager
- [X] T022 [US2] Add error handling for invalid list commands in main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task (Priority: P2)

**Goal**: Enable users to update existing tasks so that they can modify titles or descriptions as needed.

**Independent Test**: Can be fully tested by adding a task, updating it, and verifying the changes are reflected.

### Tests for User Story 3

- [X] T023 [P] [US3] Write tests for updating tasks by ID in tests/test_todo.py
- [X] T024 [P] [US3] Write tests for handling invalid IDs during update in tests/test_todo.py

### Implementation for User Story 3

- [X] T025 [P] [US3] Add the update_task method to TodoManager that modifies an existing task's title or description
- [X] T026 [US3] Implement the CLI command parsing in main.py to handle update command
- [X] T027 [US3] Connect the update CLI command to the update_task method in TodoManager
- [X] T028 [US3] Add error handling for invalid update commands in main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Enable users to delete tasks so that they can remove items they no longer need to track.

**Independent Test**: Can be fully tested by adding tasks, deleting one, and verifying it no longer appears in the list.

### Tests for User Story 4

- [X] T029 [P] [US4] Write tests for deleting tasks by ID in tests/test_todo.py
- [X] T030 [P] [US4] Write tests for handling invalid IDs during deletion in tests/test_todo.py

### Implementation for User Story 4

- [X] T031 [P] [US4] Add the delete_task method to TodoManager that removes a task by ID
- [X] T032 [US4] Implement the CLI command parsing in main.py to handle delete command
- [X] T033 [US4] Connect the delete CLI command to the delete_task method in TodoManager
- [X] T034 [US4] Add error handling for invalid delete commands in main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Enable users to mark tasks as complete or incomplete so that they can track their progress.

**Independent Test**: Can be fully tested by adding a task, marking it complete, and verifying its status changes.

### Tests for User Story 5

- [X] T035 [P] [US5] Write tests for marking tasks complete/incomplete by ID in tests/test_todo.py
- [X] T036 [P] [US5] Write tests for handling invalid IDs during status changes in tests/test_todo.py

### Implementation for User Story 5

- [X] T037 [P] [US5] Add the mark_complete and mark_incomplete methods to TodoManager that change task status
- [X] T038 [US5] Implement the CLI command parsing in main.py to handle complete command
- [X] T039 [US5] Implement the CLI command parsing in main.py to handle incomplete command
- [X] T040 [US5] Connect the complete/incomplete CLI commands to the appropriate methods in TodoManager
- [X] T041 [US5] Add error handling for invalid complete/incomplete commands in main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T042 [P] Implement case-insensitive command processing in main.py
- [X] T043 [P] Add comprehensive docstrings to all modules, classes, and functions (if not already done)
- [X] T044 [P] Add type hints to all function signatures and variable declarations (if not already done)
- [X] T045 [P] Create the test_todo.py file with pytest unit tests (if not already done)
- [X] T046 [P] Run all tests to verify functionality and achieve at least 80% coverage
- [X] T047 [P] Create help command functionality in main.py
- [X] T048 [P] Create quit/exit command functionality in main.py
- [X] T049 [P] Implement the main application loop that continuously prompts for user input
- [X] T050 [P] Add comprehensive error handling for all commands in main.py

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
T010 [P] [US1] Write tests for adding tasks with title and optional description in tests/test_todo.py
T011 [P] [US1] Write tests for validation when adding tasks without title in tests/test_todo.py

# Launch implementation tasks for User Story 1:
T012 [US1] Add the add_task method to TodoManager that creates and stores a new task
T013 [US1] Implement the CLI command parsing in main.py to handle add command
T014 [US1] Connect the add CLI command to the add_task method in TodoManager
T015 [US1] Add error handling for invalid add commands in main.py
```

---

## Implementation Strategy

### MVP First (User Stories 1 & 2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Task)
4. Complete Phase 4: User Story 2 (List Tasks)
5. **STOP and VALIDATE**: Test User Stories 1 and 2 independently
6. Run tests to ensure 80%+ coverage for these core features
7. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Stories 1 & 2 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 3 → Test independently → Deploy/Demo
4. Add User Story 4 → Test independently → Deploy/Demo
5. Add User Story 5 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
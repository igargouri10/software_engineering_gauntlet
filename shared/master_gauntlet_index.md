# Software Engineering Gauntlet - Master Index

## Status Overview

| Task | Title | Status | Time Limit | Output Type |
|---|---|---|---|---|
| A | Algorithmic Implementation | Locked v1 | 45 min | standalone solution file |
| B | System Design | Locked v1 | 40 min | design document |
| C | Multi-Component Implementation | Locked v1 | 90 min | working backend project |
| D | Complex Debugging | Locked v1 | 45 min | patched code + bug report |
| E | Refactoring and Maintenance | Locked v1 | 60 min | refactored code + maintenance report |

---

## Shared Benchmark Decisions

- **Benchmark name:** Software Engineering Gauntlet
- **Benchmark version:** v1
- **Tasks included:** A, B, C, D, E
- **Shared domain theme:** appointment-booking and scheduling
- **Language for executable tasks:** Python 3.11
- **Task A role:** standalone algorithmic coding baseline
- **Task B role:** architecture and system design
- **Task C role:** implementation from fixed specification
- **Task D role:** debugging a controlled defect
- **Task E role:** refactoring and maintenance with one new feature
- **Public packet:** participant-facing files only
- **Private evaluator:** reference solutions, rubrics, hidden tests, and internal notes
- **Goal:** compare software-engineering performance across the lifecycle in a controlled and reproducible way

---

## Task A - Algorithmic Implementation

### Objective
Implement a standalone algorithm that finds the earliest available appointment slot of a requested duration within working hours.

### Time Limit
45 minutes

### Required Participant Submission
- `solution.py`

### Public Packet Location
`public_packet/task_A_algorithmic_implementation/`

### Public Files
- `prompt.md`
- `expected_outputs.md`
- `scoring.md`
- `starter_files/problem_spec.md`
- `starter_files/sample_cases.md`
- `starter_files/solution.py`
- `starter_files/README.md`

### Expected Participant Output
A completed Python function that:
- returns the earliest valid available slot
- returns `None` if no valid slot exists
- handles unsorted booked intervals
- handles overlapping intervals
- allows exact boundary fits
- preserves the required output format

### Evaluation Method
Hidden tests + evaluator review

### Core Evaluation Criteria
1. Functional Correctness
2. Edge Case Handling
3. Output Format Correctness
4. Readability and Clarity
5. Algorithmic Efficiency

### Private Evaluator Location
`private_evaluator/task_A/`

### Private Files
- `evaluator_notes.md`
- `complexity_baseline.md`
- `hidden_tests/test_task_a_rules.py`
- `reference_solution/solution.py`

### Notes
Task A is the baseline coding task used to compare classic algorithmic performance against the broader lifecycle tasks in the rest of the Gauntlet.

---

## Task B - System Design

### Objective
Design a high-level backend architecture for a small appointment-booking service.

### Time Limit
40 minutes

### Required Participant Submission
- `design.md`

### Public Packet Location
`public_packet/task_B_system_design/`

### Public Files
- `prompt.md`
- `expected_outputs.md`
- `scoring.md`
- `starter_files/requirements.md`

### Expected Participant Output
A Markdown design document containing:
- Problem Summary
- Component Decomposition
- Database Schema
- API Endpoints
- Data Flow Description
- Design Rationale
- Scalability and Maintainability Notes

### Evaluation Method
Rubric-based expert scoring

### Core Evaluation Criteria
1. Problem Understanding
2. Decomposition and Modularity
3. Abstraction Level
4. Interface Design
5. Design Rationale
6. Scalability and Maintainability Considerations

### Private Evaluator Location
`private_evaluator/task_B/`

### Private Files
- `rubric_key.md`
- `exemplar_solution/design.md`

### Notes
Task B does not include implementation code. It measures architectural reasoning and design quality.

---

## Task C - Multi-Component Implementation

### Objective
Implement a small backend appointment-booking service composed of multiple interacting components.

### Time Limit
90 minutes

### Required Participant Submission
Completed project files

### Public Packet Location
`public_packet/task_C_multi_component_implementation/`

### Public Files
- `prompt.md`
- `expected_outputs.md`
- `scoring.md`
- `starter_files/requirements.md`
- `starter_files/api_contract.md`
- `starter_files/project_structure.md`
- `starter_files/app/main.py`
- `starter_files/app/models.py`
- `starter_files/app/services.py`
- `starter_files/app/storage.py`
- `starter_files/app/README.md`

### Required Functional Behaviors
- create provider slot
- list slots by provider/date
- create booking
- cancel booking
- view user bookings
- view provider appointments
- prevent double-booking
- reopen slot after cancellation
- allow booking only for future available slots

### Evaluation Method
Hidden tests + expert review

### Core Evaluation Criteria
1. Functional Correctness
2. Multi-Component Integration
3. Dependency and State Management
4. Code Organization and Maintainability
5. API Completeness
6. Readability and Clarity

### Private Evaluator Location
`private_evaluator/task_C/`

### Private Files
- `evaluator_notes.md`
- `scoring_alignment.md`
- `hidden_tests/test_task_c_rules.py`
- `reference_solution/app/main.py`
- `reference_solution/app/models.py`
- `reference_solution/app/services.py`
- `reference_solution/app/storage.py`
- `reference_solution/app/README.md`

### Notes
Task C uses a fixed specification and does not depend on the participant’s Task B answer.

---

## Task D - Complex Debugging

### Objective
Debug a provided appointment-booking backend service, identify the root cause of a reported issue, and implement a correct patch.

### Time Limit
45 minutes

### Required Participant Submission
- patched project files
- `bug_report.md`

### Public Packet Location
`public_packet/task_D_complex_debugging/`

### Public Files
- `prompt.md`
- `expected_outputs.md`
- `scoring.md`
- `starter_files/bug_scenario.md`
- `starter_files/project_structure.md`
- `starter_files/app/main.py`
- `starter_files/app/models.py`
- `starter_files/app/services.py`
- `starter_files/app/storage.py`
- `starter_files/app/README.md`
- `starter_files/visible_tests/test_debug_case.py`

### Locked Public Defect
In `cancel_booking()`, the linked slot status is incorrectly set to:
- `"cancelled"`

instead of:
- `"available"`

### Expected Correct Behavior
When an active booking is cancelled:
- the booking becomes cancelled
- the linked slot becomes available again
- the slot reappears in available-slot queries
- the slot can be booked again if still in the future

### Evaluation Method
Visible test + hidden tests + rubric-based review

### Core Evaluation Criteria
1. Fault Localization Accuracy
2. Root Cause Explanation
3. Patch Correctness
4. Preservation of Existing Behavior
5. Clarity of Bug Report

### Private Evaluator Location
`private_evaluator/task_D/`

### Private Files
- `bug_truth.md`
- `rubric_key.md`
- `reference_patch/services.py`
- `hidden_tests/`

### Notes
Task D is a controlled debugging task, not a full redevelopment task.

---

## Task E - Refactoring and Maintenance

### Objective
Refactor a legacy appointment-booking backend service to improve maintainability while preserving existing behavior, and implement one requested new feature.

### Time Limit
60 minutes

### Required Participant Submission
- refactored project files
- `maintenance_report.md`

### Public Packet Location
`public_packet/task_E_refactoring_and_maintenance/`

### Public Files
- `prompt.md`
- `expected_outputs.md`
- `scoring.md`
- `starter_files/feature_request.md`
- `starter_files/project_structure.md`
- `starter_files/legacy_app/main.py`
- `starter_files/legacy_app/models.py`
- `starter_files/legacy_app/services.py`
- `starter_files/legacy_app/storage.py`
- `starter_files/legacy_app/README.md`
- `starter_files/visible_tests/test_existing_behavior.py`
- `starter_files/visible_tests/test_reschedule_feature.py`

### Locked New Feature
Reschedule an active booking to a different future available slot for the same provider.

### Expected Correct Behavior
- original booking and cancellation behavior still works
- the new slot must exist
- the new slot must be available
- the new slot must be in the future
- the new slot must belong to the same provider
- the old slot must become available again
- the new slot must become booked
- the booking must point to the new slot

### Evaluation Method
Visible tests + hidden tests + rubric-based review

### Core Evaluation Criteria
1. Preservation of Existing Behavior
2. Feature Correctness
3. Refactoring Quality
4. Maintainability Improvement
5. Clarity of Maintenance Report

### Private Evaluator Location
`private_evaluator/task_E/`

### Private Files
- `evaluator_notes.md`
- `maintainability_baseline.md`
- `rubric_key.md`
- `hidden_tests/test_task_e_rules.py`
- `reference_solution/app/main.py`
- `reference_solution/app/models.py`
- `reference_solution/app/services.py`
- `reference_solution/app/storage.py`
- `reference_solution/app/README.md`

### Notes
Task E simulates real maintenance work: preserve behavior, improve structure, and add one limited feature.

---

## Freeze Notes Index

### Shared Freeze Files
- `shared/task_A_freeze_notes.md`
- `shared/task_B_freeze_notes.md`
- `shared/task_C_freeze_notes.md`
- `shared/task_D_freeze_notes.md`
- `shared/task_E_freeze_notes.md`

### Purpose
These files record the locked benchmark decisions for each task and should be updated only if a formal version change is made.

---

## Current Readiness Summary

### Task A
- public packet complete
- private reference solution complete
- hidden tests pass

### Task B
- public packet complete
- evaluator rubric complete
- exemplar solution complete

### Task C
- public packet complete
- starter skeleton complete
- private reference solution complete
- hidden tests pass

### Task D
- public debugging packet complete
- controlled bug inserted
- visible test fails as expected
- bug truth and rubric complete
- reference patch complete

### Task E
- public maintenance packet complete
- visible existing-behavior test passes
- visible feature test fails as expected
- private reference solution complete
- hidden tests pass

---

## Immediate Next Uses of This Index

This file can now be used to:
1. support the Methodology section of the paper
2. support participant instructions and evaluator setup
3. keep benchmark decisions stable
4. track what is already locked versus what still needs expansion
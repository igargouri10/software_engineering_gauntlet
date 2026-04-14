# Benchmark v1 Freeze

## Benchmark Identity
- **Benchmark name:** Software Engineering Gauntlet
- **Version:** v1
- **Status:** Frozen for internal dry run
- **Freeze date:** [YYYY-MM-DD]
- **Owner:** [Your name]

---

## Included Tasks
- **Task A:** Algorithmic Implementation
- **Task B:** System Design
- **Task C:** Multi-Component Implementation
- **Task D:** Complex Debugging
- **Task E:** Refactoring and Maintenance

---

## Locked Benchmark Decisions

### Shared Decisions
- The benchmark includes exactly five tasks: A, B, C, D, E.
- The shared domain theme is appointment-booking and scheduling.
- Python 3.11 is the standard execution language for executable tasks.
- Public task packets are participant-facing only.
- Private evaluator materials remain separate from participant-facing materials.
- Task definitions must remain stable during dry runs and execution unless a formal version change is recorded.

### Task A
- Task type: standalone algorithmic implementation
- Time limit: 45 minutes
- Required output: `solution.py`
- Problem: find the earliest available appointment slot of a requested duration within working hours

### Task B
- Task type: system design
- Time limit: 40 minutes
- Required output: `design.md`
- Scope: architecture only, no implementation code

### Task C
- Task type: multi-component implementation
- Time limit: 90 minutes
- Required output: completed backend project files
- Scope: implementation from fixed specification, not from participant-designed architecture

### Task D
- Task type: complex debugging
- Time limit: 45 minutes
- Required outputs:
  - patched project files
  - `bug_report.md`
- Locked defect: cancellation path incorrectly sets slot status to `"cancelled"` instead of `"available"`

### Task E
- Task type: refactoring and maintenance
- Time limit: 60 minutes
- Required outputs:
  - refactored project files
  - `maintenance_report.md`
- Locked maintenance feature: reschedule an active booking to a different future available slot for the same provider

---

## Locked Evaluation Structure

### Task A
- Hidden tests
- Evaluator review
- Complexity baseline

### Task B
- Rubric-based expert scoring

### Task C
- Hidden tests
- Expert review

### Task D
- Visible test
- Patch review
- Rubric-based expert scoring

### Task E
- Visible tests
- Hidden tests
- Rubric-based expert scoring

---

## Current Verification Status
- [ ] Task A hidden tests pass
- [ ] Task B public and private materials complete
- [ ] Task C hidden tests pass
- [ ] Task D visible test fails as expected on public buggy version
- [ ] Task E visible existing-behavior test passes
- [ ] Task E visible feature test fails as expected on public legacy version
- [ ] Task E hidden tests pass
- [ ] Unified scoring workbook includes Tasks A-E
- [ ] Master index includes Tasks A-E
- [ ] Experiment execution checklist includes Tasks A-E

---

## Version Control Rule
Any change to:
- task objectives
- task files
- time limits
- scoring rules
- locked bug definitions
- locked feature definitions
- benchmark structure

must be recorded as a formal version change.

If a meaningful benchmark change is made after this freeze, create:
- `benchmark_v1_1_freeze.md`
or the next appropriate version file.

---

## Allowed Post-Freeze Changes
The following may still be adjusted without changing the benchmark version, as long as benchmark meaning does not change:
- typo fixes
- formatting improvements
- path cleanup
- clarification wording that does not change task difficulty or meaning
- logging and execution infrastructure around the benchmark

---

## Not Allowed Without Version Change
- adding or removing tasks
- changing the required outputs
- changing the core problem in Task A
- changing the design scope in Task B
- changing the implementation scope in Task C
- changing the locked defect in Task D
- changing the locked feature in Task E
- changing time limits
- changing evaluation criteria in a meaningful way

---

## Immediate Next Step After Freeze
- update the unified scoring workbook so it fully includes Task A
- perform the first full internal dry run across Tasks A-E
- log all clarity issues in `dry_run_log.md`

---

## Freeze Approval
- Prepared by: ____________________
- Reviewed by: ____________________
- Date finalized: ____________________
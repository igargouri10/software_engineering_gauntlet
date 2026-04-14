# Per-Task Dry Run Checklist

## Purpose
This checklist is used during the internal dry run to verify that each public task packet is understandable, fair, executable, and consistent.

---

# Task A - Algorithmic Implementation

## Packet Clarity
- [ ] The objective is immediately understandable
- [ ] The function signature is clearly defined
- [ ] The return format is clearly defined
- [ ] The problem statement is concrete and not ambiguous
- [ ] The sample cases support understanding of the task

## Execution Check
- [ ] A participant can tell exactly what file must be edited
- [ ] A participant can tell exactly what must be submitted
- [ ] The task can be attempted using only the public packet
- [ ] The edge cases are implied well enough to avoid confusion
- [ ] The task feels realistic for 45 minutes

## Fairness Check
- [ ] The task is algorithmic, not architectural
- [ ] The task does not accidentally depend on external assumptions
- [ ] The public materials do not reveal the hidden solution
- [ ] The task difficulty is appropriate for a baseline coding task

## Dry Run Output Check
- [ ] I was able to draft a participant-style solution
- [ ] I did not need private evaluator materials to understand the task
- [ ] I know what minor clarity fixes, if any, are needed

---

# Task B - System Design

## Packet Clarity
- [ ] The design objective is immediately understandable
- [ ] The system requirements are concrete enough to design from
- [ ] The required sections of `design.md` are clearly stated
- [ ] The no-code rule is clearly stated
- [ ] The deliverable format is clear

## Execution Check
- [ ] A participant can begin without asking follow-up questions
- [ ] The system scope feels appropriately bounded
- [ ] The expected design depth is understandable
- [ ] The task can be attempted using only the public packet
- [ ] The task feels realistic for 40 minutes

## Fairness Check
- [ ] The requirements are neither too vague nor too over-specified
- [ ] Different participants would likely interpret the task similarly
- [ ] The task measures design reasoning rather than coding skill
- [ ] The public packet does not accidentally force one overly narrow design

## Dry Run Output Check
- [ ] I was able to draft a participant-style design outline
- [ ] I did not need private evaluator materials to understand the task
- [ ] I know what minor clarity fixes, if any, are needed

---

# Task C - Multi-Component Implementation

## Packet Clarity
- [ ] The implementation objective is immediately understandable
- [ ] The required behaviors are clearly stated
- [ ] The API contract is clear
- [ ] The starter project structure is understandable
- [ ] The submission expectations are clear

## Execution Check
- [ ] A participant can tell what is already provided
- [ ] A participant can tell what still needs to be implemented
- [ ] The responsibilities of `main.py`, `models.py`, `services.py`, and `storage.py` are understandable
- [ ] The task can be attempted using only the public packet
- [ ] The task feels realistic for 90 minutes

## Fairness Check
- [ ] The starter skeleton helps but does not give away the answer
- [ ] The task does not depend on Task B output
- [ ] The public files are internally consistent
- [ ] The implementation scope is large enough to be meaningful but not too large to be unfair

## Dry Run Output Check
- [ ] I was able to sketch a participant-style implementation path
- [ ] I did not need private evaluator materials to understand the task
- [ ] I know what minor clarity fixes, if any, are needed

---

# Task D - Complex Debugging

## Packet Clarity
- [ ] The debugging objective is immediately understandable
- [ ] The bug scenario is clear
- [ ] The expected outputs are clear
- [ ] The bug report requirement is clearly stated
- [ ] The public files make it obvious where to start

## Execution Check
- [ ] The visible test runs correctly
- [ ] The visible failure is informative but not too revealing
- [ ] The bug is discoverable through inspection and testing
- [ ] The expected patch scope is appropriately limited
- [ ] The task feels realistic for 45 minutes

## Fairness Check
- [ ] The codebase is not broken in too many places
- [ ] The intended bug is the main issue a participant will find
- [ ] The task rewards debugging, not full rewriting
- [ ] The public packet does not accidentally expose the private answer key

## Dry Run Output Check
- [ ] I was able to identify the likely defect as a participant
- [ ] I was able to sketch or apply a participant-style patch
- [ ] I was able to draft a participant-style bug report
- [ ] I know what minor clarity fixes, if any, are needed

---

# Task E - Refactoring and Maintenance

## Packet Clarity
- [ ] The maintenance objective is immediately understandable
- [ ] The feature request is clear
- [ ] The maintenance report requirement is clear
- [ ] The distinction between preserving behavior and adding a feature is clear
- [ ] The public legacy code feels intentional rather than random

## Execution Check
- [ ] The visible existing-behavior test runs correctly
- [ ] The visible feature test clearly exposes the missing feature
- [ ] A participant can identify maintainability problems from the code
- [ ] A participant can tell what the requested new feature should do
- [ ] The task feels realistic for 60 minutes

## Fairness Check
- [ ] The legacy code is messy enough to require maintenance judgment
- [ ] The task does not require a full rewrite
- [ ] The feature scope is small and controlled
- [ ] The public packet does not accidentally expose the full private solution

## Dry Run Output Check
- [ ] I was able to sketch a participant-style refactor plan
- [ ] I was able to understand how to add the requested feature
- [ ] I was able to draft a participant-style maintenance report
- [ ] I know what minor clarity fixes, if any, are needed

---

# Benchmark-Level Dry Run Check

## Consistency Across Tasks
- [ ] File naming is consistent across tasks
- [ ] Public vs private separation is consistent
- [ ] Time limits are clearly stated in every task
- [ ] Deliverables are clearly stated in every task
- [ ] Task difficulty progression feels reasonable
- [ ] The benchmark feels coherent as one study rather than five unrelated tasks

## Final Decision
- [ ] Ready for small clarity fixes only
- [ ] Ready for participant instruction sheet creation
- [ ] Ready for fixed LLM prompt template creation
- [ ] Ready for pilot run
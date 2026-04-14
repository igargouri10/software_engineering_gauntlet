# Experiment Execution Checklist

## Purpose
This checklist is used to transition the Software Engineering Gauntlet from benchmark construction to actual study execution.

---

## Phase 1 - Benchmark Readiness Check

### Shared Setup
- [ ] Confirm `master_gauntlet_index.md` is complete and up to date
- [ ] Confirm all freeze notes exist:
  - [ ] `task_A_freeze_notes.md`
  - [ ] `task_B_freeze_notes.md`
  - [ ] `task_C_freeze_notes.md`
  - [ ] `task_D_freeze_notes.md`
  - [ ] `task_E_freeze_notes.md`
- [ ] Confirm Python 3.11 is the standard execution version
- [ ] Confirm the project virtual environment is working
- [ ] Confirm task folder names and file locations are stable
- [ ] Confirm benchmark version is recorded as v1

### Task A Readiness
- [ ] Public packet exists and is complete
- [ ] Starter files exist and are complete
- [ ] Private reference solution exists
- [ ] Hidden tests pass successfully
- [ ] Submission format is clearly defined

### Task B Readiness
- [ ] Public packet exists and is complete
- [ ] Private rubric exists
- [ ] Exemplar solution exists
- [ ] Submission format is clearly defined

### Task C Readiness
- [ ] Public packet exists and is complete
- [ ] Starter skeleton exists
- [ ] Private reference solution exists
- [ ] Hidden tests pass successfully

### Task D Readiness
- [ ] Public debugging packet exists and is complete
- [ ] Controlled bug is present in the public version
- [ ] Visible test fails as expected on the buggy version
- [ ] Private bug truth exists
- [ ] Private reference patch exists

### Task E Readiness
- [ ] Public maintenance packet exists and is complete
- [ ] Visible existing-behavior test passes
- [ ] Visible new-feature test fails as expected on the public legacy version
- [ ] Private reference solution exists
- [ ] Hidden tests pass successfully

---

## Phase 2 - Evaluation Preparation

### Rubrics and Scoring
- [ ] Confirm Task A evaluator guidance and complexity baseline are final
- [ ] Confirm Task B rubric is final
- [ ] Confirm Task D rubric is final
- [ ] Confirm Task E rubric is final
- [ ] Confirm Task C scoring alignment is final
- [ ] Decide how total scores will be recorded across tasks
- [ ] Create one unified score sheet for all participants and LLM runs

### Evaluator Materials
- [ ] Prepare evaluator-only access to private solutions
- [ ] Prepare evaluator-only access to hidden tests
- [ ] Prepare a clean grading workflow for each task
- [ ] Decide how rubric disagreements will be handled
- [ ] Decide how final reconciled scores will be recorded

### Output Logging
- [ ] Create a folder for participant submissions
- [ ] Create a folder for LLM outputs
- [ ] Create a folder for scored results
- [ ] Create a folder for notes on unusual cases or failures

---

## Phase 3 - Participant Execution Setup

### Human Participant Packet
- [ ] Confirm the final participant instructions are written
- [ ] Confirm allowed and prohibited tools are stated clearly
- [ ] Confirm time limits are stated clearly
- [ ] Confirm submission naming conventions are defined
- [ ] Confirm each task has the correct public files only
- [ ] Confirm no evaluator-only file is exposed to participants

### LLM Execution Setup
- [ ] Confirm the model is fixed
- [ ] Confirm the prompt format is fixed
- [ ] Confirm temperature and settings are fixed
- [ ] Confirm no external tools or retrieval are used
- [ ] Confirm LLM outputs will be saved in a structured format
- [ ] Confirm each task is run under the same instructions as the human condition where appropriate

### Timing and Sessions
- [ ] Confirm whether tasks are run in one session or multiple sessions
- [ ] Confirm timing procedure for human participants
- [ ] Confirm timing procedure for the LLM condition
- [ ] Confirm how interrupted or invalid runs will be handled

---

## Phase 4 - Submission and File Control

### Submission Handling
- [ ] Define where Task A submissions will be saved
- [ ] Define where Task B submissions will be saved
- [ ] Define where Task C submissions will be saved
- [ ] Define where Task D submissions will be saved
- [ ] Define where Task E submissions will be saved
- [ ] Confirm each submission is linked to the correct participant or LLM run ID
- [ ] Confirm raw outputs are preserved without modification

### Naming Convention
- [ ] Use a consistent naming format for all submissions
- [ ] Use a consistent naming format for all evaluator outputs
- [ ] Use a consistent naming format for all scoring files

### Version Control
- [ ] Tag the current benchmark as version 1
- [ ] Avoid changing task definitions during execution
- [ ] If anything changes, log it as a formal version change

---

## Phase 5 - Testing Before Live Execution

### Public Packet Verification
- [ ] Open each public task folder and verify files manually
- [ ] Confirm Task A instructions are readable
- [ ] Confirm Task A starter files open correctly
- [ ] Confirm Task B instructions are readable
- [ ] Confirm Task C starter files open correctly
- [ ] Confirm Task D visible test exposes the intended bug
- [ ] Confirm Task E visible tests reflect the intended maintenance gap

### Private Evaluator Verification
- [ ] Confirm Task A hidden tests pass on the private reference solution
- [ ] Confirm Task C hidden tests pass on the private reference solution
- [ ] Confirm Task E hidden tests pass on the private reference solution
- [ ] Confirm Task D reference patch is correct
- [ ] Confirm evaluator rubrics match the public scoring summaries
- [ ] Confirm evaluator-only materials are stored separately from public materials

### Dry Run
- [ ] Perform one internal dry run for Task A
- [ ] Perform one internal dry run for Task B
- [ ] Perform one internal dry run for Task C
- [ ] Perform one internal dry run for Task D
- [ ] Perform one internal dry run for Task E
- [ ] Record any ambiguity, missing instruction, or confusing artifact
- [ ] Fix only genuine clarity issues, not benchmark difficulty

---

## Phase 6 - Data Collection Plan

### Human Condition
- [ ] Define participant IDs
- [ ] Define how consent or participation approval will be handled
- [ ] Define how submission times will be recorded
- [ ] Define how incomplete submissions will be handled
- [ ] Define how invalid submissions will be handled

### LLM Condition
- [ ] Define run IDs
- [ ] Record the exact model name
- [ ] Record all prompt templates used
- [ ] Record exact execution settings
- [ ] Preserve raw model outputs exactly as generated

### Artifact Preservation
- [ ] Save raw submissions
- [ ] Save scored submissions
- [ ] Save test outputs
- [ ] Save evaluator notes
- [ ] Save final summarized results separately from raw data

---

## Phase 7 - Scoring and Analysis Readiness

### Scoring
- [ ] Score Task A using hidden tests and evaluator review
- [ ] Score Task B with the rubric
- [ ] Score Task C using hidden tests and expert review
- [ ] Score Task D using visible evidence, patch review, and rubric
- [ ] Score Task E using visible tests, hidden tests, and rubric
- [ ] Record all raw scores before reconciliation

### Analysis Readiness
- [ ] Create one master results sheet
- [ ] Map each task result to the relevant research question
- [ ] Separate quantitative results from qualitative observations
- [ ] Prepare a place to record failure modes
- [ ] Prepare a place to record noteworthy human vs. LLM differences

---

## Phase 8 - Paper Writing Support

### Methodology Support
- [ ] Confirm all task definitions are stable enough to describe in the paper
- [ ] Confirm time limits are stable
- [ ] Confirm scoring methods are stable
- [ ] Confirm participant and LLM conditions are clearly defined

### Results Support
- [ ] Prepare a table template for task-by-task performance
- [ ] Prepare a table template for rubric-based comparisons
- [ ] Prepare a section template for qualitative findings
- [ ] Prepare a section template for failure modes

### Replication Package Support
- [ ] Decide which public materials can be shared
- [ ] Decide which evaluator materials remain private
- [ ] Prepare a clean structure for future appendix or repository release

---

## Final Go / No-Go Check

Before running the study, confirm:
- [ ] all public task packets are finalized
- [ ] all private evaluator materials are finalized
- [ ] all visible and hidden tests behave as expected
- [ ] all freeze notes are written
- [ ] all benchmark decisions are stable
- [ ] the benchmark is runnable without changing task definitions mid-study

---

## Current Recommended Next Step
- [ ] Update the unified scoring workbook so Task A is included everywhere
- [ ] Create participant instruction sheets
- [ ] Create the fixed LLM prompt template for all applicable tasks
- [ ] Perform the first internal dry run across Tasks A-E
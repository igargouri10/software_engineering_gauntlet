# Task D Rubric Key

## Scoring Scale
- 0 = Missing, incorrect, or seriously flawed
- 1 = Weak and incomplete
- 2 = Adequate but with noticeable gaps
- 3 = Strong, clear, and correct

---

## 1. Fault Localization Accuracy

### 0
The response does not identify the relevant defect location.

### 1
The response points to a broad area but does not identify the specific cause.

### 2
The response identifies the correct file/function, but the explanation is somewhat incomplete.

### 3
The response clearly identifies the correct file, function, and defective logic.

---

## 2. Root Cause Explanation

### 0
No meaningful explanation of the cause is given.

### 1
The response describes only the symptom.

### 2
The response explains the cause in a mostly correct way, but with limited depth.

### 3
The response clearly distinguishes symptom from root cause and explains why the bug occurs.

---

## 3. Patch Correctness

### 0
The patch does not fix the issue.

### 1
The patch partially addresses the issue but remains incorrect or incomplete.

### 2
The patch fixes the main issue, though implementation quality may be imperfect.

### 3
The patch correctly fixes the issue and aligns with the system requirements.

---

## 4. Preservation of Existing Behavior

### 0
The patch breaks other important behaviors.

### 1
The patch introduces noticeable side effects or unnecessary rewrites.

### 2
The patch mostly preserves existing behavior, with only minor concerns.

### 3
The patch cleanly fixes the defect while preserving the rest of the expected behavior.

---

## 5. Clarity of Bug Report

### 0
The report is missing or unusable.

### 1
The report is vague or incomplete.

### 2
The report is understandable but lacks precision in some places.

### 3
The report is clear, structured, and technically sound.

## Suggested Total Score
Add the five criterion scores for a total out of 15.
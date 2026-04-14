# Task B Rubric Key

## Scoring Scale
- 0 = Missing, incorrect, or seriously flawed
- 1 = Weak and incomplete
- 2 = Adequate but with noticeable gaps
- 3 = Strong, clear, and well-justified

---

## 1. Problem Understanding

### 0
The response misunderstands the task or ignores major requirements.

### 1
The response captures only part of the problem and misses several important requirements.

### 2
The response captures the main purpose of the system and most major requirements, but misses some details or constraints.

### 3
The response clearly and accurately understands the problem, including the core workflow, constraints, and major requirements.

---

## 2. Decomposition and Modularity

### 0
The design has no meaningful decomposition or mixes everything into one unclear component.

### 1
The design includes some components, but responsibilities are vague, overlapping, or poorly separated.

### 2
The design separates the system into sensible components with mostly clear responsibilities, though some boundaries may still be weak.

### 3
The design shows strong modular decomposition with clear, coherent, and well-separated responsibilities.

---

## 3. Abstraction Level

### 0
The response is either too vague to be useful or too implementation-focused for a design task.

### 1
The abstraction level is inconsistent; some parts are overly detailed while others are too vague.

### 2
The response is mostly at the right abstraction level, though some sections may still drift too low or too high.

### 3
The design remains consistently high-level, concrete, and appropriate for an architecture task.

---

## 4. Interface Design

### 0
The response does not define meaningful interfaces or endpoints.

### 1
The response includes endpoints or interfaces, but they are incomplete, vague, or poorly aligned with requirements.

### 2
The response defines the main interfaces/endpoints with reasonable clarity, though some are underspecified or missing.

### 3
The response defines coherent, relevant, and well-structured interfaces/endpoints that align clearly with the system requirements.

---

## 5. Design Rationale

### 0
The response gives no rationale for design choices.

### 1
The response includes limited reasoning, but explanations are weak, generic, or unsupported.

### 2
The response explains several key choices, though some reasoning may remain shallow.

### 3
The response clearly justifies major design decisions and shows thoughtful trade-off awareness.

---

## 6. Scalability and Maintainability Considerations

### 0
The response does not address future growth or maintainability at all.

### 1
The response mentions scalability or maintainability only superficially.

### 2
The response addresses maintainability and future growth in a reasonable way, though not in much depth.

### 3
The response meaningfully addresses maintainability, extensibility, and future growth with concrete design implications.

---

## General Evaluator Notes

A strong answer should:
- correctly identify users, providers, slots, and bookings
- separate API, business logic, and persistence concerns
- prevent double-booking in the design
- include coherent endpoint definitions
- explain important trade-offs clearly
- mention maintainability and future growth

A weak answer usually:
- mixes everything into one giant component
- forgets booking conflict prevention
- gives vague APIs
- gives entities without relationships
- provides design with little or no reasoning

## Suggested Total Score
Add the six criterion scores for a total out of 18.
# Task C Evaluator Notes

A strong answer should:
- implement all required core features
- separate models, storage, services, and API logic
- correctly prevent double-booking
- correctly reopen a slot after cancellation
- remain readable and reasonably modular

A weak answer usually:
- mixes everything into one file
- fails to enforce booking rules
- leaves broken endpoint behavior
- has unclear component boundaries
- is hard to follow or extend
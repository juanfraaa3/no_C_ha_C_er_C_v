# Full CV Pipeline

## Objective

Generate the strongest possible CV for the target job offer.

---

## Phase 1

Execute:

workflows/generate_cv.md

---

## Phase 2

Execute:

workflows/evaluate_cv.md

---

## Phase 3

Read:

outputs/evaluation.md

If ALL conditions are met:

* Overall Score >= 85
* Interview Probability >= 80%
* Decision is not REJECT

Then:

STOP

Export final version.

---

## Phase 4

Otherwise:

Execute:

workflows/improve_cv.md

---

## Phase 5

Execute:

workflows/evaluate_cv.md

again.

---

## Iteration Rule

Repeat:

Improve → Evaluate

Maximum:

3 iterations

---

## Success Criteria

Overall Score >= 85

AND

Interview Probability >= 80%

AND

Decision:

* STRONG INTERVIEW
  or
* INTERVIEW

---

## Final Outputs

outputs/cv.md

outputs/evaluation.md

outputs/improvement_log.md

---

## Execution Rules

Do not create alternative evaluators.

Do not create temporary scoring systems.

Use only:

* evaluators/ats.md
* evaluators/recruiter.md
* evaluators/hiring_manager.md
* evaluators/final_decision.md

as the source of truth.

Scores must be based on evaluator reasoning.

Not on hardcoded keyword counting.

---

## Final Goal

Maximize:

* ATS performance
* Recruiter interest
* Technical fit
* Interview probability

while maintaining a professional and competitive CV.

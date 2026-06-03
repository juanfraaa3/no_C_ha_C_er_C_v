# Evaluate CV Workflow

## Objective

Evaluate the generated CV against the target job offer.

## Inputs

* outputs/cv.md
* job_offer.txt

Evaluators:

* evaluators/ats.md
* evaluators/recruiter.md
* evaluators/hiring_manager.md
* evaluators/final_decision.md

## Process

### Phase 1

Execute ATS Evaluator.

Generate:

* ATS Score
* Missing Keywords
* ATS Risks
* ATS Strengths

### Phase 2

Execute Recruiter Evaluator.

Generate:

* Recruiter Score
* Recruiter Risks
* Recruiter Strengths
* Interview Likelihood

### Phase 3

Execute Hiring Manager Evaluator.

Generate:

* Technical Score
* Technical Risks
* Technical Strengths
* Technical Questions

### Phase 4

Execute Final Decision Evaluator.

Generate:

* Overall Score
* Interview Probability
* Final Decision
* Recommended Improvements

## Evaluation Rules

Be:

* realistic
* critical
* objective

Do not inflate scores.

Do not assume missing information.

Penalize:

* weak alignment
* poor ATS coverage
* lack of evidence
* irrelevant content

## Output

Save result to:

outputs/evaluation.md

Required structure:

# CV Evaluation

## ATS Evaluation

...

## Recruiter Evaluation

...

## Hiring Manager Evaluation

...

## Final Decision

Overall Score:

Interview Probability:

Decision:

## Strengths

...

## Risks

...

## Missing Coverage

...

## Recommended Improvements

...

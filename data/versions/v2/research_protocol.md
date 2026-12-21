# Research Protocol

## Research Title

Evaluating the Reliability and Economic Implications of Large Language Models in Business Workflows: An Empirical Study of Prompt Design, Human Oversight and Operational Efficiency

**Researcher:** Christopher Nwanya  
**Research Type:** Independent Exploratory Empirical Research  
**Version:** 1.0  
**Date:** December 20, 2026

## 1. Research Objective

This study investigates how prompt design and human oversight influence the accuracy, reliability, operational efficiency and economic costs of large language models performing common business tasks.

## 2. Research Questions

- RQ1: Does structured prompting improve model accuracy compared with basic prompting?
- RQ2: How does model performance vary across different business tasks?
- RQ3: Does human oversight improve the reliability of AI-generated outputs?
- RQ4: How much time and labor cost can AI-assisted workflows save compared with manual workflows?
- RQ5: To what extent do AI-generated errors and correction costs offset productivity gains?

## 3. Hypotheses

- H1: Structured prompting improves task accuracy.
- H2: Model performance varies across task categories.
- H3: Human oversight reduces unresolved errors.
- H4: AI-assisted workflows reduce task completion time.
- H5: Human review and correction costs reduce the economic benefits of AI adoption.

## 4. Dataset

The study will use 50 synthetic business tasks distributed equally across five categories:

- Business calculations
- Data classification
- Document summarization
- Data inconsistency detection
- Business decision support

Each task will have a verified reference answer and predefined evaluation criteria.

No confidential employer data or personally identifiable information will be used.

## 5. Experimental Conditions

- Condition A: Human-only task completion.
- Condition B: AI-generated responses using basic prompts.
- Condition C: AI-generated responses using structured prompts.
- Condition D: Structured AI-generated responses followed by human review and correction.

The human-only baseline will be collected before the researcher views AI outputs or reference answers.

Human review will use a predefined sample of structured AI outputs without access to reference answers.

## 6. Model Selection

Two large language models will be selected from OpenAI and Anthropic.

Exact model identifiers, API settings, execution dates and token usage will be recorded.

Each model will complete every task under Conditions B and C three times, resulting in 600 planned AI evaluations.

## 7. Evaluation Metrics

- Task accuracy
- Error rate
- Unsupported claim rate
- Instruction adherence
- Response consistency
- Human correction rate
- Task completion time
- Token consumption
- API expenditure
- Cost per correct output
- Error severity

## 8. Statistical Analysis

Python will be used for descriptive statistics, paired performance comparisons, confidence interval estimation and economic analysis.

Repeated responses to the same task will not be treated as independent tasks.

Comparisons will account for differences between task categories, models and prompting conditions.

## 9. Economic Analysis

Economic costs will be estimated using measured API expenditure, human labor time and explicitly stated hourly labor cost assumptions.

Sensitivity analysis will evaluate how changes in labor costs and review time affect estimated savings.

## 10. Research Limitations

- Synthetic tasks may not fully represent real-world business operations.
- The dataset contains a limited number of tasks.
- Model performance may change following provider updates.
- A single human evaluator introduces potential evaluation bias.
- Repeated exposure to tasks may introduce learning effects.
- Estimated economic savings do not establish workforce-wide productivity effects.

## 11. Research Integrity

All reported findings must originate from recorded experimental observations.

Unexpected, negative and inconclusive findings will be reported transparently.

AI assistance in dataset development, programming and manuscript preparation will be documented.

No experimental results will be fabricated.

## 12. Reproducibility

The dataset, experimental configuration, prompts, evaluation criteria, Python scripts and anonymized results will be maintained in a version-controlled research repository.

## Task Difficulty Calibration

Task difficulty classifications are provisional design
labels assigned during dataset development.

The easy, medium and hard categories reflect anticipated
reasoning complexity, the number of required operations,
the presence of conditional rules and the extent of
judgment required.

These classifications have not been independently or
empirically validated.

Task BD003 retains its original easy classification
despite requiring constrained project selection.

The original difficulty classifications will remain
fixed throughout the main experiment to avoid
post-hoc reclassification based on model performance.

Observed completion times, error rates and task-level
performance will be analyzed separately as exploratory
indicators of empirical task difficulty.

The balanced difficulty distribution does not establish
that tasks within each difficulty category are equally
challenging.

## Pilot Experiment Controls

### Purpose

The pilot experiment consists of five tasks, with one
task representing each research category.

Its purpose is to validate experimental infrastructure,
API connectivity, prompt delivery, response collection,
evaluation procedures, token tracking and cost recording.

### Dataset Separation

Pilot tasks and main research tasks have distinct task
identifiers and are stored in separate datasets.

Pilot responses will not be included in the main
experimental results.

### Conceptual Overlap

Some pilot tasks share analytical structures with
main research tasks.

PT001 shares economic calculation concepts with
BC010 and DI010.

PT005 shares economic evaluation and governance
concepts with main business decision support tasks.

These similarities reflect common business workflows
but may introduce prompt-development and learning effects.

### Contamination Controls

Each model request will use an independent conversation
context.

Pilot responses and reference answers will not be
included in main experimental prompts.

Prompt revisions based on pilot observations must
address general experimental requirements rather than
specific task answers.

All prompt revisions must be documented before the
main experiment begins.

The final experimental prompts will be frozen before
main experimental data collection.

### Human Baseline Controls

Human baseline responses will be collected before
exposure to model-generated answers and reference answers.

The researcher has participated in AI-assisted dataset
development and is therefore familiar with some task
structures.

This familiarity will be disclosed as a limitation
of the human baseline comparison.

### Reporting

Pilot results will be reported separately from main
experimental findings.

Pilot performance will not be treated as independent
confirmation of main experimental performance.

## Dataset Provenance and Data Privacy

The research dataset consists of 50 main research
tasks and five pilot tasks developed for this study.

The tasks were constructed using AI-assisted synthetic
dataset development and researcher-directed revisions.

The scenarios represent fictional business workflows
across five research categories.

No confidential employer records, private customer
records or actual employee records were intentionally
included in the dataset.

Names, identifiers, financial values and operational
records are illustrative rather than observations
collected from real organizations.

Consequently, the dataset is intended to support
controlled exploratory comparisons rather than
representative estimates of real-world business
performance.

Synthetic data may not capture the complexity,
ambiguity and variability of actual organizational
workflows.

This limitation will be acknowledged when interpreting
the experimental findings.

## Experimental Fairness and Comparability

Both AI models will receive equivalent task
descriptions and input data within each experimental
condition.

Model-specific changes to task information,
reference answers or evaluation criteria will
not be permitted.

The same evaluation rubric will be applied
to outputs from both models.

Each model request will use an independent
conversation context.

Model identifiers, experimental settings,
prompt versions, token limits and execution
timestamps will be recorded.

Differences in model capabilities, reasoning
configurations, tokenization, pricing and API
behavior will be documented.

Equivalent task information does not imply
identical computational resources or internal
model behavior.

Experimental comparability will be verified
during implementation and pilot testing.

Where practical, model identities will be
concealed during response scoring to reduce
evaluator bias.
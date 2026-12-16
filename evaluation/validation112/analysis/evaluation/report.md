# game-reasoning evaluation report

- Evaluation rules: `2.1.0`
- Samples / games: 112 / 2
- Micro accuracy: **66.96%** (75/112)
- Content-relaxed accuracy: **67.86%** (76/112; +1)
- Conservative content-relaxed accuracy: **66.96%** (75/112; +0)
- Macro game accuracy: **66.38%**
- Macro game content-relaxed accuracy: **67.51%**
- Macro game conservative relaxed accuracy: **66.38%**
- Final-line JSON: 98.21%
- Any valid answer JSON: 98.21%
- Answer extracted: 98.21%
- Truncated: 0.89%

## Answer modes

| Mode | Samples | Strict | Relaxed | Conservative relaxed |
|---|---:|---:|---:|---:|
| free_form | 10 | 10.00% | 10.00% | 10.00% |
| letter_label | 58 | 79.31% | 79.31% | 79.31% |
| number_label | 44 | 63.64% | 65.91% | 63.64% |

## Cognitive categories

| Category | Games | Samples | Strict | Relaxed | Conservative relaxed | Ambiguous uplift | Final-line JSON | Truncated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strategic Planning | 2 | 112 | 66.96% | 67.86% | 66.96% | 1 | 98.21% | 0.89% |

## Games

| Game | Category | N | Strict | Relaxed | Conservative relaxed | Uplift | Ambiguous | Final-line JSON | Missing | Truncated | Median tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| maze | Strategic Planning | 68 | 69.12% | 69.12% | 69.12% | 0 | 0 | 97.06% | 2 | 1 | 45 |
| sokoban | Strategic Planning | 44 | 63.64% | 65.91% | 63.64% | 1 | 1 | 100.00% | 0 | 0 | 126 |

## Answer diagnostics

- Standalone / embedded JSON: 110 / 0
- Relaxed answer fields / missing answers: 0 / 2
- Correct answers violating final-line JSON: 0
- Exact / semantic-normalized matches: 75 / 0

## Metric definitions

- Accuracy uses every input row as the denominator. Inference errors and missing answers are incorrect.
- Micro accuracy is sample-weighted. Macro game accuracy is the unweighted mean of game accuracies.
- Final-line JSON requires the last non-empty response line to be a complete JSON object containing `answer`.
- Any valid answer JSON includes standalone, embedded, multiline, and fenced JSON objects.
- Answer correctness and output-format compliance are independent metrics.
- Strict label accuracy compares the extracted label with the official answer label.
- Unlabeled option-value answers are compared directly with the official listed value.
- Content-relaxed accuracy additionally accepts an exact, unique option-content match only for labeled choices.
- Conservative content-relaxed accuracy excludes values that are also valid labels for a different option.

# game-reasoning evaluation report

- Evaluation rules: `2.1.0`
- Samples / games: 958 / 2
- Micro accuracy: **29.75%** (285/958)
- Content-relaxed accuracy: **31.21%** (299/958; +14)
- Conservative content-relaxed accuracy: **29.96%** (287/958; +2)
- Macro game accuracy: **27.45%**
- Macro game content-relaxed accuracy: **29.37%**
- Macro game conservative relaxed accuracy: **27.72%**
- Final-line JSON: 75.78%
- Any valid answer JSON: 98.64%
- Answer extracted: 98.64%
- Truncated: 1.04%

## Answer modes

| Mode | Samples | Strict | Relaxed | Conservative relaxed |
|---|---:|---:|---:|---:|
| free_form | 99 | 12.12% | 12.12% | 12.12% |
| letter_label | 495 | 42.02% | 42.02% | 42.02% |
| number_label | 364 | 17.86% | 21.70% | 18.41% |

## Cognitive categories

| Category | Games | Samples | Strict | Relaxed | Conservative relaxed | Ambiguous uplift | Final-line JSON | Truncated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strategic Planning | 2 | 958 | 29.75% | 31.21% | 29.96% | 12 | 75.78% | 1.04% |

## Games

| Game | Category | N | Strict | Relaxed | Conservative relaxed | Uplift | Ambiguous | Final-line JSON | Missing | Truncated | Median tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| maze | Strategic Planning | 594 | 37.04% | 37.04% | 37.04% | 0 | 0 | 99.66% | 0 | 0 | 7 |
| sokoban | Strategic Planning | 364 | 17.86% | 21.70% | 18.41% | 14 | 12 | 36.81% | 13 | 10 | 14 |

## Answer diagnostics

- Standalone / embedded JSON: 726 / 219
- Relaxed answer fields / missing answers: 0 / 13
- Correct answers violating final-line JSON: 35
- Exact / semantic-normalized matches: 285 / 0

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

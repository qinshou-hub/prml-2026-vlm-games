# game-reasoning evaluation report

- Evaluation rules: `2.1.0`
- Samples / games: 958 / 2
- Micro accuracy: **62.73%** (601/958)
- Content-relaxed accuracy: **63.26%** (606/958; +5)
- Conservative content-relaxed accuracy: **62.73%** (601/958; +0)
- Macro game accuracy: **61.28%**
- Macro game content-relaxed accuracy: **61.97%**
- Macro game conservative relaxed accuracy: **61.28%**
- Final-line JSON: 89.14%
- Any valid answer JSON: 89.14%
- Answer extracted: 89.14%
- Truncated: 10.54%

## Answer modes

| Mode | Samples | Strict | Relaxed | Conservative relaxed |
|---|---:|---:|---:|---:|
| free_form | 99 | 1.01% | 1.01% | 1.01% |
| letter_label | 495 | 80.61% | 80.61% | 80.61% |
| number_label | 364 | 55.22% | 56.59% | 55.22% |

## Cognitive categories

| Category | Games | Samples | Strict | Relaxed | Conservative relaxed | Ambiguous uplift | Final-line JSON | Truncated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strategic Planning | 2 | 958 | 62.73% | 63.26% | 62.73% | 5 | 89.14% | 10.54% |

## Games

| Game | Category | N | Strict | Relaxed | Conservative relaxed | Uplift | Ambiguous | Final-line JSON | Missing | Truncated | Median tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| maze | Strategic Planning | 594 | 67.34% | 67.34% | 67.34% | 0 | 0 | 83.50% | 98 | 95 | 40 |
| sokoban | Strategic Planning | 364 | 55.22% | 56.59% | 55.22% | 5 | 5 | 98.35% | 6 | 6 | 66 |

## Answer diagnostics

- Standalone / embedded JSON: 854 / 0
- Relaxed answer fields / missing answers: 0 / 104
- Correct answers violating final-line JSON: 0
- Exact / semantic-normalized matches: 601 / 0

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

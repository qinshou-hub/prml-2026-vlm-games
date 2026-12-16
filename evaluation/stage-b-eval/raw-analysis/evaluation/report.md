# game-reasoning evaluation report

- Evaluation rules: `2.1.0`
- Samples / games: 958 / 2
- Micro accuracy: **64.51%** (618/958)
- Content-relaxed accuracy: **64.72%** (620/958; +2)
- Conservative content-relaxed accuracy: **64.51%** (618/958; +0)
- Macro game accuracy: **63.99%**
- Macro game content-relaxed accuracy: **64.26%**
- Macro game conservative relaxed accuracy: **63.99%**
- Final-line JSON: 97.70%
- Any valid answer JSON: 97.81%
- Answer extracted: 97.81%
- Truncated: 1.77%

## Answer modes

| Mode | Samples | Strict | Relaxed | Conservative relaxed |
|---|---:|---:|---:|---:|
| free_form | 99 | 5.05% | 5.05% | 5.05% |
| letter_label | 495 | 78.38% | 78.38% | 78.38% |
| number_label | 364 | 61.81% | 62.36% | 61.81% |

## Cognitive categories

| Category | Games | Samples | Strict | Relaxed | Conservative relaxed | Ambiguous uplift | Final-line JSON | Truncated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strategic Planning | 2 | 958 | 64.51% | 64.72% | 64.51% | 2 | 97.70% | 1.77% |

## Games

| Game | Category | N | Strict | Relaxed | Conservative relaxed | Uplift | Ambiguous | Final-line JSON | Missing | Truncated | Median tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| maze | Strategic Planning | 594 | 66.16% | 66.16% | 66.16% | 0 | 0 | 96.80% | 18 | 16 | 48 |
| sokoban | Strategic Planning | 364 | 61.81% | 62.36% | 61.81% | 2 | 2 | 99.18% | 3 | 1 | 116 |

## Answer diagnostics

- Standalone / embedded JSON: 936 / 1
- Relaxed answer fields / missing answers: 0 / 21
- Correct answers violating final-line JSON: 0
- Exact / semantic-normalized matches: 618 / 0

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

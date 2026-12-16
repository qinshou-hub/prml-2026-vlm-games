# game-reasoning evaluation report

- Evaluation rules: `2.1.0`
- Samples / games: 958 / 2
- Micro accuracy: **67.01%** (642/958)
- Content-relaxed accuracy: **67.64%** (648/958; +6)
- Conservative content-relaxed accuracy: **67.01%** (642/958; +0)
- Macro game accuracy: **63.67%**
- Macro game content-relaxed accuracy: **64.49%**
- Macro game conservative relaxed accuracy: **63.67%**
- Final-line JSON: 100.00%
- Any valid answer JSON: 100.00%
- Answer extracted: 100.00%
- Truncated: 0.00%

## Answer modes

| Mode | Samples | Strict | Relaxed | Conservative relaxed |
|---|---:|---:|---:|---:|
| free_form | 99 | 12.12% | 12.12% | 12.12% |
| letter_label | 495 | 90.71% | 90.71% | 90.71% |
| number_label | 364 | 49.73% | 51.37% | 49.73% |

## Cognitive categories

| Category | Games | Samples | Strict | Relaxed | Conservative relaxed | Ambiguous uplift | Final-line JSON | Truncated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strategic Planning | 2 | 958 | 67.01% | 67.64% | 67.01% | 6 | 100.00% | 0.00% |

## Games

| Game | Category | N | Strict | Relaxed | Conservative relaxed | Uplift | Ambiguous | Final-line JSON | Missing | Truncated | Median tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| maze | Strategic Planning | 594 | 77.61% | 77.61% | 77.61% | 0 | 0 | 100.00% | 0 | 0 | 7 |
| sokoban | Strategic Planning | 364 | 49.73% | 51.37% | 49.73% | 6 | 6 | 100.00% | 0 | 0 | 7 |

## Answer diagnostics

- Standalone / embedded JSON: 958 / 0
- Relaxed answer fields / missing answers: 0 / 0
- Correct answers violating final-line JSON: 0
- Exact / semantic-normalized matches: 642 / 0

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

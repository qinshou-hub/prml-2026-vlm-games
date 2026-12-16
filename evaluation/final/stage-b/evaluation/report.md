# game-reasoning evaluation report

- Evaluation rules: `2.1.0`
- Samples / games: 1,507 / 3
- Micro accuracy: **53.02%** (799/1,507)
- Content-relaxed accuracy: **53.55%** (807/1,507; +8)
- Conservative content-relaxed accuracy: **53.02%** (799/1,507; +0)
- Macro game accuracy: **52.93%**
- Macro game content-relaxed accuracy: **53.46%**
- Macro game conservative relaxed accuracy: **52.93%**
- Final-line JSON: 99.93%
- Any valid answer JSON: 99.93%
- Answer extracted: 99.93%
- Truncated: 0.00%

## Answer modes

| Mode | Samples | Strict | Relaxed | Conservative relaxed |
|---|---:|---:|---:|---:|
| free_form | 484 | 8.47% | 8.47% | 8.47% |
| letter_label | 420 | 91.67% | 91.67% | 91.67% |
| number_label | 603 | 61.86% | 63.18% | 61.86% |

## Cognitive categories

| Category | Games | Samples | Strict | Relaxed | Conservative relaxed | Ambiguous uplift | Final-line JSON | Truncated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strategic Planning | 3 | 1507 | 53.02% | 53.55% | 53.02% | 8 | 99.93% | 0.00% |

## Games

| Game | Category | N | Strict | Relaxed | Conservative relaxed | Uplift | Ambiguous | Final-line JSON | Missing | Truncated | Median tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| maze | Strategic Planning | 504 | 77.78% | 77.78% | 77.78% | 0 | 0 | 100.00% | 0 | 0 | 7 |
| snake | Strategic Planning | 500 | 15.40% | 15.40% | 15.40% | 0 | 0 | 99.80% | 1 | 0 | 7 |
| sokoban | Strategic Planning | 503 | 65.61% | 67.20% | 65.61% | 8 | 8 | 100.00% | 0 | 0 | 7 |

## Answer diagnostics

- Standalone / embedded JSON: 1,506 / 0
- Relaxed answer fields / missing answers: 0 / 1
- Correct answers violating final-line JSON: 0
- Exact / semantic-normalized matches: 773 / 26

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

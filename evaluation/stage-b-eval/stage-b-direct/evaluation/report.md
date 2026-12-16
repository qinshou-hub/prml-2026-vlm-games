# game-reasoning evaluation report

- Evaluation rules: `2.1.0`
- Samples / games: 958 / 2
- Micro accuracy: **74.11%** (710/958)
- Content-relaxed accuracy: **75.05%** (719/958; +9)
- Conservative content-relaxed accuracy: **74.11%** (710/958; +0)
- Macro game accuracy: **72.32%**
- Macro game content-relaxed accuracy: **73.55%**
- Macro game conservative relaxed accuracy: **72.32%**
- Final-line JSON: 100.00%
- Any valid answer JSON: 100.00%
- Answer extracted: 100.00%
- Truncated: 0.00%

## Answer modes

| Mode | Samples | Strict | Relaxed | Conservative relaxed |
|---|---:|---:|---:|---:|
| free_form | 99 | 13.13% | 13.13% | 13.13% |
| letter_label | 495 | 93.13% | 93.13% | 93.13% |
| number_label | 364 | 64.84% | 67.31% | 64.84% |

## Cognitive categories

| Category | Games | Samples | Strict | Relaxed | Conservative relaxed | Ambiguous uplift | Final-line JSON | Truncated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strategic Planning | 2 | 958 | 74.11% | 75.05% | 74.11% | 9 | 100.00% | 0.00% |

## Games

| Game | Category | N | Strict | Relaxed | Conservative relaxed | Uplift | Ambiguous | Final-line JSON | Missing | Truncated | Median tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| maze | Strategic Planning | 594 | 79.80% | 79.80% | 79.80% | 0 | 0 | 100.00% | 0 | 0 | 7 |
| sokoban | Strategic Planning | 364 | 64.84% | 67.31% | 64.84% | 9 | 9 | 100.00% | 0 | 0 | 7 |

## Answer diagnostics

- Standalone / embedded JSON: 958 / 0
- Relaxed answer fields / missing answers: 0 / 0
- Correct answers violating final-line JSON: 0
- Exact / semantic-normalized matches: 710 / 0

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

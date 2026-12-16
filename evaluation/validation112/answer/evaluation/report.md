# game-reasoning evaluation report

- Evaluation rules: `2.1.0`
- Samples / games: 112 / 2
- Micro accuracy: **70.54%** (79/112)
- Content-relaxed accuracy: **70.54%** (79/112; +0)
- Conservative content-relaxed accuracy: **70.54%** (79/112; +0)
- Macro game accuracy: **68.52%**
- Macro game content-relaxed accuracy: **68.52%**
- Macro game conservative relaxed accuracy: **68.52%**
- Final-line JSON: 100.00%
- Any valid answer JSON: 100.00%
- Answer extracted: 100.00%
- Truncated: 0.00%

## Answer modes

| Mode | Samples | Strict | Relaxed | Conservative relaxed |
|---|---:|---:|---:|---:|
| free_form | 10 | 10.00% | 10.00% | 10.00% |
| letter_label | 58 | 89.66% | 89.66% | 89.66% |
| number_label | 44 | 59.09% | 59.09% | 59.09% |

## Cognitive categories

| Category | Games | Samples | Strict | Relaxed | Conservative relaxed | Ambiguous uplift | Final-line JSON | Truncated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strategic Planning | 2 | 112 | 70.54% | 70.54% | 70.54% | 0 | 100.00% | 0.00% |

## Games

| Game | Category | N | Strict | Relaxed | Conservative relaxed | Uplift | Ambiguous | Final-line JSON | Missing | Truncated | Median tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| maze | Strategic Planning | 68 | 77.94% | 77.94% | 77.94% | 0 | 0 | 100.00% | 0 | 0 | 7 |
| sokoban | Strategic Planning | 44 | 59.09% | 59.09% | 59.09% | 0 | 0 | 100.00% | 0 | 0 | 7 |

## Answer diagnostics

- Standalone / embedded JSON: 112 / 0
- Relaxed answer fields / missing answers: 0 / 0
- Correct answers violating final-line JSON: 0
- Exact / semantic-normalized matches: 79 / 0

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

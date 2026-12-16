# game-reasoning evaluation report

- Evaluation rules: `2.1.0`
- Samples / games: 116 / 2
- Micro accuracy: **66.38%** (77/116)
- Content-relaxed accuracy: **67.24%** (78/116; +1)
- Conservative content-relaxed accuracy: **66.38%** (77/116; +0)
- Macro game accuracy: **66.73%**
- Macro game content-relaxed accuracy: **67.87%**
- Macro game conservative relaxed accuracy: **66.73%**
- Final-line JSON: 87.93%
- Any valid answer JSON: 87.93%
- Answer extracted: 87.93%
- Truncated: 10.34%

## Answer modes

| Mode | Samples | Strict | Relaxed | Conservative relaxed |
|---|---:|---:|---:|---:|
| free_form | 12 | 0.00% | 0.00% | 0.00% |
| letter_label | 60 | 78.33% | 78.33% | 78.33% |
| number_label | 44 | 68.18% | 70.45% | 68.18% |

## Cognitive categories

| Category | Games | Samples | Strict | Relaxed | Conservative relaxed | Ambiguous uplift | Final-line JSON | Truncated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strategic Planning | 2 | 116 | 66.38% | 67.24% | 66.38% | 1 | 87.93% | 10.34% |

## Games

| Game | Category | N | Strict | Relaxed | Conservative relaxed | Uplift | Ambiguous | Final-line JSON | Missing | Truncated | Median tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| maze | Strategic Planning | 72 | 65.28% | 65.28% | 65.28% | 0 | 0 | 80.56% | 14 | 12 | 42 |
| sokoban | Strategic Planning | 44 | 68.18% | 70.45% | 68.18% | 1 | 1 | 100.00% | 0 | 0 | 58 |

## Answer diagnostics

- Standalone / embedded JSON: 102 / 0
- Relaxed answer fields / missing answers: 0 / 14
- Correct answers violating final-line JSON: 0
- Exact / semantic-normalized matches: 77 / 0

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

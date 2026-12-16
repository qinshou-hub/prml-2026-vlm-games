# game-reasoning evaluation report

- Evaluation rules: `2.1.0`
- Samples / games: 112 / 2
- Micro accuracy: **25.89%** (29/112)
- Content-relaxed accuracy: **26.79%** (30/112; +1)
- Conservative content-relaxed accuracy: **25.89%** (29/112; +0)
- Macro game accuracy: **24.53%**
- Macro game content-relaxed accuracy: **25.67%**
- Macro game conservative relaxed accuracy: **24.53%**
- Final-line JSON: 76.79%
- Any valid answer JSON: 99.11%
- Answer extracted: 99.11%
- Truncated: 0.89%

## Answer modes

| Mode | Samples | Strict | Relaxed | Conservative relaxed |
|---|---:|---:|---:|---:|
| free_form | 10 | 20.00% | 20.00% | 20.00% |
| letter_label | 58 | 32.76% | 32.76% | 32.76% |
| number_label | 44 | 18.18% | 20.45% | 18.18% |

## Cognitive categories

| Category | Games | Samples | Strict | Relaxed | Conservative relaxed | Ambiguous uplift | Final-line JSON | Truncated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strategic Planning | 2 | 112 | 25.89% | 26.79% | 25.89% | 1 | 76.79% | 0.89% |

## Games

| Game | Category | N | Strict | Relaxed | Conservative relaxed | Uplift | Ambiguous | Final-line JSON | Missing | Truncated | Median tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| maze | Strategic Planning | 68 | 30.88% | 30.88% | 30.88% | 0 | 0 | 100.00% | 0 | 0 | 7 |
| sokoban | Strategic Planning | 44 | 18.18% | 20.45% | 18.18% | 1 | 1 | 40.91% | 1 | 1 | 14 |

## Answer diagnostics

- Standalone / embedded JSON: 86 / 25
- Relaxed answer fields / missing answers: 0 / 1
- Correct answers violating final-line JSON: 2
- Exact / semantic-normalized matches: 29 / 0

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

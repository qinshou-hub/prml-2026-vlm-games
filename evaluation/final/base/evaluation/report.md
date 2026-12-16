# game-reasoning evaluation report

- Evaluation rules: `2.1.0`
- Samples / games: 1,507 / 3
- Micro accuracy: **22.89%** (345/1,507)
- Content-relaxed accuracy: **23.29%** (351/1,507; +6)
- Conservative content-relaxed accuracy: **22.89%** (345/1,507; +0)
- Macro game accuracy: **22.87%**
- Macro game content-relaxed accuracy: **23.26%**
- Macro game conservative relaxed accuracy: **22.87%**
- Final-line JSON: 46.32%
- Any valid answer JSON: 97.94%
- Answer extracted: 97.94%
- Truncated: 1.92%

## Answer modes

| Mode | Samples | Strict | Relaxed | Conservative relaxed |
|---|---:|---:|---:|---:|
| free_form | 484 | 8.06% | 8.06% | 8.06% |
| letter_label | 420 | 40.48% | 40.48% | 40.48% |
| number_label | 603 | 22.55% | 23.55% | 22.55% |

## Cognitive categories

| Category | Games | Samples | Strict | Relaxed | Conservative relaxed | Ambiguous uplift | Final-line JSON | Truncated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strategic Planning | 3 | 1507 | 22.89% | 23.29% | 22.89% | 6 | 46.32% | 1.92% |

## Games

| Game | Category | N | Strict | Relaxed | Conservative relaxed | Uplift | Ambiguous | Final-line JSON | Missing | Truncated | Median tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| maze | Strategic Planning | 504 | 34.92% | 34.92% | 34.92% | 0 | 0 | 99.80% | 0 | 0 | 7 |
| snake | Strategic Planning | 500 | 13.80% | 13.80% | 13.80% | 0 | 0 | 0.80% | 0 | 0 | 11 |
| sokoban | Strategic Planning | 503 | 19.88% | 21.07% | 19.88% | 6 | 6 | 37.97% | 31 | 29 | 14 |

## Answer diagnostics

- Standalone / embedded JSON: 698 / 778
- Relaxed answer fields / missing answers: 0 / 31
- Correct answers violating final-line JSON: 122
- Exact / semantic-normalized matches: 326 / 19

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

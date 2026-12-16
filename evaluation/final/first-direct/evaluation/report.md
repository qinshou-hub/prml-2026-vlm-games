# game-reasoning evaluation report

- Evaluation rules: `2.1.0`
- Samples / games: 1,507 / 3
- Micro accuracy: **48.44%** (730/1,507)
- Content-relaxed accuracy: **48.84%** (736/1,507; +6)
- Conservative content-relaxed accuracy: **48.44%** (730/1,507; +0)
- Macro game accuracy: **48.36%**
- Macro game content-relaxed accuracy: **48.76%**
- Macro game conservative relaxed accuracy: **48.36%**
- Final-line JSON: 100.00%
- Any valid answer JSON: 100.00%
- Answer extracted: 100.00%
- Truncated: 0.00%

## Answer modes

| Mode | Samples | Strict | Relaxed | Conservative relaxed |
|---|---:|---:|---:|---:|
| free_form | 484 | 10.54% | 10.54% | 10.54% |
| letter_label | 420 | 90.48% | 90.48% | 90.48% |
| number_label | 603 | 49.59% | 50.58% | 49.59% |

## Cognitive categories

| Category | Games | Samples | Strict | Relaxed | Conservative relaxed | Ambiguous uplift | Final-line JSON | Truncated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strategic Planning | 3 | 1507 | 48.44% | 48.84% | 48.44% | 6 | 100.00% | 0.00% |

## Games

| Game | Category | N | Strict | Relaxed | Conservative relaxed | Uplift | Ambiguous | Final-line JSON | Missing | Truncated | Median tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| maze | Strategic Planning | 504 | 77.78% | 77.78% | 77.78% | 0 | 0 | 100.00% | 0 | 0 | 7 |
| snake | Strategic Planning | 500 | 16.40% | 16.40% | 16.40% | 0 | 0 | 100.00% | 0 | 0 | 7 |
| sokoban | Strategic Planning | 503 | 50.89% | 52.09% | 50.89% | 6 | 6 | 100.00% | 0 | 0 | 7 |

## Answer diagnostics

- Standalone / embedded JSON: 1,507 / 0
- Relaxed answer fields / missing answers: 0 / 0
- Correct answers violating final-line JSON: 0
- Exact / semantic-normalized matches: 700 / 30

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

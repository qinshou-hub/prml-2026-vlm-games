# game-reasoning evaluation report

- Evaluation rules: `2.1.0`
- Samples / games: 4 / 1
- Micro accuracy: **25.00%** (1/4)
- Content-relaxed accuracy: **25.00%** (1/4; +0)
- Conservative content-relaxed accuracy: **25.00%** (1/4; +0)
- Macro game accuracy: **25.00%**
- Macro game content-relaxed accuracy: **25.00%**
- Macro game conservative relaxed accuracy: **25.00%**
- Final-line JSON: 75.00%
- Any valid answer JSON: 75.00%
- Answer extracted: 75.00%
- Truncated: 0.00%

## Answer modes

| Mode | Samples | Strict | Relaxed | Conservative relaxed |
|---|---:|---:|---:|---:|
| free_form | 2 | 0.00% | 0.00% | 0.00% |
| letter_label | 2 | 50.00% | 50.00% | 50.00% |

## Cognitive categories

| Category | Games | Samples | Strict | Relaxed | Conservative relaxed | Ambiguous uplift | Final-line JSON | Truncated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Strategic Planning | 1 | 4 | 25.00% | 25.00% | 25.00% | 0 | 75.00% | 0.00% |

## Games

| Game | Category | N | Strict | Relaxed | Conservative relaxed | Uplift | Ambiguous | Final-line JSON | Missing | Truncated | Median tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| maze | Strategic Planning | 4 | 25.00% | 25.00% | 25.00% | 0 | 0 | 75.00% | 1 | 0 | 1,901 |

## Answer diagnostics

- Standalone / embedded JSON: 3 / 0
- Relaxed answer fields / missing answers: 0 / 1
- Correct answers violating final-line JSON: 0
- Exact / semantic-normalized matches: 1 / 0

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

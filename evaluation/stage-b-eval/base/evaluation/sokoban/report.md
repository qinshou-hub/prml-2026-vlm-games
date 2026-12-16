# sokoban evaluation report

- Cognitive category: `Strategic Planning`
- Samples: 364
- Strict accuracy: **17.86%** (65/364)
- Content-relaxed accuracy: 21.70% (79/364)
- Conservative content-relaxed accuracy: 18.41% (67/364)
- Answer extracted: 96.43%
- Final-line JSON: 36.81%
- Truncated: 2.75%
- Median completion tokens: 14

## By question

| Question ID | QA type | Samples | Strict | Relaxed | Extracted | Truncated | Median tokens |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | State Prediction | 98 | 12.24% | 12.24% | 100.00% | 0 | 11 |
| 2 | State Prediction | 42 | 16.67% | 16.67% | 100.00% | 0 | 11 |
| 3 | Strategy Optimization | 42 | 7.14% | 21.43% | 85.71% | 4 | 418 |
| 4 | Target Perception | 98 | 29.59% | 29.59% | 98.98% | 1 | 192 |
| 5 | Target Perception | 42 | 14.29% | 33.33% | 85.71% | 5 | 138 |
| 6 | Strategy Optimization | 42 | 19.05% | 19.05% | 100.00% | 0 | 11 |

## Metric notes

- Strict accuracy is the formal answer-contract score.
- Content-relaxed metrics are diagnostic comparisons for labeled choices.
- Output-format compliance and answer correctness are reported separately.

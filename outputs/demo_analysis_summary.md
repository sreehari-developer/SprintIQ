# SprintIQ – Demo Analysis Summary

> All results below are generated from synthetic demonstration data. They are not real camera-system performance claims.

- Athlete-race records: 300
- Races: 50
- Mean absolute timing error: 0.0486 seconds
- Root mean squared error: 0.0742 seconds
- Mean signed bias (AI minus reference): 0.0106 seconds
- Records within 0.05 seconds: 68.3%
- Exact rank match: 88.0%
- Top-three set agreement: 94.0%

## Questions to investigate with real data
1. Does low light increase absolute timing error?
2. Does partial or severe occlusion reduce tracking confidence?
3. Are ranking disagreements concentrated in close finishes?
4. Does the model behave differently for 100m and 200m?

## Interpretation caution
Small differences in timing can change rankings. Agree on timing resolution, start/finish definitions, camera calibration and trusted reference procedure before interpreting results.
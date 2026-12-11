# SprintIQ – Athletics AI Model & Performance Analytics

## Purpose
SprintIQ is an analytics layer for a partially developed AI camera system used to time 100m/200m sprint races. It evaluates timing agreement, ranking agreement, detection/tracking conditions, and athlete split-time patterns.

## Important data note
`data/sprintiq_demo_data.csv` is a **synthetic demonstration dataset** (300 athlete-race observations across 50 simulated races). It is not real athlete data and must not be presented as measured camera performance. Replace it with approved, manually verified race records and actual AI model outputs before making real-world claims.

## Quick start
1. Install Python 3.10+.
2. Open a terminal in this folder.
3. Run `pip install -r requirements.txt`.
4. Run `streamlit run src/dashboard.py`.
5. Open the local URL shown in the terminal.

## Project structure
- `data/`: synthetic demo data
- `src/analysis.py`: reusable analytics and metrics
- `src/dashboard.py`: interactive Streamlit dashboard
- `sql/schema.sql`: relational schema
- `sql/analysis_queries.sql`: example SQL analysis
- `outputs/`: generated analysis summary and charts (created when running analysis)
- `PRESENTATION.pptx`: presentation deck

## Metrics
- MAE = mean absolute timing error (seconds)
- RMSE = root mean squared timing error (seconds)
- Bias = mean signed error (AI time minus reference time)
- Top-3 exact-set agreement = whether the predicted top-three athlete set matches the reference top-three set for a race
- Rank agreement = proportion of athlete records with matching AI and reference rank

Use MAE/RMSE and error distributions for timing; do not call them "accuracy percentage". For detection, calculate precision/recall only when frame-level ground-truth labels and model detections are available. The demo table has a detection-success indicator, not frame-level TP/FP/FN, so it cannot support full object-detection precision/recall.

## Integration contract
Export one row per athlete per race, including:
`race_id, race_date, distance_m, athlete_id, ai_time_s, lighting, occlusion, camera_angle, tracking_confidence, detection_success`.
For validation, add trusted manual/photo-finish reference:
`actual_time_s, actual_rank`.
Keep timestamps, camera calibration details, model version, and frame-level labels if available.

## Recommended real-world workflow
1. Agree on timing convention and finish-line crossing definition with the athletics/project supervisor.
2. Collect approved race videos and establish a manual reference using a trusted timing process.
3. Match each AI result to the correct athlete and race.
4. Validate units, missing values, duplicate IDs, and implausible values.
5. Run the dashboard and investigate error by condition and model version.
6. Report limitations and confidence intervals; do not overstate results from small samples.

## Suggested 2-week plan
Days 1–2: confirm schema and understand the model's exported fields.
Days 3–4: clean data, data dictionary, SQL tables.
Days 5–7: EDA, timing and ranking evaluation.
Days 8–10: condition-based error investigation and dashboard.
Days 11–12: validate with supervisor / real sample if available.
Days 13–14: presentation, GitHub README, demo rehearsal.

## Limitations
- Synthetic data is only for pipeline demonstration.
- Split times are simulated, not measured by the camera.
- Tracking confidence is a model-provided proxy in the demo.
- This is not a certified photo-finish timing system.

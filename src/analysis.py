import pandas as pd
import numpy as np

REQUIRED = ["race_id", "distance_m", "athlete_id", "actual_time_s", "ai_time_s",
            "actual_rank", "ai_rank", "lighting", "occlusion", "camera_angle"]

def load_data(path):
    df = pd.read_csv(path)
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return clean_data(df)

def clean_data(df):
    df = df.copy()
    df = df.drop_duplicates(subset=["race_id", "athlete_id"])
    for col in ["actual_time_s", "ai_time_s", "tracking_confidence"]:
        if col in df:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["race_id", "athlete_id", "actual_time_s", "ai_time_s"])
    df = df[(df["actual_time_s"] > 0) & (df["ai_time_s"] > 0)]
    df["timing_error_s"] = df["ai_time_s"] - df["actual_time_s"]
    df["absolute_error_s"] = df["timing_error_s"].abs()
    df["squared_error"] = df["timing_error_s"] ** 2
    return df

def overall_metrics(df):
    e = df["timing_error_s"]
    return {
        "records": int(len(df)),
        "races": int(df["race_id"].nunique()),
        "MAE_s": float(e.abs().mean()),
        "RMSE_s": float(np.sqrt((e**2).mean())),
        "bias_s": float(e.mean()),
        "within_0_05s_pct": float((e.abs() <= 0.05).mean() * 100),
        "rank_match_pct": float((df["actual_rank"] == df["ai_rank"]).mean() * 100),
    }

def top3_agreement(df):
    vals = []
    for _, g in df.groupby("race_id"):
        actual = set(g.loc[g.actual_rank <= 3, "athlete_id"])
        predicted = set(g.loc[g.ai_rank <= 3, "athlete_id"])
        vals.append(actual == predicted)
    return float(np.mean(vals) * 100) if vals else float("nan")

def group_error(df, column):
    return (df.groupby(column)
              .agg(records=("absolute_error_s", "size"),
                   MAE_s=("absolute_error_s", "mean"),
                   median_error_s=("absolute_error_s", "median"),
                   max_error_s=("absolute_error_s", "max"))
              .reset_index()
              .sort_values("MAE_s", ascending=False))

if __name__ == "__main__":
    data = load_data("data/sprintiq_demo_data.csv")
    print("OVERALL", overall_metrics(data))
    print("TOP-3 SET AGREEMENT", round(top3_agreement(data), 2), "%")
    for c in ["lighting", "occlusion", "camera_angle", "distance_m"]:
        print("\\n", c, "\\n", group_error(data, c).to_string(index=False))

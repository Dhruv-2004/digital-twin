import sqlite3
import pandas as pd
from dowhy import CausalModel

def simulate_exercise_if_sleep_more(extra_sleep_minutes: int = 60):
    conn = sqlite3.connect("data_proc/life_twin.db")
    df = pd.read_sql("SELECT * FROM wearables", conn)
    conn.close()

    avg_sleep = df["sleep_minutes"].mean()
    avg_exercise = df["exercise_per_week"].mean()

    model = CausalModel(
        data=df,
        treatment="sleep_minutes",
        outcome="exercise_per_week",
        common_causes=[]
    )

    identified_estimand = model.identify_effect()

    estimate_cf = model.estimate_effect(
        identified_estimand,
        method_name="backdoor.linear_regression",
        control_value=avg_sleep,
        treatment_value=avg_sleep + extra_sleep_minutes,
        target_units="ate"
    )

    return {
        "original_avg_exercise": round(avg_exercise, 2),
        "simulated_avg_exercise": round(avg_exercise + estimate_cf.value, 2),
        "delta": round(estimate_cf.value, 4),
        "extra_sleep_minutes": extra_sleep_minutes
    }

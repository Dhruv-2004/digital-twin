import sqlite3
import pandas as pd
from dowhy import CausalModel

def estimate_sleep_to_steps_effect():
    # Load data
    conn = sqlite3.connect('data_proc/life_twin.db')
    df = pd.read_sql("SELECT date, sleep_minutes, sleep_efficiency, n_awakenings, exercise_per_week FROM wearables", conn)
    conn.close()

    # Clean
    df.dropna(inplace=True)
    df = df[df['sleep_minutes'] < 1000]

    # Causal model
    model = CausalModel(
    data=df,
    treatment="exercise_per_week",
    outcome="sleep_efficiency",
    common_causes=["n_awakenings", "sleep_minutes"]
    )

    # Identify and estimate
    identified_estimand = model.identify_effect()
    estimate = model.estimate_effect(
        identified_estimand,
        method_name="backdoor.linear_regression"
    )

    # Refutation
    refute = model.refute_estimate(
        identified_estimand,
        estimate,
        method_name="placebo_treatment_refuter"
    )

    # Return result as dictionary
    return {
        "causal_estimate": estimate.value,
        "refutation": str(refute)
    }

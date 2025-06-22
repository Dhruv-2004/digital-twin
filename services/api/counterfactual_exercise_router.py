from fastapi import APIRouter, Query
from services.causal.counterfactual_exercise import simulate_exercise_if_sleep_more

router = APIRouter()

@router.get("/counterfactual/exercise")
def get_exercise_counterfactual(extra_sleep: int = Query(60, description="Extra sleep in minutes")):
    return simulate_exercise_if_sleep_more(extra_sleep)

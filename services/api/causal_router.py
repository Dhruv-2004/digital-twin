from fastapi import APIRouter
from services.causal.causal_model import estimate_sleep_to_steps_effect

router = APIRouter()

@router.get("/causal/sleep-to-steps")
def get_sleep_steps_causal():
    result = estimate_sleep_to_steps_effect()
    return result

# services/api/main.py

from dotenv import load_dotenv
import os
from fastapi import FastAPI
from services.api.causal_router import router as causal_router
from services.api.counterfactual_exercise_router import router as exercise_cf_router


# 1. Load variables from .env into os.environ
load_dotenv()

# 2. Retrieve and verify
hf_key = os.getenv("HF_API_KEY")
print("HF_API_KEY loaded:", bool(hf_key))

# (Later on, you’ll add FastAPI imports, app = FastAPI(), and your endpoints here.)

app = FastAPI()

app.include_router(causal_router)
app.include_router(exercise_cf_router)
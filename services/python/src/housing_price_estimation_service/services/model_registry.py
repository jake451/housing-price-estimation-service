from pathlib import Path
import joblib
import uuid
from datetime import datetime, timezone

MODELS_DIR = Path("models")
MODELS_DIR.mkdir(parents=True, exist_ok=True)

def generate_model_id() -> str:
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%SZ")
    suffix = uuid.uuid4().hex[:6]
    return f"{timestamp}_{suffix}"


def get_latest_model_id() -> str:
    model_dirs = sorted(
        [d.name for d in MODELS_DIR.iterdir() if d.is_dir()]
    )
    if not model_dirs:
        raise FileNotFoundError("No trained models found.")
    return model_dirs[-1]


def load_model(model_id: str):
    if model_id == "latest":
        model_id = get_latest_model_id()

    model_path = MODELS_DIR / model_id / "model.joblib"

    if not model_path.exists():
        raise FileNotFoundError(f"Model not found: {model_id}")

    model = joblib.load(model_path)
    return model_id, model
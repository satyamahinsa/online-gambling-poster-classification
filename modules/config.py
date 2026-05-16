from pathlib import Path
import torch

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
BASE_DIR = Path(__file__).resolve().parent
WORKSPACE_DIR = BASE_DIR.parent
MODEL_PATH = WORKSPACE_DIR / "models" / "best_xlm_roberta_optuna_20.pt"
MAX_LEN = 128

if __name__ == "__main__":
    print(f"Device: {DEVICE}")
    print(f"Base Directory: {BASE_DIR}")
    print(f"Workspace Directory: {WORKSPACE_DIR}")
    print(f"Model Path: {MODEL_PATH}")
    print(f"Max Length: {MAX_LEN}")
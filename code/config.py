"""Ortak proje ayarları. Değiştirirken gruba haber verelim (PROJE_GUNLUGU.md)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # IDM klasörü
DATA_PATH = ROOT / "Project_IDM_2026" / "IBM_HR_Attrition_Modified.csv"
TARGET = "Attrition"
RANDOM_STATE = 42
TEST_SIZE = 0.2
CV_FOLDS = 5

FIG_DIR = ROOT / "outputs" / "figures"
TABLE_DIR = ROOT / "outputs" / "tables"
MODEL_DIR = ROOT / "outputs" / "models"
for d in (FIG_DIR, TABLE_DIR, MODEL_DIR):
    d.mkdir(parents=True, exist_ok=True)
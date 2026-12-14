import pandas as pd
import numpy as np
import os 
from pathlib import Path


data_dir = Path('C:\\Users\\ffiame\\OneDrive - Globo Comunicação e Participações sa\\Área de Trabalho\\IA\\aulas\\Mãos a pratica)')

X_full = pd.read_csv(data_dir / "train.csv", index_col="Id")
X_full_test = pd.read_csv(data_dir / "test.csv", index_col="Id")

X_full.head()

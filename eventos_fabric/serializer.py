from datetime import date, datetime, time as dt_time

import numpy as np
import pandas as pd


def to_json_value(value):
    """Convierte un valor de celda Excel a un tipo serializable en JSON."""
    if pd.isna(value):
        return None
    if isinstance(value, pd.Timestamp):
        return value.to_pydatetime().isoformat()
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, dt_time):
        return value.isoformat()
    if isinstance(value, np.generic):
        return value.item()
    return value

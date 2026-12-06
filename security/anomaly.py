"""
Anomaly Detection Utilities
Statistical and velocity-based anomaly detection for market data and system events.
"""
import numpy as np
from typing import List, Dict

class AnomalyDetector:
    def __init__(self, threshold_z: float = 3.0):
        self.threshold_z = threshold_z

    def detect_price_anomaly(self, prices: List[float]) -> Dict:
        if len(prices) < 10:
            return {"anomaly": False}
        arr = np.array(prices)
        mean = np.mean(arr[:-1])
        std = np.std(arr[:-1]) + 1e-8
        z = abs(arr[-1] - mean) / std
        return {"anomaly": z > self.threshold_z, "zscore": float(z), "type": "price"}

    def detect_volume_spike(self, volumes: List[float]) -> Dict:
        if len(volumes) < 5:
            return {"anomaly": False}
        recent = np.mean(volumes[-3:])
        baseline = np.mean(volumes[:-3]) + 1e-8
        ratio = recent / baseline
        return {"anomaly": ratio > 5.0, "ratio": float(ratio), "type": "volume"}

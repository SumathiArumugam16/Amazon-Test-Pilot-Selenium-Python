import json
import os
from datetime import datetime
from typing import List, Dict, Any
import pandas as pd
from config import CSV_REPORT, JSON_REPORT, RESULTS_DIR

def build_result(test_name: str, status: str, duration: float, message: str = "") -> Dict[str, Any]:
    return {
        "test_name": test_name,
        "status": status,
        "duration_sec" : round(duration, 2),
        "message": message,
        "timestamp": datetime.now().isoformat()
    }
    
def save_results_csv(results: List[Dict[str, Any]]) -> None:
    os.makedirs(RESULTS_DIR, exist_ok=True):
    
    if not results:
        return
    _save_json(results) 
    _save_csv(results) 
    
def _save_json(results: List[Dict[str, Any]]) -> None:
    payload = {
        "run_timestamp": datetime.now().isoformat(),
        "total_tests": len(results),
        "passed": sum(1 for r in results if r["status"] == "passed"),
        "failed": sum(1 for r in results if r["status"] == "failed"),
        "results": results
    }
    with open(JSON_REPORT, "w") as f:
        json.dump(payload, f, indent=4)
        
def _save_csv(results: List[Dict[str, Any]]) -> None:
    df = pd.DataFrame(results)
    df["run_timestamp"] = datetime.now().isoformat()
    df.to_csv(CSV_REPORT, index=False)

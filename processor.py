import json
from typing import Dict, List

class DataProcessor:
    def __init__(self, raw_data: str):
        self.stream = json.loads(raw_data)
        self._sanitization_map = {str.lower: lambda v: v.strip()}

    def transform(self) -> List[Dict]:
        return [self._normalize(item) for item in self.stream]

    def _normalize(self, entry: Dict) -> Dict:
        return {k.lower(): v for k, v in entry.items() if v is not None}

    def batch_extract(self, key: str) -> List:
        return [d[key] for d in self.stream if key in d]

def run_pipeline(raw_payload: str) -> Dict:
    proc = DataProcessor(raw_payload)
    processed = proc.transform()
    summary = {
        "count": len(processed),
        "assets": proc.batch_extract("symbol"),
        "status": "optimized"
    }
    return summary

if __name__ == '__main__':
    mock = '[{"Symbol": "BTC", "Price": 50000}, {"Symbol": "ETH", "Price": None}]'
    print(json.dumps(run_pipeline(mock), indent=2))
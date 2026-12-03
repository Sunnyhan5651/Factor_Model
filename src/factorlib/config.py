import json
import os
from dataclasses import dataclass
from pathlib import Path


def _load_krx_key() -> str:
    """환경변수 → 저장소 루트의 config.json (git에 올리지 않음) 순서로 키를 찾는다."""
    if os.environ.get("KRX_API_KEY"):
        return os.environ["KRX_API_KEY"].strip()
    path = Path(__file__).resolve().parents[2] / "config.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8")).get("KRX_API_KEY", "").strip()
    return ""


KRX_API_KEY: str = _load_krx_key()
KRX_API_BASE: str = "https://data-dbg.krx.co.kr/svc/apis"

TAX_BY_YEAR: dict[int, float] = {
    2016: 23.0, 2017: 23.0, 2018: 23.0, 2019: 23.0,
    2020: 23.0, 2021: 23.0, 2022: 23.0,
    2023: 20.0, 2024: 18.0, 2025: 15.0,
}
TAX_DEFAULT: float = 15.0

@dataclass
class Params:
    lookback_long: int = 12   # 12개월 누적 수익률 (12-1 모멘텀)
    lookback_skip: int = 1
    universe_size: int = 200
    min_price: float = 500.0
    n_quantile: int = 5
    commission_bps: float = 1.5
    slippage_bps: float = 3.0
    start: str = "2016-01-01"
    end: str = "2024-12-31"

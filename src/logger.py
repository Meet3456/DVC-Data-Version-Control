import logging
from pathlib import Path
import datetime as dt

def create_log_path(module_name: str) -> Path:
    """Create a log file path based on the module name and current date."""
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
    date_str = dt.datetime.now().strftime("%Y-%m-%d")
    log_file = log_dir / f"{module_name}_{date_str}.log"
    return log_file
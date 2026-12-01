import logging
import logging.handlers
import json
import os
import sys
from datetime import datetime, timezone

os.makedirs("logs", exist_ok=True)
class JSONFormatter(logging.Formatter):

    def format(self, record):

        log_data = {
            "timestamp": datetime.fromtimestamp(
                record.created, timezone.utc
            ).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module
        }
        if hasattr(record, "user_id"):
            log_data["user_id"] = record.user_id

        if hasattr(record, "status"):
            log_data["status"] = record.status

        if record.exc_info:
            log_data["exception"] = self.formatException(
                record.exc_info
            )

        return json.dumps(log_data)

class HealthCheckFilter(logging.Filter):

    def filter(self, record):
        return "/health" not in record.getMessage()

logger = logging.getLogger("my_application")
logger.setLevel(logging.DEBUG)
logger.propagate = False
console_handler = logging.StreamHandler(sys.stderr)
console_handler.setLevel(logging.DEBUG)
console_format = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)
console_handler.setFormatter(console_format)
file_handler = logging.FileHandler(
    "logs/app.log",
    encoding="utf-8"
)
file_handler.setLevel(logging.INFO)
file_format = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
file_handler.setFormatter(file_format)
file_handler.addFilter(HealthCheckFilter())
rotating_handler = logging.handlers.RotatingFileHandler(
    "logs/rotating.log",
    maxBytes=1024 * 1024,
    backupCount=3,
    encoding="utf-8"
)
rotating_handler.setLevel(logging.DEBUG)
rotating_handler.setFormatter(file_format)
timed_handler = logging.handlers.TimedRotatingFileHandler(
    "logs/daily.log",
    when="midnight",
    interval=1,
    backupCount=7,
    encoding="utf-8"
)
timed_handler.setLevel(logging.INFO)
timed_handler.setFormatter(file_format)
json_handler = logging.FileHandler(
    "logs/app.json",
    encoding="utf-8"
)
json_handler.setLevel(logging.DEBUG)
json_handler.setFormatter(JSONFormatter())
monitoring_handler = logging.StreamHandler(sys.stdout)
monitoring_handler.setLevel(logging.WARNING)
monitoring_handler.setFormatter(JSONFormatter())
logger.addHandler(console_handler)
logger.addHandler(file_handler)
logger.addHandler(rotating_handler)
logger.addHandler(timed_handler)
logger.addHandler(json_handler)
logger.addHandler(monitoring_handler)

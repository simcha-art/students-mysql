import logging

logging.basicConfig(
    handlers=[
        logging.FileHandler("logs/app.log", encoding="utf-8"),
        logging.StreamHandler()
    ],
    format="%(asctime)s | %(levelname)s | %(module)s | line: %(lineno)s | %(message)s",
    level=logging.INFO
)

logger = logging.getLogger(__name__)

logging.getLogger("watchfiles").setLevel(logging.WARNING)
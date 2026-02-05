
import logging
logging.basicConfig(filename="logs/medix.log", level=logging.INFO)
def log_event(event, msg):
    logging.info(f"{event}: {msg}")

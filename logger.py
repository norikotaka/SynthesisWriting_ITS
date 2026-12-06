"""Record student interaction events in participant-specific JSONL files.
Logs are stored on the machine running the application.
Hosted Streamlit logs are not available.
"""

import json
from datetime import datetime, timezone
from pathlib import Path

# The directory is automatically created when the first event is logged.
LOG_DIR = Path(__file__).parent / "logs"


def log_event(participant_id, condition, event, **details):
    """Append an interaction event to a participant-specific JSONL file.

    Args:
        participant_id (str): Unique participant identifier.
        condition (int): Selected feedback condition.
        event (str): Name of the interaction event.
        **details: Additional JSON-serializable event information.

    Returns:
        dict: The recorded interaction event.

    Raises:
        OSError: If the log directory or file cannot be written.
        TypeError: If event information cannot be serialized as JSON.
    """
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "participant_id": participant_id,
        "condition": condition,
        "event": event,
        **details
    }

    # Append one JSON object per line without overwriting previous events.
    with (LOG_DIR / f"{participant_id}.jsonl").open(
        "a", encoding="utf-8"
    ) as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")

    return record

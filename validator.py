"""Sports event validation rules and logic."""

VALID_EVENT_TYPES = {'goal', 'foul', 'yellow_card', 'red_card', 'substitution'}
MIN_MINUTE = 0
MAX_MINUTE = 120


def validate_event(event, seen_events):
    """Validate a single event and return list of errors."""
    errors = []
    
    # Rule 1: event_type validation
    event_type = event.get('event_type', '').strip()
    if event_type not in VALID_EVENT_TYPES:
        errors.append(f"Invalid event_type '{event_type}'. Must be one of {VALID_EVENT_TYPES}")
    
    # Rule 2: minute validation
    try:
        minute = int(event['minute'])
        if minute < MIN_MINUTE or minute > MAX_MINUTE:
            errors.append(f"Minute {minute} out of range. Must be between {MIN_MINUTE} and {MAX_MINUTE}")
    except (ValueError, KeyError):
        errors.append(f"Invalid or missing minute value")
    
    # Rule 3: goal events must have valid player_id
    player_id = event.get('player_id', '').strip()
    if event_type == 'goal' and not player_id:
        errors.append("Goal events must have a valid player_id")
    
    # Rule 4: no duplicate events
    event_key = (event_type, event.get('minute', ''), player_id)
    if event_key in seen_events:
        errors.append(f"Duplicate event: {event_type} at minute {event.get('minute')} by player {player_id}")
    else:
        seen_events.add(event_key)
    
    return errors

"""Main entry point for sports event validation."""
import sys
from data_loader import load_events
from validator import validate_event
from reporter import generate_report


def validate_sports_data(filepath):
    """Validate sports event data from CSV file."""
    events = load_events(filepath)
    validation_results = {}
    seen_events = set()
    
    for event in events:
        event_id = event.get('event_id', 'unknown')
        errors = validate_event(event, seen_events)
        validation_results[event_id] = errors
    
    report = generate_report(len(events), validation_results)
    print(report)
    
    return sum(len(errors) for errors in validation_results.values()) == 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python main.py <csv_file_path>")
        sys.exit(1)
    
    csv_file = sys.argv[1]
    success = validate_sports_data(csv_file)
    sys.exit(0 if success else 1)

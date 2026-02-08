"""CSV data loading functionality."""
import csv


def load_events(filepath):
    """Load events from CSV file."""
    events = []
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            events.append(row)
    return events

"""Validation report generation."""


def generate_report(total_events, validation_results):
    """Generate structured validation report."""
    total_errors = sum(len(errors) for errors in validation_results.values())
    
    report = []
    report.append("=" * 60)
    report.append("SPORTS EVENT VALIDATION REPORT")
    report.append("=" * 60)
    report.append(f"Total events checked: {total_events}")
    report.append(f"Total errors found: {total_errors}")
    report.append("=" * 60)
    
    if total_errors == 0:
        report.append("\n✓ All events passed validation!")
    else:
        report.append("\nERRORS BY EVENT:\n")
        for event_id, errors in validation_results.items():
            if errors:
                report.append(f"Event ID: {event_id}")
                for error in errors:
                    report.append(f"  - {error}")
                report.append("")
    
    return "\n".join(report)

"""JSON reporting helpers for synthetic message analysis."""
import json
from pathlib import Path
from datetime import datetime, timezone

def build_report(*, records=None, issues=None, audit_events=None, metadata=None):
    records = list(records or []); issues = list(issues or []); audit_events = list(audit_events or [])
    def plain(item):
        return item.to_dict() if hasattr(item, 'to_dict') else item
    return {
      'report_type':'phase6_synthetic_analysis',
      'generated_at':datetime.now(timezone.utc).isoformat(),
      'metadata':dict(metadata or {}),
      'summary':{'record_count':len(records),'issue_count':len(issues),'audit_event_count':len(audit_events)},
      'records':[plain(item) for item in records],
      'issues':[plain(item) for item in issues],
      'audit_events':[plain(item) for item in audit_events],
    }
def write_json_report(report, output_path):
    path=Path(output_path); path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2, sort_keys=True, default=str)+'\n', encoding='utf-8')
    return path

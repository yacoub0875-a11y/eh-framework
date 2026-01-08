import json
def export_json(d,f="reports/report.json"):
    json.dump(d,open(f,"w"),indent=4)

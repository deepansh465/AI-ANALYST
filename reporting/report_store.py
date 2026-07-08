_latest_report = ""


def save_report(report: str):
    global _latest_report
    _latest_report = report


def get_report():
    return _latest_report
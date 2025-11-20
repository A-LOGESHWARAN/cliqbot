import re

def extract_deadline(text):
    text = text.lower()

    m1 = re.search(r"\b(\d{1,2} (jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]* \d{4})\b", text)
    m2 = re.search(r"\b(\d{1,2} (jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec))\b", text)
    m3 = re.search(r"\b(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})\b", text)

    if m1: return m1.group(1)
    if m2: return m2.group(1)
    if m3: return m3.group(1)
    return None


def extract_task_title(text):
    return " ".join(text.split()[:7])


def is_question(text):
    return "?" in text or text.lower().startswith(("what", "why", "how", "when"))


def is_assignment(text):
    return "will do" in text.lower() or "assigned to" in text.lower()

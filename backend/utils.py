import uuid
from datetime import datetime

def generate_case_id():
    return "CASE-" + str(uuid.uuid4())[:8]

def generate_sos_id():
    return "SOS-" + str(uuid.uuid4())[:8]

def get_current_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
import re
from datetime import datetime

def validate_patient_data(
    dob,
    email,
    glucose,
    haemoglobin,
    cholesterol
):

    email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    if not re.match(email_regex, email):

        return False, "Invalid Email Address"

    dob_date = datetime.strptime(dob, "%Y-%m-%d")

    if dob_date > datetime.now():

        return False, "DOB cannot be future date"

    try:

        float(glucose)
        float(haemoglobin)
        float(cholesterol)

    except:

        return False, "Blood values must be numeric"

    return True, "Valid"
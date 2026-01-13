import pandas as pd
import smtplib
from email.mime.text import MIMEText


def lookup_code(code):
    try:
        code = code.strip().upper()

        # ICD-10 basic mock response
        if code.startswith("E") or code.startswith("A") or code.startswith("Z") or code.startswith("F"):
            return {
                'type': 'ICD-10',
                'title': code,
                'description': 'ICD-10 code recognized. Description unavailable in lightweight mode.',
                'medicare_cost': 'N/A',
                'private_range': 'Not applicable'
            }

        # CPT code fallback
        if code.isdigit():
            return {
                'type': 'CPT',
                'title': code,
                'description': 'CPT code recognized. Medicare cost varies by location.',
                'medicare_cost': 'Varies by location',
                'private_range': 'Est. $100–$150'
            }

        return {'error': 'Code not found'}

    except Exception as e:
        return {'error': f'Lookup failed: {str(e)}'}


def send_result_email(to_email, result_data):
    print(f"Sending email to {to_email} with result:")
    print(result_data)

"""
Validation utilities
"""
import re


def validate_sa_phone_number(phone: str) -> bool:
    """
    Validate South African phone number
    Accepts formats: +27821234567, 0821234567
    """
    pattern = r'^(\+27|0)[6-8][0-9]{8}$'
    return bool(re.match(pattern, phone.replace(' ', '')))


def validate_sa_id_number(id_number: str) -> bool:
    """
    Validate South African ID number with Luhn algorithm
    """
    if not id_number or len(id_number) != 13:
        return False

    if not id_number.isdigit():
        return False

    # Luhn algorithm checksum validation
    digits = [int(d) for d in id_number]
    checksum = 0

    for i in range(12):
        if i % 2 == 0:
            checksum += digits[i]
        else:
            doubled = digits[i] * 2
            checksum += doubled if doubled < 10 else doubled - 9

    return (10 - (checksum % 10)) % 10 == digits[12]


def extract_dob_from_id(id_number: str) -> str:
    """
    Extract date of birth from SA ID number
    Returns format: YYYY-MM-DD
    """
    if not validate_sa_id_number(id_number):
        return None

    yy = int(id_number[0:2])
    mm = id_number[2:4]
    dd = id_number[4:6]

    # Determine century
    current_year = 2025
    year = 2000 + yy if yy <= (current_year - 2000) else 1900 + yy

    return f"{year}-{mm}-{dd}"


def validate_bank_account_number(account_number: str) -> bool:
    """
    Basic validation for SA bank account numbers
    """
    # Remove spaces and check if numeric
    account = account_number.replace(' ', '')
    return account.isdigit() and 8 <= len(account) <= 11

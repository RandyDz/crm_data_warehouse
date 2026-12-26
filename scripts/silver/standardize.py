import re
import pandas as pd


def normalize_text(value):

    if pd.isna(value):
        return None

    value = str(value).strip()

    if value.lower() in ["", "nan", "none", "null"]:
        return None

    return value


def normalize_name(value):

    value = normalize_text(value)

    if value is None:
        return None

    value = value.lower()

    value = re.sub(
        r"^(pak|bapak|ibu|bu|bpk|nyonya|ny)\.?\s+",
        "",
        value
    )

    value = re.sub(
        r"[^\w\s]",
        " ",
        value
    )

    value = re.sub(
        r"\s+",
        " ",
        value
    )

    return value.strip()


def normalize_phone(value):

    value = normalize_text(value)

    if value is None:
        return None

    digits = re.sub(r"\D", "", value)

    if digits.startswith("0"):
        digits = "62" + digits[1:]

    elif digits.startswith("8"):
        digits = "62" + digits

    if not digits.startswith("62"):
        return None

    return "+" + digits


def normalize_tracking(value):

    value = normalize_text(value)

    if value is None:
        return None

    value = re.sub(
        r"[\s\-]",
        "",
        value
    )

    return value.upper()

def validate_phone(phone):

    if pd.isna(phone):
        return False

    digits = str(phone).replace("+", "")

    return (
        digits.isdigit()
        and digits.startswith("62")
        and 10 <= len(digits) <= 15
    )

def clean_customer_dataframe(df):

    df = df.copy()

    df["customer_name_raw"] = df["customer_name"]

    df["phone_number_raw"] = df["phone_number"]

    df["tracking_number_raw"] = df["tracking_number"]

    df["customer_name_normalized"] = (
        df["customer_name"]
        .apply(normalize_name)
    )

    df["phone_number_normalized"] = (
        df["phone_number"]
        .apply(normalize_phone)
    )

    df["tracking_number_normalized"] = (
        df["tracking_number"]
        .apply(normalize_tracking)
    )

    df["phone_valid"] = (
        df["phone_number_normalized"]
        .apply(validate_phone)
    )

    return df
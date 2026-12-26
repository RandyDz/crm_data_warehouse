import pandas as pd


CRM1_MAPPING = {
    "Tgl": "order_date",
    "NAMA PENERIMA": "customer_name",
    "NOMOR": "phone_number",
    "DETAIL ALAMAT": "address",
    "PROV": "province",
    "KAB/KOTA": "city",
    "KECAMATAN": "district",
    "KODE POS": "postal_code",
    "EKSPEDISI": "courier",
    "RESI": "tracking_number",
    "METODE PEMBAYARAN": "payment_method",
    "HARGA TOTAL": "total_price",
    "ONGKOS KIRIM": "shipping_cost",
    "KODE SKU": "sku",
    "NAMA CS/CRM": "crm_operator"
}


CRM2_MAPPING = {
    "DATE": "order_date",
    "CUSTOMER": "customer_name",
    "NOMOR HP": "phone_number",
    "ADRESS": "address",
    "KABUPATEN": "city",
    "KECAMATAN": "district",
    "KODE POS": "postal_code",
    "EKSPEDISI": "courier",
    "RESI": "tracking_number",
    "METODE PEMBAYARAN": "payment_method",
    "HARGA TOTAL": "total_price",
    "ONGKOS KIRIM": "shipping_cost",
    "SKU": "sku",
    "CS NAME": "crm_operator"
}


def map_crm_columns(df, source_system):

    df = df.copy()

    if source_system == "CRM_1":
        mapping = CRM1_MAPPING

    elif source_system == "CRM_2":
        mapping = CRM2_MAPPING

    else:
        raise ValueError("Unknown source system")

    df = df.rename(columns=mapping)

    # Kolom wajib untuk proses standardisasi
    required_columns = [
        "customer_name",
        "phone_number",
        "tracking_number"
    ]

    for column in required_columns:
        if column not in df.columns:
            df[column] = None

    return df
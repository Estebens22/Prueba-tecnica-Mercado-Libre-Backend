import pandas as pd
import numpy as np

KEYWORDS_NEW = ["nuevo", "sellado", "sin uso", "original"]
KEYWORDS_USED = ["usado", "segunda mano", "reacondicionado", "refurbished"]

# 👇 ESTE ES EL CONTRATO DEL MODELO (training)
MODEL_FEATURES = [
    "price_log",
    "initial_quantity",
    "num_images_log",
    "sold_quantity_log",
    "has_stock",
    "free_shipping",
    "accepts_mp",
    "kw_new",
    "kw_used",
    "title_len",
    "category_id",
    "listing_type_id",
    "shipping_mode",
]


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # -----------------------------
    # Garantizar columnas crudas
    # -----------------------------
    RAW_DEFAULTS = {
        "price": 0,
        "initial_quantity": 0,
        "available_quantity": 0,
        "sold_quantity": 0,
        "pictures": [],
        "shipping": {},
        "accepts_mercadopago": False,
        "category_id": "UNKNOWN",
        "listing_type_id": "UNKNOWN",
        "title": "",
    }

    for col, default in RAW_DEFAULTS.items():
        if col not in df.columns:
            df[col] = default

    # -----------------------------
    # Feature engineering
    # -----------------------------
    df["num_images"] = df["pictures"].apply(
        lambda x: len(x) if isinstance(x, list) else 0
    )
    df["num_images_log"] = np.log1p(df["num_images"])

    df["price_log"] = df["price"].apply(
        lambda x: 0 if pd.isna(x) or x <= 0 else np.log1p(x)
    )

    df["sold_quantity_log"] = np.log1p(df["sold_quantity"].fillna(0))
    df["has_stock"] = df["available_quantity"].fillna(0) > 0

    df["free_shipping"] = df["shipping"].apply(
        lambda x: x.get("free_shipping", False) if isinstance(x, dict) else False
    )

    df["accepts_mp"] = df["accepts_mercadopago"].fillna(False)

    text = df["title"].fillna("").str.lower()
    df["kw_new"] = text.apply(lambda x: any(k in x for k in KEYWORDS_NEW))
    df["kw_used"] = text.apply(lambda x: any(k in x for k in KEYWORDS_USED))
    df["title_len"] = text.str.len()

    # shipping_mode puede no existir
    if "shipping_mode" not in df.columns:
        df["shipping_mode"] = "unknown"

    # -----------------------------
    # Alinear EXACTAMENTE al modelo
    # -----------------------------
    for col in MODEL_FEATURES:
        if col not in df.columns:
            df[col] = 0

    return df[MODEL_FEATURES]
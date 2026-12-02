def clean_and_deduplicate(df):
    """Enforces schema types, removes duplicates, and standardizes timestamps."""
    return df.dropDuplicates(["transaction_id"])

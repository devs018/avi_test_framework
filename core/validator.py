def validate_enabled(vs_data, expected=True):
    actual = vs_data.get("enabled")
    if actual != expected:
        raise Exception(
            f"Validation failed: expected enabled={expected}, got {actual}"
        )
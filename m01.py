COUNTRY_MAPPING = {
    "IT": 1,
    "DE": 2,
    "FR": 3,
    "ES": 4,
    "US": 5,
}


def build_features(payload: dict) -> list[float]:
    required_fields = ["age", "income", "total_debt", "country"]

    for field in required_fields:
        if field not in payload:
            raise ValueError(f"Missing required field: {field}")

    age = payload["age"]
    income = payload["income"]
    total_debt = payload["total_debt"]
    country = payload["country"].upper()

    if age < 0:
        raise ValueError("age cannot be negative")

    if income < 0:
        raise ValueError("income cannot be negative")

    if total_debt < 0:
        raise ValueError("total_debt cannot be negative")

    debt_ratio = 0.0 if income == 0 else total_debt / income
    country_encoded = COUNTRY_MAPPING.get(country, 0)

    return [
        float(age),
        float(income),
        float(debt_ratio),
        float(country_encoded),
    ]


example = {
    "age": -10,
    "income": 50000,
    "total_debt": 10000,
    "country": "IT",
}

print(build_features(example))
import os

# Tarifs en USD par token (tranche contexte ≤ 128 K tokens)
MODEL_PRICING: dict[str, dict[str, float]] = {
    "gemini/gemini-2.5-flash-lite": {
        "input":  0.1 / 1_000_000,
        "output": 0.40  / 1_000_000,
    },
}

USD_TO_EUR = 0.92

_W = 45  # largeur du tableau


def print_cost_summary(token_usage, model: str | None = None) -> None:
    if model is None:
        model = os.getenv("MODEL", "gemini/gemini-2.5-flash-lite")

    prompt_tokens     = getattr(token_usage, "prompt_tokens", 0) or 0
    completion_tokens = getattr(token_usage, "completion_tokens", 0) or 0
    total_tokens      = getattr(token_usage, "total_tokens", 0) or (prompt_tokens + completion_tokens)
    requests          = getattr(token_usage, "successful_requests", 0) or 0

    pricing = MODEL_PRICING.get(model)

    line  = "━" * _W
    sep   = "─" * _W

    print(f"\n{line}")
    print(f" Résumé de consommation")
    print(line)
    print(f" Modèle          : {model}")
    print(f" Appels API      : {requests:>6}")
    print(f" Tokens entrée   : {prompt_tokens:>10,}".replace(",", " "))
    print(f" Tokens sortie   : {completion_tokens:>10,}".replace(",", " "))
    print(f" Total tokens    : {total_tokens:>10,}".replace(",", " "))
    print(sep)

    if pricing:
        cost_usd = prompt_tokens * pricing["input"] + completion_tokens * pricing["output"]
        cost_eur = cost_usd * USD_TO_EUR
        print(f" Coût estimé     : ${cost_usd:.6f}  (€{cost_eur:.6f})")
    else:
        print(f" Coût estimé     : tarif inconnu pour '{model}'")
        print(f"                   (ajoutez-le dans costs.py)")

    print(f"{line}\n")

import json
import re
from pathlib import Path

BANNED_WORDS = {
    "cheap",
    "stale",
    "artificial",
    "chemical",
    "preservatives",
    "mass-produced",
    "factory-made",
}

PLATFORM_LIMITS = {
    "x": 280,
    "instagram": 2200,
    "linkedin": 3000,
}

WARM_HINTS = {
    "fresh",
    "homemade",
    "baked",
    "warm",
    "hyderabad",
    "barakah bakes",
    "@ausp5825",
    "chai",
    "winter",
    "order",
    "dm",
    "whatsapp",
}


def check_draft(idea: str, platform: str, text: str) -> dict:
    p = platform.strip().lower()
    lower = text.lower()
    issues = []

    limit = PLATFORM_LIMITS.get(p, 2000)
    if len(text.strip()) == 0:
        issues.append("empty_text")
    if len(text) > limit:
        issues.append(f"exceeds_{p}_limit_{len(text)}>{limit}")

    found_banned = [
        w for w in BANNED_WORDS if re.search(rf"\b{re.escape(w)}\b", lower)
    ]
    if found_banned:
        issues.append(f"banned_words:{','.join(sorted(found_banned))}")

    has_warmth = any(h in lower for h in WARM_HINTS)
    if not has_warmth:
        issues.append("missing_warm_homemade_cue")

    has_cta = any(
        k in lower for k in ["dm", "order", "book", "pre-order", "message", "link", "grab", "try"]
    )
    if not has_cta:
        issues.append("missing_cta")

    return {
        "idea": idea,
        "platform": platform,
        "char_count": len(text),
        "passed": len(issues) == 0,
        "issues": issues,
    }


def run_evaluation(sample_items: list[dict]) -> dict:
    results = [
        check_draft(item["idea"], item["platform"], item["text"])
        for item in sample_items
    ]
    passed_count = sum(1 for r in results if r["passed"])
    return {
        "total_drafts": len(results),
        "passed": passed_count,
        "failed": len(results) - passed_count,
        "estimated_extra_ai_cost_usd": 0.0,
        "details": results,
    }


if __name__ == "__main__":
    # Sample test set (replace or load your generated drafts JSON)
    sample_drafts = [
        {
            "idea": "Winter evening chai & flaky khasta tikiya box in Hyderabad",
            "platform": "X",
            "text": "Chilly Hyderabad evening + warm chai + flaky homemade khasta tikiya from Barakah Bakes (@Ausp5825). Freshly baked to order—DM to book your box!",
        },
        {
            "idea": "Winter evening chai & flaky khasta tikiya box in Hyderabad",
            "platform": "Instagram",
            "text": "Nothing beats warm chai on a cool Hyderabad evening with freshly baked khasta tikiya from Barakah Bakes (@Ausp5825). Prepared in small batches with a homemade touch. DM us to order your winter box today!",
        },
        {
            "idea": "Winter evening chai & flaky khasta tikiya box in Hyderabad",
            "platform": "LinkedIn",
            "text": "At Barakah Bakes (@Ausp5825) in Hyderabad, seasonal tea-time boxes like our winter khasta tikiya pair homemade recipes with small-batch freshness. Pre-orders open via DM for weekend gatherings.",
        },
    ]

    summary = run_evaluation(sample_drafts)
    Path("eval_report.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"Passed: {summary['passed']}/{summary['total_drafts']} (Extra AI cost: ${summary['estimated_extra_ai_cost_usd']})")
"""Check, filter or refresh the Q Solutions model catalog using Python 3."""
import argparse
from datetime import date
from decimal import Decimal
import json
import math
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit


HERE = Path(__file__).resolve().parent
GROUPS = {
    "reasoning": "Reasoning and research",
    "coding": "Coding and tool use",
    "documents": "Document and visual analysis",
    "multilingual": "Multilingual extraction and summarization",
    "volume": "Low-cost, high-volume work",
}
ACCESS = {
    "api_only": "Hosted API",
    "api_and_weights": "API and weights",
    "weights_only": "Weights",
}
SOURCE_TYPES = {
    "direct_api": "direct API",
    "managed_api": "managed API",
    "weight_download": "weights",
    "ollama_local": "Ollama local",
    "ollama_cloud": "Ollama Cloud",
}
# Preferred speed evidence first. The units retain the bounds recorded by the source.
SPEED_FORMATS = {
    "output_throughput": {"tokens/s": "{} tokens/s"},
    "time_to_first_token": {"s": "{} s to first token", "ms": "{} ms to first token"},
    "relative_speed": {
        "× upper bound": "up to {}×",
        "× lower bound": "more than {}×",
        "×": "{}×",
        "times baseline": "{}×",
        "%": "{}% increase",
    },
}
COST_KEYS = ("input", "output", "overall")
MEMORY_KINDS = {"ram": "RAM", "vram": "VRAM", "unified": "unified memory", "system_unspecified": "memory"}
MEMORY_BASES = {
    "published_minimum": "published minimum",
    "published_guidance": "guidance",
    "documented_fit": "documented fit",
}
BENCHMARK_GUIDE = "benchmarks.md"
BENCHMARK_BEGIN = "<!-- BEGIN BENCHMARK GUIDE -->"
BENCHMARK_END = "<!-- END BENCHMARK GUIDE -->"
BENCHMARK_GROUPS = {
    "coding": "Coding and tool use",
    "vision": "Vision and documents",
    "reasoning": "Mathematics, science, and general knowledge",
    "language": "Instructions, long context, and languages",
    "workflows": "Application workflows",
}
LOCAL_GUIDE = "local-runtimes.md"
LOCAL_BEGIN = "<!-- BEGIN LOCAL MODEL TABLE -->"
LOCAL_END = "<!-- END LOCAL MODEL TABLE -->"
WEIGHT_RUNTIMES = {
    "transformers": ("Transformers", "hugging-face-transformers"),
    "llama_cpp": ("llama.cpp", "llamacpp"),
    "vllm": ("vLLM", "vllm"),
    "sglang": ("SGLang", "sglang"),
}
BEGIN = "<!-- BEGIN MODEL TABLES -->"
END = "<!-- END MODEL TABLES -->"


TIERS = ("S", "A", "B", "C", "Unrated")
LABELS = dict(zip(TIERS, ("Frontier", "Advanced", "Competitive", "Basic", "Insufficient evidence")))
STATUSES = ("Supported", "Limited", "Tool-based", "Unsupported", "Undocumented")
INDICES = ("overall", "coding")
TOPS = (*INDICES, "use-case")
TITLES = {"overall": "Overall", "coding": "Software development", "use-case": "By use case"}
ACCESS["reference_only"] = "Access unverified"
COMPONENTS = {"frontiercode-v2.0": "FrontierCode-AA 2.0", "terminal-bench-v4": "Terminal-Bench 4.1",
              "swe-atlas-qna": "SWE-Atlas-QnA-AA"}


def capability_names(catalog):
    return [key for group in catalog["capability_groups"].values() for key in group]


def score(model, index):
    return model["evaluations"].get(index, {}).get("score")


def leaders(catalog):
    return {key: max((score(m, key) or 0 for m in catalog["models"]), default=0) for key in INDICES}


def tier(value, leader, policy):
    if value is None or not leader:
        return "Unrated"
    # Compare before rounding the percentage shown to readers.
    return next(t for t in TIERS[:-1] if 100 * value >= policy[t] * leader)


def ranked(models, index):
    def order(m):
        result = m["evaluations"][index]
        cost = result["usd"]
        return -result["score"], math.inf if cost is None else cost, m["id"]
    return sorted((m for m in models if score(m, index) is not None), key=order)


def shortlist(catalog, index):
    if index == "use-case":
        by_id = {m["id"]: m for m in catalog["models"]}
        return [by_id[catalog["picks"][g]] for g in GROUPS]
    chosen = ranked(catalog["models"], index)[:5]
    # Cost only decides inclusion at the cutoff. Display shared ranks by name.
    return sorted(chosen, key=lambda m: (-score(m, index), m["name"].casefold()))


def deployment(m):
    return {"api_only": "Cloud", "weights_only": "Local", "api_and_weights": "Hybrid",
            "reference_only": "Access unverified"}[m["access"]]


def available(m):
    return m["access"] != "reference_only" and m["availability"] != "retired"


def validate_edition(catalog):
    models = catalog["models"]
    ids = {m["id"]: m for m in models}
    policy = catalog["tier_policy"]
    require(policy == {"S": 90, "A": 70, "B": 40, "C": 0}, "Invalid tier policy")
    keys = capability_names(catalog)
    require(len(keys) == len(set(keys)) and keys, "Duplicate or missing capability names")
    metadata = catalog["evaluations"]
    require(set(metadata) == {*INDICES, "knowledge"}, "Missing evaluation metadata")
    for item in metadata.values():
        strings(item, "name version as_of")
        require(date.fromisoformat(item["as_of"]) <= date.fromisoformat(catalog["as_of"]), "Future observation")
        url(item["source"])
        url(item["methodology"])
    require(set(catalog["baseline"]["ids"]) <= ids.keys(), "Original release missing")
    observed = set()
    for m in models:
        strings(m, "example failure validation avoid")
        require(m["availability"] in {"generally available", "preview", "restricted", "retired", "unknown"},
                "Invalid availability")
        require(m["weight_status"] in {"open weights", "restricted weights", "proprietary", "unknown"},
                "Invalid weight status")
        if m["documentation"]:
            url(m["documentation"])
        for route in m["routes"]:
            context(route.get("context_tokens"))
            context(route.get("max_output_tokens"))
        context(m["max_output_tokens"])
        require(set(m["capabilities"]) <= set(keys), f"Unknown capability for {m['id']}")
        for cap in m["capabilities"].values():
            require(cap["status"] in STATUSES[:-1], "Invalid capability status")
            url(cap["source"])
        for index, result in m["evaluations"].items():
            require(index in metadata, "Unknown evaluation")
            url(result["source"])
            strings(result, "configuration")
            if index == "knowledge":
                require(all(-100 <= v <= 100 for v in result.get("domain_net", {}).values()), "Invalid domain net score")
                require(all(number(result[k]) and result[k] <= 100 for k in ("accuracy", "hallucination_rate")),
                        "Invalid knowledge rate")
                require(-100 <= result["net"] <= 100, "Invalid knowledge score")
                continue
            require(number(result["score"]) and result["score"] <= 100, "Invalid score")
            for key in ("usd", "minutes", "first_token_s"):
                require(result.get(key) is None or number(result[key]), "Invalid task cost or time")
            if index == "overall":
                require(result["source"] not in observed, "Duplicate evaluated release")
                observed.add(result["source"])
            else:
                strings(result, "agent")
                require(result["components"].keys() == COMPONENTS.keys() and
                        all(number(v) and v <= 100 for v in result["components"].values()), "Invalid coding result")
    require(len(observed) == metadata["overall"]["scored_rows"], "Incomplete leaderboard snapshot")
    require(set(catalog["picks"]) == set(GROUPS), "Missing task recommendation")
    for key in TOPS:
        picks = shortlist(catalog, key)
        require(len({m["id"] for m in picks}) == 5, "Each list needs five distinct models")
        for m in picks:
            if key == "use-case":
                require(available(m) and catalog["picks"][m["group"]] == m["id"], "Invalid deployment pick")
            require(m["id"] in catalog["recommendations"], "Missing Top 5 analysis for " + m["id"])
    for key, entry in catalog["recommendations"].items():
        strings(entry, "rationale comparison avoid")
        string_list(entry, "examples")
        require(key in ids and len(entry["examples"]) >= 3, "Incomplete recommendation")
        for field in ("peer", "local", "cheaper"):
            other = entry[field]
            require(other != key and other in ids and available(ids[other]), "Invalid alternative")
        require(ids[entry["local"]]["weights"], "Local alternative needs weights")
        require(price_usd(ids[entry["cheaper"]]) < price_usd(ids[key]), "Price comparison is stale")


def price_usd(m):
    return next((r["expected_cost"]["overall"]["usd"] for r in m["routes"]
                 if r["expected_cost"]["overall"]["usd"] is not None), math.inf)


def select(catalog, *, top=None, overall=None, coding=None, capabilities=(), max_cost=None,
           deployment_type=None, availability=None, weights=None, **filters):
    models = shortlist(catalog, top) if top else catalog["models"]
    best = leaders(catalog)
    for m in models:
        if not matches(m, **filters):
            continue
        if any(want and tier(score(m, key), best[key], catalog["tier_policy"]) != want
               for key, want in (("overall", overall), ("coding", coding))):
            continue
        if any(m["capabilities"].get(k, {}).get("status") not in STATUSES[:3] for k in capabilities):
            continue
        if deployment_type and deployment(m).lower() != deployment_type:
            continue
        if (availability and m["availability"] != availability) or (weights and m["weight_status"] != weights):
            continue
        if max_cost:
            bands = [b["label"] for b in catalog["cost_policy"]["bands"]]
            allowed = bands[:bands.index(max_cost) + 1]
            provider = filters.get("provider")
            source = filters.get("source")
            if not any(r["expected_cost"]["overall"]["band"] in allowed
                       and (not provider or provider.casefold() in (r["provider"].casefold(), r["service"].casefold()))
                       and (not source or any(s["type"] == source and s["provider"] == r["provider"]
                                              and s["identifier"] == r["model_id"] for s in m["access_sources"]))
                       for r in m["routes"]):
                continue
        yield m["id"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def strings(record, names):
    for name in names.split():
        value = record[name]
        require(isinstance(value, str) and value.strip(), f"Missing or empty {name}")


def string_list(record, key):
    values = record[key]
    require(isinstance(values, list) and values, f"Empty {key}")
    require(all(isinstance(value, str) and value.strip() for value in values), f"Invalid {key}")
    require(len(values) == len(set(values)), f"Duplicate {key}")


def url(value):
    parsed = urlsplit(value)
    require(parsed.scheme == "https" and parsed.hostname and not parsed.username, f"Invalid source URL: {value}")


def number(value):
    return type(value) in (float, int) and math.isfinite(value) and value >= 0


def context(value):
    require(value is None or (type(value) is int and value > 0), "Invalid context length")


def validate_cost_policy(policy):
    require(policy["currency"] == "USD", "Unsupported estimate currency")
    for key in ("input_tokens", "output_tokens"):
        require(type(policy[key]) is int and policy[key] > 0, f"Invalid {key} budget")
    bands = policy["bands"]
    require([b["label"] for b in bands] == ["S", "M", "L", "XL", "XXL"], "Invalid cost-band labels")
    bounds = [b["below_usd"] for b in bands[:-1]]
    require(all(number(n) and n > 0 for n in bounds) and sorted(set(bounds)) == bounds
            and bands[-1]["below_usd"] is None, "Invalid cost-band boundaries")


def expected_cost(price, policy):
    amounts = {}
    for key in ("input", "output"):
        rate = price[key]
        amounts[key] = None if rate is None else Decimal(str(rate)) * policy[key + "_tokens"] / 1_000_000
    amounts["overall"] = None if None in amounts.values() else amounts["input"] + amounts["output"]
    result = {}
    for key, amount in amounts.items():
        if amount is None:
            result[key] = {"usd": None, "band": None}
            continue
        band = next(b["label"] for b in policy["bands"]
                    if b["below_usd"] is None or amount < Decimal(str(b["below_usd"])))
        result[key] = {"usd": float(amount), "band": band}
    return result


def validate_popularity(model, checked):
    signal = model["popularity"]
    strings(signal, "metric unit window provider interpretation")
    url(signal["source"])
    require(date.fromisoformat(signal["as_of"]) <= checked, "Popularity observation is later than verification")
    require(signal["metric"] in {"weight_downloads_30d", "processed_tokens", "requests", "rank", "unknown"},
            "Unknown popularity metric")
    value = signal["value"]
    require((value is None and signal["metric"] == "unknown") or
            (signal["metric"] != "unknown" and number(value)), "Invalid popularity observation")
    if signal["metric"] == "weight_downloads_30d":
        require(type(value) is int and signal["unit"] == "downloads" and model["weights"] is not None,
                "Invalid checkpoint download count")
    if signal["metric"] == "rank":
        require(type(value) is int and value > 0, "Invalid leaderboard rank")


def popularity_text(signal):
    if signal["value"] is None:
        return "Usage unknown"
    value = format(signal["value"], ",")
    return f"{value} {signal['unit']} ({signal['window']})"


def brief_popularity(signal):
    if signal["metric"] not in {"processed_tokens", "weight_downloads_30d"}:
        return popularity_text(signal)
    count = signal["value"]
    magnitude = str(count)
    for divisor, suffix in ((10**12, "T"), (10**9, "B"), (10**6, "M"), (10**3, "K")):
        if count >= divisor:
            magnitude = f"{count / divisor:.3g}{suffix}"
            break
    return f"{magnitude} {signal['unit']}"


def validate_ollama_local(entry):
    strings(entry, "package_publisher")
    require(urlsplit(entry["url"]).path.endswith("/" + entry["identifier"]), "Registry URL and tag disagree")
    require(not entry["identifier"].endswith("-cloud") and not entry["identifier"].endswith(":cloud"),
            "Cloud tag marked as local")
    require(number(entry["download_gb"]) and entry["download_gb"] > 0, "Invalid Ollama download size")
    memory = entry["memory"]
    if memory is not None:
        require(number(memory["gb"]) and memory["gb"] > 0, "Invalid Ollama memory figure")
        require(memory["kind"] in MEMORY_KINDS and memory["basis"] in MEMORY_BASES, "Invalid Ollama memory evidence")
        strings(memory, "notes")
        url(memory["source"])


def validate_sources(model):
    entries = model["access_sources"]
    if model["access"] == "reference_only":
        require(entries == [], "Unverified access cannot list a route")
        return
    require(isinstance(entries, list) and entries, "Missing access sources")
    ids = set()
    for entry in entries:
        strings(entry, "type provider service identifier how_to_use")
        kind = entry["type"]
        require(kind in SOURCE_TYPES, "Unknown access source type")
        url(entry["url"])
        key = kind, entry["provider"], entry["service"], entry["identifier"]
        require(key not in ids, "Duplicate access source")
        ids.add(key)
        if kind.startswith("ollama_"):
            require(entry["provider"] == "Ollama" and urlsplit(entry["url"]).hostname == "ollama.com",
                    "Ollama tag needs a registry link")
            require(entry["how_to_use"] == "ollama run " + entry["identifier"], "Ollama command and tag disagree")
        if kind == "ollama_local":
            require(model["weights"] is not None, "Local source needs weights")
            validate_ollama_local(entry)
    weight_ids = [s["identifier"] for s in entries if s["type"] == "weight_download"]
    require(weight_ids == ([model["weights"]["model_id"]] if model["weights"] else []), "Weight source mismatch")
    api_ids = {(s["provider"], s["service"], s["identifier"]) for s in entries if s["type"] in ("direct_api", "managed_api")}
    require(api_ids == {(r["provider"], r["service"], r["model_id"]) for r in model["routes"]}, "API source mismatch")


def validate_record(model, edition, policy, benchmarks):
    strings(model, "id name developer description strength limitation context_note performance_note")
    require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", model["id"]), "Invalid catalog ID")
    require(model["group"] in GROUPS, "Unknown primary group")
    for field in ("tags", "inputs", "outputs", "risks", "security", "sources"):
        string_list(model, field)
    for source in model["sources"]:
        url(source)
    checked = date.fromisoformat(model["verified"])
    require(checked <= edition, "Verification date is later than the edition")
    context(model["context_tokens"])
    strings(model["license"], "name commercial")
    url(model["license"]["source"])
    require(model["license"]["category"] in {"hosted_terms", "permissive_weights", "custom_weights", "unknown"}, "Unknown license category")

    weights = model["weights"]
    routes = model["routes"]
    require(isinstance(routes, list), "Invalid routes")
    expected = ("api_and_weights" if routes else "weights_only") if weights else ("api_only" if routes else "reference_only")
    require(model["access"] == expected, "Access category disagrees with routes or weights")
    require((weights is None) == (model["license"]["category"] in {"hosted_terms", "unknown"}), "License category disagrees with weights")
    if expected == "reference_only":
        strings(model, "availability_note")
    if weights is not None:
        strings(weights, "model_id runtime notes")
        require(isinstance(weights["runtime_ids"], list), "Expected a runtime list")
        if weights["runtime_ids"]:
            string_list(weights, "runtime_ids")
        require(set(weights["runtime_ids"]) <= WEIGHT_RUNTIMES.keys(), "Unknown weights runtime ID")
        if weights.get("lm_studio_url"):
            listing = weights["lm_studio_url"]
            url(listing)
            require(urlsplit(listing).hostname in {"lmstudio.ai", "www.lmstudio.ai"}, "Invalid LM Studio listing")
        for field in ("url", "quickstart", "source"):
            url(weights[field])
        for field in ("download_gb", "ram_gb", "vram_gb"):
            value = weights[field]
            require(value is None or (number(value) and value > 0), f"Invalid {field}")
        require(weights["basis"] in {"measured", "publisher_guidance", "estimate", "unknown"}, "Invalid hardware evidence")
        require(weights["vram_scope"] in {"inference", "loading", "weights_only", "unknown"}, "Unknown VRAM scope")
        require((weights["vram_gb"] is None) == (weights["vram_scope"] == "unknown"), "VRAM scope lacks a value or a meaning")
        require(weights["precision"] is None or isinstance(weights["precision"], str), "Invalid precision")
        context(weights["context_tokens"])

    validate_sources(model)
    validate_popularity(model, checked)
    for route in routes:
        strings(route, "provider service model_id availability")
        require(route["id_type"] in {"snapshot", "versioned", "alias"}, "Unknown API ID type")
        url(route["source"])
        url(route["quickstart"])
        price = route["pricing"]
        require(price["currency"] == "USD" and price["unit"] == "million_tokens", "Invalid price unit")
        for field in ("input", "output"):
            require(price[field] is None or number(price[field]), f"Invalid {field} price")
        require(date.fromisoformat(price["as_of"]) <= checked, "Price date is later than verification")
        strings(price, "conditions")
        url(price["source"])
        require(route["expected_cost"] == expected_cost(price, policy), "Cost estimate disagrees with rates or bands")

    require(isinstance(model["performance"], list), "Invalid benchmark list")
    for result in model["performance"]:
        strings(result, "metric unit conditions kind")
        if result["kind"] == "quality":
            require(result.get("benchmark_id") in benchmarks, "Quality score needs a benchmark definition")
        else:
            require("benchmark_id" not in result, "Speed measurement references a quality benchmark")
            require(result["kind"] in SPEED_FORMATS, "Unknown performance measurement kind")
            require(result["unit"] in SPEED_FORMATS[result["kind"]], "Invalid speed measurement unit")
            strings(result, "speed_context")
        require(number(result["value"]), "Invalid benchmark value")
        require(result["evidence"] in {"source_reported", "q_solutions_measured"}, "Missing evidence type")
        url(result["source"])


def validate(catalog):
    edition = date.fromisoformat(catalog["as_of"])
    require(catalog["schema_version"] == 2, "Unsupported schema")
    require(catalog["local_runtime_guide"] == LOCAL_GUIDE, "Local runtime guide path disagrees with generator")
    require(catalog["benchmark_guide"] == BENCHMARK_GUIDE, "Benchmark guide path disagrees with generator")
    benchmarks = catalog["benchmarks"]
    require(isinstance(benchmarks, dict) and benchmarks, "Missing benchmark definitions")
    for key, definition in benchmarks.items():
        require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", key), f"Invalid benchmark ID: {key}")
        strings(definition, "name purpose measurement strength limitation")
        require(definition["group"] in BENCHMARK_GROUPS, f"Unknown benchmark group for {key}")
        sources = definition["sources"]
        require(isinstance(sources, dict) and sources, f"Missing methodology source for {key}")
        for label, link in sources.items():
            require(label.strip(), f"Empty source label for {key}")
            url(link)
    validate_cost_policy(catalog["cost_policy"])
    models = catalog["models"]
    require(len(models) == catalog["release_count"], "Release count does not match records")
    ids, route_ids, weights_ids, releases = set(), set(), set(), set()
    for model in models:
        try:
            validate_record(model, edition, catalog["cost_policy"], benchmarks)
            model_id = model["id"]
            release = model["developer"].casefold(), model["name"].casefold()
            require(model_id not in ids and release not in releases, "Duplicate release or catalog ID")
            ids.add(model_id)
            releases.add(release)
            if model["weights"]:
                weights_id = model["weights"]["model_id"].casefold()
                require(weights_id not in weights_ids, "Duplicate weights ID")
                weights_ids.add(weights_id)
            for route in model["routes"]:
                key = route["provider"].casefold(), route["service"].casefold(), route["model_id"]
                require(key not in route_ids, "Duplicate provider and API ID")
                route_ids.add(key)
        except (KeyError, TypeError, ValueError) as error:
            raise ValueError(f"{model.get('id', '?')}: {error}") from error
    require({model["group"] for model in models} == set(GROUPS), "Missing task group")
    validate_edition(catalog)


def matches(model, *, group=None, tag=None, access=None, provider=None, source=None, min_context=None, max_vram=None):
    if group and group != model["group"]:
        return False
    if tag and tag not in model["tags"]:
        return False
    if access and access != model["access"]:
        return False
    if min_context is not None and (model["context_tokens"] is None or model["context_tokens"] < min_context):
        return False
    sources = [s for s in model["access_sources"] if (not source or s["type"] == source)
               and (not provider or provider.casefold() in (s["provider"].casefold(), s["service"].casefold()))]
    if not sources:
        return model["access"] == "reference_only" and not (source or provider) and max_vram is None
    if max_vram is not None:
        if source in {"ollama_local", "ollama_cloud"} or (provider and provider.casefold() in {"ollama", "ollama local runtime", "ollama cloud"}):
            return any(s["type"] == "ollama_local" and s["memory"] is not None
                       and s["memory"]["kind"] == "vram" and s["memory"]["gb"] <= max_vram for s in sources)
        hardware = model["weights"]
        return bool(hardware and hardware["vram_scope"] == "inference"
                    and hardware["basis"] in {"measured", "publisher_guidance"}
                    and hardware["vram_gb"] <= max_vram)
    return True


def filter_checks(models):
    hosted = [m for m in models if matches(m, access="api_only")]
    require(any(r["model_id"] == "claude-fable-5-2" for m in hosted for r in m["routes"]), "Missing hosted Fable release")
    require(any(matches(m, provider="OCI Generative AI") for m in models), "No verified OCI route")
    require(any(matches(m, source="ollama_local", provider="Ollama") for m in models), "No verified local Ollama tag")
    require(all(not matches(m, source="ollama_local") for m in hosted), "Hosted-only release matched Ollama local")
    require(all(matches(m, source="ollama_local") == any(s["type"] == "ollama_local" for s in m["access_sources"])
                for m in models), "Ollama cloud and local filters disagree with sources")
    require(not any(matches(m, source="ollama_local", max_vram=16) for m in models
                    if all(s["type"] != "ollama_local" or s["memory"] is None for s in m["access_sources"])),
            "Unverified Ollama memory matched a VRAM budget")
    small = [m for m in models if matches(m, max_vram=16)]
    require(len(small) >= 2, "Need two documented 16 GB inference configurations")
    for m in models:
        if not m["weights"] or m["weights"]["vram_gb"] is None or m["weights"]["vram_scope"] != "inference":
            require(m not in small, f"Unqualified hardware match: {m['id']}")


def table_cell(text):
    return text.replace("|", r"\|").replace("\n", " ")


def brief_context(tokens):
    if tokens is None:
        return "unknown"
    if tokens >= 1_048_576 and tokens % 1_048_576 == 0:
        return f"{tokens // 1_048_576}M"
    if tokens >= 1_000_000:
        return f"{tokens / 1_000_000:.3g}M"
    if tokens >= 1024 and tokens % 1024 == 0:
        return f"{tokens // 1024}k"
    if tokens >= 1000:
        return f"{tokens / 1000:.3g}k"
    return str(tokens)


def model_anchor(model):
    return "model-" + model["id"]


def runtime_links(weights, guide=""):
    links = [f"[{name}]({guide}#{anchor})" for name, anchor in
             (WEIGHT_RUNTIMES[runtime_id] for runtime_id in weights["runtime_ids"])]
    if weights.get("lm_studio_url"):
        links.append(f"[LM Studio]({weights['lm_studio_url']})")
    return ", ".join(links)


def cost_amount_text(item):
    if item["usd"] is None:
        return "unknown"
    amount = f"${item['usd']:.6f}".rstrip("0").rstrip(".")
    return f"{amount} ({item['band']})"


def cost_text(route):
    return " / ".join(cost_amount_text(route["expected_cost"][key]) for key in COST_KEYS)


def source_label(entry):
    if entry["type"].startswith("ollama_"):
        return SOURCE_TYPES[entry["type"]]
    if entry["type"] == "weight_download":
        return entry["provider"] + " weights"
    return entry["provider"] + " (" + entry["service"] + ")" if entry["provider"] not in entry["service"] else entry["service"]


def ollama_memory_text(entry):
    memory = entry["memory"]
    if memory is None:
        return "Minimum unverified"
    return f"{memory['gb']:g} GB {MEMORY_KINDS[memory['kind']]} {MEMORY_BASES[memory['basis']]}"


def ollama_local_profile(entry):
    summary = f"- **Ollama (local):** `{entry['how_to_use']}`. {entry['download_gb']:g} GB download. {ollama_memory_text(entry)}."
    if entry["package_publisher"] != "Ollama":
        summary += f" Community package by `{entry['package_publisher']}`."
    if entry.get("package_notes"):
        summary += " " + entry["package_notes"]
    if entry["memory"] is not None:
        memory = entry["memory"]
        summary += " " + memory["notes"]
        if memory["source"] != entry["url"]:
            summary += f" [Memory source]({memory['source']})"
    return f"{summary} [Ollama tag]({entry['url']})"


def benchmark_link(result):
    return f"[{result['metric']}]({BENCHMARK_GUIDE}#benchmark-{result['benchmark_id']})"


def brief_benchmarks(performance):
    quality = [result for result in performance if result["kind"] == "quality"]
    links = []
    for result in quality[:2]:
        unit = result["unit"]
        score = f"{result['value']}{'' if unit.startswith('%') else ' '}{unit}"
        links.append(f"{benchmark_link(result)} [{score}]({result['source']})")
    return "<br>".join(links) or "No benchmark data"


def brief_speed(performance):
    for kind, formats in SPEED_FORMATS.items():
        for result in performance:
            if result["kind"] == kind:
                speed = formats[result["unit"]].format(result["value"])
                return f"[{speed}]({result['source']}) · {result['speed_context']}"
    return "No speed data"


def overall_cost(routes):
    for route in routes:
        overall = route["expected_cost"]["overall"]
        if overall["usd"] is not None:
            return f"{cost_amount_text(overall)} · {route['provider']}"
    return "Unpublished" if routes else "Local compute unpriced"


def model_link(m, prefix="models/"):
    return f"[{m['name']}]({prefix}{m['id']}.md)"


def section_id(title):
    return re.sub(r"[^a-z0-9 -]", "", title.lower()).replace(" ", "-")


def table(headers, rows):
    def row(values):
        return "| " + " | ".join(table_cell(str(v)) for v in values) + " |"
    return [row(headers), row(["---"] * len(headers)), *(row(values) for values in rows)]


def cost_label(m):
    return overall_cost(m["routes"]) if m["access"] != "reference_only" else "Access unverified"


def money(value):
    return "—" if value is None else f"${value:.2f}"


def tier_text(catalog, m, key, best):
    value = score(m, key)
    label = tier(value, best[key], catalog["tier_policy"])
    return label if value is None else f"{label} · {value}"


def tables(catalog):
    models = catalog["models"]
    best = leaders(catalog)
    baseline = catalog["baseline"]
    rated = ranked(models, "overall")
    overlap = sum(m["id"] in baseline["ids"] for m in rated)
    lines = [BEGIN, "", "## At a glance", "",
             f"**{len(models)} releases** · {catalog['as_of']} · "
             f"{sum(available(m) for m in models)} with an API or downloadable weights · "
             f"{len(ranked(models, 'coding'))} with comparable coding results.", "",
             f"The original {len(baseline['ids'])} releases from {baseline['date']} (commit `{baseline['commit']}`) "
             f"overlap with {overlap} of the {len(rated)} scored [leaderboard entries]"
             f"({catalog['evaluations']['overall']['source']}). We retain the original local and specialist choices "
             "and add every distinct scored release. An effort setting or another host does not create a release.", "",
             "## Top 5 recommendations", ""]
    lines += table(["Selection", "Five profiles"], (
        (f"[{TITLES[key]}](top-5.md#{key})", " · ".join(model_link(m) for m in shortlist(catalog, key)))
        for key in TOPS))
    lines += ["", "[Read the comparisons, examples and alternatives](top-5.md) · "
              "[Compare performance tiers](tiers.md) · [Check capabilities](capabilities.md)", "",
              "## Browse all models", "",
              "Each tier is followed by the index score. **Unrated** means comparable evidence is missing. "
              "Prices cover the [reference workload](#expected-cost) on the first fully priced route. "
              "Open a profile for configuration, route-specific prices and release evidence.", ""]
    rows = []
    for m in sorted(models, key=lambda x: x["name"].casefold()):
        route = deployment(m)
        if m["weights"]:
            route = f"[{route}]({LOCAL_GUIDE}#{model_anchor(m)})"
        if m["availability"] != "generally available":
            route += " · " + m["availability"]
        name = f'<a name="{model_anchor(m)}"></a>' + model_link(m)
        rows.append((name, tier_text(catalog, m, "overall", best), tier_text(catalog, m, "coding", best),
                     GROUPS[m["group"]], route, brief_context(m["context_tokens"]), cost_label(m), brief_popularity(m["popularity"])))
    lines += table(["Release", "Overall", "Coding", "Task", "Deployment", "Context", "Cost", "Popularity"], rows)
    lines += ["", "## Grouped comparisons", "", " · ".join(f"[{title}](#{section_id(title)})"
              for title in GROUPS.values()), "",
              "The table gives one example to evaluate and one limitation or failure to test. "
              "Reference-only releases are listed for comparison. Profiles distinguish measured results from proposed checks."]
    for group, title in GROUPS.items():
        lines += ["", f"### {title}", ""]
        rows = []
        for m in sorted((m for m in models if m["group"] == group), key=lambda x: x["name"].casefold()):
            result = m["evaluations"].get("overall")
            evidence = brief_benchmarks(m["performance"])
            if result and evidence == "No benchmark data":
                evidence = f"[Intelligence Index {result['score']}]({result['source']})"
            speed = brief_speed(m["performance"])
            if result and result["minutes"] is not None and speed == "No speed data":
                speed = f"[{result['minutes']:g} min/task]({catalog['evaluations']['overall']['source']})"
            rows.append((model_link(m), m["example"], m["availability_note"] or m["limitation"], evidence, speed, cost_label(m)))
        lines += table(["Release", "Example", "Main constraint or risk", "Benchmarks", "Speed", "Cost"], rows)
        lines += ["", "[Back to task groups](#grouped-comparisons) · [Contents](#contents)"]
    return "\n".join([*lines, "", END])


def evaluation_link(catalog, key):
    meta = catalog["evaluations"][key]
    return f"[{meta['name']} v{meta['version']}]({meta['source']}) · [Method]({meta['methodology']}) · {meta['as_of']}"


def tier_guide(catalog):
    models = catalog["models"]
    best = leaders(catalog)
    policy = catalog["tier_policy"]
    lines = ["# Performance tiers", "", "[Catalog](README.md) · [Top 5](top-5.md) · [Capabilities](capabilities.md)", "",
             "Use the overall tier for broad screening and the coding tier for repository and terminal work. "
             "Price, access and language fit need separate checks. A small local model may still win on a narrow workload.", "",
             "Catalog tiers compare the displayed score with the highest score on the same index. "
             "Divide by that leader before rounding. Equal scores share a tier. "
             "The ratio describes index points, not a probability of success. Recalculate both columns on each refresh.", ""]
    counts = {k: [] for k in INDICES}
    for key in INDICES:
        for label in TIERS:
            counts[key].append(sum(tier(score(m, key), best[key], policy) == label for m in models))
    def band(key, i):
        if i == 4:
            return "—"
        low = math.ceil(best[key] * policy[TIERS[i]] / 100)
        high = best[key] if i == 0 else math.ceil(best[key] * policy[TIERS[i-1]] / 100) - 1
        return f"{low}–{high}"
    lines += table(["Tier", "Classification", "Minimum", "Overall", "Releases", "Coding", "Releases"],
                   ((label, LABELS[label], f"{policy[label]}%" if label in policy else "—",
                     band("overall", i), counts["overall"][i], band("coding", i), counts["coding"][i])
                    for i, label in enumerate(TIERS)))
    for key in INDICES:
        lines += ["", f"## {TITLES[key]}", "", evaluation_link(catalog, key), "",
                  f"Leader score **{best[key]}**. Task costs and times use this evaluation's workload. "
                  "A dash means no reported value."]
        if key == "coding":
            lines += ["", "Each row describes one model and agent pairing. We use its best measured configuration "
                      "and exclude multi-model routers. Results can change with the agent, tools and effort setting."]
        members = ranked(models, key)
        for label in TIERS:
            lines += ["", f"### {TITLES[key]} · {label}", ""]
            if label == "Unrated":
                lines += [" · ".join(model_link(m) for m in models if score(m, key) is None) or "None"]
                continue
            rows = []
            for m in members:
                result = m["evaluations"][key]
                value = result["score"]
                if tier(value, best[key], policy) != label:
                    continue
                rows.append((model_link(m), f"[{value}]({result['source']})", f"{100 * value / best[key]:.1f}%",
                             result.get("agent", "") + " " + result["configuration"], money(result["usd"]),
                             result["minutes"] if result["minutes"] is not None else "—"))
            lines += table(["Release", "Index", "Relative", "Configuration", "USD/task", "Minutes/task"], rows) if rows else ["None"]
    return lines


def feature_label(key):
    return {"mcp": "MCP", "json_mode": "JSON mode", "fine_tuning": "Fine-tuning"}.get(key, key.replace("_", " ").capitalize())


def capability_guide(catalog):
    groups = catalog["capability_groups"]
    lines = ["# Capability matrix", "", "[Catalog](README.md) · [Tiers](tiers.md) · [Top 5](top-5.md)", "",
             " · ".join(f"[{g}](#{section_id(g)})" for g in groups), "",
             "**Yes** = Supported · **Ltd** = Limited · **Tool** = Tool-based · **No** = Unsupported · **—** = Undocumented", "",
             "Select a cell for the source and a model for the applicable endpoint or runtime. "
             "Task support means the publisher describes or evaluates that task. It does not imply a quality threshold. "
             "Outputs refer to model responses or explicit tools. Writing text in a file format does not establish a document export feature."]
    legend = dict(zip(STATUSES, ["Yes", "Ltd", "Tool", "No", "—"]))
    for group, keys in groups.items():
        lines += ["", f"## {group}", ""]
        rows = []
        for m in sorted(catalog["models"], key=lambda x: x["name"].casefold()):
            row = [model_link(m)]
            for key in keys:
                item = m["capabilities"].get(key)
                row.append(f"[{legend[item['status']]}]({item['source']})" if item else "—")
            rows.append(row)
        lines += table(["Release"] + [feature_label(k) for k in keys], rows)
    return lines


def knowledge(m):
    item = m["evaluations"].get("knowledge")
    if not item:
        return "No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case."
    return (f"[AA-Omniscience v1.1]({item['source']}) · {item['configuration']} · "
            f"{item['accuracy']}% correct. Among responses outside the correct set, "
            f"{item['hallucination_rate']}% were wrong. That denominator also includes partial answers and abstentions.")


def result_line(m, key):
    r = m["evaluations"].get(key)
    if not r:
        return "Unrated. No comparable result in this edition."
    config = (r["agent"] + " · " if "agent" in r else "") + r["configuration"]
    parts = [f"[{r['score']} points]({r['source']})", config]
    if r["usd"] is not None:
        parts.append(f"{money(r['usd'])} per test task")
    if r["minutes"] is not None:
        parts.append(f"{r['minutes']:g} min/task")
    if r.get("first_token_s") is not None:
        parts.append(f"{r['first_token_s']:g} s to first answer token")
    if key == "coding":
        parts += [f"{label} {r['components'][field]}" for field, label in COMPONENTS.items()]
    return " · ".join(parts)


def source_line(m):
    refs = []
    if m["documentation"]:
        refs.append(f"[Publisher documentation]({m['documentation']})")
    if m["evaluations"].get("overall"):
        refs.append(f"[Independent evaluation]({m['evaluations']['overall']['source']})")
    return " · ".join(refs) or "See the evidence in the release profile."


def top_guide(catalog):
    ids = {m["id"]: m for m in catalog["models"]}
    lines = ["# Top 5 model selection guide", "", "[Catalog](README.md) · [Tiers](tiers.md) · [Capabilities](capabilities.md)", "",
             " · ".join(f"[{TITLES[k]}](#{k})" for k in TOPS), "",
             "The first two lists rank distinct releases by published whole points. We keep the highest measured "
             "configuration per release. Equal points share rank. Lower measured cost per task breaks a tie at the cutoff, "
             "then the release ID. Multi-model routers are excluded. The third list gives editorial starting points.", "",
             "Index costs and times describe the benchmark workload. The catalog estimate uses "
             "[1,000 short requests](README.md#expected-cost). A missing speed figure means the source gave no comparable measurement."]
    for key in TOPS:
        members = shortlist(catalog, key)
        lines += ["", f'<a name="{key}"></a>', "", f"## Top 5 · {TITLES[key]}", ""]
        rows = []
        if key != "use-case":
            lines += [evaluation_link(catalog, key), ""]
            if key == "coding":
                lines += ["The coding index combines repository implementation, terminal workflows and repository questions. "
                          "Read the component scores below before choosing an agent for a specific ticket.", ""]
            for m in members:
                r = m["evaluations"][key]
                rank = 1 + sum(score(other, key) > r["score"] for other in members)
                rows.append((rank, f"[Read analysis](#analysis-{m['id']})", r["score"],
                             r.get("agent", r["configuration"]), money(r["usd"]), model_link(m)))
            lines += table(["Rank", "Analysis", "Index", "Environment", "USD/task", "Profile"], rows)
            last = members[-1]
            for other in ranked(catalog["models"], key)[5:]:
                if score(other, key) == score(last, key):
                    lines += ["", f"{model_link(other)} also scored {score(other, key)} "
                              f"at {money(other['evaluations'][key]['usd'])} per task. "
                              f"{model_link(last)} takes the cutoff at {money(last['evaluations'][key]['usd'])}."]
        else:
            lines += table(["Task", "Profile", "Decision to test"],
                           ((f"[{GROUPS[m['group']]}](#analysis-{m['id']})", model_link(m), m["example"]) for m in members))
    lines += ["", "## Selection notes", "", "Each profile below covers all lists in which it appears. "
              "The examples and checks are proposed trials. Validate them with representative inputs.", "", evaluation_link(catalog, "knowledge"), "", "Net knowledge scores range from −100 to 100. Correct answers add credit and incorrect guesses lose credit. Abstention carries no penalty."]
    for key, entry in catalog["recommendations"].items():
        m = ids[key]
        lists = " · ".join(f"[{TITLES[k]}](#{k})" for k in TOPS if m in shortlist(catalog, k))
        cheap, local, peer = (ids[entry[k]] for k in ("cheaper", "local", "peer"))
        lines += ["", f'<a name="analysis-{key}"></a>', "", "### " + model_link(m), "", lists, "",
                  entry["rationale"], "", m["strength"], "", "**Tradeoffs**", "", m["limitation"], "",
                  m["failure"] + " " + m["validation"], "", knowledge(m), "",
                  "**Three practical trials**", "", *["- " + e for e in entry["examples"]], "",
                  "**Evidence and cost**", "", "- Overall · " + result_line(m, "overall"),
                  "- Coding · " + result_line(m, "coding"),
                  "- Reference workload · " + cost_label(m) + ". " + brief_speed(m["performance"]), "",
                  f"**Compared with {model_link(peer)}**", "", entry["comparison"], "",
                  f"- Lower-cost trial · {model_link(cheap)} · {cost_label(cheap)}. {cheap['example']}",
                  f"- Local trial · {model_link(local)}. {local['example']}", "",
                  entry["avoid"], "", source_line(m), ""]
    return lines


def alternatives(catalog, m):
    by_id = {x["id"]: x for x in catalog["models"]}
    entry = catalog["recommendations"].get(m["id"])
    group = [x for x in by_id.values() if available(x) and x["group"] == m["group"] and x != m]
    ordered = ranked(group, "overall")
    stronger = next((x for x in ordered if score(m, "overall") is None
                     or score(x, "overall") > score(m, "overall")), None)
    if entry:
        yield "Compare", by_id[entry["peer"]]
        cheap, local = by_id[entry["cheaper"]], by_id[entry["local"]]
    else:
        cheap = min(group, key=price_usd, default=None)
        local = next((x for x in ordered + group if x["weights"]), None)
    if stronger and (not entry or entry["peer"] != stronger["id"]):
        yield ("Higher overall score" if score(m, "overall") is not None else "Rated alternative"), stronger
    if cheap and price_usd(cheap) < price_usd(m) < math.inf:
        yield "Lower reference cost", cheap
    if local:
        yield "Local option", local


def capability_rows(catalog, m):
    for group, keys in catalog["capability_groups"].items():
        for key in keys:
            cap = m["capabilities"].get(key)
            status = f"[{cap['status']}]({cap['source']})" if cap else "Undocumented"
            yield group, feature_label(key), status, cap.get("scope", "") if cap else ""


def profile(m, catalog, best):
    benchmarks = catalog["benchmarks"]
    task = GROUPS[m["group"]]
    key = m["id"]
    featured = catalog["recommendations"].get(key)
    top = f"../top-5.md#analysis-{key}" if featured else "../top-5.md"
    lines = ["# " + m["name"], "",
             f"[Catalog](../README.md) · [{task}](../README.md#{section_id(task)}) · "
             f"[Tiers](../tiers.md) · [Top 5]({top}) · [Capabilities](../capabilities.md)", "",
             f"{m['developer']} · `{key}` · {m['availability'].capitalize()} · {deployment(m)} · Weights · {m['weight_status']}",
             "", source_line(m), "", "## Overview", "", m["description"], "",
             f"**Overall** {tier_text(catalog, m, 'overall', best)} · **Coding** {tier_text(catalog, m, 'coding', best)} "
             f"· **Reference cost** {cost_label(m)}", "", "**Tags** " + ", ".join(m["tags"])]
    if not available(m):
        lines += ["", "> **Reference only.** " + m["availability_note"]]
    elif m["availability_note"]:
        lines += ["", m["availability_note"]]
    result = m["evaluations"].get("coding")
    strength = m["strength"]
    weak = m["limitation"]
    if result:
        parts = result["components"]
        high, low = max(parts, key=parts.get), min(parts, key=parts.get)
        strength += f" The largest component score with {result['agent']} was {COMPONENTS[high]} ({parts[high]})."
        weak += f" The smallest component score was {COMPONENTS[low]} ({parts[low]}). The tasks use different grading rules."
    measure = m["evaluations"].get("knowledge")
    if measure and measure.get("domain_net"):
        domains = measure["domain_net"]
        high, low = max(domains, key=domains.get), min(domains, key=domains.get)
        strength += f" Highest [knowledge domain]({measure['source']}) by net score · {high} ({domains[high]:g})."
        weak += f" Lowest [knowledge domain]({measure['source']}) by net score · {low} ({domains[low]:g})."
    input_label = "Evaluated inputs → outputs" if not available(m) else "Inputs → outputs"
    examples = featured["examples"] if featured else [m.get("trial", m["example"])]
    lines += ["", "## Best at", "", strength, "", "## Weak at", "", weak,
              "", "## Unreliable at", "", knowledge(m), "",
              "**Failure scenario to test**", "", m["failure"],
              "", "## Recommended use cases", ""]
    if not available(m):
        lines += ["Historical or research comparison only.", ""]
    lines += ["- " + e for e in examples]
    lines += ["", "## When to avoid", "", m["avoid"],
              "", "## Validation guidance", "", m["validation"], "",
              "## Capabilities", "", f"**{input_label}** {', '.join(m['inputs'])} → {', '.join(m['outputs'])}", "",
              "**Context** " + (f"{m['context_tokens']:,} tokens" if m["context_tokens"] else "Exact limit unverified") +
              " · **Max output** " + (f"{m['max_output_tokens']:,} tokens" if m["max_output_tokens"] else "Unverified"),
              "", m["context_note"], "", "Select a status for evidence. Undocumented means the reviewed sources did not establish support.", ""]
    lines += table(["Area", "Feature", "Status", "Scope"], capability_rows(catalog, m))
    lines += ["", "## Benchmarks", ""]
    for index in INDICES:
        meta = catalog["evaluations"][index]
        lines += [f"- [{TITLES[index]} v{meta['version']}]({meta['source']}) · {meta['as_of']} · {result_line(m, index)}"]
    lines += ["", "[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)", ""]
    for b in m["performance"]:
        kind = "Source-reported" if b["evidence"] == "source_reported" else "Q Solutions measurement"
        metric = b["metric"]
        purpose = ""
        if b["kind"] == "quality":
            metric = benchmark_link(b).replace("](benchmarks.md", "](../benchmarks.md")
            purpose = benchmarks[b["benchmark_id"]]["purpose"] + " "
        lines.append(f"- **{kind} — {metric}:** {b['value']:g} {b['unit']}. "
                     f"{purpose}{b['conditions']} [Evidence]({b['source']})")
    lines += ["", m["performance_note"], "", "## Deployment and pricing", "",
              "Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.", ""]
    signal = m["popularity"]
    if signal["metric"] != "unknown":
        lines.append(f"- **Popularity signal** · {popularity_text(signal)}. {signal['interpretation']} "
                     f"[{signal['provider']}, {signal['as_of']}]({signal['source']})")
    else:
        lines.append("- **Popularity signal** · " + signal["interpretation"])
    if m["access_sources"]:
        labels = list(dict.fromkeys(source_label(item) for item in m["access_sources"]))
        lines.append("- **Access** · " + ", ".join(labels))
    for entry in m["access_sources"]:
        if entry["type"] == "ollama_local":
            lines.append(ollama_local_profile(entry))
        elif entry["type"] == "ollama_cloud":
            lines.append(f"- **Ollama Cloud:** `{entry['how_to_use']}`. [Ollama tag]({entry['url']})")
    for r in m["routes"]:
        p = r["pricing"]
        rates = " / ".join("unknown" if p[key] is None else f"${p[key]:g}" for key in ("input", "output"))
        lines.append(f"- **{r['provider']} · {r['service']}:** `{r['model_id']}` ({r['id_type']}). {r['availability']} "
                     f"[Model]({r['source']}) · [Quickstart]({r['quickstart']}). "
                     f"Input / output {rates} per million tokens. Estimated input / output / overall: {cost_text(r)}. {p['conditions']} [Pricing, {p['as_of']}]({p['source']})")
        if r.get("context_tokens"):
            lines.append(f"  - Route context {r['context_tokens']:,} tokens" + (f" · output limit {r['max_output_tokens']:,}" if r.get("max_output_tokens") else ""))
    if not m["routes"]:
        lines.append("- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.")
    lines.extend(["", "## Hardware and local inference", ""])
    w = m["weights"]
    if w:
        lines.append(f"- **Run locally:** [`{w['model_id']}`]({w['url']}) · [Runtime instructions]({w['quickstart']}). {w['runtime']}")
        lines.append(f"- **Local options:** {runtime_links(w, '../' + LOCAL_GUIDE) or 'Review publisher instructions'}. "
                     f"[Local setup index](../{LOCAL_GUIDE}#{model_anchor(m)})")
        memory = ", ".join(f"{label} {w[field]:g} GB" for field, label in
                           (("download_gb", "artifact"), ("ram_gb", "RAM"), ("vram_gb", "VRAM")) if w[field] is not None)
        config = ", ".join(x for x in (w["precision"], f"{w['context_tokens']:,} tokens" if w["context_tokens"] else None) if x)
        lines.append(f"- **Hardware:** {memory or 'No verified numeric memory profile'}"
                     f"{' (' + config + ')' if config else ''}. {w['notes']} [Hardware source]({w['source']})")
    else:
        lines.append("- **Run locally:** No downloadable weights documented for this release.")
    lines += ["", "## Security and licensing", "",
              f"[{m['license']['name']}]({m['license']['source']}). {m['license']['commercial']}",
              "", " ".join(m["security"])]
    if m["risks"] != [m["failure"]]:
        lines += ["", " ".join(m["risks"])]
    lines += ["", "## Alternatives", ""]
    for label, other in alternatives(catalog, m):
        lines.append(f"- {label} · {model_link(other, '')} · {cost_label(other)}. {other['example']}")
    lines += ["", "## References", "", f"Profile reviewed {m['verified']}. Prices and usage retain their original observation dates.", ""]
    if not m["documentation"]:
        lines += ["Publisher documentation for the exact release is unverified. Provider listings and independent assessments are identified separately.", ""]
    for s in m["sources"]:
        parsed = urlsplit(s)
        label = "Publisher documentation" if s == m["documentation"] else parsed.hostname + "/" + (parsed.path.rstrip("/").split("/")[-1] or "documentation")
        lines.append(f"- [{label}]({s})")
    return lines


def guide_files(catalog):
    best = leaders(catalog)
    yield "tiers.md", tier_guide(catalog)
    yield "top-5.md", top_guide(catalog)
    yield "capabilities.md", capability_guide(catalog)
    for model in catalog["models"]:
        yield f"models/{model['id']}.md", profile(model, catalog, best)


def refresh_guides(catalog, write):
    for name, lines in guide_files(catalog):
        path = HERE / name
        content = "\n".join(lines).rstrip() + "\n"
        if path.is_file() and path.read_text(encoding="utf-8") == content:
            continue
        require(write, f"{name} missing or stale. Use --write-tables.")
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(content.encode("utf-8"))


def benchmark_guide(benchmarks, models):
    model_links = {key: [] for key in benchmarks}
    for model in models:
        keys = {r["benchmark_id"] for r in model["performance"] if r["kind"] == "quality"}
        for key in keys:
            model_links[key].append(model_link(model))

    lines = [BENCHMARK_BEGIN, "", "## Find a benchmark", "",
             "| Task | Benchmarks |", "| --- | --- |"]
    sections = []
    for group, title in BENCHMARK_GROUPS.items():
        members = sorted(((key, b) for key, b in benchmarks.items() if b["group"] == group),
                         key=lambda item: item[1]["name"].casefold())
        if not members:
            continue
        links = [f"[{b['name']}](#benchmark-{key})" for key, b in members]
        lines.append(f"| [{title}](#group-{group}) | {' · '.join(links)} |")
        sections.extend(["", f'<a name="group-{group}"></a>', "", f"## {title}"])
        for key, b in members:
            sources = " · ".join(f"[{label}]({link})" for label, link in b["sources"].items())
            sections.extend(["", f'<a name="benchmark-{key}"></a>', "", f"### {b['name']}", "",
                             b["purpose"], "", f"- **Scoring.** {b['measurement']}",
                             f"- **Strength.** {b['strength']}", f"- **Limitation.** {b['limitation']}",
                             f"- **Sources.** {sources}"])
            if model_links[key]:
                sections.extend(["", "**Catalog results** · " + " · ".join(sorted(model_links[key]))])
        sections.extend(["", "[Back to benchmark index](#find-a-benchmark)"])
    return "\n".join([*lines, *sections, "", BENCHMARK_END])


def local_tables(models):
    lines = [LOCAL_BEGIN, "",
             "| Release | Context | Download and setup | Runtimes | Ollama packages |",
             "| --- | ---: | --- | --- | --- |"]
    for m in sorted(models, key=lambda model: (model["developer"], model["name"])):
        weights = m["weights"]
        if weights is None:
            continue
        model = f'<a name="{model_anchor(m)}"></a>{model_link(m)}'
        setup = f"[Weights]({weights['url']}) · [Setup]({weights['quickstart']})"
        ollama = ", ".join(f"[`{s['identifier']}`]({s['url']})" for s in m["access_sources"]
                           if s["type"] == "ollama_local")
        row = (model, brief_context(m["context_tokens"]), setup, runtime_links(weights) or 'See card', ollama or "—")
        lines.append("| " + " | ".join(table_cell(cell) for cell in row) + " |")
    return "\n".join([*lines, "", LOCAL_END])


def refresh_tables(path, begin, end, rows, write):
    current = path.read_text(encoding="utf-8")
    require(current.count(begin) == current.count(end) == 1 and current.index(begin) < current.index(end),
            f"Missing or ambiguous table markers in {path.name}")
    rebuilt = current[:current.index(begin)] + rows + current[current.index(end) + len(end):]
    if current != rebuilt:
        require(write, f"{path.name} tables are stale. Run with --write-tables and review the diff.")
        path.write_bytes(rebuilt.encode("utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    catalog = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))
    validate(catalog)
    parser.add_argument("--write-tables", action="store_true", help="Refresh the generated catalog, benchmark guide and local-runtime tables")
    parser.add_argument("--group", choices=GROUPS)
    parser.add_argument("--tag", help="Exact secondary task tag")
    parser.add_argument("--access", choices=ACCESS)
    parser.add_argument("--provider", help="Provider or service name, e.g. Oracle, OCI Generative AI, Ollama")
    parser.add_argument("--source", choices=SOURCE_TYPES)
    parser.add_argument("--min-context-tokens", dest="min_context", type=int, help="Require a verified model context window at least this large")
    parser.add_argument("--max-vram-gb", dest="max_vram", type=float, help="Require a documented GPU inference configuration in this budget. Select ollama_local to check the tag's VRAM.")
    parser.add_argument("--tier", choices=TIERS, dest="overall")
    parser.add_argument("--coding-tier", choices=TIERS, dest="coding")
    parser.add_argument("--capability", action="append", choices=capability_names(catalog), dest="capabilities")
    parser.add_argument("--top", choices=TOPS)
    parser.add_argument("--max-cost-band", dest="max_cost", choices=[b["label"] for b in catalog["cost_policy"]["bands"]])
    parser.add_argument("--deployment", dest="deployment_type", choices=sorted({deployment(m).lower() for m in catalog["models"]}))
    parser.add_argument("--availability", choices=sorted({m["availability"] for m in catalog["models"]}))
    parser.add_argument("--weights", choices=sorted({m["weight_status"] for m in catalog["models"]}))
    args = parser.parse_args()
    if args.min_context is not None and args.min_context < 1:
        parser.error("--min-context-tokens requires a positive number")
    if args.max_vram is not None and not number(args.max_vram):
        parser.error("--max-vram-gb requires a finite nonnegative number")

    models = catalog["models"]
    filter_checks(models)
    refresh_tables(HERE / "README.md", BEGIN, END, tables(catalog), args.write_tables)
    refresh_tables(HERE / BENCHMARK_GUIDE, BENCHMARK_BEGIN, BENCHMARK_END,
                   benchmark_guide(catalog["benchmarks"], models), args.write_tables)
    refresh_tables(HERE / LOCAL_GUIDE, LOCAL_BEGIN, LOCAL_END, local_tables(models), args.write_tables)

    refresh_guides(catalog, args.write_tables)
    options = {k: v for k, v in vars(args).items() if k != "write_tables" and v is not None}
    if options:
        print(json.dumps(list(select(catalog, **options))))
    else:
        print(f"Checked {len(models)} releases, {len(GROUPS)} task groups, {len(catalog['benchmarks'])} "
              "benchmark definitions, access filters and generated guides.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as exc:
        sys.exit(f"Catalog check failed: {exc}")

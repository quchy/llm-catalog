"""Check, filter or refresh the Q Design model catalog using Python 3."""
import argparse
from datetime import date
from decimal import Decimal
from html import escape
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
    require(model["license"]["category"] in {"hosted_terms", "permissive_weights", "custom_weights"}, "Unknown license category")

    weights = model["weights"]
    routes = model["routes"]
    require(isinstance(routes, list) and (weights or routes), "No access route")
    expected = "api_only" if weights is None else ("api_and_weights" if routes else "weights_only")
    require(model["access"] == expected, "Access category disagrees with routes or weights")
    require((weights is None) == (model["license"]["category"] == "hosted_terms"), "License category disagrees with weights")
    if weights is not None:
        strings(weights, "model_id runtime notes")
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
    require(catalog["schema_version"] == 1, "Unsupported schema")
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
        return False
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


def profile(m, benchmarks):
    # These details come from the same record as the comparison row.
    lines = ["", f'<a name="{model_anchor(m)}"></a>', "", "<details>",
             f"<summary>{escape(m['name'])} — release details</summary>", "",
             m["description"], "",
             f"- **Catalog ID:** `{m['id']}` · **Developer:** {m['developer']} · **Tags:** {', '.join(m['tags'])}",
             f"- **Inputs → outputs:** {', '.join(m['inputs'])} → {', '.join(m['outputs'])}",
             f"- **Context:** {format(m['context_tokens'], ',') if m['context_tokens'] else 'unverified'} tokens. {m['context_note']}",
             f"- **License:** [{m['license']['name']}]({m['license']['source']}). {m['license']['commercial']}"]
    signal = m["popularity"]
    lines.append(f"- **Popularity signal:** {popularity_text(signal)}. {signal['interpretation']} "
                 f"[{signal['provider']}, {signal['as_of']}]({signal['source']})")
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
    if not m["routes"]:
        lines.append("- **Expected cost:** No verified metered API price. Local compute, power and infrastructure costs depend on the deployment.")
    w = m["weights"]
    if w:
        lines.append(f"- **Run locally:** [`{w['model_id']}`]({w['url']}) · [Runtime instructions]({w['quickstart']}). {w['runtime']}")
        lines.append(f"- **Local options:** {runtime_links(w, LOCAL_GUIDE)}. "
                     f"[Local setup index]({LOCAL_GUIDE}#{model_anchor(m)})")
        memory = ", ".join(f"{label} {w[field]:g} GB" for field, label in
                           (("download_gb", "artifact"), ("ram_gb", "RAM"), ("vram_gb", "VRAM")) if w[field] is not None)
        config = ", ".join(x for x in (w["precision"], f"{w['context_tokens']:,} tokens" if w["context_tokens"] else None) if x)
        lines.append(f"- **Hardware:** {memory or 'No verified numeric memory profile'}"
                     f"{' (' + config + ')' if config else ''}. {w['notes']} [Hardware source]({w['source']})")
    else:
        lines.append("- **Run locally:** No downloadable weights documented for this release.")
    for b in m["performance"]:
        kind = "Source-reported" if b["evidence"] == "source_reported" else "Q Solutions measurement"
        metric = b["metric"]
        purpose = ""
        if b["kind"] == "quality":
            metric = benchmark_link(b)
            purpose = benchmarks[b["benchmark_id"]]["purpose"] + " "
        lines.append(f"- **{kind} — {metric}:** {b['value']:g} {b['unit']}. "
                     f"{purpose}{b['conditions']} [Evidence]({b['source']})")
    lines.extend([f"- **Interpreting performance:** {m['performance_note']}",
                  f"- **Risks:** {' '.join(m['risks'])}",
                  f"- **Security and data handling:** {' '.join(m['security'])}"])
    refs = " · ".join(f"[{urlsplit(s).hostname}/{urlsplit(s).path.rstrip('/').split('/')[-1] or 'documentation'}]({s})"
                      for s in m["sources"])
    lines.extend([f"- **Sources checked {m['verified']}:** {refs}", "", "</details>"])
    return lines


def brief_source(entry):
    if entry["type"] == "ollama_local":
        label = "Ollama (local)" if entry["package_publisher"] == "Ollama" else "Ollama (local, community)"
        return f"[{label}]({entry['url']}) · {ollama_memory_text(entry)}"
    if entry["type"] in {"direct_api", "managed_api"}:
        if entry["provider"] == "Oracle":
            return "Oracle (OCI Generative AI)"
        if entry["provider"] == "Ollama":
            return "Ollama Cloud"
        return entry["provider"] + " API"
    return source_label(entry)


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


def summary_rows(models):
    lines = ["", "## At a glance", "",
             "USD estimates cover 1,000 requests totaling 2 million input and 200,000 output tokens. See the [S–XXL bands](#expected-cost). The total names the first documented provider with complete rates. Popularity uses 30-day Hugging Face downloads or OpenRouter tokens for Dec 7–13, 2026 UTC. Profiles give measurement details and per-provider input and output costs.", "",
             "| Release | Primary task | Providers and access | Context (tokens) | Overall cost | Popularity signal |",
             "| --- | --- | --- | ---: | --- | --- |"]
    for group, task in GROUPS.items():
        for m in sorted((m for m in models if m["group"] == group), key=lambda m: m["name"]):
            sources = ", ".join(dict.fromkeys(brief_source(s) for s in m["access_sources"]))
            if m["weights"]:
                sources += f", [Local setup]({LOCAL_GUIDE}#{model_anchor(m)})"
            window = brief_context(m["context_tokens"])
            release = f"[{m['name']}](#{model_anchor(m)})"
            row = (release, task, sources, window, overall_cost(m["routes"]), brief_popularity(m["popularity"]))
            lines.append("| " + " | ".join(table_cell(cell) for cell in row) + " |")
    return lines


def tables(models, benchmarks):
    lines = [BEGIN, *summary_rows(models), "", "[Back to contents](#contents)", "", "## Grouped comparisons", ""]
    for title in GROUPS.values():
        anchor = re.sub(r"[^a-z0-9 -]", "", title.lower()).replace(" ", "-")
        lines.append(f"- [{title}](#{anchor})")
    lines.extend(["", "Each row shows up to two quality scores in catalog order. Select a benchmark name for "
                  "its definition, strengths, and limitations, or select the score for the original result. "
                  "Compare scores from the same "
                  "benchmark and version. Speed shows output tokens per second when available, followed in "
                  "priority by time to first token and relative speedups. Cost covers the [same 1,000 requests]"
                  "(#expected-cost) as the overview. The speed measurement and price can use different providers "
                  "or service tiers."])
    for group, title in GROUPS.items():
        lines.extend(["", f"### {title}", "",
                      "| Release | Why shortlist it | Main constraint | Benchmarks | Speed | Cost |",
                      "| --- | --- | --- | --- | --- | --- |"])
        members = sorted((m for m in models if m["group"] == group), key=lambda m: (m["developer"], m["name"]))
        for m in members:
            reference = m["weights"]["url"] if m["weights"] else m["routes"][0]["source"]
            name = f"[{m['name']}]({reference})"
            row = (name, m["strength"], m["limitation"], brief_benchmarks(m["performance"]),
                   brief_speed(m["performance"]), overall_cost(m["routes"]))
            lines.append("| " + " | ".join(table_cell(cell) for cell in row) + " |")
        for m in members:
            lines.extend(profile(m, benchmarks))
        lines.extend(["", "[Back to task groups](#grouped-comparisons) · [Contents](#contents)"])
    return "\n".join([*lines, "", END])


def benchmark_guide(benchmarks, models):
    model_links = {key: [] for key in benchmarks}
    for model in models:
        keys = {r["benchmark_id"] for r in model["performance"] if r["kind"] == "quality"}
        for key in keys:
            model_links[key].append(f"[{model['name']}](README.md#{model_anchor(model)})")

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
        model = f'<a name="{model_anchor(m)}"></a>{escape(m["name"])}'
        setup = f"[Weights]({weights['url']}) · [Setup]({weights['quickstart']})"
        ollama = ", ".join(f"[`{s['identifier']}`]({s['url']})" for s in m["access_sources"]
                           if s["type"] == "ollama_local")
        row = (model, brief_context(m["context_tokens"]), setup, runtime_links(weights), ollama or "—")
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
    parser.add_argument("--write-tables", action="store_true", help="Refresh the generated catalog, benchmark guide and local-runtime tables")
    parser.add_argument("--group", choices=GROUPS)
    parser.add_argument("--tag", help="Exact secondary task tag")
    parser.add_argument("--access", choices=ACCESS)
    parser.add_argument("--provider", help="Provider or service name, e.g. Oracle, OCI Generative AI, Ollama")
    parser.add_argument("--source", choices=SOURCE_TYPES)
    parser.add_argument("--min-context-tokens", type=int, help="Require a verified model context window at least this large")
    parser.add_argument("--max-vram-gb", type=float, help="Require a documented GPU inference configuration in this budget. Select ollama_local to check the tag's VRAM.")
    args = parser.parse_args()
    if args.min_context_tokens is not None and args.min_context_tokens < 1:
        parser.error("--min-context-tokens requires a positive number")
    if args.max_vram_gb is not None and not number(args.max_vram_gb):
        parser.error("--max-vram-gb requires a finite nonnegative number")

    catalog = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))
    validate(catalog)
    models = catalog["models"]
    filter_checks(models)
    refresh_tables(HERE / "README.md", BEGIN, END, tables(models, catalog["benchmarks"]), args.write_tables)
    refresh_tables(HERE / BENCHMARK_GUIDE, BENCHMARK_BEGIN, BENCHMARK_END,
                   benchmark_guide(catalog["benchmarks"], models), args.write_tables)
    refresh_tables(HERE / LOCAL_GUIDE, LOCAL_BEGIN, LOCAL_END, local_tables(models), args.write_tables)

    if any(v is not None for v in (args.group, args.tag, args.access, args.provider, args.source, args.min_context_tokens, args.max_vram_gb)):
        selected = [m["id"] for m in models if matches(m, group=args.group, tag=args.tag, access=args.access,
                                                      provider=args.provider, source=args.source,
                                                      min_context=args.min_context_tokens, max_vram=args.max_vram_gb)]
        print(json.dumps(selected))
    else:
        print(f"Checked {len(models)} releases, {len(GROUPS)} task groups, {len(catalog['benchmarks'])} "
              "benchmark definitions, access filters and generated guides.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as exc:
        sys.exit(f"Catalog check failed: {exc}")

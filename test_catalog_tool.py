"""Check the task-group tables in the published README against the catalog."""
import json
from pathlib import Path
from urllib.parse import urlsplit
import catalog_tool as tool
import re
import unittest

from catalog_tool import GROUPS, HERE, brief_benchmarks, brief_speed


def release_rows(section):
    rows = {}
    for line in section.splitlines():
        line = re.sub(r'<a name="model-[^"]+"></a>', "", line)
        if line.startswith("| ["):
            cells = re.split(r"(?<!\\)\|", line)[1:-1]
            name = cells[0].strip().split("](", 1)[0][1:]
            if name in rows:
                raise ValueError(f"Duplicate row for {name}")
            rows[name] = [cell.strip() for cell in cells]
    return rows


class GroupedTablesTest(unittest.TestCase):
    def test_published_rows(self):
        models = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))["models"]
        readme = (HERE / "README.md").read_text(encoding="utf-8")
        overview, grouped = readme.split("\n## Grouped comparisons\n", 1)
        overview_rows = release_rows(overview.split("\n## Browse all models\n", 1)[1])
        self.assertEqual(set(overview_rows), {m["name"] for m in models})
        for group, title in GROUPS.items():
            section = grouped.split(f"\n### {title}\n", 1)[1].split("\n### ", 1)[0]
            self.assertIn("| Release | Example | Main constraint or risk | Benchmarks | Speed | Cost |", section)
            rows = release_rows(section)
            members = [m for m in models if m["group"] == group]
            self.assertEqual(set(rows), {m["name"] for m in members})
            for model in members:
                with self.subTest(model=model["name"]):
                    _, _, _, benchmarks, speed, cost = rows[model["name"]]
                    self.assertEqual(cost, overview_rows[model["name"]][6])
                    results = model["performance"]
                    quality = [r for r in results if r["kind"] == "quality"][:2]
                    expected = []
                    for r in quality:
                        unit = r["unit"]
                        score = str(r["value"]) + (unit if unit.startswith("%") else " " + unit)
                        definition = f"benchmarks.md#benchmark-{r['benchmark_id']}"
                        expected.append(f"[{r['metric']}]({definition}) [{score}]({r['source']})")
                    overall = model["evaluations"].get("overall")
                    if not expected and overall:
                        expected.append(f"[Intelligence Index {overall['score']}]({overall['source']})")
                    self.assertEqual(benchmarks.split("<br>"), expected or ["No benchmark data"])
                    for kind in ("output_throughput", "time_to_first_token", "relative_speed"):
                        match = next((r for r in results if r["kind"] == kind), None)
                        if match:
                            self.assertIn(str(match["value"]), speed)
                            self.assertIn(f"]({match['source']})", speed)
                            self.assertIn(match["speed_context"], speed)
                            break
                    else:
                        if overall and overall["minutes"] is not None:
                            self.assertIn(f"{overall['minutes']:g} min/task", speed)
                        else:
                            self.assertEqual(speed, "No speed data")

    def test_benchmark_definitions_and_profile_links(self):
        catalog = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))
        definitions = catalog["benchmarks"]
        guide_file = catalog["benchmark_guide"]
        guide = (HERE / guide_file).read_text(encoding="utf-8")
        readme = (HERE / "README.md").read_text(encoding="utf-8")
        sections = re.split(r'<a name="benchmark-([a-z0-9-]+)"></a>', guide)
        keys = sections[1::2]
        self.assertCountEqual(keys, definitions.keys())
        entries = dict(zip(keys, sections[2::2]))
        for key, definition in definitions.items():
            with self.subTest(benchmark=key):
                entry = entries[key]
                for field in ("name", "purpose", "measurement", "strength", "limitation"):
                    self.assertIn(definition[field], entry)
                for source in definition["sources"].values():
                    self.assertIn(f"]({source})", entry)
                self.assertIn(f"](#benchmark-{key})", sections[0])

        for model in catalog["models"]:
            anchor = "model-" + model["id"]
            self.assertIn(f'<a name="{anchor}"></a>', readme)
            profile = (HERE / "models" / (model["id"] + ".md")).read_text(encoding="utf-8")
            for result in model["performance"]:
                if result["kind"] != "quality":
                    continue
                key = result["benchmark_id"]
                with self.subTest(model=model["name"], benchmark=key):
                    label = f"[{result['metric']}](../{guide_file}#benchmark-{key})"
                    line, = [line for line in profile.splitlines() if label in line]
                    self.assertIn(definitions[key]["purpose"], line)
                    self.assertIn(f"[Evidence]({result['source']})", line)
                    self.assertIn(f"[{model['name']}](models/{model['id']}.md)", entries[key])

    def test_relative_speed_bounds_and_latency_fallback(self):
        relative = dict(kind="relative_speed", unit="× upper bound", value=2.5,
                        source="https://example.org/speed", speed_context="Fast vs. Standard")
        latency = dict(relative, kind="time_to_first_token", unit="s", value=0.64)
        self.assertIn("[up to 2.5×]", brief_speed([relative]))
        self.assertIn("[more than 2.5×]", brief_speed([dict(relative, unit="× lower bound")]))
        self.assertIn("[0.64 s to first token]", brief_speed([relative, latency]))
        self.assertEqual(brief_benchmarks([dict(relative, unit="%")]), "No benchmark data")

class CatalogTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))
        cls.models = cls.catalog["models"]
        cls.by_id = {m["id"]: m for m in cls.models}

    def query(self, **options):
        return list(tool.select(self.catalog, **options))

    def test_inventory_and_tiers(self):
        tool.validate(self.catalog)
        self.assertEqual((len(self.models), len(self.by_id)), (96, 96))
        scored = {m["id"] for m in self.models if tool.score(m, "overall") is not None}
        self.assertEqual(len(scored), 79)
        self.assertEqual(len(scored.intersection(self.catalog["baseline"]["ids"])), 13)
        self.assertEqual([len(self.query(overall=k)) for k in tool.TIERS], [5, 8, 23, 43, 17])
        self.assertEqual([len(self.query(coding=k)) for k in tool.TIERS], [7, 9, 6, 1, 73])
        for leader, cutoffs in [(65, [59, 46, 26]), (59, [54, 42, 24]), (100, [90, 70, 40])]:
            for i, n in enumerate(cutoffs):
                for v, label in [(n, tool.TIERS[i]), (n - 1, tool.TIERS[i+1]), (None, "Unrated"), (0, "C")]:
                    self.assertEqual(tool.tier(v, leader, self.catalog["tier_policy"]), label)

    def test_selection_and_ties(self):
        self.assertEqual(self.query(top="overall"), [
            "anthropic-claude-fable-5-2", "openai-gpt-6-3-astra", "google-gemini-4-neon",
            "google-gemini-4-carbon", "anthropic-claude-opus-5-5"])
        coding = self.query(top="coding")
        self.assertEqual(coding[0], "google-gemini-4-neon")
        self.assertCountEqual(coding[1:3], ["anthropic-claude-fable-5-2", "anthropic-claude-opus-5-5"])
        self.assertEqual(coding[3:], ["anthropic-claude-sonnet-5-5", "openai-gpt-6-3-astra"])
        self.assertEqual(self.query(top="coding", provider="OpenAI"), ["openai-gpt-6-3-astra"])
        self.assertCountEqual([self.by_id[k]["group"] for k in self.query(top="use-case")], GROUPS.keys())
        for key in tool.TOPS:
            self.assertEqual(len(set(self.query(top=key))), 5)

    def test_capability_and_access_filters(self):
        astra = "openai-gpt-6-3-astra"
        self.assertEqual(self.query(overall="S", provider="OpenAI"), [astra])
        self.assertIn(astra, self.query(capabilities=["video_input", "function_calling", "audio_input"]))
        self.assertNotIn(astra, self.query(capabilities=["fine_tuning"]))
        self.assertNotIn(astra, self.query(max_cost="XL"))
        self.assertIn(astra, self.query(max_cost="XXL", provider="OpenAI"))
        self.assertIn("openai-gpt-oss-20b", self.query(max_vram=16))
        self.assertNotIn("openai-gpt-oss-120b", self.query(max_vram=16, source="ollama_local"))
        self.assertTrue(self.query(provider="Oracle", source="managed_api"))
        references = set(self.query(access="reference_only"))
        self.assertIn("google-gemini-4-argon", references)
        self.assertFalse(references.intersection(self.query(top="use-case")))
        for key in tool.SOURCE_TYPES:
            self.assertFalse(references.intersection(self.query(source=key)))
        for m in self.models:
            self.assertTrue(all(tool.available(alt) for _, alt in tool.alternatives(self.catalog, m)))

    def test_model_scoped_evidence(self):
        multilingual = self.query(capabilities=["multilingual"])
        self.assertNotIn("phi-4-reasoning-plus", multilingual)
        self.assertNotIn("devstral-small-2", multilingual)
        self.assertIn("anthropic-claude-sonnet-5-5", multilingual)
        astra = self.by_id["openai-gpt-6-3-astra"]
        self.assertEqual(astra["capabilities"]["video_input"]["status"], "Tool-based")
        self.assertEqual(astra["capabilities"]["audio_input"]["status"], "Supported")
        self.assertNotIn("coding", self.by_id["stepfun-step-5"]["evaluations"])
        self.assertEqual(self.by_id["stepfun-step-5"]["capabilities"]["coding"]["status"], "Supported")
        self.assertEqual(len([m for m in self.models if "knowledge" in m["evaluations"]]), 30)

    def test_profiles_and_regeneration(self):
        expected = dict(tool.guide_files(self.catalog))
        self.assertEqual({p.name for p in (HERE / "models").glob("*.md")},
                         {key + ".md" for key in self.by_id})
        for name, lines in expected.items():
            body = (HERE / name).read_text(encoding="utf-8")
            self.assertEqual(body, "\n".join(lines).rstrip() + "\n", name)
            if name.startswith("models/"):
                m = self.by_id[Path(name).stem]
                for heading in ("Best at", "Weak at", "Unreliable at", "Recommended use cases", "Validation guidance",
                                "Capabilities", "Benchmarks", "Alternatives", "References", "When to avoid"):
                    self.assertIn("## " + heading, body)
                for key in tool.capability_names(self.catalog):
                    self.assertIn("| " + tool.feature_label(key) + " |", body)
                for row in m["capabilities"].values():
                    self.assertIn(f"[{row['status']}]({row['source']})", body)
                self.assertIn(m["failure"], body)

    def test_all_internal_links(self):
        paths = list(HERE.glob("*.md")) + list((HERE / "models").glob("*.md"))
        anchors = {}
        links = []
        for path in paths:
            body = path.read_text(encoding="utf-8")
            names = set(re.findall(r'<a name="([^"]+)">', body))
            names.update(tool.section_id(title) for title in re.findall(r"^#+ (.+)$", body, re.M))
            anchors[path.resolve()] = names
            for href in re.findall(r"\]\(([^)]+)\)", body):
                dest = urlsplit(href)
                if dest.scheme:
                    self.assertEqual(dest.scheme, "https")
                    self.assertTrue(dest.hostname)
                    continue
                target = (path.parent / dest.path).resolve() if dest.path else path.resolve()
                links.append((path.name, href, target, dest.fragment))
        for source, href, target, anchor in links:
            self.assertTrue(target.is_relative_to(HERE.resolve()) and target.is_file(), (source, href))
            if anchor:
                self.assertIn(anchor, anchors[target], (source, href))

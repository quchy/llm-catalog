"""Check the task-group tables in the published README against the catalog."""
import json
import re
import unittest

from catalog_tool import GROUPS, HERE, brief_benchmarks, brief_speed


def release_rows(section):
    rows = {}
    for line in section.splitlines():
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
        overview_rows = release_rows(overview.split("\n## At a glance\n", 1)[1])
        self.assertEqual(set(overview_rows), {m["name"] for m in models})
        for group, title in GROUPS.items():
            section = grouped.split(f"\n### {title}\n", 1)[1].split("\n<details>", 1)[0]
            self.assertIn("| Release | Why shortlist it | Main constraint | Benchmarks | Speed | Cost |", section)
            rows = release_rows(section)
            members = [m for m in models if m["group"] == group]
            self.assertEqual(set(rows), {m["name"] for m in members})
            for model in members:
                with self.subTest(model=model["name"]):
                    _, _, _, benchmarks, speed, cost = rows[model["name"]]
                    self.assertEqual(cost, overview_rows[model["name"]][4])
                    results = model["performance"]
                    quality = [r for r in results if r["kind"] == "quality"][:2]
                    expected = []
                    for r in quality:
                        unit = r["unit"]
                        score = str(r["value"]) + (unit if unit.startswith("%") else " " + unit)
                        definition = f"benchmarks.md#benchmark-{r['benchmark_id']}"
                        expected.append(f"[{r['metric']}]({definition}) [{score}]({r['source']})")
                    self.assertEqual(benchmarks.split("<br>"), expected or ["No benchmark data"])
                    for kind in ("output_throughput", "time_to_first_token", "relative_speed"):
                        match = next((r for r in results if r["kind"] == kind), None)
                        if match:
                            self.assertIn(str(match["value"]), speed)
                            self.assertIn(f"]({match['source']})", speed)
                            self.assertIn(match["speed_context"], speed)
                            break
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
            profile = readme.split(f'<a name="{anchor}"></a>', 1)[1].split("</details>", 1)[0]
            for result in model["performance"]:
                if result["kind"] != "quality":
                    continue
                key = result["benchmark_id"]
                with self.subTest(model=model["name"], benchmark=key):
                    label = f"[{result['metric']}]({guide_file}#benchmark-{key})"
                    line, = [line for line in profile.splitlines() if label in line]
                    self.assertIn(definitions[key]["purpose"], line)
                    self.assertIn(f"[Evidence]({result['source']})", line)
                    self.assertIn(f"[{model['name']}](README.md#{anchor})", entries[key])

    def test_relative_speed_bounds_and_latency_fallback(self):
        relative = dict(kind="relative_speed", unit="× upper bound", value=2.5,
                        source="https://example.org/speed", speed_context="Fast vs. Standard")
        latency = dict(relative, kind="time_to_first_token", unit="s", value=0.64)
        self.assertIn("[up to 2.5×]", brief_speed([relative]))
        self.assertIn("[more than 2.5×]", brief_speed([dict(relative, unit="× lower bound")]))
        self.assertIn("[0.64 s to first token]", brief_speed([relative, latency]))
        self.assertEqual(brief_benchmarks([dict(relative, unit="%")]), "No benchmark data")

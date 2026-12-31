"""Check Paper Sense package integrity or one saved evidence chain."""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from locale_brief import normalize, EN, ZH

ROOT = Path(__file__).resolve().parents[1]
OUTCOMES = {
    "well supported", "supported with qualifications", "partially supported",
    "inconclusive", "speculative", "not assessed",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    text = path.read_text(encoding="utf-8")
    require(text.strip(), f"Empty file: {path}")
    return text


def fields(record, names, where):
    require(isinstance(record, dict), f"Expected an object in {where}")
    for name in names.split():
        value = record.get(name)
        require(isinstance(value, str) and value.strip(), f"Missing text in {where}.{name}")


def index(data, key, required):
    records = data.get(key)
    require(isinstance(records, list) and records, f"Missing records in {key}")
    result = {}
    for position, record in enumerate(records):
        fields(record, "id " + required, f"{key}[{position}]")
        identifier = record["id"]
        require(identifier not in result, f"Duplicate {key} ID: {identifier}")
        result[identifier] = record
    return result


def links(record, key, targets, where, allow_empty=False):
    values = record.get(key)
    require(isinstance(values, list) and (allow_empty or values), f"Missing {key} in {where}")
    for value in values:
        require(isinstance(value, str) and value in targets, f"Unknown {key} ID in {where}: {value}")
    return values


PARTS = ["Part I — Understanding the Research", "Part II — Assessing the Findings",
         "Part III — Discovering the Story", "Research Resources"]
BUDGETS = {
    "At a Glance": (75, 100), "The Bigger Picture": (90, 130),
    "What the Researchers Found": (180, 260), "Why It Matters": (75, 120),
    "Limitations & Open Questions": (65, 110), "Editorial Potential": (45, 80),
    "Further Reporting Directions": (60, 140), "Behind the Research": (50, 80),
    "Key Terms & Concepts": (60, 120), "Sources & Further Reading": (60, 120),
    "Verification note": (20, 40),
}


def count_words(text, lang="en"):
    text = re.sub(r"\[[^\]]*\]\([^\n]*?\)", "", text)
    text = re.sub(r"(?m)^#{1,6} .*|^\s*\|.*\n\|[ :|-]+\|\s*$", "", text)
    text = re.sub(r"(?m)^\s*\d+[.)]\s+", "", text)
    if lang == "zh":
        return len(re.findall(r"[一-鿿㐀-䶿]|[A-Za-z0-9]+(?:[.-][A-Za-z0-9]+)*", text))
    return len([word for word in text.split() if re.search(r"\w", word.strip("_"))])


def measure(brief, lang="en"):
    main = brief[brief.index("### At a Glance"):] if "### At a Glance" in brief else ""
    body = list(BUDGETS)
    expected = [body[0], PARTS[0], *body[1:3], PARTS[1], *body[3:5],
                PARTS[2], *body[5:7], PARTS[3], *body[7:10]]
    heads = list(re.finditer(r"^#{2,3} (.+)$", main, re.M))
    names = [m[1] for m in heads]
    optional = {body[6], body[7], body[8]}
    require(names == [x for x in expected if x not in optional or x in names],
            "Missing, extra or misordered sections. Use the current template and #### for reading groups")
    result = {}
    for i, m in enumerate(heads):
        name = m[1]
        require(m[0].startswith("## " if name in PARTS else "### "), f"Wrong level for {name}")
        if name in PARTS:
            continue
        value = main[m.end():heads[i+1].start() if i+1 < len(heads) else None]
        if name == body[9]:
            items = re.split(r"(?im)^\s*\*{0,2}Verification note\b", value, maxsplit=1)
            require(len(items) == 2, "Missing verification note")
            value = items[0]
            result[body[10]] = count_words(items[1], lang)
        result[name] = count_words(value, lang)
    require(all(result.values()), "Empty section")
    core = sum(result.get(x, 0) for x in body[:7])
    return core, sum(result.values()) - core, result


def check_story(brief):
    section = re.search(r"^### What the Researchers Found[ \t]*\n(.*?)(?=^#{1,3} |\Z)",
                        brief, re.M | re.S)
    require(section and section[1].strip(), "Missing findings")
    for p in re.split(r"\n\s*\n", section[1].strip()):
        match = re.match(r"^\*\*([^\n*]+[.!?。！？])\*\*[ \t]+(.+)", p)
        require(match, "Start each finding with a bold sentence followed by supporting prose")
        support = re.sub(r"\[[^\]]+\]\([^)]+\)", "", match[2]).strip()
        require(support and not support.startswith("**"), "Missing ordinary supporting prose")


def check_sentence(item, claims, evidence, sources, primary):
    chosen = set(links(item, "evidence", evidence, item["id"]))
    available = {e for c in item["claims"] for e in claims[c]["evidence"]}
    require(chosen <= available, "Evidence outside claim in " + item["id"])
    needed = {sources[evidence[e]["source"]]["location"] for e in chosen
              if evidence[e]["source"] != primary}
    if not needed:
        return
    text = item["text"].strip()
    suffix = re.search(r"[.!?。！？](?:\*\*)?(?:[ \t]+\[[^\]\n]+\]\(https?://[^()\s]+\))+$", text)
    require(suffix, "Missing sentence-final citation in " + item["id"])
    targets = set(re.findall(r"\]\((https?://[^()\s]+)\)", suffix[0]))
    require(targets == needed, "Source links disagree with evidence in " + item["id"])


def check_reporting(brief, context, sources, primary, decisions, evidence, version):
    fields(context, "significance reporting_search", "context")
    leads = context.get("reporting")
    require(isinstance(leads, list) and len(leads) <= 2, "Expected 0–2 reporting leads")
    label = "Further Reporting Directions" if version == 3 else "Communication & Further Inquiry"
    section = re.search(r"^### " + label + r"[ \t]*\n(.*?)(?=^#{1,3} |\Z)",
                        brief, re.M | re.S)
    paragraphs = re.split(r"\n\s*\n", section[1].strip()) if section else []
    require(len(paragraphs) == len(leads), "Reporting record and section differ")
    for lead, paragraph in zip(leads, paragraphs):
        fields(lead, "question discovery connection insight", "reporting")
        question = lead["question"]
        require(question.endswith(("?", "？")) and paragraph.startswith(f"**{question}** "),
                "Start each direction with its bold question")
        used = {evidence[e]["source"] for item in decisions.values()
                if item["action"] != "retain" and item["text"] in paragraph
                for e in item["evidence"]}
        for sid in links(lead, "sources", sources, question):
            url = sources[sid]["location"]
            require(sid != primary and url != sources[primary]["location"]
                    and sid in context["sources"] and sid in used and f"]({url})" in paragraph,
                    f"Missing linked external reporting evidence for {sid}")


def section_text(brief, title):
    match = re.search(r"^### " + re.escape(title) + r"[ \t]*\n(.*?)(?=^#{1,3} |\Z)",
                      brief, re.M | re.S)
    require(match and match[1].strip(), f"Missing {title}")
    return match[1].strip()


def check_method(data, brief, claims, decisions, sources, evidence):
    fields(data.get("questions"), "public field study", "questions")
    body = section_text(brief, "What the Researchers Found")
    used = {c for d in decisions.values() if d["action"] != "retain" and d["text"] in body
            for c in d["claims"]}
    for d in decisions.values():
        if d["action"] != "retain":
            urls = set(re.findall(r"\]\((https?://[^()\s]+)\)", d["text"]))
            allowed = {sources[evidence[e]["source"]]["location"] for e in d["evidence"]}
            require(urls <= allowed, f"Undeclared citation for {d['id']}")
    steps = index(data, "argument", "question role claim contribution")
    seen, needed = set(), set()
    for sid, step in steps.items():
        require(step["role"] in "establish compare explain eliminate corroborate extend qualify".split(),
                f"Unknown role in {sid}")
        require(step["claim"] in used, f"Step {sid} needs a published finding")
        needed.update(links(step, "depends_on", seen, sid, allow_empty=True))
        seen.add(sid)
    require(seen - needed == {next(reversed(steps))}, "Disconnected argument")
    editorial = data.get("editorial")
    fields(editorial, "fit text review", "editorial")
    require(editorial["fit"] in {"standalone", "supporting", "defer"}, "Unknown editorial fit")
    links(editorial, "claims", claims, "editorial")
    require(any("## " + part in brief for part in [PARTS[2], "Part IV — Discovering the Story"]) and
            editorial["text"] == section_text(brief, "Editorial Potential"), "Editorial text mismatch")
    primary = data["paper"]["source"]
    for sid, source in sources.items():
        if sid != primary:
            require(source.get("relationship") in {"independent research", "independent context",
                    "related research", "primary record", "institutional account", "media", "unknown"},
                    f"Missing or invalid source relationship for {sid}")
    candidates = data.get("candidates")
    require(isinstance(candidates, list), "Missing candidates")
    chosen = {}
    for item in candidates:
        fields(item, "question relation reason", "candidate")
        require(isinstance(item.get("selected"), bool), "Expected selection flag")
        require(item["relation"] in {"direct", "explanatory", "contextual", "thematic", "unresolved"},
                "Unknown connection")
        refs = links(item, "sources", set(sources) - {primary}, "candidate", not item["selected"])
        if item["selected"]:
            require(item["relation"] not in {"unresolved", "thematic"}, "Unsupported lead")
            require(item["question"] not in chosen, "Repeated lead")
            chosen[item["question"]] = set(refs)
    leads = data["context"].get("reporting")
    require(isinstance(leads, list) and len(chosen) == len(leads), "Selected leads mismatch")
    for lead in leads:
        require(chosen.get(lead["question"]) == set(lead["sources"]), "Candidate sources mismatch")


def verify_anchors(data,text,claims,decisions):
    import hashlib
    require(data.get("brief_sha256")==hashlib.sha256(text.encode()).hexdigest(),"Stale copy or index")
    reverse={c:[] for c in claims}
    source_index={s["id"]:[] for s in data["sources"]}
    origin={e["id"]:e["source"] for e in data["evidence"]}
    end=0
    for ident,row in decisions.items():
        for c in row["claims"]:
            reverse[c].append(ident)
        if row["action"]=="retain":
            continue
        a,b=row["offset"]
        require(end<=a<b<=len(text) and text[a:b]==row["text"],"Stale sentence "+ident)
        end=b
        if row["section"]=="headline":
            require(text[:a].endswith("\n## ") and text[b:b+1]=="\n","Invalid headline")
        used,observations=set(),set()
        cursor=a
        for span in row["spans"]:
            u,v=span["offset"]
            require(cursor<=u<v<=b and not text[cursor:u].strip(" *"),"Bad span "+ident)
            cursor=v
            for c,es in span["links"].items():
                require(es and set(es)<=set(claims[c]["evidence"]),"Evidence outside claim in "+ident)
                used.add(c)
                observations.update(es)
        require(not re.sub(r"\[[^]]+\]\([^)]+\)","",text[cursor:b]).strip(" *"),"Unmapped copy "+ident)
        require(used==set(row["claims"]) and observations==set(row["evidence"]),"Span mismatch "+ident)
        for src in {origin[e] for e in observations}:
            source_index[src].append(ident)
    require(reverse==data["claim_decisions"] and source_index==data["source_decisions"],"Stale reverse index")


def check_run(folder, current=False):
    brief = read(folder / "research-brief.md")
    data = json.loads(read(folder / "evidence.json"))
    require(isinstance(data, dict) and data.get("schema_version") in (1, 2, 3), "Unknown schema")
    modern = data["schema_version"] >= 2
    require(data["schema_version"] == 3 or not current, "New runs require schema_version 3")
    lang = data.get("language", "zh" if "### 研究概览" in brief else "en")
    if lang not in ("en","zh"):
        require(data.get("labels"), "Localized headings required")
    brief = normalize(brief, lang, data.get("labels") if lang not in ("en","zh") else None)
    if current or "## Research Resources" in brief:
        core, resources, counts = measure(brief, lang)
        unit = {"en":"words","zh":"reading units"}.get(lang,"approximate tokens")
        print(f"Core {core} {unit}. Resources {resources} {unit}.")
        print("Section counts (soft targets): " + ", ".join(f"{k} {v}" for k,v in counts.items()))
        if ((lang=="zh" and not (1100<=core<=1900 and 300<=resources<=850))
                or (lang=="en" and not (600<=core<=950 and 150<=resources<=420))):
            print("Advisory only. Preserve consequential details.")
    if modern:
        check_story(brief)
    sources = index(data, "sources", "title location access role")
    paper = data.get("paper")
    fields(paper, "title version status source", "paper")
    require(paper["source"] in sources, "Unknown primary source")
    require(sources[paper["source"]]["access"] != "metadata", "Metadata alone cannot support a brief")
    for identifier, source in sources.items():
        require(source["access"] in {"full-text", "excerpt", "abstract", "metadata"},
                f"Invalid access for {identifier}")
    context = data.get("context")
    fields(context, "search cutoff findings", "context")
    links(context, "sources", sources, "context", allow_empty=True)
    evidence = index(data, "evidence", "source locator basis finding scope")
    for identifier, item in evidence.items():
        require(item["source"] in sources, f"Unknown source for {identifier}")
        require(item["basis"] in {"reported", "inspected", "external", "calculated"},
                f"Unknown basis for {identifier}")
    claims = index(data, "assessments", "claim outcome reason boundary")
    for identifier, claim in claims.items():
        links(claim, "evidence", evidence, identifier)
        require(claim["outcome"].lower() in OUTCOMES, f"Invalid outcome for {identifier}")
    indexed = data.get("generator") in ("paper-sense/0.8.0","paper-sense/0.9.0","paper-sense/0.9.1")
    decisions = index(data, "decisions", "action text" if indexed else "action text reason")
    if indexed:
        verify_anchors(data,read(folder/"research-brief.md"),claims,decisions)
    used = set()
    published = 0
    for identifier, decision in decisions.items():
        used.update(links(decision, "claims", claims, identifier))
        action = decision["action"]
        require(action in {"include", "condense", "integrate", "retain"},
                f"Invalid action for {identifier}")
        if action != "retain":
            require(decision["text"] in brief, f"Text missing from brief for {identifier}")
            if modern:
                if not (indexed and decision.get("section")=="headline"):
                    check_sentence(decision, claims, evidence, sources, paper["source"])
            published += 1
    if data["schema_version"] == 3:
        check_method(data, brief, claims, decisions, sources, evidence)
    if data["schema_version"] == 3 or "reporting" in context:
        check_reporting(brief, context, sources, paper["source"], decisions, evidence, data["schema_version"])
    require(published, "No published decisions")
    require(used == set(claims), f"Unmapped claims: {sorted(set(claims) - used)}")
    print(f"{folder.name}: {len(claims)} claims, {published} published decisions, links intact")


def check_package():
    read(ROOT / "scripts/build.py")
    read(ROOT / "scripts/stages.py")
    read(ROOT / "references/composition.md")
    read(ROOT / "references/input.md")
    entry = read(ROOT / "SKILL.md")
    require(ROOT.name == "paper-sense", "Keep the paper-sense directory name")
    require(entry.startswith("---\nname: paper-sense\ndescription: "), "Invalid skill header")
    groups = {
        "extraction": "E1a E1b E1c E1d E2a E2b E2c E2d E2e E2f E3 E4 E5 E6",
        "reasoning": "R1 R2 R3 R4 R5a R5b R5c R6",
        "communication": "C1 C2 C3 C4 C5",
    }
    for guide, identifiers in groups.items():
        path = f"references/{guide}.md"
        require(path in entry, f"Missing runtime link: {path}")
        actual = re.findall(r"^## ([ERC][0-9][a-z]?) — ", read(ROOT / path), re.M)
        require(actual == identifiers.split(), f"Unexpected tasks in {path}: {actual}")
    for path in ["references/records.md", "assets/research-brief.md", "scripts/validate.py"]:
        require(path in entry, f"Missing runtime link: {path}")
    template = read(ROOT / "assets/research-brief.md")
    require(re.findall(r"^### (.+)$", template, re.M) == list(BUDGETS)[:-1],
            "Unexpected report template sections")
    require(re.findall(r"^## (.+)$", template, re.M)[1:] == PARTS, "Unexpected report parts")
    for path in ["agents/openai.yaml", "references/paper-anatomy.md", "references/argument.md"]:
        read(ROOT / path)
    for document in ROOT.rglob("*.md"):
        for target in re.findall(r"\]\(([^)]+)\)", read(document)):
            if target.startswith(("https://", "http://", "#")):
                continue
            linked = (document.parent / target.split("#")[0]).resolve()
            require(ROOT in linked.parents and linked.is_file(), f"Broken link in {document}: {target}")
    print("Package checks passed: 14 + 8 + 5 tasks and local links")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", nargs="?", type=Path, help="Directory containing a brief and evidence.json")
    parser.add_argument("--current", action="store_true", help="Require the current record format")
    args = parser.parse_args()
    if args.current and not args.run:
        parser.error("--current requires a run directory")
    try:
        if args.run:
            check_run(args.run, args.current)
        else:
            check_package()
    except (ValueError, OSError, KeyError, TypeError) as error:
        print(f"Validation failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

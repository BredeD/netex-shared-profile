"""Extract object descriptions, examples, XSD locations and ontology links
from the trusted sources in _references/ into data/source-extract.json.

Run from the repository root after ./scripts/sync_references.sh:
    python3 scripts/extract_sources.py
Then build the page index:
    python3 scripts/build_index.py
"""
import glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.join(ROOT, "_references")
D = R + "/nordic-netex-documentation"
O = R + "/nordic-netex-ontology"
X = R + "/NeTEx/xsd"

OBJECTS = ("Line Route JourneyPattern ScheduledStopPoint PassengerStopAssignment ServiceJourney "
           "DayType DayTypeAssignment OperatingPeriod OperatingDay StopPlace Quay TopographicPlace "
           "Parking SanitaryEquipment WaitingRoomEquipment SiteConnection Interchange DestinationDisplay "
           "Notice DatedServiceJourney Train CompoundTrain TrainBlock TrainNumber VehicleType Vehicle "
           "Operator Authority FlexibleServiceProperties Network GroupOfLines").split()
GUIDES = ("GetStarted HowToBuildATimetable StopInfrastructure Calendar PassengerInformation "
          "Interchange VehicleScheduling RollingStock").split()

model = open(O + "/netex-nordic-model.ttl").read()
align = open(O + "/netex-transmodel-alignment.ttl").read()
bridge = open(O + "/netex-siri-bridge.ttl").read()
base = open(O + "/netex-nordic-baseline.ttl").read()

frames = {}
for m in re.finditer(r"netex:(\w+Frame)\s[^.]*?nordic:contains\s+([^.]+)\.", model, re.S):
    for c in re.findall(r"netex:(\w+)", m.group(2)):
        frames.setdefault(c, []).append(m.group(1))

xsd = {f: open(f, errors="ignore").read() for f in glob.glob(X + "/**/*.xsd", recursive=True)}

out = {}
for o in OBJECTS:
    e = {"name": o}
    p = f"{D}/objects/{o}/Description_{o}.md"
    if os.path.exists(p):
        t = open(p).read()
        m = re.search(r"## 1\. Purpose\s+(.*?)\n## ", t, re.S)
        e["purpose"] = m.group(1).strip() if m else ""
        m = re.search(r"## 5\. Usage Notes\s+(.*?)(\n## |\Z)", t, re.S)
        e["notes"] = m.group(1).strip()[:900] if m else ""
        e["doc"] = f"objects/{o}/Description_{o}.md"
    e["examples"] = [{"file": f"objects/{o}/" + os.path.basename(f), "xml": open(f).read()[:4000]}
                     for f in sorted(glob.glob(f"{D}/objects/{o}/Example_*.xml"))[:3]]
    for f, t in xsd.items():
        if f'<xsd:element name="{o}" ' in t:
            e["xsd"] = os.path.relpath(f, R + "/NeTEx")
            break
    m = re.search(rf"netex:{o} skos:exactMatch <([^>]+)>", align)
    if m:
        e["transmodel"] = m.group(1)
    m = re.search(rf'netex:{o} nordic:referencedBySIRI ([^;]+);\s*rdfs:comment "([^"]*)"', bridge)
    if m:
        e["siri"] = {"services": re.findall(r"siri:(\w+)", m.group(1)), "via": m.group(2)}
    m = re.search(rf"netex:{o} profile:scope profile:(\w+)", base)
    e["nordicScope"] = m.group(1) if m else None
    e["members"] = re.findall(rf'nordic:onClass netex:{o} ;\s*nordic:element "([^"]+)" ;\s*nordic:path "[^"]+" ;\s*nordic:cardinality "([^"]+)"', base)
    e["frames"] = frames.get(o, [])
    out[o] = e

guides = {}
for g in GUIDES:
    fs = glob.glob(f"{D}/guides/{g}/*Guide*.md")
    if not fs:
        continue
    t = open(fs[0]).read()
    title = re.search(r"^# (.+)$", t, re.M)
    paras = [p.strip() for p in re.split(r"\n\s*\n", t)
             if p.strip() and not p.strip().startswith(("#", ">", "|", "```", "-", "*", "<", "!"))]
    guides[g] = {"title": title.group(1) if title else g, "file": f"guides/{g}/" + os.path.basename(fs[0]),
                 "intro": " ".join(paras[:2])[:900]}

json.dump({"objects": out, "guides": guides}, open(os.path.join(ROOT, "data", "source-extract.json"), "w"), indent=1)
print(f"Extracted {len(out)} objects and {len(guides)} guides")

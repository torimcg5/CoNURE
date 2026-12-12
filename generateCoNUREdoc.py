from rdflib import Graph
from rdflib.namespace import DCTERMS, RDF, RDFS, Namespace

g = Graph()
g.parse("data/application_profile_terms.rdf", format="xml")

# binding DWC and CNRE here so qname can read it later

DWC = Namespace("http://rs.tdwg.org/dwc/terms/")
CNRE = Namespace("http://metadataregistry.org/uri/schema/cnre/")

g.bind("dwc",DWC, override = True)
g.bind("cnre",CNRE, override = True)

# debugging, prints out my triples cleanly
# for s,p,o in g:
#    print(f"subject: {s}")
#    print(f"predicate: {p}")
#    print(f"object: {o}")
#    print(f"-----")

# debugging because what the heck is it even loading for namespaces
# for prefix, uri in g.namespaces():
#    print(f"{prefix:10} -> {repr(str(uri))}")

def get_lit(subj, pred):
    return str(g.value(subj, pred) or "").replace("\n", " ").strip()

lines = ["# CoNURE Application Profile\n", "## Classes\n", "| Term | Label | Definition |", "| :--- | :--- | :--- |"]
for s in sorted(g.subjects(RDF.type, RDFS.Class), key=str):
    lines.append(f"| `{g.qname(s)}` | {get_lit(s, RDFS.label)} | {get_lit(s, RDFS.comment)} |")

lines.extend(["\n## Properties\n", "| Term | Label | Definition | Usage Notes |", "| :--- | :--- | :--- | :--- |"])
for s in sorted(g.subjects(RDF.type, RDF.Property), key=str):
    lines.append(
        f"| `{g.qname(s)}` | {get_lit(s, RDFS.label)} | {get_lit(s, RDFS.comment)} | {get_lit(s, DCTERMS.description)} |"
    )

with open("data/application_profile.md", "w", encoding="utf-8") as finaldoc:
    finaldoc.write("\n".join(lines) + "\n")
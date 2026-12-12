from rdflib import Graph
from rdflib.namespace import DCTERMS, SDO, RDF, OWL, RDFS, SKOS, Namespace
from rdflib.plugins.serializers.rdfxml import XMLSerializer

# DWC: not supported so adding it here as a namespace
# CNRE: CoNURE's brand new namespace

DWC = Namespace("http://rs.tdwg.org/dwc/terms/")
CNRE = Namespace("http://metadataregistry.org/uri/schema/cnre/")

# define and bind terms to profile_graph

profile_graph = Graph()

profile_graph.bind("dcterms", DCTERMS)
profile_graph.bind("sdo",SDO)
profile_graph.bind("dwc",DWC)
profile_graph.bind("cnre",CNRE)

# CNRE: initial load out of open metadata registry export for custom namespace

profile_graph.parse("CoNURE/data/schema_cnre.rdf", format="xml")

# DCTERMS, SDO, DWC: parsing additional namespaces for application profile

outside_schemas = {"https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_type.rdf":
                    [DCTERMS.type
                    ],
                    "https://schema.org/version/latest/schemaorg-current-https.rdf":
                    [SDO.WebSite,
                     SDO.PetStore,
                     SDO.VeterinaryCare,
                     SDO.MediaObject,
                     SDO.LocalBusiness,
                     SDO.name,
                     SDO.description,
                     SDO.offers,
                     SDO.about,
                     SDO.subOrganization,
                     SDO.mainEntityOfPage,
                     SDO.url]}

dwc_terms = [
    DWC.scientificName,
    DWC.taxonRank
]

# for each outside URL, parse the terms and add them to final profile_graph

for schemaUrl, terms in outside_schemas.items():
    outside_graph = Graph()
    outside_graph.parse(schemaUrl, format = "xml")
    for term in terms:
        for triple in outside_graph.triples((term, None, None)):
            profile_graph.add(triple)

# need to handle dwc seperately
# this sucks and i learned way more about json-ld than i wanted to

dwc_custom = Graph()
dwc_custom.parse("data/dwc_custom_package.json", format = "json-ld")

# debugging because dwc hates me
# print("Sample subjects in dwc_custom:", list(dwc_custom.subjects())[:5])
# print("First term in my list:      ", repr(dwc_terms[0]))

for term in dwc_terms:
    triples = list(dwc_custom.triples((term, None, None)))
    for triple in triples:
        profile_graph.add(triple)

# standardize to rdfs from owl (thanks open metadata registry)

for subject in list(profile_graph.subjects(RDF.type, OWL.Class)):
    profile_graph.remove((subject, RDF.type, OWL.Class))
    profile_graph.add((subject, RDF.type, RDFS.Class))

# standardize to rdfs from skos (open metadata again)

for subject, obj in list(profile_graph.subject_objects(SKOS.definition)):
    profile_graph.remove((subject, SKOS.definition, obj))
    profile_graph.add((subject, RDFS.comment, obj))

# export the combined Application Profile definitions
# have to specify XMLSerializer as the serializer
# because pretty-xml wraps terms in Property and Class tags instead of Description tags

with open("data/application_profile_terms.rdf", "wb") as final:
    XMLSerializer(profile_graph).serialize(final)

# pretty-xml and json-ld versions that don't get the Dublin Core inspired schema right
# profile_graph.serialize("data/application_profile_terms_notDC.rdf", format="pretty-xml")
# profile_graph.serialize("data/application_profile_test.json", format = "json-ld")
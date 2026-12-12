# CoNURE Application Profile

## Classes

| Term | Label | Definition |
| :--- | :--- | :--- |
| `cnre:Caretaker` | Caretaker | A human caretaker of one or more companion animals. |
| `cnre:Pet` | Pet | A single unique companion animal, e.g., Sparky the dog. |
| `cnre:PetFood` | Pet Food | Food for a pet such as a dog, cat, hamster, or bird. |
| `cnre:PetItem` | Pet Item | A physical item, such as a toy or a crate, intended for use in caring for a pet. |
| `cnre:PetSpecies` | Pet Species | A group of pets commonly referred to with a single species-specific (or other taxon-rank specific) name (e.g., Green Cheek Conure, Chihuahua, Dwarf Hamster). |
| `schema:LocalBusiness` | LocalBusiness | A particular physical business or branch of an organization. Examples of LocalBusiness include a restaurant, a particular branch of a restaurant chain, a branch of a bank, a medical practice, a club, a bowling alley, etc. |
| `schema:MediaObject` | MediaObject | A media object, such as an image, video, audio, or text object embedded in a web page or a downloadable dataset i.e. DataDownload. Note that a creative work may have many media objects associated with it on the same web page. For example, a page about a single song (MusicRecording) may have a music video (VideoObject), and a high and low bandwidth audio stream (2 AudioObject's). |
| `schema:PetStore` | PetStore | A pet store. |
| `schema:VeterinaryCare` | VeterinaryCare | A vet's office. |
| `schema:WebSite` | WebSite | A WebSite is a set of related web pages and other items typically served from a single web domain and accessible via URLs. |

## Properties

| Term | Label | Definition | Usage Notes |
| :--- | :--- | :--- | :--- |
| `cnre:caredForBy` | Cared For By | Indicates the relationship between a human caretaker and a companion animal. |  |
| `cnre:eats` | Eats | Indicates a PetFood that a Pet or PetSpecies may eat. |  |
| `cnre:isSpecies` | Is Species | Indicates what species of pet the Pet entity belongs to. |  |
| `cnre:petRelationDescription` | Pet Relation Description | A text description of how the member of a collection is related to a pet. |  |
| `cnre:uses` | Uses | Indicates an item, such as a toy or a mobility aid, that is used by a Pet or a PetSpecies. |  |
| `dwc:scientificName` | Scientific Name | A scientific name string, not including authorship, date or identification qualifiers. | When applied to an Organism or Occurrence, this term should be used to represent the scientific name that was applied to the associated Organism in accordance with the Taxon to which it was or is currently identified. Names should be compliant to the most recent nomenclatural code. For example, names of hybrids for algae, fungi and plants should follow the rules of the International Code of Nomenclature for algae, fungi, and plants (Shenzhen Code Articles H.1, H.2 and H.3). Thus, use the multiplication sign `×` (Unicode `U+00D7`, HTML `&times;`) to identify a hybrid, not `x` or `X`, if possible. |
| `dwc:taxonRank` | Taxon Rank | The taxonomic rank of the most specific name in the dwc:scientificName. | Recommended best practice is to use a controlled vocabulary. The taxon ranks of algae, fungi and plants are defined in the International Code of Nomenclature for algae, fungi, and plants (Shenzhen Code Articles H3.2, H4.4 and H.3.1). |
| `schema:about` | about | The subject matter of an object. |  |
| `schema:description` | description | A description of the item. |  |
| `schema:mainEntityOfPage` | mainEntityOfPage | Indicates a page (or other CreativeWork) for which this thing is the main entity being described. See [background notes](/docs/datamodel.html#mainEntityBackground) for details. |  |
| `schema:name` | name | The name of the item. |  |
| `schema:offers` | offers | An offer to provide this item&#x2014;for example, an offer to sell a product, rent the DVD of a movie, perform a service, or give away tickets to an event. Use [[businessFunction]] to indicate the kind of transaction offered, i.e. sell, lease, etc. This property can also be used to describe a [[Demand]]. While this property is listed as expected on a number of common types, it can be used in others. In that case, using a second type, such as Product or a subtype of Product, can clarify the nature of the offer. |  |
| `schema:subOrganization` | subOrganization | A relationship between two organizations where the first includes the second, e.g., as a subsidiary. See also: the more specific 'department' property. |  |
| `schema:url` | url | URL of the item. |  |

"""Initialize ontology storage."""
import sys
sys.path.insert(0, r'C:\Users\15978\.openclaw\workspace\skills\ontology\scripts')
import ontology

GRAPH = "memory/ontology/graph.jsonl"
SCHEMA = "memory/ontology/schema.yaml"

schema = {
    "types": {
        "Person": {"required": ["name"]},
        "Project": {"required": ["name", "status"]},
        "Task": {"required": ["title", "status"]},
        "Product": {"required": ["name"]},
        "Store": {"required": ["name"]}
    }
}
ontology.append_schema(SCHEMA, schema)
print("Schema OK")

p = ontology.create_entity("Person", {"name": "用户", "role": "用户"}, GRAPH)
print(f"Created: {p['id']} - {p['properties']['name']}")

ppl = ontology.list_entities("Person", GRAPH)
print(f"People count: {len(ppl)}")
for pp in ppl:
    print(f"  {pp['id']}: {pp['properties']}")

def to_atlas_schema(contract):
    hcl = f"""
schema "public" {{}}

table "{contract["dataset"]}" {{
    schema = schema.public
"""
    for column in contract["columns"]:
        hcl += f"""
    column "{column['name']}" {{
        type = {column['data_type'].lower()}
    }}
"""
    hcl += "}"
    return hcl

protobuf_type_map = {
    "varchar": "string",
    "integer": "int64",
    # proto doesn't have a timestamp field, so we'll just
    # use string for this example
    "timestamp": "string",
}
def to_protobuf(contract):
    proto = f"message {contract['dataset']} {{\n"

    for i, column in enumerate(contract["columns"], start=1):
        type = protobuf_type_map.get(column['data_type'].lower())
        proto += f"\toptional {type} {column['name']} = {i};\n"
    
    proto += "}"
    return proto
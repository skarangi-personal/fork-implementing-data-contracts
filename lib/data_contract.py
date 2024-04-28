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

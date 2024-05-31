import yaml

def to_atlas_schema(contract):
    hcl = f"""schema "public" {{}}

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
    # protobuf doesn't have a timestamp field, so we'll just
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

def to_datacontract_cli(contract):
    data = dict(
        dataContractSpecification = '0.9.3',
        id = contract["dataset"],
        info = dict (
            title = contract["dataset"],
            version = str(contract["version"]),
            description = contract["description"],
            owner = contract["owner"]["email"],
        ),
        servers = dict(
            workshop = dict(
                type = 'postgres',
                host = 'localhost',
                port = 5432,
                database = 'postgres',
                schema = 'public',
            ),
        ),
        models = dict()
    )

    fields = dict()
    for column in contract["columns"]:
        fields[column["name"]] = dict(
            description = column["description"],
            type = column["data_type"].lower()
        )

    data["models"][contract["dataset"]] = {
        'fields': fields,
        'description': contract["description"],
    }
    

    return data

def to_pace(contract):
    # The schema
    fields = []
    for column in contract["columns"]:
        fields.append({
            'name_parts': [column["name"]],
            'type': column["data_type"].lower(),
        })

    # The access policies
    conditions = []
    for policy in contract["access"]:
        conditions.append(dict(
            principals = policy.get("principals", []),
            condition = policy.get("condition")
        ))

    filters = [dict(
        generic_filter = dict(
            conditions = conditions
        )
    )]

    return dict(
        metadata = dict(
            title = f"public.{contract['dataset']}",
        ),
        source = dict(
            ref = dict(
                integration_fqn = f"public.{contract['dataset']}",
                platform = dict(
                    id = "postgres",
                    platform_type = "POSTGRES",
                )
            ),
            fields = fields,
        ),
        rule_sets = [dict(
            target = dict(
                ref = dict(
                    integration_fqn = f"public.{contract['dataset']}_view",
                ),
            ),
            filters = filters,
        )]
    )
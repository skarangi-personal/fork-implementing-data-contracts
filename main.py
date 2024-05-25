#!/usr/bin/env python

import sys
sys.path.append("lib/")

from data_contract import *

import yaml
from soda.contracts.contract import Contract

with open("./customers.contract.yml", "r") as stream:
    contents = stream.read()
    contract = yaml.safe_load(contents)
    soda_contract = Contract.from_yaml_str(contents)

print(
    f'Successfully parsed the `{contract["dataset"]}` contract, which is owned by `{contract["owner"]}`.')

atlas_schema = to_atlas_schema(contract)
schema_file = 'schema.hcl'
with open(schema_file, 'w') as writer:
    writer.write(atlas_schema)
    print(f'Written Atlas schema of `{contract["dataset"]}` data contract to `{schema_file}`')

protobuf_schema = to_protobuf(contract)
proto_file = 'v1/customers.proto'
with open(proto_file, 'w') as writer:
    writer.write(protobuf_schema)
    print(f'Written Protobuf schema of `{contract["dataset"]}` data contract to `{proto_file}`')

datacontract_cli_schema = to_datacontract_cli(contract)
datacontract_cli_file = 'datacontractcli/customers.yaml'
with open(datacontract_cli_file, 'w') as writer:
    yaml.dump(datacontract_cli_schema, writer)
    print(f'Written datacontract CLI schema of `{contract["dataset"]}` data contract to `{datacontract_cli_file}`')


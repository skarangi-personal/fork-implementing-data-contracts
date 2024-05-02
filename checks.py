#!/usr/bin/env python

from soda.contracts.connection import Connection, SodaException
from soda.contracts.contract import Contract, ContractResult

try:
    with Connection.from_yaml_file("./connection.yml") as connection:
        contract: Contract = Contract.from_yaml_file("./customers.contract.yml")
        contract_result: ContractResult = contract.verify(connection)
    
    print("Soda checks passed")
except SodaException as e:
    print(e.contract_result)

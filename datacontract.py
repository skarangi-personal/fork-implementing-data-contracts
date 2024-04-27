from soda.contracts.contract import Contract
from pprint import pprint

# Or, parse myself and create using the init function or from_yaml_str
# so I can go beyond Soda.
# Which I think I have to do, as I don't even have access to description, etc

contract = Contract.from_yaml_file("./customers.contract.yml")

pprint(contract.checks[0].columns)
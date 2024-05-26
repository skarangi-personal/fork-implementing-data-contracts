#!/usr/bin/env python

from soda.contracts.contract_verification import ContractVerification, ContractVerificationResult

contract_verification_result: ContractVerificationResult = (
    ContractVerification.builder()
    .with_contract_yaml_file('./customers.contract.yml')
    .with_warehouse_yaml_file('./connection.yml')
    .execute()
    .assert_ok()
)
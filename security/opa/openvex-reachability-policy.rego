package supplychain.openvex

default allow = false

valid_justifications := {
    "component_not_present",
    "vulnerable_code_not_present",
    "vulnerable_code_not_in_execute_path",
    "vulnerable_code_cannot_be_controlled_by_adversary",
    "inline_mitigations_already_exist",
}

allow if {
    input["@context"] == "https://openvex.dev/ns/v0.2.0"
    count(invalid_statements) == 0
}

invalid_statements contains stmt if {
    some stmt in input.statements
    stmt.status == "not_affected"
    not valid_justifications[stmt.justification]
}

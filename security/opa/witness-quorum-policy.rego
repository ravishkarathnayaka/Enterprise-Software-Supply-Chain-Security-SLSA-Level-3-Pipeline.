package supplychain.witness

default allow = false

min_witness_quorum := 3

unique_witnesses := {w | some w in input.witness_names}

allow if {
    input.tree_size > 0
    count(unique_witnesses) >= min_witness_quorum
}

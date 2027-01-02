package supplychain.reproducibility

default allow = false

allow if {
    input.builder_a.builder_id != ""
    input.builder_b.builder_id != ""
    input.builder_a.builder_id != input.builder_b.builder_id
    input.builder_a.sha256 == input.builder_b.sha256
    count(input.builder_a.sha256) == 64
}

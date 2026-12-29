package supplychain.tuf

default allow = false

allow if {
    input.version >= input.last_seen_version
    input.signature_count >= input.threshold
    input.threshold >= 1
    not input.expired
}

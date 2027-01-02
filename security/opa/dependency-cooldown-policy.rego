package supplychain.cooldown

default allow = false

min_cooldown_hours := 72

allow if {
    input.hours_since_publish >= min_cooldown_hours
}

allow if {
    input.is_security_patch == true
    input.dual_reviewed == true
}

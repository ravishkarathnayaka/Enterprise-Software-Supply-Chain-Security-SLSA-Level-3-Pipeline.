package supplychain.cbom

default allow = false

prohibited_algorithms := {"MD5", "SHA-1", "DES", "3DES", "RC4", "AES-ECB"}

allow if {
    input.bomFormat == "CycloneDX"
    count(violations) == 0
}

violations contains comp.name if {
    some comp in input.components
    prohibited_algorithms[comp.name]
}

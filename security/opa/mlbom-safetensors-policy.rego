package supplychain.mlbom

default allow = false

approved_formats := {"safetensors", "onnx"}

allow if {
    input.bomFormat == "CycloneDX"
    count(unsafe_models) == 0
}

unsafe_models contains model.name if {
    some model in input.models
    not approved_formats[model.format]
}

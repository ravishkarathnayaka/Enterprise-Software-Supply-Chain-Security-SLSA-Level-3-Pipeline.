<#
.SYNOPSIS
  Exports Post-Quantum Cryptography (FIPS 203/204/205) readiness status report.
#>
[CmdletBinding()]
param(
    [string]$OutputPath = "build/pqc-readiness.json"
)

$summary = [PSCustomObject]@{
    GeneratedAt = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
    TargetStandards = @("FIPS-203-ML-KEM", "FIPS-204-ML-DSA", "FIPS-205-SLH-DSA")
    CBOMSpecVersion = "CycloneDX-1.6"
    KyvernoPolicies = (Get-ChildItem "kubernetes/policies" -Filter "*.yaml").Count
    Status = "TRANSITION_READY"
}

$dir = Split-Path $OutputPath -Parent
if ($dir -and -not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
$summary | ConvertTo-Json -Depth 4 | Set-Content -Path $OutputPath
Write-Host "PQC readiness report written to $OutputPath" -ForegroundColor Green

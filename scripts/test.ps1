[CmdletBinding()]
param()
. (Join-Path $PSScriptRoot 'common.ps1')
$env:VTUBERTAILOR_PWSH = (Get-Process -Id $PID).Path
Push-Location $script:TailorRoot
try {
    & (Get-TailorPython) -B -m unittest discover -s tests -p 'test_*.py' -v
    if ($LASTEXITCODE) { throw 'Python helper tests failed.' }
    $tests = @(Get-ChildItem -LiteralPath tests -File | Where-Object { $_.Name -match '\.test\.m?js$' })
    & (Get-TailorNode) --test @($tests.FullName)
    if ($LASTEXITCODE) { throw 'Node helper tests failed.' }
} finally { Pop-Location }

[CmdletBinding(PositionalBinding=$false)]
param(
    [Parameter(Position=0)][ValidateSet('setup','doctor','inspect','compare','garment','package-vts','smoke','help')][string]$Command='help',
    [Parameter(ValueFromRemainingArguments=$true)][string[]]$Arguments
)
. (Join-Path $PSScriptRoot 'common.ps1')
if ($Command -eq 'help' -or ($Command -in 'setup','doctor' -and $Arguments -contains '--help')) {
    Write-Output @'
VTuberTailor | Live2D Cubism Editor QA
  setup [-PythonPath <python>]     Install image QA dependencies in .runtime/python
  doctor [--json]                 Check image QA and optional Node.js availability
  smoke [--output <new-dir>]      Exercise synthetic image comparison
  inspect <image> [options]
  compare <source> <candidate> --out <new-dir> [options]
  garment <coordinates.json> [thresholds]    Use garment --help for required thresholds
  package-vts --export <dir> --output <new-dir> --name <name> [--preset <model.vtube.json>]
Use --help after a command for details. Create and export the model in Cubism Editor.
'@
    exit 0
}
switch ($Command) {
    'setup' {
        & (Get-Process -Id $PID).Path -NoLogo -NoProfile -File (Join-Path $PSScriptRoot 'setup.ps1') @Arguments
        exit $LASTEXITCODE
    }
    'doctor' {
        if (@($Arguments | Where-Object { $_ -and $_ -ne '--json' }).Count) { throw 'Usage: doctor [--json]' }
        $node = Get-TailorNode -Optional
        $available = $null
        if ($node) {
            $available = & $node -p 'process.versions.node'
            if ($LASTEXITCODE) { $available = $null }
        }
        $python = Get-TailorPython
        $versions = & $python -c "import platform,PIL,numpy;print(platform.python_version(),PIL.__version__,numpy.__version__)"
        $ready = $LASTEXITCODE -eq 0
        $check = [ordered]@{ ready = $ready; pythonPillowNumpy = $versions; optionalNode = $available }
        if ($Arguments -contains '--json') { $check | ConvertTo-Json } else { [PSCustomObject]$check }
        if (-not $ready) { exit 1 }
        exit 0
    }
    'package-vts' {
        & (Get-TailorNode) (Join-Path $PSScriptRoot 'package_vts.mjs') @Arguments
        exit $LASTEXITCODE
    }
}
$entry = @{ inspect = 'inspect_rgba.py'; compare = 'compare_overlay.py'; garment = 'check_garment_motion.py'; smoke = 'smoke.py' }
& (Get-TailorPython) (Join-Path $PSScriptRoot $entry[$Command]) @Arguments
exit $LASTEXITCODE

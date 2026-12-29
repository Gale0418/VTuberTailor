[CmdletBinding()]
param([string]$PythonPath)
. (Join-Path $PSScriptRoot 'common.ps1')

$runtime = Join-Path $script:TailorRoot '.runtime/python'
if (-not (Test-Path -LiteralPath $runtime)) {
    if (-not $PythonPath) { $PythonPath = Get-TailorPython -System }
    & $PythonPath -c "import sys; sys.exit(0 if sys.version_info >= (3, 12) else 1)"
    if ($LASTEXITCODE) { throw 'Use -PythonPath with Python 3.12 or newer.' }
    & $PythonPath -m venv $runtime
    if ($LASTEXITCODE) { throw 'Could not create the local Python environment.' }
} elseif ($PythonPath) {
    Write-Host 'Using the existing .runtime/python environment. -PythonPath only selects a new environment.'
}
$relative = if ($IsWindows) { 'Scripts/python.exe' } else { 'bin/python' }
$python = Join-Path $runtime $relative
if (-not (Test-Path -LiteralPath (Join-Path $runtime 'pyvenv.cfg') -PathType Leaf) -or
    -not (Test-Path -LiteralPath $python -PathType Leaf)) {
    throw 'Incomplete .runtime/python environment. Back it up and move it aside before running setup.'
}
& $python -c "import sys; sys.exit(0 if sys.prefix != sys.base_prefix and sys.version_info >= (3, 12) else 1)"
if ($LASTEXITCODE) { throw 'Expected a Python 3.12+ virtual environment at .runtime/python.' }
& $python -m pip install --disable-pip-version-check --no-input -r (Join-Path $script:TailorRoot 'requirements-lock.txt')
if ($LASTEXITCODE) { throw 'Image QA dependencies failed to install.' }
& $python -m pip check
if ($LASTEXITCODE) { throw 'The local Python environment has dependency conflicts.' }

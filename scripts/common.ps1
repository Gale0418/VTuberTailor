$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
$script:TailorRoot = Split-Path -Parent $PSScriptRoot
$rootTarget = (Get-Item -LiteralPath $script:TailorRoot -Force).ResolveLinkTarget($true)
if ($rootTarget) { $script:TailorRoot = $rootTarget.FullName }
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'

function Get-TailorPython {
    param([switch]$System)
    if (-not $System) {
        $relative = if ($IsWindows) { '.runtime/python/Scripts/python.exe' } else { '.runtime/python/bin/python' }
        $local = Join-Path $script:TailorRoot $relative
        if (Test-Path -LiteralPath $local -PathType Leaf) { return $local }
    }
    $commands = if ($IsWindows) { 'python.exe', 'python3.exe' } else { 'python3', 'python' }
    foreach ($name in $commands) {
        $cmd = Get-Command $name -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($cmd) { return $cmd.Source }
    }
    throw 'Python was not found. Run setup -PythonPath <python executable>.'
}

function Get-TailorNode {
    param([switch]$Optional)
    if ($env:VTUBERTAILOR_NODE) {
        if (Test-Path -LiteralPath $env:VTUBERTAILOR_NODE -PathType Leaf) {
            return (Resolve-Path -LiteralPath $env:VTUBERTAILOR_NODE).Path
        }
    } else {
        $local = Join-Path $script:TailorRoot '.runtime/node/node.exe'
        if ($IsWindows -and (Test-Path -LiteralPath $local -PathType Leaf)) { return $local }
        $cmd = Get-Command node -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($cmd) { return $cmd.Source }
    }
    if (-not $Optional) { throw 'Install Node.js or set VTUBERTAILOR_NODE to a Node.js executable to package VTS files.' }
}

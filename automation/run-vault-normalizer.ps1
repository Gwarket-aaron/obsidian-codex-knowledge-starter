param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$Source,

    [Parameter(Mandatory = $false)]
    [string]$Slug,

    [Parameter(Mandatory = $false)]
    [string]$VaultRoot = (Split-Path -Parent $PSScriptRoot)
)

$ErrorActionPreference = "Stop"
$runtimePython = Join-Path $VaultRoot ".vault-runtime\Scripts\python.exe"
$candidates = @()

if ($env:VAULT_PYTHON -and (Test-Path -LiteralPath $env:VAULT_PYTHON)) {
    $candidates += ,@($env:VAULT_PYTHON)
}
if (Test-Path -LiteralPath $runtimePython) {
    $candidates += ,@($runtimePython)
}

$python = Get-Command python -ErrorAction SilentlyContinue
if ($python) { $candidates += ,@($python.Source) }
$python3 = Get-Command python3 -ErrorAction SilentlyContinue
if ($python3) { $candidates += ,@($python3.Source) }
$py = Get-Command py -ErrorAction SilentlyContinue
if ($py) { $candidates += ,@($py.Source, "-3") }

if ($candidates.Count -eq 0) {
    throw "Python 3 was not found. Install Python 3.11 or newer, then retry."
}

$selected = $null
foreach ($candidate in $candidates) {
    $exe = $candidate[0]
    $prefix = @()
    if ($candidate.Count -gt 1) { $prefix = $candidate[1..($candidate.Count - 1)] }
    & $exe @prefix -c "import sys; assert sys.version_info >= (3, 11); import pypdf, docx, pptx, openpyxl" 2>$null
    if ($LASTEXITCODE -eq 0) {
        $selected = $candidate
        break
    }
}

if (-not $selected) {
    $base = $candidates[0]
    $baseExe = $base[0]
    $basePrefix = @()
    if ($base.Count -gt 1) { $basePrefix = $base[1..($base.Count - 1)] }
    & $baseExe @basePrefix (Join-Path $PSScriptRoot "bootstrap-vault-runtime.py") --vault-root $VaultRoot
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    $selected = ,@($runtimePython)
}

$exe = $selected[0]
$argsForPython = @()
if ($selected.Count -gt 1) { $argsForPython += $selected[1..($selected.Count - 1)] }
$argsForPython += @((Join-Path $PSScriptRoot "normalize-vault-source.py"), $Source, "--vault-root", $VaultRoot)
if ($Slug) { $argsForPython += @("--slug", $Slug) }

& $exe @argsForPython
exit $LASTEXITCODE

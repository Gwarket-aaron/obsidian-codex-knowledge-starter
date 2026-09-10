$ErrorActionPreference = "Stop"

$root = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$required = @(
  "README.md", "LICENSE", "NOTICE.md", "CHANGELOG.md", "SECURITY.md", "PRIVACY.md",
  "START-HERE.md", "AGENTS.md", "CLAUDE.md", "index.md", "log.md", "VALIDATION.md",
  "inbox/.gitkeep", "raw/.gitkeep", "wiki/concepts/.gitkeep", "wiki/entities/.gitkeep",
  "wiki/notes/.gitkeep", "wiki/references/.gitkeep", "templates/raw-note.md",
  "templates/wiki-page.md", "automation/MULTIFORMAT-INGEST.md",
  "automation/bootstrap-vault-runtime.py", "automation/normalize-vault-source.py",
  "automation/validate-vault-links.py", "automation/run-vault-normalizer.ps1",
  "automation/run-vault-normalizer.sh", "automation/requirements-vault-normalizer.txt",
  "automation/requirements-dev.txt", ".github/workflows/package-validation.yml",
  ".github/ISSUE_TEMPLATE/usability.yml",
  "tests/test-multiformat-and-links.py", "tests/clean-room-dry-run.md",
  "examples/synthetic-first-ingest/raw/2026-07-31-synthetic-project-retro.md",
  "examples/synthetic-first-ingest/proposed-wiki.md",
  "examples/synthetic-first-ingest/structured-status-review.md",
  "examples/synthetic-first-ingest/query-example.md"
)

$missing = $required | Where-Object { -not (Test-Path -LiteralPath (Join-Path $root $_)) }
if ($missing) { throw "Missing required files: $($missing -join ', ')" }

$textExtensions = @(".md", ".yml", ".yaml", ".py", ".ps1", ".sh", ".txt")
$textFiles = Get-ChildItem -LiteralPath $root -Recurse -File |
  Where-Object {
    $_.FullName -ne $PSCommandPath -and
    $_.FullName -notmatch '[\\/]\.git[\\/]' -and
    $_.FullName -notmatch '[\\/]\.vault-runtime[\\/]' -and
    $_.Extension -in $textExtensions
  }
$combined = ($textFiles | ForEach-Object { Get-Content -Raw -LiteralPath $_.FullName }) -join "`n"

$forbidden = @(
  'C:\\Users\\', '/Users/', '/home/', 'BEGIN (RSA|OPENSSH|EC) PRIVATE KEY',
  'gho_[A-Za-z0-9]+', 'github_pat_[A-Za-z0-9_]+'
)
foreach ($pattern in $forbidden) {
  if ($combined -match $pattern) { throw "Forbidden content matched: $pattern" }
}

if (Test-Path -LiteralPath (Join-Path $root ".vault-runtime")) {
  throw "Generated .vault-runtime must not be present in the release source."
}

Write-Output "Obsidian and Codex Knowledge Starter v2 package validation passed."

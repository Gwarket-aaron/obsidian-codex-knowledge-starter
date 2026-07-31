$ErrorActionPreference = "Stop"

$root = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$required = @(
  "README.md", "LICENSE", "NOTICE.md", "CHANGELOG.md", "SECURITY.md", "PRIVACY.md",
  "START-HERE.md", "AGENTS.md", "index.md", "log.md", "VALIDATION.md",
  "raw/.gitkeep", "wiki/concepts/.gitkeep", "wiki/entities/.gitkeep",
  "wiki/notes/.gitkeep", "wiki/references/.gitkeep", "templates/raw-note.md",
  "templates/wiki-page.md",
  "examples/synthetic-first-ingest/raw/2026-07-31-synthetic-project-retro.md",
  "examples/synthetic-first-ingest/proposed-wiki.md",
  "examples/synthetic-first-ingest/query-example.md"
)

$missing = $required | Where-Object { -not (Test-Path -LiteralPath (Join-Path $root $_)) }
if ($missing) { throw "Missing required files: $($missing -join ', ')" }

$textFiles = Get-ChildItem -LiteralPath $root -Recurse -File |
  Where-Object { $_.Extension -in @(".md", ".yml", ".yaml") }
$combined = ($textFiles | ForEach-Object { Get-Content -Raw -LiteralPath $_.FullName }) -join "`n"

$forbidden = @(
  'C:\\Users\\', '/Users/', '/home/', 'BEGIN (RSA|OPENSSH|EC) PRIVATE KEY',
  'gho_[A-Za-z0-9]+', 'github_pat_[A-Za-z0-9_]+'
)
foreach ($pattern in $forbidden) {
  if ($combined -match $pattern) { throw "Forbidden content matched: $pattern" }
}

Write-Output "Obsidian and Codex Knowledge Starter package validation passed."

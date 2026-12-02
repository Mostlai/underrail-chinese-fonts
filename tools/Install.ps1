param([Parameter(Mandatory=$true)][string]$GamePath)
$ErrorActionPreference = 'Stop'
$game = (Resolve-Path -LiteralPath $GamePath).Path
if (!(Test-Path -LiteralPath (Join-Path $game 'underrail.exe'))) {
    throw 'Select the game directory containing underrail.exe.'
}
$manifest = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'manifest.json') -Raw | ConvertFrom-Json
$entries = @($manifest.files.PSObject.Properties)
$installed = 0
foreach ($entry in $entries) {
    $relative = $entry.Name.Replace('/', [IO.Path]::DirectorySeparatorChar)
    $source = Join-Path $PSScriptRoot $relative
    $target = Join-Path $game $relative
    if ((Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash -ine $entry.Value.sha256) {
        throw "Package verification failed: $relative"
    }
    if (!(Test-Path -LiteralPath $target)) { throw "Missing original font: $relative. Install C Chinese Patch first." }
    $hash = (Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash
    if ($hash -ieq $entry.Value.sha256) { $installed++; continue }
    if ($hash -ine $entry.Value.source_sha256) {
        throw "Unrecognized font: $relative. Nothing changed. See README for manual installation."
    }
}
if ($installed -eq $entries.Count) { Write-Host 'PingFang is already installed.'; exit 0 }
if ($installed -gt 0) { throw 'Mixed font installation detected. Restore your original fonts before installing.' }
$backup = Join-Path $game ('FontBackups/PingFang-' + (Get-Date -Format 'yyyyMMdd-HHmmssfff'))
# Back up every file before changing any game resource.
foreach ($entry in $entries) {
    $relative = $entry.Name.Replace('/', [IO.Path]::DirectorySeparatorChar)
    $saved = Join-Path $backup $relative
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $saved) | Out-Null
    Copy-Item -LiteralPath (Join-Path $game $relative) -Destination $saved
}
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'manifest.json') -Destination (Join-Path $backup 'manifest.json')
try {
    foreach ($entry in $entries) {
        $relative = $entry.Name.Replace('/', [IO.Path]::DirectorySeparatorChar)
        $target = Join-Path $game $relative
        Copy-Item -LiteralPath (Join-Path $PSScriptRoot $relative) -Destination $target -Force
        if ((Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash -ine $entry.Value.sha256) {
            throw "Installed file verification failed: $relative"
        }
    }
} catch {
    foreach ($entry in $entries) {
        $relative = $entry.Name.Replace('/', [IO.Path]::DirectorySeparatorChar)
        Copy-Item -LiteralPath (Join-Path $backup $relative) -Destination (Join-Path $game $relative) -Force
    }
    throw
}
Write-Host 'Installed 73 fonts. Restart Underrail.'
Write-Host "Original fonts backed up to: $backup"

param(
    [Parameter(Mandatory=$true)][string]$GamePath,
    [Parameter(Mandatory=$true)][string]$BackupPath
)
$ErrorActionPreference = 'Stop'
$game = (Resolve-Path -LiteralPath $GamePath).Path
$backup = (Resolve-Path -LiteralPath $BackupPath).Path
if (!(Test-Path -LiteralPath (Join-Path $game 'underrail.exe'))) {
    throw 'Select the game directory containing underrail.exe.'
}
$manifest = Get-Content -LiteralPath (Join-Path $backup 'manifest.json') -Raw | ConvertFrom-Json
$entries = @($manifest.files.PSObject.Properties)
# Validate the entire backup before restoring any font.
foreach ($entry in $entries) {
    $relative = $entry.Name.Replace('/', [IO.Path]::DirectorySeparatorChar)
    $saved = Join-Path $backup $relative
    if ((Get-FileHash -LiteralPath $saved -Algorithm SHA256).Hash -ine $entry.Value.source_sha256) {
        throw "Backup verification failed: $relative"
    }
    $current = (Get-FileHash -LiteralPath (Join-Path $game $relative) -Algorithm SHA256).Hash
    if (($current -ine $entry.Value.sha256) -and ($current -ine $entry.Value.source_sha256)) {
        throw "Font changed since installation: $relative. Nothing restored. Back it up before restoring manually."
    }
}
foreach ($entry in $entries) {
    $relative = $entry.Name.Replace('/', [IO.Path]::DirectorySeparatorChar)
    $target = Join-Path $game $relative
    Copy-Item -LiteralPath (Join-Path $backup $relative) -Destination $target -Force
    if ((Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash -ine $entry.Value.source_sha256) {
        throw "Restored file verification failed: $relative"
    }
}
Write-Host 'Original fonts restored. Restart Underrail.'

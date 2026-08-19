<#
.SYNOPSIS
    Loads AWS sandbox credentials from a team-XX.env file into the current
    PowerShell session — the Windows PowerShell equivalent of running
    `source team-XX.env` in bash/zsh or Git Bash.

.DESCRIPTION
    team-XX.env contains lines like `export AWS_ACCESS_KEY_ID=...`. PowerShell
    does not understand `export`, so this script parses each line and sets
    the equivalent session environment variable with Set-Item Env:.

.EXAMPLE
    .\load-team-env.ps1 -Path C:\Users\you\team-01.env

.NOTES
    Run this in the same PowerShell window you'll use for
    `python3 verify_aws_setup.py` or launching Jupyter/VS Code — environment
    variables set here apply only to this session and anything started from it.
#>
param(
    [Parameter(Mandatory = $true)]
    [string]$Path
)

if (-not (Test-Path $Path)) {
    Write-Error "File not found: $Path"
    exit 1
}

$loaded = 0
Get-Content $Path | ForEach-Object {
    if ($_ -match '^\s*export\s+([A-Za-z_][A-Za-z0-9_]*)=(.*)$') {
        $name = $Matches[1]
        $value = $Matches[2].Trim().Trim('"').Trim("'")
        Set-Item -Path "Env:$name" -Value $value
        $loaded++
        Write-Host "Set $name"
    }
}

if ($loaded -eq 0) {
    Write-Warning "No 'export KEY=value' lines found in $Path — check the file contents."
} else {
    Write-Host "`nLoaded $loaded variable(s) for this PowerShell session only."
    Write-Host "Now run: python3 verify_aws_setup.py"
}

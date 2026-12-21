$ErrorActionPreference = 'Stop'
$scriptPath = Join-Path $PSScriptRoot 'mobile.py'
$runtime = Get-Command python -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
if ($runtime) {
    & $runtime.Source -B $scriptPath @args
} else {
    $launcher = Get-Command py -CommandType Application -ErrorAction Stop | Select-Object -First 1
    & $launcher.Source -3 -B $scriptPath @args
}
exit $LASTEXITCODE

$ErrorActionPreference = 'Stop'
$tools = @('studio','inspect_project','discover','snapshot','health','diagnostics','route','plan','locales','economy')
if ($args.Count -eq 0 -or $args[0] -notin $tools) {
    Write-Output ($tools -join ', ')
    exit 2
}
$script = Join-Path $PSScriptRoot ($args[0] + '.py')
$parameters = @($args | Select-Object -Skip 1)
$python = Get-Command python -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
if ($python) {
    & $python.Source -B $script @parameters
} else {
    & py -3 -B $script @parameters
}
exit $LASTEXITCODE


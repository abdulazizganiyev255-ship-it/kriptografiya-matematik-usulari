$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
python -m pip install -r requirements-lab.txt
if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed' }
Write-Host 'Open http://127.0.0.1:8000/lab/ in your browser.'
python -m uvicorn api.main:app --host 127.0.0.1 --port 8000

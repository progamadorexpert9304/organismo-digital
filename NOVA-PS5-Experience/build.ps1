$ErrorActionPreference = 'Stop'
if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
    Write-Host 'Docker nao foi encontrado. Instale e abra o Docker Desktop.' -ForegroundColor Red
    exit 1
}
docker pull openorbisofficial/toolchain:latest
if ($LASTEXITCODE -ne 0) { throw 'Falha ao baixar a imagem OpenOrbis.' }
$workspace = (Get-Location).Path
docker run --rm -w /workspace -v "${workspace}:/workspace" openorbisofficial/toolchain:latest make pkg
if ($LASTEXITCODE -ne 0) { throw 'A compilacao falhou. Consulte o log acima.' }
Write-Host 'Build concluido: IV0000-NOVA00001_00-NOVAPS5EXP000001.pkg' -ForegroundColor Green

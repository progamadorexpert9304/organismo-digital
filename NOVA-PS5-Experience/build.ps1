$ErrorActionPreference = 'Stop'

if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
    Write-Host 'Docker nao foi encontrado. Instale e abra o Docker Desktop.' -ForegroundColor Red
    exit 1
}

$workspace = (Get-Location).Path
$project = Join-Path $workspace 'NOVA-PS5-Experience'
if (-not (Test-Path $project)) { $project = $workspace }

$srcDir = Join-Path $project 'src'
$partsDir = Join-Path $srcDir 'v3-source'
$fontDir = Join-Path $project 'assets/fonts'
New-Item -ItemType Directory -Force -Path $fontDir | Out-Null

# Reassemble the versioned C source archive from the committed base64 parts.
$parts = Get-ChildItem -Path $partsDir -Filter '*.b64' | Sort-Object Name
if ($parts.Count -ne 9) { throw "Fonte NOVA incompleta: esperados 9 blocos, encontrados $($parts.Count)." }
$encodedParts = foreach ($part in $parts) { (Get-Content -Path $part.FullName -Raw).Trim() }
$encoded = $encodedParts -join ''
$gzipBytes = [Convert]::FromBase64String($encoded)
[System.IO.File]::WriteAllBytes((Join-Path $srcDir 'main.c.gz'), $gzipBytes)

# Fetch the pinned, licensed font and PNG decoder used by NOVA.
Invoke-WebRequest -Uri 'https://raw.githubusercontent.com/rsms/inter/353b61b9f4430d5f420d56605a6e7993e0941470/docs/font-files/InterVariable.ttf' -OutFile (Join-Path $fontDir 'InterVariable.ttf')
Invoke-WebRequest -Uri 'https://raw.githubusercontent.com/rsms/inter/353b61b9f4430d5f420d56605a6e7993e0941470/LICENSE.txt' -OutFile (Join-Path $fontDir 'OFL.txt')
Invoke-WebRequest -Uri 'https://raw.githubusercontent.com/nothings/stb/21866938dc8288aec83f31bb02e655a0d3847cd7/stb_image.h' -OutFile (Join-Path $srcDir 'stb_image.h')

$input = [System.IO.File]::OpenRead((Join-Path $srcDir 'main.c.gz'))
$gzip = [System.IO.Compression.GzipStream]::new($input, [System.IO.Compression.CompressionMode]::Decompress)
$output = [System.IO.File]::Create((Join-Path $srcDir 'main.c'))
try { $gzip.CopyTo($output) } finally { $output.Dispose(); $gzip.Dispose(); $input.Dispose() }

docker pull openorbisofficial/toolchain:latest
if ($LASTEXITCODE -ne 0) { throw 'Falha ao baixar a imagem OpenOrbis.' }
docker run --rm -w /workspace -v "${project}:/workspace" openorbisofficial/toolchain:latest make pkg
if ($LASTEXITCODE -ne 0) { throw 'A compilacao falhou. Consulte o log acima.' }
Write-Host 'Build concluido: IV0000-NOVA00001_00-NOVAPS5EXP000001.pkg' -ForegroundColor Green

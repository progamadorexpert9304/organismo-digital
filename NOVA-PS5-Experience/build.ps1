$ErrorActionPreference = 'Stop'
if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
    throw 'Docker Desktop nao foi encontrado. Instale e abra o Docker Desktop.'
}
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    throw 'Python 3 e necessario para restaurar e ajustar o codigo-fonte.'
}
$workspace = (Get-Location).Path
$project = Join-Path $workspace 'NOVA-PS5-Experience'
if (-not (Test-Path $project)) { $project = $workspace }
$srcDir = Join-Path $project 'src'
$partsDir = Join-Path $srcDir 'v4-source'
$fontDir = Join-Path $project 'assets/fonts'
New-Item -ItemType Directory -Force -Path $fontDir | Out-Null
$parts = Get-ChildItem -Path $partsDir -Filter 'part-*.b64' | Sort-Object Name
if ($parts.Count -ne 5) { throw "Fonte NOVA 4 incompleta: esperados 5 blocos, encontrados $($parts.Count)." }
$encoded = (($parts | ForEach-Object { (Get-Content -Path $_.FullName -Raw).Trim() }) -join '')
$gzipBytes = [Convert]::FromBase64String($encoded)
[System.IO.File]::WriteAllBytes((Join-Path $srcDir 'main.c.gz'), $gzipBytes)
$input = [System.IO.File]::OpenRead((Join-Path $srcDir 'main.c.gz'))
$gzip = [System.IO.Compression.GzipStream]::new($input, [System.IO.Compression.CompressionMode]::Decompress)
$output = [System.IO.File]::Create((Join-Path $srcDir 'main.c'))
try { $gzip.CopyTo($output) } finally { $output.Dispose(); $gzip.Dispose(); $input.Dispose() }

$patchSource = @'
from pathlib import Path
p = Path("src/main.c")
s = p.read_text(encoding="utf-8")
marker = "#include <proto-include.h>"
enum_fix = marker + "\nenum OrbisSysModule { NOVA_SYSMODULE_FREETYPE_OL = 0x009A };"
if marker not in s:
    raise SystemExit("Could not find OpenOrbis include marker")
s = s.replace(marker, enum_fix, 1)
s = s.replace("ORBIS_SYSMODULE_FREETYPE_OL", "NOVA_SYSMODULE_FREETYPE_OL")
s = s.replace("static int static char search_query[32]", "static char search_query[32]")
s = s.replace(r"'\\n'", r"'\n'")
s = s.replace(r"'\\t'", r"'\t'")
if "static int static char search_query[32]" in s or "ORBIS_SYSMODULE_FREETYPE_OL" in s:
    raise SystemExit("NOVA source compatibility patch was incomplete")
if "read_pkg_entry_data(pkg_path, 0x1000u" not in s or "read_pkg_entry_data(path, 0x1200u" not in s:
    raise SystemExit("NOVA clear PKG metadata reader was not found")
p.write_text(s, encoding="utf-8")
'@
$patchPath = Join-Path $project 'patch-nova-source.py'
Set-Content -Path $patchPath -Value $patchSource -Encoding UTF8
Push-Location $project
try {
    python $patchPath
    if ($LASTEXITCODE -ne 0) { throw 'Patch do codigo-fonte falhou.' }
    python (Join-Path $project 'tools/ps5_dashboard_patch.py')
    if ($LASTEXITCODE -ne 0) { throw 'Patch visual PS5 da NOVA falhou.' }
}
finally { Pop-Location; Remove-Item $patchPath -ErrorAction SilentlyContinue }

if (-not (Test-Path (Join-Path $fontDir 'InterVariable.ttf'))) {
    Invoke-WebRequest -Uri 'https://raw.githubusercontent.com/rsms/inter/353b61b9f4430d5f420d56605a6e7993e0941470/docs/font-files/InterVariable.ttf' -OutFile (Join-Path $fontDir 'InterVariable.ttf')
}
if (-not (Test-Path (Join-Path $fontDir 'OFL.txt'))) {
    Invoke-WebRequest -Uri 'https://raw.githubusercontent.com/rsms/inter/353b61b9f4430d5f420d56605a6e7993e0941470/LICENSE.txt' -OutFile (Join-Path $fontDir 'OFL.txt')
}
if (-not (Test-Path (Join-Path $srcDir 'stb_image.h'))) {
    Invoke-WebRequest -Uri 'https://raw.githubusercontent.com/nothings/stb/21866938dc8288aec83f31bb02e655a0d3847cd7/stb_image.h' -OutFile (Join-Path $srcDir 'stb_image.h')
}
$runtime = @{
    'sce_sys/about/right.sprx' = 'aed25c03faae7aba45a2871b6fe443fa6a70f5d7'
    'sce_module/libc.prx' = 'e49b25d011281d52131a34d5a18106dd49605919'
    'sce_module/libSceFios2.prx' = '1f83bdc8f1fd0ddf6a56f0d5faa1d914e35095fa'
}
foreach ($relative in $runtime.Keys) {
    $destination = Join-Path $project $relative
    New-Item -ItemType Directory -Force -Path (Split-Path $destination) | Out-Null
    $url = 'https://raw.githubusercontent.com/OpenOrbis/OpenOrbis-PS4-Toolchain/master/samples/piglet/' + $relative.Replace('\','/')
    Invoke-WebRequest -Uri $url -OutFile $destination
    $actual = (Get-FileHash -Path $destination -Algorithm SHA1).Hash.ToLowerInvariant()
    if ($actual -ne $runtime[$relative]) { throw "Hash invalido para $relative" }
}
docker pull openorbisofficial/toolchain:latest
if ($LASTEXITCODE -ne 0) { throw 'Falha ao baixar a imagem OpenOrbis.' }
docker run --rm -w /workspace -v "${project}:/workspace" openorbisofficial/toolchain:latest make pkg
if ($LASTEXITCODE -ne 0) { throw 'A compilacao falhou. Consulte o log acima.' }
Write-Host 'Build concluido: IV0000-NOVA00001_00-NOVAPS5EXP000001.pkg' -ForegroundColor Green

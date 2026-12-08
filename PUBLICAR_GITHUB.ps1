# Importacion unica del paquete verificado. No sobrescribe ramas existentes.
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$repo = 'https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant.git'
$temp = Join-Path ([System.IO.Path]::GetTempPath()) ('apolo-import-' + [guid]::NewGuid().ToString('N'))
function Invoke-Git {
    & git @args
    if ($LASTEXITCODE -ne 0) { throw ('Git ha devuelto un error: ' + ($args -join ' ')) }
}
try {
    if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw 'Instala Git for Windows (https://git-scm.com/download/win) y vuelve a ejecutar este archivo.' }
    $heads = @(& git ls-remote --heads $repo)
    if ($LASTEXITCODE -ne 0) { throw 'No se puede consultar el repositorio. Revisa la conexion a GitHub.' }
    if ($heads.Count -gt 0) { throw 'El repositorio ya tiene ramas. No se sobrescribira su historial. Abre GitHub y comprueba su contenido.' }
    New-Item -ItemType Directory -Path $temp | Out-Null
    $manifest = Join-Path $root 'MANIFIESTO_SHA256.txt'
    foreach ($line in Get-Content -LiteralPath $manifest -Encoding UTF8) {
        if ($line -notmatch '^([a-f0-9]{64})  (.+)$') { throw 'Manifiesto no valido.' }
        $expected = $Matches[1]; $rel = $Matches[2]
        if ($rel -match '(^[\\/]|:|(^|[\\/])\.\.([\\/]|$)|(^|[\\/])\.git([\\/]|$))') { throw 'Ruta no permitida.' }
        $source = Join-Path $root $rel
        if ((Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expected) { throw "Archivo modificado o danado: $rel. Descomprime de nuevo el paquete original." }
        $target = Join-Path $temp $rel
        New-Item -ItemType Directory -Path (Split-Path -Parent $target) -Force | Out-Null
        Copy-Item -LiteralPath $source -Destination $target -Force
    }
    Copy-Item -LiteralPath $manifest -Destination (Join-Path $temp 'MANIFIESTO_SHA256.txt')
    Invoke-Git -C $temp init -b main
    Invoke-Git -C $temp remote add origin $repo
    Invoke-Git -C $temp add --all
    Invoke-Git -C $temp -c 'user.name=SantiagoMB7766' -c 'user.email=241495014+SantiagoMB7766@users.noreply.github.com' commit -m 'Importar APOLO LAW FIRM y pruebas automatizadas'
    Write-Host 'Se va a publicar el paquete completo en el repositorio PUBLICO. Si Git pide iniciar sesion, utiliza tu cuenta de GitHub.'
    Invoke-Git -C $temp push -u origin main
    $local = (& git -C $temp rev-parse HEAD).Trim()
    if ($LASTEXITCODE -ne 0) { throw 'No se ha podido verificar el commit local.' }
    $remote = @(& git ls-remote $repo refs/heads/main)
    if ($LASTEXITCODE -ne 0 -or $remote.Count -ne 1 -or ($remote[0] -split '\s+')[0] -ne $local) { throw 'No se ha podido verificar que main contiene el commit publicado.' }
    Write-Host "PUBLICACION VERIFICADA: $local" -ForegroundColor Green
    Start-Process 'https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions'
    exit 0
} catch {
    Write-Host $_.Exception.Message -ForegroundColor Red
    exit 1
} finally {
    if (Test-Path -LiteralPath $temp) { Remove-Item -LiteralPath $temp -Recurse -Force }
}

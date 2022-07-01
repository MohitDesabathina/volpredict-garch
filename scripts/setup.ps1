param([ValidateSet('online','offline')]$Mode='online')
$ErrorActionPreference='Stop'
$ProgressPreference='SilentlyContinue'
Set-Location (Split-Path -Parent $PSScriptRoot)
$name,$url,$hash=(Get-Content runtime.windows-x64.manifest -First 1).Split('|')
New-Item -ItemType Directory -Force .runtime,.tools/cache/runtime|Out-Null
$file=".tools/cache/runtime/$name"
if(!(Test-Path $file)){
 if($Mode -eq 'offline'){throw 'Missing Python archive'}
 Invoke-WebRequest -UseBasicParsing -Uri $url -OutFile $file
}
if((Get-FileHash $file).Hash -ne $hash){throw 'Python checksum mismatch'}
if(!(Test-Path .tools/python/python.exe)){
 tar.exe -xzf $file -C .tools
 if($LASTEXITCODE){throw 'Python extraction failed'}
}
$env:PYTHONUTF8='1'
$env:PYTHONNOUSERSITE='1'
$env:PIP_DISABLE_PIP_VERSION_CHECK='1'
$env:PIP_NO_CACHE_DIR='1'
& .tools/python/python.exe -I scripts/install.py $Mode
exit $LASTEXITCODE

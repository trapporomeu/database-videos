# Gera a narração bloco a bloco no Voicebox (http://127.0.0.1:17493) — não precisa de Python.
# Uso: powershell -ExecutionPolicy Bypass -File voz_voicebox.ps1 -Texto narracao-v2.txt -Saida narracao-v2
param(
  [string]$Perfil = "Adam Narrador",
  [string]$Motor = "qwen",
  [string]$Tamanho = "1.7B",
  [int]$Semente = 1904,
  [string]$Texto = "narracao.txt",
  [string]$Saida = "narracao",
  [int]$De = 1,
  [int]$Ate = 99999
)
$ErrorActionPreference = "Stop"
$URL = "http://127.0.0.1:17493"
$H = @{ "X-Voicebox-Client-Id" = "curva-de-nivel" }
Set-Location $PSScriptRoot
$log = Join-Path $PSScriptRoot "voz-log.txt"
function Log($m) { $l = "{0:HH:mm:ss} {1}" -f (Get-Date), $m; Write-Host $l; Add-Content -Path $log -Value $l -Encoding UTF8 }
try { Invoke-RestMethod -Uri "$URL/health" -Headers $H -TimeoutSec 10 | Out-Null } catch { Log "ERRO: o Voicebox nao respondeu. Abra o Voicebox (uma janela so) e rode de novo."; exit 1 }
$perfis = Invoke-RestMethod -Uri "$URL/profiles" -Headers $H
$p = $perfis | Where-Object { $_.name -eq $Perfil -or $_.id -eq $Perfil } | Select-Object -First 1
if (-not $p) { Log "ERRO: perfil '$Perfil' nao encontrado."; exit 1 }
New-Item -ItemType Directory -Force -Path $Saida | Out-Null
$linhas = Get-Content -Path $Texto -Encoding UTF8 | Where-Object { $_ -match '^b\d+: ' }
Log "INICIO: $($linhas.Count) blocos, perfil $($p.name), motor $Motor $Tamanho"
foreach ($ln in $linhas) {
  $nome, $txt = $ln -split ': ', 2
  $n = [int]$nome.Substring(1)
  if ($n -lt $De -or $n -gt $Ate) { continue }
  $arq = Join-Path $Saida "$nome.wav"
  if (Test-Path $arq) { continue }
  $ok = $false
  for ($tent = 1; $tent -le 3 -and -not $ok; $tent++) {
    $t0 = Get-Date
    $corpo = @{ profile_id = $p.id; text = $txt; language = "pt"; seed = $Semente; model_size = $Tamanho; engine = $Motor; normalize = $true } | ConvertTo-Json -Compress
    $bytes = [System.Text.Encoding]::UTF8.GetBytes($corpo)
    try { $g = Invoke-RestMethod -Uri "$URL/generate" -Method Post -Headers $H -ContentType "application/json; charset=utf-8" -Body $bytes -TimeoutSec 120 }
    catch { Log "$nome tentativa $tent : erro ao pedir ($($_.Exception.Message))"; Start-Sleep 10; continue }
    # o endpoint de status é um fluxo (SSE) que só termina quando a fala fica pronta ou falha
    $estado = ""
    try {
      $st = Invoke-WebRequest -Uri "$URL/generate/$($g.id)/status" -Headers $H -UseBasicParsing -TimeoutSec 1800
      $ms = [regex]::Matches($st.Content, '"status":\s*"(\w+)"')
      if ($ms.Count -gt 0) { $estado = $ms[$ms.Count - 1].Groups[1].Value }
    } catch { $estado = "" }
    if ($estado -eq "failed") {
      $em = [regex]::Match($st.Content, '"error":\s*"([^"]+)"').Groups[1].Value
      Log "$nome tentativa $tent : o Voicebox falhou ($em)"; Start-Sleep 5; continue
    }
    $fim = (Get-Date).AddMinutes(30)
    while ((Get-Date) -lt $fim) {
      try {
        Invoke-WebRequest -Uri "$URL/audio/$($g.id)" -Headers $H -OutFile "$arq.tmp" -UseBasicParsing -TimeoutSec 120
        Move-Item -Force "$arq.tmp" $arq; $ok = $true; break
      } catch { Start-Sleep 3 }
    }
    if ($ok) { Log ("{0} ok ({1:N0} s, {2} palavras)" -f $nome, ((Get-Date) - $t0).TotalSeconds, ($txt -split ' ').Count) }
  }
  if (-not $ok) { Log "$nome FALHOU 3 vezes; seguindo para o proximo" }
}
Log "FIM"

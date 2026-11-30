# Instala o MCP do Voicebox no Claude Code (e, se você quiser, no app Claude para desktop).
# Rode com dois cliques em instalar-mcp-voicebox.bat. Não precisa de administrador.
$ErrorActionPreference = 'Stop'
Write-Host "== MCP do Voicebox ==" -ForegroundColor Yellow

# 1) Claude Code (linha de comando)
$claude = Get-Command claude -ErrorAction SilentlyContinue
if ($claude) {
  Write-Host "Claude Code encontrado: $($claude.Source)"
  try { & claude mcp remove voicebox 2>$null | Out-Null } catch {}
  & claude mcp add voicebox --scope user --transport http --url http://127.0.0.1:17493/mcp --header "X-Voicebox-Client-Id: claude-code"
  Write-Host "`nServidores MCP do Claude Code agora:" -ForegroundColor Green
  & claude mcp list
} else {
  Write-Host "O Claude Code (comando 'claude') nao esta instalado neste computador." -ForegroundColor Red
  Write-Host "Instale com:  irm https://claude.ai/install.ps1 | iex   (PowerShell)  e rode este arquivo de novo."
}

# 2) App Claude para desktop (opcional): usa o programa voicebox-mcp.exe que veio com o Voicebox
$shim = 'C:\Program Files\Voicebox\voicebox-mcp.exe'
$cfg  = Join-Path $env:APPDATA 'Claude\claude_desktop_config.json'
if ((Test-Path $shim) -and (Test-Path (Split-Path $cfg))) {
  $r = Read-Host "`nAdicionar tambem no app Claude para desktop? (S/N)"
  if ($r -match '^[sS]') {
    if (Test-Path $cfg) { Copy-Item $cfg "$cfg.backup-$(Get-Date -Format yyyyMMdd-HHmmss)"; $j = Get-Content $cfg -Raw | ConvertFrom-Json } else { $j = [pscustomobject]@{} }
    if (-not $j.PSObject.Properties['mcpServers']) { $j | Add-Member mcpServers ([pscustomobject]@{}) }
    $srv = [pscustomobject]@{ command = $shim; env = [pscustomobject]@{ VOICEBOX_CLIENT_ID = 'claude-desktop' } }
    if ($j.mcpServers.PSObject.Properties['voicebox']) { $j.mcpServers.voicebox = $srv } else { $j.mcpServers | Add-Member voicebox $srv }
    $j | ConvertTo-Json -Depth 20 | Set-Content $cfg -Encoding UTF8
    Write-Host "Adicionado em $cfg (copia de seguranca criada ao lado). Feche e abra o app Claude." -ForegroundColor Green
  }
}
Write-Host "`nLembre: o Voicebox precisa estar aberto para as ferramentas voicebox_speak e voicebox_transcribe funcionarem."
Read-Host "`nPronto. Aperte Enter para fechar"

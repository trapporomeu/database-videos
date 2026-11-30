@echo off
rem Gera a narracao no Voicebox (perfil Adam Narrador) a partir de narracao.txt -> pasta narracao\
rem Duplo clique com o Voicebox aberto (uma janela so). Pode demorar horas no processador. Log em voz-log.txt.
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0voz_voicebox.ps1" -Texto narracao.txt -Saida narracao
echo.
echo Terminou. Pode fechar esta janela.
pause

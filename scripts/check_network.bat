@echo off
setlocal
echo =====================
echo Smart Factory Network Check
echo =====================
ipconfig
echo.
netsh wlan show interfaces
echo.
arp -a

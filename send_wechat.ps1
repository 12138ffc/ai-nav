$wshell = New-Object -ComObject wscript.shell
$wshell.AppActivate('微信')
Start-Sleep 1
# Ctrl+F to search
$wshell.SendKeys('^f')
Start-Sleep 1
# Type the name
$wshell.SendKeys('彪砸')
Start-Sleep 1
# Enter to go to chat
$wshell.SendKeys('{ENTER}')
Start-Sleep 1
# Send a sticker/emoticon: maybe Ctrl+Alt+E to open emoticon panel?
# Or send a text first
$wshell.SendKeys('👋')
Start-Sleep 0.5
# Send message
$wshell.SendKeys('{ENTER}')
Write-Host 'Done'

Get-ChildItem "C:\Users\towne\AppData" -Filter "*todoist*" -Recurse -Depth 3 -ErrorAction SilentlyContinue | Select-Object -First 10 FullName | Out-String | Write-Host

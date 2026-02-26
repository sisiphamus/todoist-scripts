# Search for Todoist API token in Edge cookies database
$cookieDb = "C:\Users\towne\AppData\Local\Microsoft\Edge\User Data\Default\Cookies"
$localStateFile = "C:\Users\towne\AppData\Local\Microsoft\Edge\User Data\Local State"

# Check for token in Edge's IndexedDB for todoist
$idbPath = "C:\Users\towne\AppData\Local\Microsoft\Edge\User Data\Default\IndexedDB"
if (Test-Path $idbPath) {
    $todoistDirs = Get-ChildItem $idbPath -Filter "*todoist*" -ErrorAction SilentlyContinue
    foreach ($d in $todoistDirs) {
        Write-Host "IndexedDB: $($d.FullName)"
    }
}

# Check for token in Edge's Session Storage
$sessionPath = "C:\Users\towne\AppData\Local\Microsoft\Edge\User Data\Default\Session Storage"
if (Test-Path $sessionPath) {
    foreach ($f in Get-ChildItem "$sessionPath\*.log","$sessionPath\*.ldb" -ErrorAction SilentlyContinue) {
        $bytes = [System.IO.File]::ReadAllBytes($f.FullName)
        $text = [System.Text.Encoding]::UTF8.GetString($bytes)
        if ($text -match 'todoist') {
            Write-Host "Session Storage FOUND in $($f.Name)"
            # Look for token patterns
            $matches = [regex]::Matches($text, '[0-9a-f]{40}')
            foreach ($m in $matches) {
                Write-Host "Possible token: $($m.Value)"
            }
        }
    }
}

# Also search Local Storage more specifically for API token
$ldbDir = "C:\Users\towne\AppData\Local\Microsoft\Edge\User Data\Default\Local Storage\leveldb"
foreach ($f in Get-ChildItem "$ldbDir\*.ldb") {
    $bytes = [System.IO.File]::ReadAllBytes($f.FullName)
    $text = [System.Text.Encoding]::UTF8.GetString($bytes)
    if ($text -match 'todoist.*token|td_token|api_token.*todoist') {
        Write-Host "Token reference in $($f.Name)"
        $idx = $text.IndexOf('token')
        if ($idx -gt 0) {
            $start = [Math]::Max(0, $idx - 50)
            $len = [Math]::Min(300, $text.Length - $start)
            $snippet = $text.Substring($start, $len) -replace '[^\x20-\x7E]', ' '
            Write-Host $snippet
        }
    }
}

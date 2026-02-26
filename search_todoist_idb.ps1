# Search Todoist IndexedDB for API token
$idbPath = "C:\Users\towne\AppData\Local\Microsoft\Edge\User Data\Default\IndexedDB\https_app.todoist.com_0.indexeddb.leveldb"

foreach ($f in Get-ChildItem "$idbPath\*" -ErrorAction SilentlyContinue) {
    try {
        $bytes = [System.IO.File]::ReadAllBytes($f.FullName)
        $text = [System.Text.Encoding]::UTF8.GetString($bytes)
        if ($text.Length -gt 0) {
            Write-Host "=== $($f.Name) (len=$($text.Length)) ==="
            # Search for api_token, token, access_token patterns
            if ($text -match 'api_token|access_token|bearer|Authorization') {
                Write-Host "AUTH REFERENCE FOUND"
                $patterns = @('api_token', 'access_token', 'bearer', 'Authorization')
                foreach ($p in $patterns) {
                    $idx = $text.IndexOf($p)
                    while ($idx -ge 0) {
                        $start = [Math]::Max(0, $idx - 20)
                        $len = [Math]::Min(200, $text.Length - $start)
                        $snippet = $text.Substring($start, $len) -replace '[^\x20-\x7E]', '.'
                        Write-Host "  [$p at $idx]: $snippet"
                        $idx = $text.IndexOf($p, $idx + 1)
                    }
                }
            }
            # Also look for hex-like token patterns (32+ hex chars)
            $hexMatches = [regex]::Matches($text, '[0-9a-f]{32,}')
            if ($hexMatches.Count -gt 0) {
                Write-Host "Hex tokens found: $($hexMatches.Count)"
                foreach ($m in $hexMatches | Select-Object -First 5) {
                    Write-Host "  HEX: $($m.Value.Substring(0, [Math]::Min(50, $m.Value.Length)))..."
                }
            }
        }
    } catch {
        Write-Host "Error reading $($f.Name): $($_.Exception.Message)"
    }
}

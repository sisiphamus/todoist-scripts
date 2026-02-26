$ldbDir = "C:\Users\towne\AppData\Local\Microsoft\Edge\User Data\Default\Local Storage\leveldb"
foreach ($f in Get-ChildItem "$ldbDir\*.ldb") {
    $bytes = [System.IO.File]::ReadAllBytes($f.FullName)
    $text = [System.Text.Encoding]::UTF8.GetString($bytes)
    if ($text -match 'todoist') {
        Write-Host "FOUND in $($f.Name)"
        $idx = $text.IndexOf('todoist')
        $start = [Math]::Max(0, $idx - 100)
        $len = [Math]::Min(500, $text.Length - $start)
        $snippet = $text.Substring($start, $len)
        # Clean non-printable chars
        $clean = $snippet -replace '[^\x20-\x7E]', ' '
        Write-Host $clean
        Write-Host "---"
    }
}

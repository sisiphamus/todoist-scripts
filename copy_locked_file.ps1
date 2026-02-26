# Copy a locked file using .NET FileStream with FileShare.ReadWrite
$src = "C:\Users\towne\AppData\Local\Microsoft\Edge\User Data\Default\Network\Cookies"
$dst = "C:\Users\towne\Code\Pepper2-master\bot\outputs\cookies_copy.db"

try {
    $fs = [System.IO.File]::Open($src, [System.IO.FileMode]::Open, [System.IO.FileAccess]::Read, [System.IO.FileShare]::ReadWrite)
    $buf = New-Object byte[] $fs.Length
    $fs.Read($buf, 0, $fs.Length) | Out-Null
    $fs.Close()
    [System.IO.File]::WriteAllBytes($dst, $buf)
    Write-Host "Copied $($buf.Length) bytes to $dst"
} catch {
    Write-Host "Failed: $($_.Exception.Message)"
}

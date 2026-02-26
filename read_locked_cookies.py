"""Read the locked Edge cookies file using win32 API"""
import ctypes
import ctypes.wintypes
import tempfile
import os
import sqlite3

# Win32 constants
GENERIC_READ = 0x80000000
FILE_SHARE_READ = 0x00000001
FILE_SHARE_WRITE = 0x00000002
FILE_SHARE_DELETE = 0x00000004
OPEN_EXISTING = 3
FILE_ATTRIBUTE_NORMAL = 128

kernel32 = ctypes.windll.kernel32

src = r"C:\Users\towne\AppData\Local\Microsoft\Edge\User Data\Default\Network\Cookies"
dst = os.path.join(tempfile.gettempdir(), "edge_cookies_unlocked.db")

# Open with full sharing
handle = kernel32.CreateFileW(
    src,
    GENERIC_READ,
    FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE,
    None,
    OPEN_EXISTING,
    FILE_ATTRIBUTE_NORMAL,
    None
)

if handle == -1:
    print(f"CreateFileW failed with error {ctypes.get_last_error()}")
    exit(1)

# Get file size
file_size = kernel32.GetFileSize(handle, None)
print(f"File size: {file_size} bytes")

# Read the file
buf = ctypes.create_string_buffer(file_size)
bytes_read = ctypes.wintypes.DWORD()
result = kernel32.ReadFile(handle, buf, file_size, ctypes.byref(bytes_read), None)
kernel32.CloseHandle(handle)

if not result:
    print(f"ReadFile failed")
    exit(1)

print(f"Read {bytes_read.value} bytes")

# Write to temp file
with open(dst, 'wb') as f:
    f.write(buf.raw[:bytes_read.value])

print(f"Written to {dst}")

# Now read the cookies
try:
    conn = sqlite3.connect(dst)
    cursor = conn.cursor()
    cursor.execute("SELECT name, host_key, path, length(encrypted_value) as enc_len, expires_utc FROM cookies WHERE host_key LIKE '%todoist%'")
    rows = cursor.fetchall()
    print(f"\nFound {len(rows)} todoist cookies:")
    for row in rows:
        name, host, path, enc_len, expires = row
        print(f"  {name} @ {host}{path} (enc_bytes={enc_len})")
    conn.close()
except Exception as e:
    print(f"SQLite error: {e}")

os.unlink(dst)

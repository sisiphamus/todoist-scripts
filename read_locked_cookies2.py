"""Read the locked Edge cookies file using win32 API with error handling"""
import ctypes
import ctypes.wintypes
import tempfile
import os
import sqlite3

kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)

GENERIC_READ = 0x80000000
FILE_SHARE_READ = 1
FILE_SHARE_WRITE = 2
FILE_SHARE_DELETE = 4
OPEN_EXISTING = 3
INVALID_HANDLE_VALUE = ctypes.wintypes.HANDLE(-1).value

src = r"C:\Users\towne\AppData\Local\Microsoft\Edge\User Data\Default\Network\Cookies"
dst = os.path.join(tempfile.gettempdir(), "edge_cookies_unlocked.db")

handle = kernel32.CreateFileW(
    src,
    GENERIC_READ,
    FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE,
    None,
    OPEN_EXISTING,
    0,
    None
)

if handle == INVALID_HANDLE_VALUE:
    err = ctypes.get_last_error()
    print(f"CreateFileW failed: error code {err}")
    # Try alternative: robocopy
    print("Trying robocopy...")
    import subprocess
    result = subprocess.run(
        ['robocopy', os.path.dirname(src), tempfile.gettempdir(), os.path.basename(src), '/B'],
        capture_output=True, text=True
    )
    print(f"robocopy exit: {result.returncode}")
    print(result.stdout[-500:] if result.stdout else "no stdout")
    dst = os.path.join(tempfile.gettempdir(), "Cookies")
    if os.path.exists(dst):
        print(f"robocopy succeeded, file at {dst}")
    else:
        print("robocopy also failed")
        exit(1)
else:
    file_size = kernel32.GetFileSize(handle, None)
    print(f"File size: {file_size}")
    buf = ctypes.create_string_buffer(file_size)
    bytes_read = ctypes.wintypes.DWORD()
    kernel32.ReadFile(handle, buf, file_size, ctypes.byref(bytes_read), None)
    kernel32.CloseHandle(handle)
    with open(dst, 'wb') as f:
        f.write(buf.raw[:bytes_read.value])
    print(f"Read {bytes_read.value} bytes")

# Read cookies
conn = sqlite3.connect(dst)
cursor = conn.cursor()
cursor.execute("SELECT name, host_key, path, length(encrypted_value) as enc_len FROM cookies WHERE host_key LIKE '%todoist%'")
rows = cursor.fetchall()
print(f"\nFound {len(rows)} todoist cookies:")
for row in rows:
    print(f"  {row[0]} @ {row[1]}{row[2]} (enc={row[3]} bytes)")

# Also get the encrypted value for td_token if it exists
cursor.execute("SELECT name, encrypted_value FROM cookies WHERE host_key LIKE '%todoist%' AND name = 'td_token'")
token_rows = cursor.fetchall()
if token_rows:
    print(f"\nFound td_token cookie! Encrypted value length: {len(token_rows[0][1])}")
else:
    # Try other possible session cookies
    cursor.execute("SELECT name FROM cookies WHERE host_key LIKE '%todoist%'")
    all_names = [r[0] for r in cursor.fetchall()]
    print(f"\nAll todoist cookie names: {all_names}")

conn.close()
try:
    os.unlink(dst)
except:
    pass

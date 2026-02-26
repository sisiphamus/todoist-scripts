"""Copy locked Edge cookies file using CopyFileW which handles sharing"""
import ctypes
import tempfile
import os
import sqlite3

kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)

src = r"C:\Users\towne\AppData\Local\Microsoft\Edge\User Data\Default\Network\Cookies"
dst = os.path.join(tempfile.gettempdir(), "edge_cookies_copy.db")

# Try CopyFileW (sometimes works even when Python copy doesn't)
result = kernel32.CopyFileW(src, dst, False)
if result:
    print(f"CopyFileW succeeded")
else:
    err = ctypes.get_last_error()
    print(f"CopyFileW failed: {err}")

    # Try using subprocess with cmd /c copy
    import subprocess
    r = subprocess.run(['cmd', '/c', 'copy', '/Y', src, dst], capture_output=True, text=True)
    print(f"cmd copy exit: {r.returncode}")
    if r.returncode != 0:
        print(r.stderr)
        # Try xcopy
        r2 = subprocess.run(['xcopy', src, dst + '\\', '/Y', '/H'], capture_output=True, text=True, input='F\n')
        print(f"xcopy exit: {r2.returncode}")
        if r2.returncode != 0:
            print("All copy methods failed")
            exit(1)

if not os.path.exists(dst):
    print("File not created")
    exit(1)

print(f"File size: {os.path.getsize(dst)}")
conn = sqlite3.connect(dst)
cursor = conn.cursor()
cursor.execute("SELECT name, host_key FROM cookies WHERE host_key LIKE '%todoist%'")
rows = cursor.fetchall()
print(f"Todoist cookies: {len(rows)}")
for r in rows:
    print(f"  {r[0]} @ {r[1]}")
conn.close()
os.unlink(dst)

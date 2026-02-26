import sqlite3
import shutil
import os
import tempfile

# Copy the cookies DB (it's locked by Edge)
src = r"C:\Users\towne\AppData\Local\Microsoft\Edge\User Data\Default\Cookies"
tmp = os.path.join(tempfile.gettempdir(), "edge_cookies_copy.db")

try:
    shutil.copy2(src, tmp)
    print(f"Copied cookies to {tmp}")
except Exception as e:
    print(f"Copy failed: {e}")
    exit(1)

conn = sqlite3.connect(tmp)
cursor = conn.cursor()

# Look for todoist cookies
cursor.execute("SELECT name, host_key, path, encrypted_value, expires_utc FROM cookies WHERE host_key LIKE '%todoist%'")
rows = cursor.fetchall()
print(f"\nFound {len(rows)} todoist cookies:")
for row in rows:
    name, host, path, enc_val, expires = row
    print(f"  {name} @ {host}{path} (encrypted, {len(enc_val)} bytes, expires={expires})")

conn.close()
os.unlink(tmp)

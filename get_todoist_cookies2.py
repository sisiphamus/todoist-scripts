import sqlite3
import shutil
import os
import tempfile

# Copy the cookies DB (it's locked by Edge)
src = r"C:\Users\towne\AppData\Local\Microsoft\Edge\User Data\Default\Network\Cookies"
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
cursor.execute("SELECT name, host_key, path, length(encrypted_value), expires_utc FROM cookies WHERE host_key LIKE '%todoist%'")
rows = cursor.fetchall()
print(f"\nFound {len(rows)} todoist cookies:")
for row in rows:
    name, host, path, enc_len, expires = row
    print(f"  {name} @ {host}{path} (enc_len={enc_len}, expires={expires})")

# Also check for td_token or similar
cursor.execute("SELECT name, host_key FROM cookies WHERE name LIKE '%token%' AND host_key LIKE '%todoist%'")
token_rows = cursor.fetchall()
print(f"\nToken cookies: {len(token_rows)}")
for row in token_rows:
    print(f"  {row[0]} @ {row[1]}")

conn.close()
os.unlink(tmp)

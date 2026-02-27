# todoist-scripts

Here's a fun problem: Chromium-based browsers hold an exclusive lock on their cookie SQLite database. So if Edge is running (it's always running), you can't just open the file and query it. But I needed Todoist session cookies extracted programmatically, so I found three ways in.

The **naive way** (`get_todoist_cookies.py`) -- copy the database file with `shutil.copy2`, then query the copy. Works great. Unless Edge is running. Which, again, it always is.

The **kernel way** (`read_locked_cookies.py`) -- opens the database using `CreateFileW` with `FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE` flags, which tells Windows "I know someone else has this file, I don't care, let me read it anyway." Bypasses the lock at the Win32 API level. This one actually works.

The **stubborn way** (`copy_cookies_win32.py`) -- tries `CopyFileW`. If that fails, tries `cmd /c copy`. If *that* fails, tries `xcopy`. Something will eventually stick.

There are also PowerShell variants for when you need cookies from a `.ps1` context instead of Python.

All of them filter for `todoist.com` cookies specifically. All of them exist because browser automation without cookies is just opening a login page and staring at it.

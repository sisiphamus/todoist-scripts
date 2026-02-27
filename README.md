# Todoist Scripts

A collection of Python scripts for extracting Todoist authentication cookies from Microsoft Edge on Windows.

If you've ever needed programmatic access to Todoist but the browser has a death grip on its cookie database, these scripts offer three increasingly creative ways to pry it open.

## The Scripts

| Script | Strategy | How It Works |
|--------|----------|-------------|
| `get_todoist_cookies.py` | File copy | Copies Edge's SQLite cookie database with `shutil.copy2`, then queries for all `%todoist%` cookies |
| `read_locked_cookies.py` | Win32 API | Uses `CreateFileW` with `FILE_SHARE_READ + WRITE + DELETE` flags to read the database while Edge still has it locked |
| `copy_cookies_win32.py` | Multi-fallback | Tries `CopyFileW`, then `cmd /c copy`, then `xcopy` until something works |

## Why Three Approaches

Chromium-based browsers hold an exclusive lock on their cookie SQLite database while running. The naive approach (just copy the file) fails if Edge is open. The Win32 API approach bypasses this by requesting shared access at the kernel level. The multi-fallback script is the pragmatic option: try everything until something sticks.

## Tech

Python, sqlite3, ctypes (Windows kernel32.dll interop)

## Requirements

- Windows (these use Win32-specific APIs)
- Microsoft Edge (Chromium-based)
- Python 3.x

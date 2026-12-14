# Daily attendance

A browser-based register for a teacher using one device. No server account is required. Use a class name and date to start, then add student aliases and roll numbers or try sample data. Select a class from the saved names to reopen it.

- Record present, absent or leave. Leave and unmarked dates are excluded from percentage calculations.
- Search, rename and remove roster entries. Removing a student also removes that student's historical marks after confirmation.
- Export the selected class as CSV across all dates.

Data stays in local storage for the current browser profile and origin. It is not encrypted or synchronized. Avoid shared devices. Export before clearing site data. CSV export is a report, not a restorable backup.

Run locally with `python3 -m http.server 8000 --directory site`. For Render, serve only the site directory as a static site. Run the browser test with `python3 test_register.py` after installing Playwright and its Chromium browser.

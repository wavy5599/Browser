# Starter Browser (PySide6)

A minimal web browser built with PySide6 and Qt WebEngine. The UI includes a navigation toolbar (back, forward, reload, home) and an address bar that accepts URLs without requiring the protocol.

## Requirements
- Python 3.10+
- PySide6 (includes Qt WebEngine modules)

## Run
Install dependencies and start the browser:

```bash
pip install PySide6
python main.py
```

The browser opens to DuckDuckGo by default. Use the home button (🏠) to return to the start page at any time.

### Tips
- Enter plain words (no dots or slashes) to search DuckDuckGo automatically.
- If a protocol is omitted, the browser will prepend `https://` for you.

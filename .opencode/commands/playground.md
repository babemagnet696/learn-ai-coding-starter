---
description: Start the SlopLang playground server on a port (default 8080)
---

Start the SlopLang playground server on port `$ARGUMENTS` (default `8080` if no argument is given).

First check the current listening TCP sockets for an existing Sloperator playground server:

!`lsof -nP -iTCP -sTCP:LISTEN`

If a Sloperator playground server is already listening, report it and do not start another one. Otherwise start the server in the background with `uv run playground/server.py $ARGUMENTS` (omit the argument to use the default port 8080), then tell the user the URL.

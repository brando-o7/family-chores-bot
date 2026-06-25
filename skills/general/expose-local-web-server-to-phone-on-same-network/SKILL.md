---
name: expose-local-web-server-to-phone-on-same-network
description: Expose local web server to phone on same network
version: 1.0.0
category: general
tags: [local network, WiFi access, mobile access, localhost, binding address, development server]
status: draft
confidence: 0.95
source: learned
owner: admin
created: "2026-06-09T17:02:11Z"
---

## When to Use

A web application running on a laptop on localhost (127.0.0.1) cannot be accessed from a phone on the same WiFi network.

## Procedure

1. Find how the server is started (e.g., a command line with uvicorn, flask run, or a script) and note the current host/port setting.
2. Stop the running server (Ctrl+C in the terminal or kill the process).
3. Restart the server with `--host 0.0.0.0` (for uvicorn) or `--host=0.0.0.0` (for Flask), keeping the same port (e.g., 7000).
4. Find the laptop's local IP address (e.g., `ipconfig` on Windows, `ifconfig` on Mac/Linux, or check network settings).
5. On the phone's browser, go to `http://<laptop-IP>:<port>` (e.g., http://192.168.1.8:7000).
6. If it still doesn't work, check that both devices are on the same WiFi subnet and that the laptop's firewall allows inbound connections on that port. Restart the server binding to 0.0.0.0 instead of 127.0.0.1 so it listens on all network interfaces, then connect using the laptop's local IP address.

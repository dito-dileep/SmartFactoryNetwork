# Smart Factory Network Project

This project demonstrates a smart factory network built as a Windows-compatible software prototype using Flask, SQLite, Python monitoring, and a browser dashboard. It follows the original Cisco Packet Tracer architecture concept but implements the behavior on three actual Windows laptops over a shared Wi-Fi network.

## Included
- Central server with dashboard and APIs
- IT user role with restricted access
- OT operator role with sensor submission and monitoring
- DMZ-style application security layer
- SQLite historian database
- Centralized security logging
- Wi-Fi and network metrics monitoring
- Demo login accounts and automated scripts

## Quick Start
1. Open a Command Prompt as Administrator.
2. Go to the project folder.
3. Run `scripts\install_server.bat`.
4. Run `scripts\start_server.bat`.
5. Open http://localhost:5000/login or the laptop IP address from another machine.

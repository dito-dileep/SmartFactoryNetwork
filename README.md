# SmartFactoryNetwork

This project is a complete Windows-compatible prototype for a secure smart factory network using IT/OT segmentation, DMZ-style application controls, industrial monitoring, historian storage, and centralized logging.

## Project structure
- `server/` — Flask backend and monitoring modules
- `dashboard/` — HTML, CSS, JavaScript dashboard
- `database/` — SQLite database and schema
- `clients/` — IT and OT client examples
- `simulator/` — Industrial sensor simulator
- `scripts/` — Windows setup and start scripts
- `documentation/` — Project documentation and viva materials
- `tests/` — Automated smoke tests

## Quick setup
1. Open a Command Prompt as Administrator in the project root.
2. Run `scripts\install_server.bat`.
3. Run `scripts\start_server.bat`.
4. Log in with one of the demo accounts.

## Demo credentials
- `admin` / `Admin@123`
- `it_user` / `ITUser@123`
- `ot_operator` / `OTUser@123`
- `viewer` / `Viewer@123`

Each account gets a role-specific dashboard: administrators can manage alert thresholds and submit test readings, IT users see network and security activity, OT operators see factory telemetry and can submit sensor readings, and viewers have read-only monitoring access.

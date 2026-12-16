# SmartFactoryNetwork

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite&logoColor=white)](https://sqlite.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows-0078D4?logo=windows&logoColor=white)](https://www.microsoft.com/windows)

A Windows-compatible smart factory monitoring prototype that demonstrates IT/OT network segmentation, role-based access, industrial telemetry, a historian database, centralized security logs, and a modern browser dashboard.

> This project is an application-level simulation for academic demonstration. It reproduces the concepts of the proposed Cisco Packet Tracer network on actual Windows laptops without requiring managed switches or industrial hardware.

## Network Topology and info

![Smart Factory Cisco Packet Tracer topology](assets/cisco-topology.png)

The laboratory topology separates the network into three logical zones:

| Zone | Network | Purpose |
|---|---|---|
| IT Department | `10.10.0.0/16` | Business systems and IT operations |
| DMZ / Server Zone | `172.16.50.0/24` | Central server, dashboard and historian |
| OT Department | `192.168.0.0/16` | Industrial telemetry and OT operations |

## Dashboard Preview

### Secure Login

![Smart Factory login page](assets/screenshots/login.png)

### Administrator Console

![Administrator dashboard](assets/screenshots/dashboard-admin.png)

### OT Operator Console

![OT operator dashboard](assets/screenshots/dashboard-ot.png)

## Key Features

- Secure, role-based login for Administrator, IT User, OT Operator, and Viewer accounts
- Real-time temperature and smoke telemetry
- IT, OT, DMZ, wireless, alert, and client-status monitoring
- OT sensor-reading submission
- Administrator-configurable warning and critical thresholds
- SQLite-based sensor historian
- Security event and audit logging
- Responsive desktop and mobile dashboard interface
- Windows installation and startup scripts.

## Technology Stack

| Area | Technology |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript |
| Charts | Chart.js |
| Database | SQLite |
| Platform | Microsoft Windows |
| Network Model | Shared Wi-Fi with logical IT/OT segmentation |

## Project Structure

```text
SmartFactoryNetwork/
├── assets/
│   ├── cisco-topology.png
│   └── screenshots/
├── clients/
│   ├── it_client/
│   └── ot_client/
├── dashboard/
│   ├── static/
│   └── templates/
├── database/
├── documentation/
├── scripts/
├── server/
├── simulator/
└── tests/
```

## Quick Start:-

Open **Command Prompt as Administrator**, enter the project directory, and run:

```bat
scripts\install_server.bat
scripts\start_server.bat
```

Open the dashboard at:

- <http://localhost:5000/login>
- `http://<SERVER-LAPTOP-IP>:5000/login` from another laptop

## Demo Accounts:-

| Role | Username | Password |
|---|---|---|
| Administrator | `admin` | `Admin@123` |
| IT User | `it_user` | `ITUser@123` |
| OT Operator | `ot_operator` | `OTUser@123` |
| Viewer | `viewer` | `Viewer@123` |

## Running the Simulator

```bat
scripts\start_it_client.bat
scripts\start_ot_client.bat
scripts\start_server.bat
```

## Tests

```bat
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Documentation

- [Installation Guide](documentation/INSTALLATION.md)
- [Network Architecture](documentation/NETWORK_ARCHITECTURE.md)
- [User Guide](documentation/USER_GUIDE.md)
- [Viva Questions](documentation/VIVA_QUESTIONS.md)

## Academic Disclaimer

The system is an educational proof-of-concept. It demonstrates secure application workflows and logical segmentation, but it is not a substitute for a production OT security platform or for physical firewall, VLAN, and industrial-control-system protections.

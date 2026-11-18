# Beginner Installation Guide

## Part 1 - Preparation
1. Install Python 3.11 or newer from https://www.python.org/downloads/windows/
2. Tick **Add Python to PATH** during the installer.
3. Confirm Python is available:
   `python --version`
4. Connect all laptops and phones to the same Wi-Fi network.
5. On Laptop 1, open Command Prompt as Administrator.

## Part 2 - Laptop 1: Central Server
1. Place the project folder in a convenient location, for example `C:\Users\YourName\Desktop\SmartFactoryNetwork`.
2. Open Command Prompt in that folder.
3. Run:
   `scripts\install_server.bat`
4. Then start the server:
   `scripts\start_server.bat`
5. Check the command output for the local IP address.
6. Open the browser on Laptop 1 or another laptop with:
   `http://<LAPTOP1_IP>:5000/login`

## Part 3 - Laptop 2: IT Department
1. Copy the project folder or the same files to Laptop 2.
2. Open a Command Prompt in the project folder.
3. Run:
   `scripts\install_client.bat`
4. Open the browser to the central server URL and log in with:
   - Username: `it_user`
   - Password: `ITUser@123`

## Part 4 - Laptop 3: OT Department
1. Open a Command Prompt in the project folder.
2. Run:
   `scripts\install_client.bat`
3. Start the simulator:
   `python simulator\industrial_simulator.py --server http://<LAPTOP1_IP>:5000 --interval 10`
4. Log in to the dashboard using:
   - Username: `ot_operator`
   - Password: `OTUser@123`

## Part 5 - Smartphones
1. Connect each phone to the same Wi-Fi.
2. Open a browser.
3. Navigate to `http://<LAPTOP1_IP>:5000/login`.
4. Use `viewer` / `Viewer@123` to monitor the dashboard.

## Troubleshooting
- If laptops cannot ping one another, check Wi-Fi and IP settings.
- If the server does not start, run `install_server.bat` again.
- If a port is in use, close the old Flask server or adjust `SMART_FACTORY_PORT`.
- If a phone cannot access the dashboard, ensure it is on the same Wi-Fi and use the correct server IP address.

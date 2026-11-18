# User Guide

## Default credentials
- admin / Admin@123
- it_user / ITUser@123
- ot_operator / OTUser@123
- viewer / Viewer@123

## Live demonstration steps
1. Start the central server on Laptop 1.
2. Open the dashboard on Laptop 2 with the IT credentials.
3. Open the dashboard on Laptop 3 with OT credentials.
4. Start the industrial simulator on Laptop 3.
5. Observe the dashboard update automatically.
6. Try to access an admin-only API with IT credentials to show unauthorized access blocking.
7. Show historical sensor plots and the security log.

## Dashboard controls
- Use **Refresh** to fetch the latest monitoring data immediately.
- Use **Pause updates** / **Resume updates** to control automatic refresh.
- Select 10, 20, or 30 readings to adjust the sensor chart.
- Filter the security activity by typing in the log search field.
- OT operators and administrators can submit sensor readings; administrators can also update alert thresholds.

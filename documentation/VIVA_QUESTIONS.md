# Viva Questions and Answers

## 1. What is the difference between IT and OT?
IT handles business systems such as ERP and office workloads, while OT handles physical processes, automation, and factory operations.

## 2. Why is DMZ important?
A DMZ isolates public-facing or semi-public services from internal networks so that attackers cannot directly reach critical systems.

## 3. What is a firewall?
A firewall filters traffic based on rules and policies to protect internal networks.

## 4. What is VLAN?
A VLAN is a logical segmentation of a network at Layer 2, often used to separate departments and traffic types.

## 5. What is Flask?
Flask is a lightweight Python web framework used to build web applications and APIs.

## 6. What is SQLite?
SQLite is a file-based relational database that is easy to use and suits local prototypes.

## 7. What is a REST API?
A REST API exposes resources and operations via HTTP methods such as GET and POST.

## 8. Why is authentication needed?
Authentication verifies who a user is before granting access to resources.

## 9. What is authorization?
Authorization decides what an authenticated user is allowed to do.

## 10. What is a historian database?
A historian stores time-stamped industrial data used for analysis and monitoring.

## 11. What is a PLC?
A Programmable Logic Controller is industrial hardware used to automate manufacturing equipment.

## 12. What is SCADA?
SCADA is a supervisory control and data acquisition system for monitoring industrial processes.

## 13. What is machine status monitoring?
It tracks whether a process or equipment unit is operating normally or in warning or fault condition.

## 14. What is the purpose of security logging?
Security logging records system events and helps detect unauthorized access or abnormal operations.

## 15. What is Wi-Fi signal strength?
It indicates how strong the wireless connection is between a device and an access point.

## 16. Why is this project described as a software prototype?
Because real VLANs, PLCs, and physical sensors are not present; the project simulates them using software and real laptop communication.

## 17. What is the role of Laptop 1?
Laptop 1 hosts the central dashboard, Flask server, SQLite database, and monitoring modules.

## 18. What is the role of Laptop 2?
Laptop 2 acts as an IT client and accesses only authorized business functions.

## 19. What is the role of Laptop 3?
Laptop 3 simulates OT sensors and sends readings to the central server.

## 20. How is role-based access enforced?
By checking the current session role before allowing specific routes or API actions.

## 21. What does the DMZ layer do in this project?
It provides a controlled middle layer for server access, historian data, and centralized monitoring while separating internal access.

## 22. How is data stored historically?
Sensor readings are stored in the SQLite database with timestamps and metadata.

## 23. What is a firewall-like restriction in this project?
It is the application-level control that blocks unauthorized roles from working with restricted endpoints.

## 24. Why is this not a production DMZ?
Because it runs on normal laptops with software controls, not on physically isolated networking equipment.

## 25. Why should the server remain on a local Wi-Fi network?
Because the project is designed only for in-lab local demonstration, not for public internet exposure.

## 26. What does the project monitor?
Temperature, smoke, system health, network interfaces, Wi-Fi signal, and app-level traffic.

## 27. How can administrators change thresholds?
By using the admin-only endpoints and session validation.

## 28. Where is the login data stored?
It is stored in the SQLite database as password hashes.

## 29. What is password hashing?
Hashing transforms the password into a secure representation that is not saved in plain text.

## 30. Why use sessions?
Sessions keep the user authenticated while using the app, without re-entering credentials each request.

## 31. What is network bandwidth monitoring?
It tracks bytes sent and received over network interfaces.

## 32. Why does the project not claim real router QoS?
Because QOS and physical networking are not implemented on actual routers or switches in this demonstration.

## 33. What is the purpose of the historian service?
It preserves industrial trends for later review and charting.

## 34. Why are smartphone users optional?
Because a mobile dashboard is meant to show the system can be accessed on a browser, but the core project is designed around the three laptops.

## 35. What is the difference between a demo and a production implementation?
A demo is simplified for learning and classroom demonstration, while production requires real hardware, full security hardening, and operational procedures.

## 36. What is the role of log entries?
They provide event history, auditability, and support for security and operations review.

## 37. What kinds of logs are recorded?
Login attempts, unauthorized access, sensor submissions, threshold changes, and access events.

## 38. What is the benefit of a browser dashboard?
It allows easy monitoring on laptops and phones without custom apps.

## 39. Why should sensitive data not be exposed publicly?
Because public exposure raises the risk of unauthorized access and cyber attacks.

## 40. What is an OT operator allowed to do?
Submit sensor readings and monitor plant status within the allowed OT operations.

## 41. What is an IT user not allowed to do?
They are prevented from performing restricted OT administrative or factory control functions.

## 42. What is a central server?
A central server gathers data, provides the dashboard, and acts as the control point for the whole prototype.

## 43. What is the purpose of the API?
The API allows the central application to accept data from OT clients and display it to the dashboard.

## 44. Why use real Wi-Fi communication?
It allows the project to demonstrate live laptop-to-laptop communication within the same network environment.

## 45. What is the importance of network monitoring?
It helps detect whether the client is connected and whether the system is working as expected.

## 46. What is the purpose of the IT/OT segmentation model?
To reduce risk by separating business and production concerns.

## 47. What kinds of values are simulated?
Temperature, smoke, machine status, production line state, and status severity.

## 48. Is the project physically connected to industrial equipment?
No. It is a software simulation designed to model the behavior without hardware sensors or PLCs.

## 49. What hardware is required for the prototype?
Three Windows laptops and a common Wi-Fi network.

## 50. Why is this useful for academics?
Because it demonstrates security, networking, industrial monitoring, and web application design in a practical way.

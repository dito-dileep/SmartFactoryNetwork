# Network Architecture Notes

The project is a software-level prototype of the design requested in the academic specification.

## Original Packet Tracer Architecture
- IT network: 10.10.0.0/16
- DMZ: 172.16.50.0/24
- OT network: 192.168.0.0/16

## Software Prototype Implementation
The physical laptops do not create real VLANs. Instead, the project uses application-level segmentation by user role, session authentication, and API permissions. This makes the prototype suitable for demonstration on three laptops without managed switches or routers.

## Logical Zones
- IT Department: business services and authorized monitoring
- DMZ: controlled access and historian services
- OT Department: industrial sensor simulation and machine data

## Security Model
- Admin-only endpoints for threshold changes and admin functions
- IT User can view dashboards and non-sensitive services
- OT Operator can submit measurements and view OT data
- Viewer has read-only access

This design demonstrates the concept of IT/OT segmentation and DMZ-style isolation in a safe classroom environment without claiming real industrial network appliances.

# AI-Driven Classroom Vacancy Detection System

# Overview
The AI-Driven Classroom Vacancy Detection System is a project designed to help students and faculty identify available classrooms and laboratories on campus.

The system uses computer vision to analyze classroom footage and determine whether a room is occupied or vacant. It also provides a platform for faculty to manage classroom bookings and allows students to view room availability.

## Problem Statement
Students and faculty often face difficulties finding available classrooms and laboratories, especially during busy college hours. This project aims to simplify the process by providing classroom availability information through a centralized application.

## Key Features
- **Classroom Occupancy Detection:** Uses computer vision to identify occupied and vacant classrooms.
- **Real-Time Availability:** Displays classroom availability information.
- **Faculty Booking:** Allows teachers and administrators to manage classroom bookings.
- **Student Access:** Enables students to view classroom availability.
- **Authentication:** Provides role-based access for different users.

## Technology Stack

| Component | Technologies |
| Frontend | Flutter |
| Backend | Python, FastAPI |
| Database | Supabase |
| Computer Vision | Python, OpenCV, YOLOv8 |
| Communication | REST API, WebSockets |

## How It Works
1. Classroom footage is obtained through a CCTV stream or recorded video.
2. The computer vision module analyzes the footage.
3. The system identifies classroom occupancy.
4. Availability information is processed by the backend.
5. Users can view classroom availability through the mobile application.
6. Faculty and administrators can manage classroom bookings.

## Project Objective
To develop a centralized and intelligent classroom management solution that reduces the time spent searching for available rooms and improves the utilization of campus resources.

## Future Enhancements
- Integration with additional CCTV cameras.
- Improved occupancy detection accuracy.
- Automated classroom scheduling.
- Notifications for classroom availability changes.

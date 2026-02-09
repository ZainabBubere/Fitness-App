# Fitness Class Booking System

A robust backend application designed to manage fitness class registrations, scheduling, and real-time bookings with tiered user memberships and waitlist management.

---

## 🚀 Features

### 1. User Management
* **Authentication:** Secure user registration and login system.
* **Tiered Membership:** Users are assigned tiers based on their purchased packages, which dictates their booking capacity:
    | Tier | Booking Limit |
    | :--- | :--- |
    | **Platinum** | 10 Classes |
    | **Gold** | 5 Classes |
    | **Silver** | 3 Classes |

### 2. Class Administration (Admin Only)
* **Diversity:** Support for multiple class types (e.g., Yoga, Gym, Dance, HIIT).
* **Scheduling:** Define class times and daily schedules.
* **Capacity Management:** Set maximum attendee limits per session.
* **Cancellations:** Ability to cancel entire sessions.

### 3. Booking & Waitlisting
* **Real-time Booking:** Users can browse and book available slots based on their tier limit.
* **Smart Waitlisting:** If a class hits capacity, users join a FIFO (First-In-First-Out) waitlist.

### 4. Cancellation Policy
* **User Flexibility:** Users can cancel bookings up to **30 minutes** before the class start time.
* **Quota Restoration:** Upon successful cancellation, the user's booking limit is instantly restored.

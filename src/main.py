from src.services.booking_service_impl import BookingServiceImpl
from datetime import datetime, timedelta
from src.utils.exceptions import CustomError

def main():
    service = BookingServiceImpl()

    # Consolidate all method calls into a single try...except block
    try:
        # User Registration and Login
        print("--- User Registration and Login ---")
        service.register_user("rohan", "rohan123", "Gold")
        service.register_user("sahil", "sahil123", "Platinum")
        service.register_user("meena", "meena123", "Silver")

        logged_in_user1 = service.login_user("rohan", "rohan123")
        logged_in_user2 = service.login_user("sahil", "sahil123")
        logged_in_user3 = service.login_user("meena", "meena123")

        print("\n--- Admin creates, schedules and cancels classes ---")

        # Create classes
        yoga_class = service.create_class("Yoga for Beginners", 1)
        dance_class = service.create_class("Zumba Dance", 2)
        gym_class = service.create_class("Gym workout", 3)

        # Schedule classes
        yoga_time = (datetime.now() + timedelta(minutes=60)).strftime('%Y-%m-%d %H:%M')
        zumba_time = (datetime.now() + timedelta(minutes=90)).strftime('%Y-%m-%d %H:%M')
        gym_time = (datetime.now() + timedelta(minutes=120)).strftime('%Y-%m-%d %H:%M')
        
        service.schedule_class(yoga_class.class_id, yoga_time)
        service.schedule_class(dance_class.class_id, zumba_time)
        service.schedule_class(gym_class.class_id, gym_time)

        # Cancel class
        service.cancel_class(gym_class.class_id)
        print("Gym class canceled successfully.")

        print("\n--- User Booking ---")
        print(f"{logged_in_user1.username} booking Yoga class...")
        service.book_class(logged_in_user1, yoga_class.class_id)
        
        print(f"\n{logged_in_user2.username} booking Yoga class...")
        service.book_class(logged_in_user2, yoga_class.class_id)
        
        print("\n--- User Cancellation ---")
        print(f"{logged_in_user1.username} cancelling Yoga class...")
        service.cancel_booking(logged_in_user1, yoga_class.class_id)
        
        print("\n--- Waitlist Allocation ---")
        yoga_class_obj = service.class_scheduler.classes[yoga_class.class_id]
        if len(yoga_class_obj.current_attendees) > 0:
            attendee = yoga_class_obj.current_attendees[0].user
            print(f"New attendee for Yoga class: {attendee.username}")
        else:
            print("No attendees for Yoga class.")
            
        print("\n--- Booking Limit Test ---")
        class_a = service.create_class("Class A", 1)
        class_b = service.create_class("Class B", 1)
        class_c = service.create_class("Class C", 1)
        class_d = service.create_class("Class D", 1)
    
        service.schedule_class(class_a.class_id, (datetime.now() + timedelta(hours=1)).strftime('%Y-%m-%d %H:%M'))
        service.schedule_class(class_b.class_id, (datetime.now() + timedelta(hours=2)).strftime('%Y-%m-%d %H:%M'))
        service.schedule_class(class_c.class_id, (datetime.now() + timedelta(hours=3)).strftime('%Y-%m-%d %H:%M'))
        service.schedule_class(class_d.class_id, (datetime.now() + timedelta(hours=4)).strftime('%Y-%m-%d %H:%M'))
    
        print(f"{logged_in_user3.username} ({logged_in_user3.package}) booking classes...")
        service.book_class(logged_in_user3, class_a.class_id)
        service.book_class(logged_in_user3, class_b.class_id)
        service.book_class(logged_in_user3, class_c.class_id)
        
        # This will raise a CustomError, which will be caught below
        service.book_class(logged_in_user3, class_d.class_id)

    except CustomError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
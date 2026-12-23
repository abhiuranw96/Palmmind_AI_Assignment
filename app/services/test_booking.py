from app.services.booking_services import check_missing_details

details = {
    "is_booking_request": True,
    "name": "Rahul",
    "email": "rahul@gmail.com",
    "interview_date": None,
    "interview_time": "10:00"
}
missing = check_missing_details(details)
print("Missing details:", missing)
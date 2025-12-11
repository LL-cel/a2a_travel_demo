import uvicorn
from FlightBookingApp import flight_booking_app

if __name__ == "__main__":
    """机票预订Agent服务（A2A服务端）"""
    uvicorn.run(flight_booking_app.server().build(), host="0.0.0.0", port=28011, access_log=False)

raw_rooms = [ 
{"room_no": "R301", "type": "deluxe", "price": 1200000, "status": "available"}, 
{"room_no": " r101 ", "type": "standard", "price": 500000, "status": "available"}, 
{"room_no": "R202", "type": "suite", "price": 2500000, "status": "occupied"}, 
{"room_no": "R102", "type": "standard", "price": 600000, "status": "maintenance"}, 
{"room_no": "R302", "type": "deluxe", "price": 1500000, "status": "available"} 
]



def clean_and_validate_rooms(rooms):
    for room in rooms:
        room['room_no'] = room['room_no'].upper().strip()
        
        if not room['room_no'].startswith('r'.upper()) or 'r':
            rooms.remove(room)
            
clean_and_validate_rooms(raw_rooms)

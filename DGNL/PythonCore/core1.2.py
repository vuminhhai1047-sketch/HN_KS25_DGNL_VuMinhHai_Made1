raw_rooms = [ 
{"room_no": "R301", "type": "deluxe", "price": 1200000, "status": "available"}, 
{"room_no": " r101 ", "type": "standard", "price": 500000, "status": "available"}, 
{"room_no": "R202", "type": "suite", "price": 2500000, "status": "occupied"}, 
{"room_no": "R102", "type": "standard", "price": 600000, "status": "maintenance"}, 
{"room_no": "R302", "type": "deluxe", "price": 1500000, "status": "available"} 
]



def binary_search_room(rooms, target_code):
    for room in rooms:
        if room['room_no'] == target_code:
            return room
        
    return None

code_search = input('Please enter code: ').upper().strip()

result = binary_search_product(raw_rooms, code_search) if binary_search_product(raw_rooms, code_search) else 'Room not found'

print(result)


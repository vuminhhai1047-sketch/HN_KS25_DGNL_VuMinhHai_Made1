raw_rooms = [ 
{"room_no": "R301", "type": "deluxe", "price": 1200000, "status": "available"}, 
{"room_no": " r101 ", "type": "standard", "price": 500000, "status": "available"}, 
{"room_no": "R202", "type": "suite", "price": 2500000, "status": "occupied"}, 
{"room_no": "R102", "type": "standard", "price": 600000, "status": "maintenance"}, 
{"room_no": "R302", "type": "deluxe", "price": 1500000, "status": "available"} 
]




def sort_rooms_by_price_desc(rooms):
    n = len(rooms)
    for i in range(n):
        for j in range(0, n - 1 - i):
            if rooms[j]['price'] <= rooms[j + 1]['price']:
                rooms[j], rooms[j + 1] = rooms[j + 1], rooms[j]
                
sort_rooms_by_price_desc(raw_rooms)


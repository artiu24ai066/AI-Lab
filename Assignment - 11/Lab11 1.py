districts = [
    "Kutchh", "Banaskantha", "Patan", "Mehsana", "Sabarkantha",
    "Gandhinagar", "Ahmedabad", "Surendranagar", "Rajkot",
    "Jamnagar", "Porbandar", "Junagadh", "Amreli", "Panchmahal", 
    "Bhavnagar", "Anand", "Kheda", "Dahod", "Vadodara",
    "Bharuch", "Narmada", "Surat", "Navsari", "Valsad", "Dang"
]

neighbors = {
    "Kutchh": ["Banaskantha", "Patan", "Surendranagar", "Rajkot"],

    "Banaskantha": ["Kutchh", "Patan", "Mehsana", "Sabarkantha"],

    "Patan": ["Kutchh", "Surendranagar", "Banaskantha", "Mehsana"],

    "Mehsana": ["Banaskantha", "Patan", "Gandhinagar", "Sabarkantha", "Ahmedabad"],

    "Sabarkantha": ["Banaskantha", "Mehsana", "Gandhinagar", "Kheda", "Panchmahal"],

    "Gandhinagar": ["Mehsana", "Sabarkantha", "Ahmedabad", "Kheda"],

    "Ahmedabad": ["Gandhinagar", "Kheda", "Anand", "Surendranagar", "Mehsana", "Bhavnagar"],

    "Surendranagar": ["Kutchh", "Ahmedabad", "Rajkot", "Bhavnagar", "Patan", "Mehsana"],

    "Rajkot": ["Surendranagar", "Jamnagar", "Junagadh", "Kutchh", "Bhavnagar", "Amreli", "Porbandar"],

    "Jamnagar": ["Rajkot", "Porbandar"],

    "Porbandar": ["Jamnagar", "Junagadh", "Rajkot"],

    "Junagadh": ["Rajkot", "Porbandar", "Amreli"],

    "Amreli": ["Junagadh", "Bhavnagar", "Rajkot"],

    "Bhavnagar": ["Amreli", "Surendranagar", "Rajkot", "Ahmedabad"],

    "Anand": ["Ahmedabad", "Vadodara", "Kheda"],

    "Kheda": ["Ahmedabad", "Vadodara", "Anand", "Sabarkantha", "Panchmahal", "Gandhinagar"],

    "Panchmahal": ["Kheda", "Sabarkantha", "Dahod", "Vadodara"],

    "Dahod": ["Panchmahal", "Vadodara"],
              
    "Vadodara": ["Anand", "Kheda", "Panchmahal", "Bharuch", "Dahod"],

    "Bharuch": ["Vadodara", "Surat", "Narmada"],

    "Narmada": ["Bharuch", "Surat", "Vadodara"],

    "Surat": ["Bharuch", "Narmada", "Navsari", "Dang"],

    "Navsari": ["Surat", "Valsad", "Dang"],

    "Valsad": ["Navsari"],

    "Dang": ["Surat", "Navsari"]
}

def is_safe(district, color):
    for neighbor in neighbors[district]:
        if neighbor in color_map and color_map[neighbor] == color:
            return False
    return True

def solve(index):
    if index == len(districts):
        return True
    district = districts[index]

    for color in colors:
        if is_safe(district, color):
            color_map[district] = color
            if solve(index + 1):
                return True
            del color_map[district]
    return False

def solve_with_k_colors(k):
    global colors, color_map
    colors = ["Red", "Green", "Blue", "Yellow"][:k]
    color_map = {}
    return solve(0)

for k in range(1, 5):
    if solve_with_k_colors(k):
        print(f"\nMinimum colors required: {k}")
        for d in districts:
            print(f"{d} -> {color_map[d]}")
        break

def get_back_calculations(data):
    # IRIS Formula: B/4 - 1 for Back Bust
    bust_back = (data["bust"] / 4) - 1
    
    # IRIS Formula: W/4 - 1 + 3 (Dart) for Back Waist
    waist_back = (data["waist"] / 4) - 1 + 3
    
    # BW/2 calculation
    bw_half = data["back_width"] / 2
    
    return bust_back, waist_back, bw_half


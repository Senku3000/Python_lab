# room_costs.py

def whitewashing_area(length, width, height):
    walls_area = 2 * height * (length + width)
    ceiling_area = length * width
    return walls_area + ceiling_area

def whitewashing_cost(area, rate_per_sq_m=15):
    return area * rate_per_sq_m

def flooring_cost(length, width, rate_per_sq_m):
    floor_area = length * width
    return floor_area * rate_per_sq_m

def display_costs(length, width, height):
    area = whitewashing_area(length, width, height)
    w_cost = whitewashing_cost(area)    
    mosaic_cost = flooring_cost(length, width, 100)
    cement_cost = flooring_cost(length, width, 55)
    
    print(f"Total Whitewashing Area: {area} sq.m")
    print(f"Whitewashing Cost (@ Rs. 15/sq.m): Rs. {w_cost}")
    print(f"Mosaic Flooring Cost (@ Rs. 100/sq.m): Rs. {mosaic_cost}")
    print(f"Cement Flooring Cost (@ Rs. 55/sq.m): Rs. {cement_cost}")

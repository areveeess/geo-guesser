import math
EARTH_RADIUS_KM = 6371

def km_per_lon_degree(lat):
    a = math.radians(lat)
    b = math.cos(a)
    return 111.2*b

def lon_gap(lon1, lon2):
    sub = abs(lon1 - lon2)
    other_sub = 360 - sub
    return min(sub, other_sub)

def approx_distance_km(lat1, lon1, lat2, lon2):
    ns = abs(lat1 - lat2) * 111.2
    ew = lon_gap(lon1, lon2) * km_per_lon_degree((lat1+lat2)/2)
    pythagoras = math.sqrt(ns**2 + ew**2)
    return pythagoras

def arc_km(angle_deg):
    angle_rad = math.radians(angle_deg)
    return EARTH_RADIUS_KM*angle_rad

def chord_to_angle_deg(chord_km):
    a = chord_km/(2*EARTH_RADIUS_KM)
    return math.degrees(2*math.asin(a))


print(lon_gap(179, -179))   # should be 2
print(lon_gap(10, 30))      # should be 20
print(lon_gap(-170, 170))   # should be 20
print(lon_gap(0, 180))      # should be 180

print(km_per_lon_degree(0))    # equator
print(km_per_lon_degree(60))
print(km_per_lon_degree(90))

print(round(approx_distance_km(28.61, 77.21, 19.08, 72.88)))
print(round(approx_distance_km(-17.7, 178.0, -17.7, -179.0)))  
print(round(approx_distance_km(60, 0, -60, 180)))

print(round(arc_km(180)))   # should be 20015
print(round(arc_km(20)))    # should be 2224
print(round(arc_km(1), 1))  # should be 111.2

print(round(chord_to_angle_deg(12742)))   # chord = 2R: a tunnel straight through the centre
print(round(chord_to_angle_deg(6371)))    # chord = R
print(round(chord_to_angle_deg(0)))       # chord = 0
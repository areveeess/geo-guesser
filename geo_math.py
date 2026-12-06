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
    b= min(1,math.asin(a))
    return math.degrees(2*b)

def to_xyz(lat, lon):
    lat_rad = math.radians(lat)
    lon_rad = math.radians(lon)
    x = EARTH_RADIUS_KM*math.cos(lat_rad)*math.cos(lon_rad)
    y = EARTH_RADIUS_KM*math.cos(lat_rad)*math.sin(lon_rad)
    z = EARTH_RADIUS_KM*math.sin(lat_rad)
    return x, y, z

def great_circle_km(lat1, lon1, lat2, lon2):
    x1, y1, z1 = to_xyz(lat1, lon1)
    x2, y2, z2 = to_xyz(lat2, lon2)
    dx = x1-x2
    dy = y1-y2
    dz = z1-z2
    chord = math.sqrt(dx**2+dy**2+dz**2)
    angle = chord_to_angle_deg(chord)
    km = arc_km(angle)
    return km

print(round(great_circle_km(28.61, 77.21, 19.08, 72.88)))    # Delhi → Mumbai, about 1,150
print(round(great_circle_km(-17.7, 178.0, -17.7, -179.0)))   # Fiji, flat version said 318
print(round(great_circle_km(80, 0, 80, 180)))                # over the pole, should be 2,224
print(round(great_circle_km(60, 0, -60, 180)))               # flat version said 24,056
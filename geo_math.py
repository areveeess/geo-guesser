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
    a = min(1, a)
    return math.degrees(2*math.asin(a))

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

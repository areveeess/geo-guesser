from geo_math import great_circle_km, approx_distance_km

best_loss = float("inf")
labels = [179.5, -179.5, 179.5, -179.5]
def total_squared_loss(guess, labels):
    b = 0
    for x in labels:
        a = (guess-x)**2
        b= b+a
    return b
for x in range(-180, 181):
    a = total_squared_loss(x,labels)
    best_loss = min(best_loss, a)
    if(best_loss == a):
        best_guess = x

madrid = (40.42, -3.70)
buenos_aires = (-34.60, -58.38)

avg_lat = (madrid[0]+buenos_aires[0])/2
avg_lon = (madrid[1]+buenos_aires[1])/2
print(avg_lat, avg_lon)

print(great_circle_km(madrid[0], madrid[1], avg_lat, avg_lon))
print(approx_distance_km(avg_lat, avg_lon, buenos_aires[0], buenos_aires[1]))
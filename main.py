weather_predictions= (1,0,0,0,1,1,0)
rainy = 0
sunny = 0 

for i in weather_predictions:
    if (weather_predictions[i]== 0):
        rainy+=1
    
    else:
        sunny+=1

if rainy>sunny:
    print ("Today its a RAINY weather!")

else :
    print ("Today its a SUNNY weather!")

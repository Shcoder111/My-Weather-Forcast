city = input("Please enter your city name 🙌: ")
temp = float(input("And there's temperature too 🙌🙌(in C):"))

if temp > 20 :
        print ("Looks like its too hot today in ", city, ". Make sure too wear full clothes to protect yourself from UV rays 🥵🥵🥵")

if temp > 25 :
        print("Whoa! Gets go for outside !")
else :
        print("Too cold ourside ! I think you shouldn't be going outside today.")


if temp > 35 :
        print("OMG ! It's too hot today !!! 🥵🔥🥵🔥🥵")
elif temp > 25 :
        print("Hmmm🤔🤔, It's a bit cold and a bit hot today. It's the perfect day for picnic 😃😃😃")
elif temp > 15 :
        print("Pretty cold I think. Are you going somewhere ??(Don't go)")
else :
        print("Too cold🤧🥶 don't go anywhere !!")

import calendar
import datetime

now = datetime.datetime.now()

print("I also know where you live. You live in ", city)
print("I also know time in there. Now it's timing ", now)

print(calendar.calendar(now.year))

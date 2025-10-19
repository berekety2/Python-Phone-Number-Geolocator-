import phonenumbers
from phonenumbers import geocoder
from phonenumbers import timezone
from phonenumbers import carrier

number = input("Whats your number: ")

phoneNumber = phonenumbers.parse(number)

location = geocoder.description_for_number(phoneNumber,"en")
print("Your location is: " + location)

timeZone = timezone.time_zones_for_number(phoneNumber)
print("The timezone is: " + str(timeZone))

serviceCarrier = carrier.name_for_number(phoneNumber,"en")
print("Your carrier is: " + serviceCarrier)

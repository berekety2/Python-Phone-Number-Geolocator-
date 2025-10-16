import phonenumbers from phonenumbers 
import geocoder from phonenumbers 
import timezone from phonenumbers 
import carrier

number = input("Input your phone number with the country code: ")

phonenumber = phonenumbers.parse(number)

timezones = timezone.time_zones_for_number(phonenumber)
print("The timezone is: " + str(timezones))

geolocator = geocoder.description_for_number(phonenumber,"en")
print("The location of this phone is: " + gelocator)

carrierservice = carrier.name_for_number(phonenumber,"en")
print("The service provider for this number is: " + carrierservice)

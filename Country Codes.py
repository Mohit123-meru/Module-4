
country_codes = {"India" : "0091",
                 "Australia" : "0061",
                 "USA" : "0001"}

print ("The country code for India is", end = " ")
print (country_codes.get("India", "Not found"))

print ("The country code for Russia is", end = " ")
print (country_codes.get("Russia", "Not found"))
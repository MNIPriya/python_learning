#key value pair 
month_conversion = {
     "jan": "january",
     "feb" :"february",
     "mar":"march",
     "may" :"may",
     "jun":"june",
     "aug":"august",
     "sep":"september",
     "oct":"october",
     "nov":"november",
     "dec":"decmber",
}
print(month_conversion["nov"])
print(month_conversion.get("luv"))
print(month_conversion.get("luv","not a valid key "))

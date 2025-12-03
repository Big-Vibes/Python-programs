# To write a csv code from scrash 
import csv 

name = input("Whats your name? ")
house = input("Whats your house? ")

with open("DataCsv.csv", "a") as file:
    write= csv.DictWriter(file, fieldnames=["name", "house"])
    write.writerow({"name": name , "house": house} )
    
import pickle

with open("house_model.pkl", "rb") as file:
    model=pickle.load(file)
    
print("Model loaded successfully!")

print("Enter details of the new house")

crim = float(input("Crime rate of the area: "))
zn = float(input("residential land zoned: "))
indus = float(input("non retail bussiness area proportion: "))
chas = int(input("border charles river (0 or 1): "))
nox = float(input("nitric oxide concentration: "))
rm = float(input("average number of rooms: "))
age = float(input("percentage of old houses: "))
dis = float(input("distance to emplyement centres: "))
rad = float(input("accesblity to highways: "))
tax = float(input("property tax rate: "))
ptratio = float(input("pupil-teacher ratio ratio: "))
b = float(input("black population index: "))
lstat = float(input("percentage of lower status population: "))

new_house = [[
    crim, zn, indus, chas, nox,
    rm, age, dis, rad, tax,
    ptratio, b, lstat
]]

prediction = model.predict(new_house)

print("Predicted House Price:", prediction[0])
print ("feautures")
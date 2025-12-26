a = [100,200,300, True, 4.6]    # LIST banane ka 1la tareeka

print(type(a))
a.append(600)
a.append(700)
a.append(True)
a.append(-1.5)
print(a)

clouds = list()

print(type(clouds))

clouds.append("aws")
clouds.append("azure")
clouds.append("gcp")
clouds.append("ibm")
clouds.append("alibaba")
clouds.append("utho")
print(clouds)
print("lenght of clouds is", len(clouds))
print("world leader cloud is",clouds[0])
print("Indian cloud is",clouds[5])

for cloud in clouds:
    if cloud == "aws":
        print(f"{cloud} is makrket leader:")

    elif cloud == "utho":
        print(f"{cloud} is indian cloud")

    elif cloud == "azure" or cloud == "gcp":
        print(f"{cloud} will cover in class")

    else:
        print(f"{cloud} nhi honge class me")

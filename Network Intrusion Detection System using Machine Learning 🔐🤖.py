import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

data = {
    "Duration": [1,2,3,4,5,6,7,8,9,10],
    "Packets": [100,150,200,250,300,350,400,450,500,550],
    "Intrusion": [0,0,0,0,1,1,1,1,1,1]
}

df = pd.DataFrame(data)

X = df[["Duration", "Packets"]]
y = df["Intrusion"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", round(accuracy * 100, 2), "%")

while True:
    duration = float(input("Enter Connection Duration: "))
    packets = float(input("Enter Number of Packets: "))

    network = pd.DataFrame({
        "Duration": [duration],
        "Packets": [packets]
    })

    prediction = model.predict(network)

    if prediction[0] == 1:
        print("Intrusion Detected")
    else:
        print("Normal Network Traffic")

    again = input("Check another connection? (yes/no): ").lower()

    if again != "yes":
        print("Thank You!")
        break
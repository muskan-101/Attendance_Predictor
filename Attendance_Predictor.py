import pandas as pd
import random
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, accuracy_score
from IPython.display import display

#create synthetic data set

total_students = 200
data_list = []
for _ in range(total_students):
  total_classes = random.randint(60,120)#total classes
  attended = random.randint(30,total_classes)#attended classes
  skip = random.randint(0,10)#future skip

  curr_percent = (attended/total_classes)*100
  projected_percent = ((attended + skip)/total_classes)*100

  label = "Yes" if projected_percent >= 75 else "No"

  data_list.append([total_classes, attended, skip, round(curr_percent,2), round(projected_percent,2), label])
  
data_list.append([100, 75, 10, 75.00, (75/(100+10))*100, "No"])

#CREATE DATAFRAME
data = pd.DataFrame(data_list,columns=["Total_Classes","Attended","To_Skip","Current_Percent","Projected_Percent","Label"])
display(data.head())

X = data[["Total_Classes","Attended","To_Skip","Current_Percent"]]
y = data["Label"].map({"Yes":1, "No":0})#encode yes to 1 and no to 0

#Train-Test-Split 20% for testing and 80% for training
X_train, X_test, y_train, y_test = train_test_split(X,y, test_size = 0.2, random_state=42)

#scale the dataset
#normalised values for knn
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

#KNN model for prediction
knn = KNeighborsClassifier(n_neighbors=20)

#train the model
knn.fit(X_train, y_train)

#predict on testing data
y_pred = knn.predict(X_test)

#Evaluate
print("Acuuracy :", accuracy_score(y_test,y_pred))
print("Confusion Matric: ", confusion_matrix(y_test, y_pred))

#New datapoint
def new_datapoint():
  total_classes = int(input("Enter the total classes : "))
  attended = int(input("Enter the total classes you have attended: "))
  skip = int(input("Enter the total classes you want to skip: "))
  curr_percent = (attended/total_classes)*100
  projected_percent = (attended/(total_classes+skip))*100


  return [total_classes, attended, skip, round(curr_percent,2)]
new_student = []
new_student.append(new_datapoint())
new_student_scaled = scaler.transform(new_student)

prediction = knn.predict(new_student_scaled)
print(new_student_scaled)
print("Prediction: ", "Safe" if prediction[0] == 1 else "Defaulter")






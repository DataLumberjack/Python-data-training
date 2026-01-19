import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score
from sklearn.preprocessing import OneHotEncoder

# load the dataset
data = pd.read_csv('/Users/martinravelo/Downloads/ML.csv')

# split into features and target variable
X = data.iloc[:, :-1]
y = data.iloc[:, -1]

# one-hot encode the type of action column
ohe = OneHotEncoder(sparse=False)
type_ohe = ohe.fit_transform(X[['typeofaction']])
type_ohe_df = pd.DataFrame(type_ohe, columns=ohe.get_feature_names(['typeofaction']))
X = pd.concat([X.drop('typeofaction', axis=1), type_ohe_df], axis=1)

# split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# create and train the logistic regression model
model = LogisticRegression()
model.fit(X_train, y_train)

# make predictions on the testing set
y_pred = model.predict(X_test)

# compute confusion matrix, precision, and recall
cm = confusion_matrix(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)

print("Confusion matrix:\n", cm)
print("Precision:", precision)
print("Recall:", recall)

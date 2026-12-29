# from sklearn.pipeline import Pipeline
# from sklearn.impute import SimpleImputer
# from sklearn.preprocessing import StandardScaler

# # Build a preprocessing pipeline for all 20 numerical features
# preprocessor = Pipeline(steps=[
#     ("imputer", SimpleImputer(strategy="median")),
#     ("scaler", StandardScaler())
# ])

# print(preprocessor)


# from sklearn.linear_model import LogisticRegression

# # Combine preprocessing pipeline with Logistic Regression
# model = Pipeline(steps=[
#     ("preprocessing", preprocessor),
#     ("classifier", LogisticRegression(max_iter=1000, random_state=42))
# ])

# # Fit the model and generate predictions
# model.fit(X_train, y_train)
# y_pred_train = model.predict(X_train)
# y_pred_test = model.predict(X_test)

# print("Number of test predictions produced:", len(y_pred_test))

import joblib

model_loaded=joblib.load('Loan_approval_pipeline.pkl')
data_s = [[2,1,0, 500000, 1000000, 10, 750, 3000000, 0, 500000, 400000]]

pred = model_loaded.predict(data_s)
if pred[0] == 1:
    print("Loan Approved")
else:
    print("Loan Rejected")
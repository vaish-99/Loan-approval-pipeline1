from flask import Flask
import joblib
import numpy as np
import os

model_loaded=joblib.load('Loan_approval_pipeline.pkl')

app = Flask(__name__)

@app.route('/')
def home():
    data_s = [[2,1,0, 500000, 1000000, 10, 750, 3000000, 0, 500000, 400000]]
    pred = model_loaded.predict(data_s)
    if pred[0] == 1:
        return "Loan Approved"
    else:
        return "Loan Rejected"  


if __name__ == '__main__':  #0.0.4.4 port can be alternatively used
    app.run(host='0.0.0.0',port=int(os.environ.get('PORT',5000)),debug=True)
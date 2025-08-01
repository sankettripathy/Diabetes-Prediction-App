import numpy as np
import pickle
import streamlit as st

loaded_model = pickle.load(open('trained_model.sav', 'rb'))

def diabetes_prediction(input_data):


    # changing the input_data to numpy array
    input_data_as_numpy_array = np.asarray(input_data)

    # reshape the array as we are predicting for one instance
    input_data_reshaped = input_data_as_numpy_array.reshape(1, -1)

    prediction = loaded_model.predict(input_data_reshaped)
    print(prediction)

    if (prediction[0] == 0):
        return 'The person is not diabetic'
    else:
        return 'The person is diabetic'


def main():

    st.title('Diabetes Prediction')

    pregnancies = st.text_input("Number of Pregnancies")

    glucose = st.text_input("Gluecose Level")

    bloodpressure = st.text_input("Blood Pressure Level")

    skinthickness = st.text_input("Enter SkinThickness")

    insulin = st.text_input("Insulin Level")

    bmi = st.text_input("BMI value")

    diabetespedigreefunction = st.text_input("Diabetic Patient Function Value")

    age = st.text_input("Age")


    diagnosis = ''

    if st.button('Give Result'):
        diagnosis = diabetes_prediction([pregnancies, glucose, bloodpressure, skinthickness, insulin, bmi, diabetespedigreefunction, age])

    st.success(diagnosis)


if __name__ == '__main__':
    main()
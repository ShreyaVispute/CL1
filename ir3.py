# Import necessary libraries
import numpy as np
import pandas as pd
from pgmpy.estimators import MaximumLikelihoodEstimator
from pgmpy.models import BayesianModel
from pgmpy.inference import VariableElimination

# Read the heart disease dataset
heartDisease = pd.read_csv('heart.csv')

# Replace missing values with NaN (if any)
heartDisease = heartDisease.replace('?', np.nan)

# Display the first few records of the dataset
print('Sample instances from the dataset are given below:')
print(heartDisease.head())
# Display the attributes and their datatypes
print('\nAttributes and datatypes:')
print(heartDisease.dtypes)
# Model the Bayesian Network with the given attributes
model = BayesianModel([
    ('age', 'target'),
    ('sex', 'target'),
    ('exang', 'target'),
    ('cp', 'target'),
    ('trestbps', 'target'),
    ('chol', 'target'),
    ('fbs', 'target'),
    ('restecg', 'target'),
    ('thalach', 'target'),
    ('oldpeak', 'target'),
    ('slope', 'target'),
    ('ca', 'target'),
    ('thal', 'target')
])
# Learning CPDs using Maximum Likelihood Estimators
print('\nLearning CPD using Maximum likelihood estimators...')
model.fit(heartDisease, estimator=MaximumLikelihoodEstimator)
# Inferencing with Bayesian Network
print('\nInferencing with Bayesian Network:')
HeartDisease_infer = VariableElimination(model)
# Computing the Probability of Heart Disease given evidence 'restecg'
print('\n1. Probability of Heart Disease given evidence= restecg:')
q1 = HeartDisease_infer.query(variables=['target'], evidence={'restecg': 1})
print(q1)
# Computing the Probability of Heart Disease given evidence 'cp' (chest pain type)
print('\n2. Probability of Heart Disease given evidence= cp:')
q2 = HeartDisease_infer.query(variables=['target'], evidence={'cp': 2})
print(q2)
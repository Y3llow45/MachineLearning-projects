# MachineLearning-NeuralNetwork-stuff
Data classification, LLM, ML, other AI projects

## Projects
**Custom Linear Regression model** - Custom linear regression without external libraries (only matplotlib for plotting the data on a graph) <br>
Version 1 <br>
Uses bruteforce to find best model within the given range <br>
TIME: 2mins 25 seconds 500ms <br>
COMBINATIONS CHECKED: 2,508,000 <br>
INIDVIDUAL POINT ERROR CALCULATED: 75,240,000 <br>
UNIQUE WEIGHTS USED: 836 <br>
UNIQUE BIAS USED: 3,000 <br>
<img width="640" height="480" alt="Figure_1" src="https://github.com/user-attachments/assets/f3318b19-6fbc-45db-91f6-0c7c1045cc8f" />

Version 2 <br>
Uses calculated ranges and adjusts both weight and bias according to the mean square error of the previous model

**Digit Recognition** - 6 different AI model trained to recognize hand written digits. Best model is Convolutional Neural Networks trained with enhanced data augmentation and scheduled optimzer.
Accuracy: 98.69% and test score: 9/10

**Cats and Dogs** - Convolutional neural network (CNN) trained on a large dataset (24k images total). <br>
The model uses convolutional layers for feature extraction and dense layers for binary classification.

**Titanic Problem** - A machine learning model trained on a small dataset containing passenger details like age, gender, class, and more.
A preprocessing pipeline handles missing values, encodes categorical features, and scales the data. The tuned RandomForestClassifier achieves 81% accuracy on the test set.

**Linear Regression** - Model that uses linear regression to predict student's test score based on how many hours they studied.

**K-Nearest Neighbors** - Classification algorithm which uses Euclidean distance formula to categorize data into classes.

**Support Vector Machines** - Support Vector classification algorithm.

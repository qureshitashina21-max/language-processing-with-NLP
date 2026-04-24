# Language Processing with NLP

##  Project Overview
This project is a Natural Language Processing (NLP) based application that detects the language of a given text and translates it into English. It uses Machine Learning techniques to classify text into different languages with high accuracy.

##  Features
- Detects multiple languages from input text
- Uses CountVectorizer for text feature extraction
- Uses Multinomial Naive Bayes for classification
- Achieves around 95% accuracy
- Translates detected text into English using Googletrans
- Simple user input system

##  Technologies Used
- Python
- Scikit-learn
- Pandas
- Googletrans
- Google Colab

##  Dataset
The dataset contains text samples in multiple languages such as:
- English
- French
- Tamil
- Swedish
- Estonian
- Thai
and more.

##  How It Works
1. Load dataset using Pandas
2. Check and clean data (null values)
3. Split dataset into training and testing sets
4. Convert text into numerical features using CountVectorizer
5. Train model using Multinomial Naive Bayes
6. Evaluate model accuracy
7. Take user input and predict language
8. Translate text into English

##  Model Performance
The model achieves approximately **95% accuracy** on test data.




##  Future Improvements
- Add more languages
- Use deep learning models (LSTM, CNN)
- Build web app using Streamlit or Flask
- Improve translation accuracy

##  Conclusion
This project demonstrates the power of NLP in solving real-world problems like language detection and translation. It is beginner-friendly and useful for understanding text classification.

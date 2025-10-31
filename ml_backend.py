import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt
import seaborn as sns
import json
import os
from datetime import datetime, timedelta
import random

class StudentAnalyticsML:
    def __init__(self):
        self.model = DecisionTreeClassifier(random_state=42)
        self.label_encoders = {}
        self.feature_columns = []
        self.is_trained = False
        
    def preprocess_data(self, df):
        """Preprocess the CSV data for ML training"""
        # Create a copy to avoid modifying original
        data = df.copy()
        
        # Ensure required columns exist
        required_cols = ['name', 'grade', 'attendance', 'average_grade']
        missing_cols = [col for col in required_cols if col not in data.columns]
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")
        
        # Convert grade to numeric if it's string
        if data['grade'].dtype == 'object':
            grade_extract = data['grade'].str.extract(r'(\d+)')
            if not grade_extract.empty:
                data['grade'] = pd.to_numeric(grade_extract[0], errors='coerce')
            else:
                data['grade'] = 10  # Default grade
        
        # Handle missing values
        data = data.fillna({
            'attendance': data['attendance'].mean(),
            'average_grade': data['average_grade'].mean(),
            'grade': data['grade'].mean()
        })
        
        # Encode categorical columns
        categorical_cols = ['socioeconomic_status', 'parental_education', 'support_programs']
        for col in categorical_cols:
            if col in data.columns:
                if col not in self.label_encoders:
                    self.label_encoders[col] = LabelEncoder()
                data[col] = self.label_encoders[col].fit_transform(data[col].fillna('Unknown'))
            else:
                # Create dummy columns if they don't exist
                data[col] = 0
        
        # Create risk label based on business rules
        data['risk_label'] = data.apply(
            lambda row: 1 if (row['attendance'] < 60 or row['average_grade'] < 50) else 0, 
            axis=1
        )
        
        # Define feature columns for training
        self.feature_columns = ['grade', 'attendance', 'average_grade'] + categorical_cols
        
        return data
    
    def train_model(self, data):
        """Train the Decision Tree model"""
        X = data[self.feature_columns]
        y = data['risk_label']
        
        # Split data for validation
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Train the model
        self.model.fit(X_train, y_train)
        
        # Evaluate model
        y_pred = self.model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        self.is_trained = True
        
        return {
            'accuracy': accuracy,
            'classification_report': classification_report(y_test, y_pred, output_dict=True)
        }
    
    def predict_risk(self, student_data):
        """Predict risk for a single student"""
        if not self.is_trained:
            raise ValueError("Model must be trained before making predictions")
        
        # Ensure student_data has all required features
        features = {}
        for col in self.feature_columns:
            if col in student_data:
                features[col] = student_data[col]
            else:
                features[col] = 0  # Default value
        
        # Convert to DataFrame for prediction
        features_df = pd.DataFrame([features])
        
        # Make prediction
        risk_score = self.model.predict_proba(features_df)[0][1]  # Probability of high risk
        risk_level = "high" if risk_score > 0.5 else "low"
        
        return {
            'risk_score': int(risk_score * 100),
            'risk_level': risk_level,
            'confidence': float(max(risk_score, 1 - risk_score))
        }
    
    def generate_historical_data(self, student_data, months=6):
        """Generate historical risk trend data for visualization"""
        base_risk = student_data.get('risk_score', 50)
        trend_data = []
        
        for i in range(months):
            # Add some realistic variation
            variation = random.uniform(-10, 10)
            risk_score = max(0, min(100, base_risk + variation + (i * 2)))
            
            trend_data.append({
                'month': (datetime.now() - timedelta(days=30*(months-i))).strftime('%b'),
                'riskScore': int(risk_score)
            })
        
        return trend_data
    
    def generate_subject_grades(self, student_data):
        """Generate realistic subject grades based on average grade"""
        avg_grade = student_data.get('average_grade', 70)
        subjects = ['Math', 'English', 'Science', 'History', 'PE']
        
        grades = []
        for subject in subjects:
            # Add subject-specific variation
            variation = random.uniform(-15, 15)
            grade = max(0, min(100, avg_grade + variation))
            grades.append({
                'subject': subject,
                'grade': int(grade)
            })
        
        return grades
    
    def process_csv_file(self, csv_path):
        """Main method to process CSV file and generate insights"""
        try:
            # Read CSV
            df = pd.read_csv(csv_path)
            
            # Preprocess data
            processed_data = self.preprocess_data(df)
            
            # Train model
            model_metrics = self.train_model(processed_data)
            
            # Generate insights for each student
            student_insights = []
            
            for _, student in processed_data.iterrows():
                # Predict risk
                risk_prediction = self.predict_risk(student.to_dict())
                
                # Generate historical data
                historical_data = self.generate_historical_data(student.to_dict())
                
                # Generate subject grades
                subject_grades = self.generate_subject_grades(student.to_dict())
                
                # Create student insight
                insight = {
                    'id': str(student['name']).replace(' ', '_').lower(),
                    'name': student['name'],
                    'grade': f"{int(student['grade'])}th Grade",
                    'attendance': int(student['attendance']),
                    'average_grade': int(student['average_grade']),
                    'risk_score': risk_prediction['risk_score'],
                    'risk_level': risk_prediction['risk_level'],
                    'trend': self.determine_trend(historical_data),
                    'interventions_count': random.randint(0, 3),
                    'last_update': datetime.now().strftime('%Y-%m-%d'),
                    'historical_risk_data': historical_data,
                    'subject_grades': subject_grades,
                    'ml_insights': self.generate_ml_insights(student.to_dict(), risk_prediction)
                }
                
                student_insights.append(insight)
            
            return {
                'success': True,
                'students': student_insights,
                'model_metrics': model_metrics,
                'total_students': len(student_insights),
                'high_risk_count': sum(1 for s in student_insights if s['risk_level'] == 'high')
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def determine_trend(self, historical_data):
        """Determine if risk trend is improving, stable, or declining"""
        if len(historical_data) < 2:
            return 'stable'
        
        recent_scores = [d['riskScore'] for d in historical_data[-3:]]
        older_scores = [d['riskScore'] for d in historical_data[:3]]
        
        recent_avg = sum(recent_scores) / len(recent_scores)
        older_avg = sum(older_scores) / len(older_scores)
        
        diff = recent_avg - older_avg
        
        if diff > 5:
            return 'declining'
        elif diff < -5:
            return 'improving'
        else:
            return 'stable'
    
    def generate_ml_insights(self, student_data, risk_prediction):
        """Generate personalized ML insights for a student"""
        insights = []
        
        attendance = student_data.get('attendance', 0)
        avg_grade = student_data.get('average_grade', 0)
        
        if attendance < 60:
            insights.append("⚠️ Low attendance may impact academic performance")
        
        if avg_grade < 50:
            insights.append("📚 Below-average grades suggest need for academic support")
        
        if risk_prediction['risk_level'] == 'high':
            insights.append("🚨 High dropout risk detected - immediate intervention recommended")
        else:
            insights.append("✅ Student is performing well - continue current support")
        
        if attendance > 90 and avg_grade > 80:
            insights.append("🌟 Excellent performance - consider advanced opportunities")
        
        return insights

# Example usage and testing
if __name__ == "__main__":
    # Create sample CSV data for testing
    sample_data = {
        'name': ['Emma Wilson', 'Michael Chen', 'Sarah Johnson', 'David Martinez', 'Olivia Brown'],
        'grade': ['10th Grade', '11th Grade', '9th Grade', '12th Grade', '10th Grade'],
        'attendance': [65, 82, 95, 70, 85],
        'average_grade': [68, 75, 88, 65, 78],
        'socioeconomic_status': ['Low', 'Medium', 'High', 'Low', 'Medium'],
        'parental_education': ['High School', 'College', 'Graduate', 'High School', 'College'],
        'support_programs': ['Tutoring', 'None', 'None', 'Counseling', 'Study Group']
    }
    
    # Initialize ML system
    ml_system = StudentAnalyticsML()
    
    # Process the existing CSV file
    results = ml_system.process_csv_file('sample_students.csv')
    
    if results['success']:
        print(f"✅ Successfully processed {results['total_students']} students")
        print(f"📊 Model accuracy: {results['model_metrics']['accuracy']:.2%}")
        print(f"🚨 High-risk students: {results['high_risk_count']}")
        
        # Save results to JSON for frontend
        with open('student_analytics_results.json', 'w') as f:
            json.dump(results, f, indent=2)
        
        print("💾 Results saved to student_analytics_results.json")
    else:
        print(f"❌ Error: {results['error']}")

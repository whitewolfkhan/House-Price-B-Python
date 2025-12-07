import os
import numpy as np
import pandas as pd
import joblib
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from translations import translations

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Required for session

# Load the trained model
model_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(model_dir, 'house_price_model.pkl')

try:
    model, scaler = joblib.load(model_path)
    model_loaded = True
except FileNotFoundError:
    model_loaded = False
    print("Model not found. Please run model_training.py first.")

# Detailed areas in Dhaka with rent multipliers
dhaka_areas = [
    # Lower Income/Poor Areas
    'Mirpur (Basic)', 'Jurain', 'Kamrangirchar', 'Mohammadpur (Basic)', 
    'Badda (Outskirts)', 'Tejgaon Slums',
    
    # Middle Income Areas
    'Dhanmondi', 'Mohakhali', 'Wari', 'Paltan', 'Shantinagar',
    'Uttara (Older)', 'Mirpur (Newer)', 'Bashundhara (Older)', 'Rampura', 'Banasree',
    
    # Upper-Middle to Rich Areas
    'Gulshan', 'Banani', 'Baridhara', 'Bashundhara R/A',
    'Dhanmondi (Prime)', 'Uttara (Sector 1-4)', 'Badda (Gulshan-facing)',
    
    # Other Major Cities
    'Chittagong', 'Sylhet', 'Khulna', 'Rajshahi', 'Barisal', 'Rangpur', 'Mymensingh'
]

@app.before_request
def before_request():
    # Set default language if not in session
    if 'language' not in session:
        session['language'] = 'en'

@app.route('/set_language/<language>')
def set_language(language):
    if language in ['en', 'bn']:
        session['language'] = language
        session.permanent = True  # Make the session permanent
    # Redirect to the referring page or home if no referrer
    return redirect(request.referrer or url_for('home'))

def get_text(key):
    """Get translation text based on current language"""
    lang = session.get('language', 'en')
    return translations[lang].get(key, key)

@app.route('/')
def home():
    """Render the home page"""
    return render_template('index.html', 
                          model_loaded=model_loaded, 
                          dhaka_areas=dhaka_areas,
                          get_text=get_text)

@app.route('/about')
def about():
    """Render the about page"""
    return render_template('about.html', get_text=get_text)

@app.route('/predict', methods=['POST'])
def predict():
    """Handle prediction requests"""
    if not model_loaded:
        return jsonify({'error': get_text('error'), 'message': 'Model not loaded. Please train the model first.'})
    
    try:
        # Get form data
        median_income = float(request.form.get('median_income'))
        house_age = float(request.form.get('house_age'))
        area_size = float(request.form.get('area_size'))
        bedrooms = float(request.form.get('bedrooms'))
        bathrooms = float(request.form.get('bathrooms'))
        floor = float(request.form.get('floor'))
        location = dhaka_areas.index(request.form.get('location'))
        furnished = float(request.form.get('furnished', 0))
        generator = float(request.form.get('generator', 0))
        security = float(request.form.get('security', 0))
        lift = float(request.form.get('lift', 0))
        gym = float(request.form.get('gym', 0))
        property_type = float(request.form.get('property_type', 1))
        
        # Create input array
        input_data = np.array([[
            median_income, house_age, area_size, bedrooms, bathrooms,
            floor, location, furnished, generator, security,
            lift, gym, property_type
        ]])
        
        # Scale the input data
        input_data_scaled = scaler.transform(input_data)
        
        # Make prediction
        prediction = model.predict(input_data_scaled)[0]
        
        # Ensure prediction is within realistic range
        prediction = max(3000, prediction)  # Minimum rent of 3,000 BDT
        
        # Cap maximum rent based on location
        location_name = dhaka_areas[int(location)]
        if location_name in ['Gulshan', 'Banani', 'Baridhara', 'Bashundhara R/A']:
            prediction = min(prediction, 200000)  # Max 200,000 for prime areas
        elif 'Dhaka' in location_name:
            prediction = min(prediction, 80000)   # Max 80,000 for other Dhaka areas
        else:
            prediction = min(prediction, 40000)   # Max 40,000 for other cities
        
        # Format the rent
        if session.get('language') == 'bn':
            # Bangla number formatting
            rent_str = f"৳{prediction:,.0f}"
        else:
            rent_str = f"৳{prediction:,.0f}"
        
        # Return the prediction
        return jsonify({
            'prediction': rent_str,
            'status': 'success'
        })
    
    except Exception as e:
        return jsonify({
            'error': get_text('error'),
            'message': str(e),
            'status': 'error'
        })

if __name__ == '__main__':
    app.run(debug=True)
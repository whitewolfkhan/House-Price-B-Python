import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler
import joblib
import os

def generate_bangladesh_housing_data(n_samples=1000):
    """
    Generate synthetic Bangladesh housing data with realistic rent prices (3,000-200,000+ BDT)
    """
    np.random.seed(42)
    
    # Detailed areas in Dhaka with rent multipliers
    dhaka_areas = {
        # Lower Income/Poor Areas
        'Mirpur (Basic)': 1.0, 'Jurain': 0.9, 'Kamrangirchar': 0.8, 
        'Mohammadpur (Basic)': 1.0, 'Badda (Outskirts)': 0.7, 'Tejgaon Slums': 0.6,
        
        # Middle Income Areas
        'Dhanmondi': 2.5, 'Mohakhali': 2.4, 'Wari': 2.2, 'Paltan': 2.1,
        'Shantinagar': 2.0, 'Uttara (Older)': 1.9, 'Mirpur (Newer)': 1.8,
        'Bashundhara (Older)': 2.1, 'Rampura': 1.7, 'Banasree': 1.8,
        
        # Upper-Middle to Rich Areas
        'Gulshan': 4.0, 'Banani': 3.8, 'Baridhara': 3.7,
        'Bashundhara R/A': 3.9, 'Dhanmondi (Prime)': 3.2, 'Uttara (Sector 1-4)': 3.0,
        'Badda (Gulshan-facing)': 3.1,
        
        # Other Major Cities
        'Chittagong': 1.5, 'Sylhet': 1.3, 'Khulna': 1.2,
        'Rajshahi': 1.1, 'Barisal': 0.9, 'Rangpur': 0.8, 'Mymensingh': 0.85
    }
    
    data = []
    for _ in range(n_samples):
        # Generate features
        location = np.random.choice(list(dhaka_areas.keys()))
        location_multiplier = dhaka_areas[location]
        
        # Income level affects rent range
        income_level = np.random.choice(['low', 'medium', 'high', 'luxury'], p=[0.3, 0.4, 0.2, 0.1])
        
        if income_level == 'low':
            median_income = np.random.normal(12000, 5000)  # Lower income
            house_age = np.random.randint(5, 30)         # Older buildings
            area_size = np.random.uniform(0.3, 1.5)       # Very small units
            bedrooms = np.random.randint(1, 2)             # 1 room or shared
            bathrooms = np.random.randint(0, 1)             # Shared bathroom
            floor = np.random.randint(1, 4)               # Lower floors
            furnished = 0                                   # Unfurnished
            generator = 0                                   # No generator
            security = 0                                     # No security
            lift = 0                                         # No lift
            gym = 0                                           # No gym
            base_rent = 3000                            # Base rent for low income
            property_type = 0  # 0 = basic room/shared space
            
        elif income_level == 'medium':
            median_income = np.random.normal(30000, 10000)  # Middle income
            house_age = np.random.randint(0, 20)          # Newer buildings
            area_size = np.random.uniform(1, 3)           # Small to medium units
            bedrooms = np.random.randint(1, 3)             # 1-3 rooms
            bathrooms = np.random.randint(1, 2)             # 1-2 bathrooms
            floor = np.random.randint(1, 10)              # Mid floors
            furnished = np.random.randint(0, 1)             # May be furnished
            generator = np.random.randint(0, 1)            # May have generator
            security = np.random.randint(0, 1)              # May have security
            lift = np.random.randint(0, 1)                 # May have lift
            gym = 0                                           # No gym
            base_rent = 12000                           # Base rent for middle income
            property_type = 1  # 1 = apartment
            
        elif income_level == 'high':
            median_income = np.random.normal(60000, 20000)  # Upper-middle income
            house_age = np.random.randint(0, 15)          # Newer buildings
            area_size = np.random.uniform(2, 5)           # Medium to large units
            bedrooms = np.random.randint(2, 4)             # 2-4 rooms
            bathrooms = np.random.randint(1, 3)             # 1-3 bathrooms
            floor = np.random.randint(1, 15)              # Higher floors
            furnished = np.random.randint(0, 1)             # Likely furnished
            generator = np.random.randint(0, 1)            # Likely has generator
            security = np.random.randint(0, 1)              # Likely has security
            lift = np.random.randint(0, 1)                 # May have lift
            gym = np.random.randint(0, 1)                   # May have gym
            base_rent = 40000                           # Base rent for high income
            property_type = 1  # 1 = apartment
            
        else:  # luxury
            median_income = np.random.normal(120000, 30000)  # High income
            house_age = np.random.randint(0, 10)          # Newest buildings
            area_size = np.random.uniform(3, 8)           # Large units
            bedrooms = np.random.randint(3, 5)             # 3-5 rooms
            bathrooms = np.random.randint(2, 4)             # 2-4 bathrooms
            floor = np.random.randint(1, 20)              # Higher floors
            furnished = 1                                     # Furnished
            generator = 1                                     # Has generator
            security = 1                                       # Has security
            lift = 1                                             # Has lift
            gym = np.random.randint(0, 1)                   # May have gym
            base_rent = 60000                           # Base rent for luxury
            property_type = 1  # 1 = apartment
        
        # Rent calculation (adjusted for realistic rent prices)
        rent = (
            base_rent * location_multiplier +
            (median_income / 100) * 8 +      # Income factor
            area_size * 3000 +                # Area factor
            bedrooms * 3000 +                 # Bedroom factor
            bathrooms * 2000 +                 # Bathroom factor
            floor * 200 +                     # Floor factor
            furnished * 5000 +                 # Furnished factor
            generator * 3000 +                 # Generator factor
            security * 2500 +                  # Security factor
            lift * 4000 +                       # Lift factor
            gym * 5000 +                        # Gym factor
            (property_type * 2000)              # Apartment vs room factor
        )
        
        # Add some noise
        rent += np.random.normal(0, 3000)
        
        # Ensure rent is within realistic range
        rent = max(3000, rent)  # Minimum rent of 3,000 BDT
        
        # Cap maximum rent based on location
        if location in ['Gulshan', 'Banani', 'Baridhara', 'Bashundhara R/A']:
            rent = min(rent, 200000)  # Max 200,000 for prime areas
        elif 'Dhaka' in location:
            rent = min(rent, 80000)   # Max 80,000 for other Dhaka areas
        else:
            rent = min(rent, 40000)   # Max 40,000 for other cities
        
        data.append([
            median_income, house_age, area_size, bedrooms, bathrooms,
            floor, list(dhaka_areas.keys()).index(location), furnished, generator, security,
            lift, gym, property_type, rent
        ])
    
    # Create DataFrame
    columns = [
        'MedianIncome', 'HouseAge', 'AreaSize', 'Bedrooms', 'Bathrooms',
        'Floor', 'Location', 'Furnished', 'Generator', 'Security',
        'Lift', 'Gym', 'PropertyType', 'Rent'
    ]
    df = pd.DataFrame(data, columns=columns)
    
    return df

def train_model():
    """
    Train a house rent prediction model using Bangladesh housing data
    """
    # Generate synthetic data
    df = generate_bangladesh_housing_data()
    
    # Split features and target
    X = df.drop('Rent', axis=1)
    y = df['Rent']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train a Random Forest model
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train_scaled, y_train)
    
    # Evaluate model
    y_pred = model.predict(X_test_scaled)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print(f"Model trained successfully!")
    print(f"Mean Squared Error: {mse:.2f}")
    print(f"R² Score: {r2:.2f}")
    print(f"Average predicted rent: {np.mean(y_pred):.2f} BDT")
    print(f"Min predicted rent: {np.min(y_pred):.2f} BDT")
    print(f"Max predicted rent: {np.max(y_pred):.2f} BDT")
    
    # Save model and scaler
    model_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(model_dir, 'house_price_model.pkl')
    scaler_path = os.path.join(model_dir, 'scaler.pkl')
    
    joblib.dump((model, scaler), model_path)
    print(f"Model saved to {model_path}")
    
    return model, scaler

if __name__ == "__main__":
    train_model()
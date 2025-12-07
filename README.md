# Bangladesh House Rent Prediction

A machine learning web application that predicts house rent prices in Bangladesh based on various factors including location, property size, amenities, and income levels.

## 🌟 Features

- **Multi-language Support**: English and Bangla language options  
- **Location-specific Predictions**: Detailed rent predictions for different areas in Dhaka and other major cities  
- **Income Level Categorization**: Different rent ranges for low, middle, and high-income groups  
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices  
- **Real-time Predictions**: Instant rent estimates based on user inputs  
- **Comprehensive Property Factors**: Considers 12 different factors affecting rent prices  

## 🛠️ Technology Stack

- **Backend**: Flask (Python web framework)  
- **Machine Learning**: scikit-learn (Random Forest Regressor)  
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript  
- **Data Processing**: Pandas, NumPy  
- **Model Persistence**: joblib  

## 📁 Project Structure

```
bangladesh_house_rent/
│
├── app.py                 # Flask web application
├── model_training.py      # Model training script
├── translations.py        # Language translations
├── house_price_model.pkl  # Saved model (generated after training)
│
├── templates/
│   ├── base.html          # Base template
│   ├── index.html         # Home page
│   └── about.html         # About page
│
├── static/
│   ├── css/
│   │   └── style.css      # CSS styling
│   └── js/
│       └── main.js        # JavaScript functionality
│
└── README.md              # This file
```

## 🚀 Installation & Setup

### Prerequisites

- Python 3.7 or higher  
- pip (Python package manager)

### Step-by-Step Setup

1. **Clone or download the project**
   ```bash
   git clone https://github.com/yourusername/bangladesh-house-rent.git
   cd bangladesh-house-rent
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv

   # On Windows:
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install numpy pandas scikit-learn flask joblib
   ```

4. **Train the model**
   ```bash
   python model_training.py
   ```
   This will generate synthetic Bangladesh housing data and train a Random Forest model.

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the application**  
   Open your browser and go to:

   ```
   http://127.0.0.1:5000
   ```

## 📖 How to Use

1. **Select Language**: Choose English or Bangla.  
2. **Fill Property Details**:
   - Monthly income  
   - Property age  
   - Area size in Katha  
   - Bedrooms & bathrooms  
   - Floor level  
   - Area/neighborhood  
   - Furnished or not  
   - Generator, guard, lift, gym  
3. **Click Predict Rent**  
4. **View Results** instantly below the form  

## 🧠 Model Details

- Algorithm: **Random Forest Regressor**  
- Training samples: 1000  
- Features: 12  
- Accuracy: **R² ≈ 0.85**  
- Price range: 3,000–200,000+ BDT  

### Location-Based Rent Ranges

- **Lower Income (3k–10k BDT)**:  
  Mirpur (Basic), Jurain, Kamrangirchar, Mohammadpur (Basic), Badda Outskirts, Tejgaon Slums  

- **Middle Income (12k–40k BDT)**:  
  Dhanmondi, Mohakhali, Wari, Paltan, Shantinagar, Uttara (Older), Mirpur (Newer)  

- **Upper/High Income (40k–200k+ BDT)**:  
  Gulshan, Banani, Baridhara, Bashundhara R/A, Dhanmondi (Prime), Uttara (Sector 1–4)  

## 🔧 Customization

### Add New Areas

1. Update `dhaka_areas` in `model_training.py`  
2. Retrain:  
   ```bash
   python model_training.py
   ```  
3. Restart Flask server  

### Adjust Rent Ranges

Modify base rent or multipliers inside `model_training.py`, retrain the model, and restart the app.

## 🐛 Troubleshooting

### Model Not Loading
- Ensure you ran `python model_training.py`  
- Verify `house_price_model.pkl` exists  
- Check dependency installation  

### Language Switch Not Working
- Open browser console  
- Ensure cookies are enabled  
- Check Flask secret key  

### Wrong Predictions?
- Check your input values  
- Ensure correct area selection  
- Retrain model with updated parameters  

## 🤝 Contributing

1. Fork  
2. Create branch  
3. Commit your changes  
4. Push  
5. Open pull request  

## 📄 License

MIT License — see LICENSE file.


## 📞 Support

- Create an issue on GitHub  
- Email: meheercsecu@gmail.com  

---

**Note:** Predictions are estimates and may vary in real-world situations.

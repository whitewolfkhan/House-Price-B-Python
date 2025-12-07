# Translation dictionary for English and Bangla
translations = {
    'en': {
        'title': 'Bangladesh House Rent Prediction',
        'home': 'Home',
        'about': 'About',
        'language': 'Language',
        'predict_price': 'Predict Rent',
        'median_income': 'Median Monthly Income (BDT)',
        'house_age': 'House Age (years)',
        'area_size': 'Area Size (Katha)',
        'bedrooms': 'Number of Bedrooms',
        'bathrooms': 'Number of Bathrooms',
        'floor': 'Floor Level',
        'location': 'Location (Area)',
        'property_type': 'Property Type',
        'furnished': 'Furnished (0=No, 1=Yes)',
        'generator': 'Generator (0=No, 1=Yes)',
        'security': 'Security Guard (0=No, 1=Yes)',
        'lift': 'Lift/Elevator (0=No, 1=Yes)',
        'gym': 'Gym/Fitness (0=No, 1=Yes)',
        'predicted_price': 'Predicted House Rent',
        'predicted_title': 'Predicted Monthly Rent',
        'about_title': 'About This Application',
        'about_content': '''
        <h4>How to Use This Application</h4>
        <ol>
            <li>Select your preferred language (English/Bangla) from the top menu</li>
            <li>Fill in all the required fields with accurate information about the property</li>
            <li>Click the "Predict Rent" button to get an estimated monthly rent</li>
            <li>The prediction will appear below the form</li>
        </ol>
        
        <h4>Dhaka Rent Market Overview</h4>
        <p>Rent prices in Dhaka vary drastically based on location and amenities:</p>
        <ul>
            <li><strong>Lower-Income/Poor (Basic Rooms/Shared Spaces):</strong> 3,000-10,000 BDT for a small room, shared bathroom/kitchen, or a basic single-room unit in areas like Mirpur (specific pockets), Jurain, Kamrangirchar, parts of Mohammadpur, Badda (outskirts), Tejgaon slums.</li>
            <li><strong>Middle-Income (Apartments/Decent Living):</strong> 12,000-40,000+ BDT for 1-3 bedroom apartments in areas like Dhanmondi, Mohakhali, Wari, Paltan, Shantinagar, Uttara (older blocks), Mirpur (newer blocks), Bashundhara (older sections), Rampura, Banasree.</li>
            <li><strong>Upper-Middle to Rich (Premium Apartments/Luxury Homes):</strong> 40,000-100,000+ BDT (even 200k+) for larger, modern apartments with amenities in areas like Gulshan, Banani, Baridhara, Bashundhara R/A (posh blocks), Dhanmondi (prime), Uttara (Sector 1-4), Badda (Gulshan-facing).</li>
        </ul>
        
        <h4>Features Used for Prediction</h4>
        <ul>
            <li><strong>Median Income:</strong> Average monthly income in the area (in BDT)</li>
            <li><strong>House Age:</strong> Age of the property in years</li>
            <li><strong>Area Size:</strong> Size of the property in Katha (1 Katha ≈ 720 sq ft)</li>
            <li><strong>Bedrooms:</strong> Number of bedrooms in the property</li>
            <li><strong>Bathrooms:</strong> Number of bathrooms in the property</li>
            <li><strong>Floor Level:</strong> Which floor the property is located on</li>
            <li><strong>Location:</strong> Specific area within cities (prime areas have higher rents)</li>
            <li><strong>Property Type:</strong> Basic room/shared space vs. apartment</li>
            <li><strong>Furnished:</strong> Whether the property is furnished</li>
            <li><strong>Generator:</strong> Whether there's a backup generator</li>
            <li><strong>Security:</strong> Whether there's a security guard</li>
            <li><strong>Lift/Elevator:</strong> Whether the building has a lift</li>
            <li><strong>Gym/Fitness:</strong> Whether there's a gym or fitness center</li>
        </ul>
        
        <h4>About the Model</h4>
        <p>This application uses a Random Forest Regressor model trained on simulated Bangladesh housing data. The model considers various factors that influence property rents in Bangladesh, with special emphasis on location and amenities.</p>
        
        <h4>Note</h4>
        <p>The predicted rent is an estimate based on the provided data. Actual rents may vary based on market conditions, negotiation, and other factors not included in this model. Rent prices in Dhaka range from ৳3,000 to over ৳200,000 per month depending on location and amenities.</p>
        ''',
        'loading': 'Loading...',
        'error': 'Error',
        'required_field': 'This field is required',
        'invalid_number': 'Please enter a valid number',
        'select_option': 'Select an option',
        'basic_room': 'Basic Room/Shared Space',
        'apartment': 'Apartment'
    },
    'bn': {
        'title': 'বাংলাদেশ বাড়ি ভাড়া পূর্বাভাস',
        'home': 'হোম',
        'about': 'সম্পর্কে',
        'language': 'ভাষা',
        'predict_price': 'ভাড়া পূর্বাভাস করুন',
        'median_income': 'গড় মাসিক আয় (টাকা)',
        'house_age': 'বাড়ির বয়স (বছর)',
        'area_size': 'এলাকার আকার (কাঠা)',
        'bedrooms': 'শয়নকক্ষের সংখ্যা',
        'bathrooms': 'গোসলখানার সংখ্যা',
        'floor': 'তলা',
        'location': 'অবস্থান (এলাকা)',
        'property_type': 'সম্পত্তির ধরন',
        'furnished': 'আসবাবপট্টি (০=না, ১=হ্যাঁ)',
        'generator': 'জেনারেটর (০=না, ১=হ্যাঁ)',
        'security': 'নিরাপত্তা রক্ষী (০=না, ১=হ্যাঁ)',
        'lift': 'লিফট/এলিভেটর (০=না, ১=হ্যাঁ)',
        'gym': 'জিম/ফিটনেস (০=না, ১=হ্যাঁ)',
        'predicted_price': 'পূর্বাভাসিত বাড়ি ভাড়া',
        'predicted_title': 'পূর্বাভাসিত মাসিক ভাড়া',
        'about_title': 'এই অ্যাপ্লিকেশন সম্পর্কে',
        'about_content': '''
        <h4>কিভাবে এই অ্যাপ্লিকেশনটি ব্যবহার করবেন</h4>
        <ol>
            <li>উপরের মেনু থেকে আপনার পছন্দের ভাষা (ইংরেজি/বাংলা) নির্বাচন করুন</li>
            <li>সম্পত্তি সম্পর্কে সঠিক তথ্য দিয়ে সমস্ত প্রয়োজনীয় ক্ষেত্র পূরণ করুন</li>
            <li>আনুমানিক মাসিক ভাড়া পেতে "ভাড়া পূর্বাভাস করুন" বোতামে ক্লিক করুন</li>
            <li>পূর্বাভাসটি ফর্মের নীচে প্রদর্শিত হবে</li>
        </ol>
        
        <h4>ঢাকা ভাড়া বাজারের ওভারভিউ</h4>
        <p>ঢাকায় ভাড়া মূল্য অবস্থান এবং সুবিধার উপর ভিত্তি করে ড্রাস্টিকভাবে পরিবর্তিত হয়:</p>
        <ul>
            <li><strong>নিম্ন-আয়/দরিদ্র (মৌলিক কক্ষ/ভাগ করা স্থান):</strong> মিরপুর (নির্দিষ্ট অংশ), জুরাইন, কামরাঙগীরচর, মোহাম্মদপুর (মৌলিক), বাড্ডা (শহরতলী), তেজগাঁও স্লামে এলাকায় ছোট কক্ষ, ভাগ করা বাথরুম/রান্নাঘর, বা মৌলিক এককক্ষের ইউনিটের জন্য ৩,০০০-১০,০০০ টাকা।</li>
            <li><strong>মধ্যম-আয় (অ্যাপার্টমেন্ট/ভালো বসবাস):</strong> ধানমন্ডি, মোহাখালি, ওয়ারি, পালতান, শান্তিনগর, উত্তরা (পুরানো ব্লক), মিরপুর (নতুন ব্লক), বশুন্ধারা (পুরানো অংশ), রামপুরা, বানশ্রী এলাকায় ১-৩ বেডরুমের অ্যাপার্টমেন্টের জন্য ১২,০০০-৪০,০০০+ টাকা।</li>
            <li><strong>উচ্চ-মধ্যম থেকে ধনী (প্রিমিয়াম অ্যাপার্টমেন্ট/বিলাসবতি বাড়ি):</strong> গুলশান, বানানী, বারিধারা, বশুন্ধারা আর/এ (পশ ব্লক), ধানমন্ডি (প্রধান), উত্তরা (সেক্টর ১-৪), বাড্ডা (গুলশান-মুখী) এলাকায় বড়, আধুনিক, সুবিধাসম্পন্ন ৩-৪ বেডরুমের অ্যাপার্টমেন্টের জন্য ৪০,০০০-১০০,০০০+ টাকা (এমনকি ২০০ক+)।</li>
        </ul>
        
        <h4>পূর্বাভাসের জন্য ব্যবহৃত বৈশিষ্ট্য</h4>
        <ul>
            <li><strong>গড় আয়:</strong> এলাকায় গড় মাসিক আয় (টাকায়)</li>
            <li><strong>বাড়ির বয়স:</strong> সম্পত্তির বয়স বছরে</li>
            <li><strong>এলাকার আকার:</strong> কাঠায় সম্পত্তির আকার (১ কাঠা ≈ ৭২০ বর্গফুট)</li>
            <li><strong>শয়নকক্ষ:</strong> সম্পত্তিতে শয়নকক্ষের সংখ্যা</li>
            <li><strong>গোসলখানা:</strong> সম্পত্তিতে গোসলখানার সংখ্যা</li>
            <li><strong>তলা:</strong> সম্পত্তিটি কোন তলায় অবস্থিত</li>
            <li><strong>অবস্থান:</strong> শহরের মধ্যে নির্দিষ্ট এলাকা (প্রধান এলাকায় ভাড়া বেশি)</li>
            <li><strong>সম্পত্তির ধরন:</strong> মৌলিক কক্ষ/ভাগ করা স্থান বনাম অ্যাপার্টমেন্ট</li>
            <li><strong>আসবাবপট্টি:</strong> সম্পত্তিতে আসবাবপট্টি আছে কিনা</li>
            <li><strong>জেনারেটর:</strong> ব্যাকআপ জেনারেটর আছে কিনা</li>
            <li><strong>নিরাপত্তা:</strong> নিরাপত্তা রক্ষী আছে কিনা</li>
            <li><strong>লিফট/এলিভেটর:</strong> বিল্ডিংয় লিফট আছে কিনা</li>
            <li><strong>জিম/ফিটনেস:</strong> জিম বা ফিটনেস সেন্টার আছে কিনা</li>
        </ul>
        
        <h4>মডেল সম্পর্কে</h4>
        <p>এই অ্যাপ্লিকেশনটি সিমুলেটেড বাংলাদেশ হাউজিং ডেটাতে প্রশিক্ষিত একটি র্যান্ডম ফরেস্ট রিগ্রেসর মডেল ব্যবহার করে। মডেলটি বাংলাদেশে সম্পত্তির ভাড়াকে প্রভাবিত করে এমন বিভিন্ন কারণ বিবেচনা করে, বিশেষ করে অবস্থান এবং সুবিধার উপর জোর দেয়।</p>
        
        <h4>নোট</h4>
        <p>পূর্বাভাসিত ভাড়াটি প্রদত্ত ডেটার উপর ভিত্তি করে একটি আনুমানিক মূল্য। বাজারের অবস্থা, আলোচনা এবং এই মডেলে অন্তর্ভুক্ত নয় এমন অন্যান্য কারণগুলির উপর নির্ভর করে প্রকৃত ভাড়া পরিবর্তিত হতে পারে। ঢাকায় ভাড়া মূল্য ৳৩,০০০ থেকে ৳২০০,০০০+ পর্যন্ত হয় অবস্থান এবং সুবিধার উপর নির্ভর করে।</p>
        ''',
        'loading': 'লোড হচ্ছে...',
        'error': 'ত্রুটি',
        'required_field': 'এই ক্ষেত্রটি প্রয়োজনীয়',
        'invalid_number': 'অনুগ্রহ করে একটি বৈধ সংখ্যা লিখুন',
        'select_option': 'একটি বিকল্প নির্বাচন করুন',
        'basic_room': 'মৌলিক কক্ষ/ভাগ করা স্থান',
        'apartment': 'অ্যাপার্টমেন্ট'
    }
}
import streamlit as st
import pandas as pd

# ١. ڕێکخستنی سەرەتایی پەڕە (فول سکرین و ئایکۆن)
st.set_page_config(page_title="سیستەمی لەشجوانی من", page_icon="💪", layout="wide")

# ٢. ستایلی CSS بۆ ڕووکارێکی زۆر جوان، فۆنتی ڕووداو، و گونجاندن لەگەڵ زمانی کوردی (RTL)
st.markdown("""
    <style>
    /* هێنانە ناوەوەی فۆنتی ڕووداو لە ئینتەرنێتەوە (گەڕانەوە بۆ فۆنتەکانی تر ئەگەر ئینتەرنێت نەبوو) */
    @font-face {
        font-family: 'RudawRegular';
        src: url('https://cdn.rudaw.net/rudaw/fonts/RudawRegular.ttf') format('truetype');
        font-weight: normal;
        font-style: normal;
    }
    
    /* جێبەجێکردنی فۆنتەکە بەسەر تەواوی پەیجەکەدا و گۆڕینی ئاراستە بۆ لای ڕاست */
    html, body, [class*="css"], [class*="st-"], .stMarkdown, .stTabs, div, p, h1, h2, h3, h4, h5, h6, span, label {
        font-family: 'RudawRegular', 'Tahoma', 'Arial', sans-serif !important;
        direction: rtl !important;
        text-align: right !important;
    }

    /* دڵنیابوونەوە لەوەی بلۆکە سەرەکییەکان بەتەواوی لە لای ڕاستن */
    .block-container {
        direction: rtl !important;
        text-align: right !important;
    }

    /* ڕێکخستنەوەی نووسینی ناو پێوەرەکان (Metrics) بۆ لای ڕاست */
    div[data-testid="stMetricLabel"], div[data-testid="stMetricValue"], div[data-testid="stMetricDelta"] {
        text-align: right !important;
        width: 100%;
        display: block;
    }

    /* دیزاینی تابەکان (بەشەکانی سەرەوە) */
    .stTabs [data-baseweb="tab-list"] {
        display: flex;
        justify-content: center;
        background-color: #1E1E1E;
        padding: 10px;
        border-radius: 12px;
        gap: 10px;
        direction: rtl; /* دڵنیابوونەوە کە لیستەکەش لە ڕاستەوە بۆ چەپە */
    }
    .stTabs [data-baseweb="tab"] {
        font-size: 18px;
        font-weight: bold;
        color: #d1d1d1;
        padding: 12px 25px;
        border-radius: 8px;
        transition: 0.3s;
    }
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #333333;
        color: white;
    }
    .stTabs [aria-selected="true"] {
        background-color: #E50914 !important; 
        color: white !important;
        box-shadow: 0px 4px 10px rgba(229, 9, 20, 0.5);
    }

    /* دیزاینی کارتەکانی داتا (Metrics) */
    div[data-testid="metric-container"] {
        background: linear-gradient(135deg, #2b2b2b, #1a1a1a);
        padding: 20px;
        border-radius: 15px;
        border-left: 4px solid #E50914; /* لەبەر ئەوەی عەرەبییە هێڵەکە دەخەینە لای چەپ */
        border-right: none;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    
    /* ڕێکخستنی Selectbox بۆ لای ڕاست */
    .stSelectbox label {
        text-align: right !important;
        width: 100%;
        display: block;
    }
    
    /* ڕێکخستنی نووسینی ناو چوارچێوەی سەوز و شینەکان */
    .stAlert {
        text-align: right !important;
    }
    </style>
""", unsafe_allow_html=True)

# ٣. دروستکردنی بەشەکانی سەرەوە (Tabs)
tab_home, tab_schedule, tab_exercises = st.tabs([
    "🏠 بەشی هۆم (سەرەکی)", 
    "📅 ڕۆژەکانی هەفتە", 
    "🏋️‍♂️ ڕاهێنانەکان (١٠٠+ یاری)"
])

# ==========================================
# ============== بەشی هۆم ==================
# ==========================================
with tab_home:
    # لێرەدا ناوەڕاستکراوە چونکە ناونیشانی سەرەکییە (و جوانترە)
    st.markdown("<h1 style='text-align: center; color: #E50914;'>🌟 بەخێربێیت بۆ قاعەی تایبەتی خۆت</h1>", unsafe_allow_html=True)
    st.markdown("<h4 style='text-align: center; color: gray;'>ڕێگای تۆ بۆ تەندروستییەکی باشتر و جەستەیەکی بەهێزتر لێرەوە دەست پێدەکات!</h4>", unsafe_allow_html=True)
    
    st.write("---")
    
    # کارتەکانی زانیاری - بەهۆی CSSـەکەی سەرەوە ئێستا هەمووی لەلای ڕاستەوە دەردەکەوێت
    col1, col2, col3 = st.columns(3)
    col1.metric("کۆی ڕۆژەکانی ڕاهێنان", "٥ ڕۆژ لە هەفتەدا", "بەردەوامە")
    col2.metric("کاتی تەرخانکراوی هەفتانە", "٥ کاتژمێر", "+٢٠٪ باشتر")
    col3.metric("ئامانجی سەرەکی", "گەورەکردنی ماسولکە", "پێشکەوتنی باش")
    
    st.write("---")
    col_a, col_b = st.columns(2)
    with col_a:
        st.info("💡 **ئامۆژگاری ڕۆژ:** هەمیشە پێش دەستپێکردنی ڕاهێنانەکانت بۆ ماوەی ٥-١٠ خولەک خۆت گەرم بکەرەوە بۆ پاراستنی ماسولکەکانت لە پێکان.")
    with col_b:
        st.success("🔥 **پەیامی هاندان:** بەردەوام بە! هەموو دڵۆپە ئارەقەیەک هەنگاوێکە بەرەو ئامانجەکەت. جەستەی ئەمڕۆت دەرەنجامی ماندووبوونی دوێنێتە.")

# ==========================================
# ========== بەشی ڕۆژەکانی هەفتە ==========
# ==========================================
with tab_schedule:
    st.header("📅 خشتەی ڕاهێنانەکانت بۆ ئەم هەفتەیە")
    
    workout_data = {
        "شەممە": {
            "جۆر": "سنگ و سێ سەر (Chest & Triceps)",
            "کاتی_یاری": "٦٠ خولەک",
            "ڕاهێنانەکان": ["بێنج پرێس دەکە - ٤ سێت", "سنگ بەرزە بە دامبڵ - ٣ سێت", "تڕایسێپس بە کەیبڵ - ٤ سێت", "پوش ئەپ - ٣ سێت"],
            "شێواز": "گەورەکردنی ماسولکە",
            "پشوو": "٦٠ چرکە"
        },
        "یەکشەممە": {
            "جۆر": "پشت و دوو سەر (Back & Biceps)",
            "کاتی_یاری": "٦٥ خولەک",
            "ڕاهێنانەکان": ["ڕاکێشانی کەیبڵ بۆ خوارەوە - ٤ سێت", "ڕۆو بە باربێل - ٣ سێت", "بایسێپس کێرڵ بە دامبڵ - ٤ سێت"],
            "شێواز": "گەورەکردنی ماسولکە",
            "پشوو": "٦٠ چرکە"
        },
        "دووشەممە": {
            "جۆر": "پشوو (Rest Day) 🛌",
            "کاتی_یاری": "٠ خولەک",
            "ڕاهێنانەکان": ["پشوودان و نوێبوونەوە"],
            "شێواز": "پشوو",
            "پشوو": "-"
        },
        "سێشەممە": {
            "جۆر": "قاچ (Legs)",
            "کاتی_یاری": "٧٥ خولەک",
            "ڕاهێنانەکان": ["سکوات - ٤ سێت", "لێگ پرێس - ٤ سێت", "لێگ ئێکستێنشن - ٣ سێت", "بەرزکردنەوەی قاچ بۆ ماسولکەی پوز - ٤ سێت"],
            "شێواز": "هێز و گەورەکردن",
            "پشوو": "٩٠ چرکە"
        },
        "چوارشەممە": {
            "جۆر": "شان (Shoulders)",
            "کاتی_یاری": "٥٠ خولەک",
            "ڕاهێنانەکان": ["شۆڵدەر پرێس - ٤ سێت", "بەرزکردنەوەی لاتراڵ بە دامبڵ - ٤ سێت", "فەیس پوڵ - ٣ سێت"],
            "شێواز": "گەورەکردنی ماسولکە",
            "پشوو": "٦٠ چرکە"
        },
        "پێنجشەممە": {
            "جۆر": "کاردیۆ و ورگ (Cardio & Abs)",
            "کاتی_یاری": "٤٥ خولەک",
            "ڕاهێنانەکان": ["ڕاکردن لەسەر ئامێر - ٢٠ خولەک", "کرەنچ - ٣ سێت", "پلانک - ٣ سێت (یەک خولەک)"],
            "شێواز": "سوتاندنی چەوری و بەهێزکردنی ناوەند",
            "پشوو": "٣٠ چرکە"
        },
        "هەینی": {
            "جۆر": "پشوو (Rest Day) 🛌",
            "کاتی_یاری": "٠ خولەک",
            "ڕاهێنانەکان": ["پشوودان و نوێبوونەوە"],
            "شێواز": "پشوو",
            "پشوو": "-"
        }
    }

    days_of_week = list(workout_data.keys())
    selected_day = st.selectbox("ڕۆژێک هەڵبژێرە بۆ بینینی یارییەکان:", days_of_week)

    data = workout_data[selected_day]

    st.markdown(f"### 📌 بەرنامەی ڕۆژی: **{selected_day}**")
    
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🎯 جۆری یاری", data['جۆر'])
    c2.metric("⏱ کات", data['کاتی_یاری'])
    c3.metric("🔥 شێواز", data['شێواز'])
    c4.metric("⏳ پشوو", data['پشوو'])

    st.markdown("#### 📝 لیستی ڕاهێنانەکان بۆ ئەمڕۆ:")
    for i, exercise in enumerate(data["ڕاهێنانەکان"], 1):
        st.markdown(f"> **{i}.** {exercise}")


# ==========================================
# ====== بەشی ڕاهێنانەکان (١٢٠ یاری) =======
# ==========================================
with tab_exercises:
    st.header("🏋️‍♂️ گەورەترین داتابەیسی یارییەکانی لەشجوانی (١٢٠ یاری ستاندارد)")
    st.write("لێرەدا دەتوانیت تەواوی یارییە ستانداردەکانی جیهان ببینی بەپێی بەشەکانی جەستە.")
    
    all_exercises = {
        "سنگ (Chest)": [
            "Flat Barbell Bench Press (بێنج پرێس دەکە)", "Incline Barbell Bench Press (بێنج پرێس سەرەوە)", "Decline Barbell Bench Press (بێنج پرێس خوارەوە)",
            "Flat Dumbbell Press (دەکە بە دامبڵ)", "Incline Dumbbell Press (سەرەوە بە دامبڵ)", "Decline Dumbbell Press (خوارەوە بە دامبڵ)",
            "Flat Dumbbell Flyes (فڕین دەکە)", "Incline Dumbbell Flyes (فڕین سەرەوە)", "Cable Crossover (کەیبڵ کرۆسۆڤەر)",
            "High Cable Crossover (کەیبڵ بۆ خوارەوە)", "Low Cable Crossover (کەیبڵ بۆ سەرەوە)", "Pec Deck Machine (پەک دێک ئامێر)",
            "Chest Dip (گۆشەی سنگ)", "Push-Ups (شناو / پوش ئەپ)", "Wide Grip Push-Ups (شناوی قۆڵ کراوە)",
            "Close Grip Push-Ups (شناوی قۆڵ داخراو)", "Decline Push-Ups (شناوی قاچ بەرز)", "Incline Push-Ups (شناوی دەست بەرز)",
            "Dumbbell Pullover (پوڵ ئۆڤەر بە دامبڵ)", "Machine Chest Press (مەکینەی سنگ)"
        ],
        "پشت (Back)": [
            "Deadlift (دێدلیفت)", "Barbell Row (ڕۆو بە باربێل)", "Dumbbell Row (موشاری دامبڵ)",
            "T-Bar Row (تی-بار)", "Seated Cable Row (کەیبڵ ڕۆو دانیشتوو)", "Lat Pulldown (ڕاکێشانی کەیبڵ بۆ سنگ)",
            "Close Grip Lat Pulldown (ڕاکێشانی کەیبڵ دەست نزیک)", "Reverse Grip Pulldown (ڕاکێشانی کەیبڵ دەست پێچەوانە)", "Pull-Ups (عوقلە پان)",
            "Chin-Ups (عوقلە دەست پێچەوانە)", "Straight Arm Pulldown (کەیبڵ بە دەستی ڕاست)", "Machine Row (ئامێری ڕۆو)",
            "Barbell Shrugs (شراگز بە باربێل)", "Dumbbell Shrugs (شراگز بە دامبڵ)", "Hyperextensions (پشتی خوارەوە بە ئامێر)",
            "Good Mornings (گود مۆرنینگ)", "Renegade Row (ڕۆو لەسەر زەوی)", "Inverted Row (ڕۆوی پێچەوانە)",
            "Single Arm Cable Row (کەیبڵ یەک دەست)", "Rack Pulls (ڕاک پوڵ)"
        ],
        "قاچ (Legs)": [
            "Barbell Squat (سکوات بە باربێل)", "Front Squat (سکواتی پێشەوە)", "Hack Squat (هاک سکوات)",
            "Goblet Squat (گۆبلێت سکوات)", "Leg Press (لێگ پرێس / دەفعی قاچ)", "Forward Lunges (هەنگاوی پێشەوە)",
            "Reverse Lunges (هەنگاوی دواوە)", "Walking Lunges (هەنگاوی ڕۆیشتن)", "Bulgarian Split Squat (سکواتی بولگاری)",
            "Leg Extension (بەرزکردنەوەی قاچ ئامێر)", "Lying Leg Curl (ڕاکێشانی قاچ لەسەر سک)", "Seated Leg Curl (ڕاکێشانی قاچ دانیشتوو)",
            "Romanian Deadlift (دێدلیفتی ڕۆمانی)", "Stiff-Leg Deadlift (دێدلیفت قاچ ڕاست)", "Standing Calf Raise (پوز بە پێوە)",
            "Seated Calf Raise (پوز دانیشتوو)", "Leg Press Calf Raise (پوز بە ئامێری دەفع)", "Hip Thrust (بەرزکردنەوەی حەوز)",
            "Glute Bridge (پردی قاچ)", "Inner Thigh Machine (ئامێری ڕانی ناوەوە)", "Outer Thigh Machine (ئامێری ڕانی دەرەوە)"
        ],
        "شان (Shoulders)": [
            "Overhead Press (شۆڵدەر پرێس)", "Seated Dumbbell Press (شانی دامبڵ دانیشتوو)", "Arnold Press (ئارنۆڵد پرێس)",
            "Machine Shoulder Press (ئامێری شان)", "Dumbbell Lateral Raise (فڕینی شان بە دامبڵ)", "Cable Lateral Raise (فڕینی شان بە کەیبڵ)",
            "Front Raise Dumbbell (بەرزکردنەوەی پێشەوە بە دامبڵ)", "Front Raise Barbell (بەرزکردنەوەی پێشەوە بە باربێل)", "Front Raise Cable (بەرزکردنەوەی پێشەوە بە کەیبڵ)",
            "Reverse Pec Deck (فڕینی پشتی شان)", "Face Pulls (فەیس پوڵ کەیبڵ)", "Upright Row Barbell (ڕاکێشانی چەنە بە باربێل)",
            "Upright Row Cable (ڕاکێشانی چەنە بە کەیبڵ)", "Single Arm Dumbbell Press (پرێسی یەک دەست)", "Push Press (پوش پرێس)",
            "Cuban Press (کوبان پرێس)", "Plate Front Raise (بەرزکردنەوەی قورسایی خڕ)", "Leaning Lateral Raise (فڕینی لاری)",
            "Seated Rear Delt Raise (پشتی شان دانیشتوو)", "Y-Raises (بەرزکردنەوەی وای)"
        ],
        "قۆڵ - بایسێپس و ترایسێپس (Arms)": [
            "Barbell Curl (بایسێپس بە باربێل)", "Dumbbell Curl (بایسێپس بە دامبڵ)", "Hammer Curl (چاکوشی بە دامبڵ)",
            "Preacher Curl (بایسێپس لەسەر ئامێر)", "EZ Bar Curl (بایسێپس بە شیشی خوار)", "Cable Curl (بایسێپس بە کەیبڵ)",
            "Concentration Curl (بایسێپسی تەرکیز)", "Reverse Curl (بایسێپس دەست پێچەوانە)", "Zottman Curl (زۆتمان کێرڵ)",
            "Incline Dumbbell Curl (بایسێپس لەسەر کورسی لار)", "Triceps Pushdown (تڕایسێپس کەیبڵ بۆ خوارەوە)", "Overhead Cable Extension (تڕایسێپس کەیبڵ بۆ سەرەوە)",
            "Skull Crushers (شکاندنی کاسەی سەر - تڕایسێپس)", "Close Grip Bench Press (بێنج پرێسی دەست داخراو)", "Triceps Dip (گۆشەی تڕایسێپس)",
            "Dumbbell Overhead Extension (تڕایسێپس دامبڵ لە پشت سەروە)", "Tricep Kickbacks (کیک باک)", "Rope Pushdown (تڕایسێپس بە حەبل)",
            "Single Arm Reverse Pushdown (تڕایسێپس یەک دەست پێچەوانە)", "JM Press (جەی ئێم پرێس)"
        ],
        "ورگ و کاردیۆ (Core & Cardio)": [
            "Crunches (کرەنچ / سک)", "Sit-ups (هەستانەوەی تەواو)", "Plank (پلانک)",
            "Side Plank (پلانکی تەنیشت)", "Russian Twists (خولانەوەی ڕووسی)", "Leg Raises (بەرزکردنەوەی قاچ)",
            "Hanging Leg Raises (بەرزکردنەوەی قاچ بە هەڵواسراوی)", "Bicycle Crunches (پایسکیلی سک)", "Ab Wheel Rollout (ویل ڕۆڵاوت)",
            "Cable Crunches (سکی کەیبڵ)", "Mountain Climbers (شاخەوان)", "Flutter Kicks (شەقەی قاچ)",
            "V-Ups (ڤی-ئەپ)", "Toe Touches (دەستدان لە پەنجەی پێ)", "Treadmill Running (ڕاکردن لەسەر ئامێر)",
            "Elliptical Machine (ئامێری ئەلیپتیکاڵ)", "Stairmaster (ئامێری قادرمە)", "Rowing Machine (ئامێری سەوڵ لێدان)",
            "Stationary Bike (پایسکیلی جێگیر)", "Jump Rope (پەت پەتێن)"
        ]
    }

    category = st.selectbox("👇 ئەو بەشەی جەستە هەڵبژێرە کە دەتەوێت یارییەکانی ببینی:", list(all_exercises.keys()))
    
    st.write("---")
    st.markdown(f"### 🔹 یارییەکانی تایبەت بە: **{category}** ({len(all_exercises[category])} یاری)")
    
    ex_col1, ex_col2 = st.columns(2)
    
    half_point = len(all_exercises[category]) // 2
    
    with ex_col1:
        for ex in all_exercises[category][:half_point]:
            st.success(ex)
            
    with ex_col2:
        for ex in all_exercises[category][half_point:]:
            st.info(ex)

st.markdown("<br><br><center><p style='color:gray;'>دروستکراوە بە 💻 پایتۆن و Streamlit - تایبەت بە یەحیا</p></center>", unsafe_allow_html=True)
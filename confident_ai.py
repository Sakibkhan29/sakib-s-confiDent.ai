import streamlit as st
from PIL import Image
import datetime
from random import choice

# --- Page Config ---
st.set_page_config(page_title="🦷 Sakib's ConfiDent.ai", layout="wide", initial_sidebar_state="expanded")

# --- Helper Functions ---
def get_greeting():
    hour = datetime.datetime.now().hour
    if hour < 12:
        return "🌅 Good Morning"
    elif hour < 18:
        return "🌞 Good Afternoon"
    else:
        return "🌙 Good Evening"

def show_footer():
    st.markdown("---")
    st.markdown(
        f"<p style='text-align: center;'>Made with ❤️ by Sakib | Powered by Sakib's ConfiDent.ai | {datetime.date.today()}<br>"
        "📧 Contact: <a href='mailto:sakibk5526@gmail.com'>sakibk5526@gmail.com</a> | 🌐 <a href='https://www.linkedin.com/in/sakib-khan-b53220380?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app'>LinkedIn</a></p>",
        unsafe_allow_html=True
    )

# --- Sidebar Navigation ---
st.sidebar.title("🦷 Sakib's ConfiDent.ai Menu")
page = st.sidebar.radio("Choose a section:", [
    "Home", "Upload Image", "Symptom Checker", "Dental Tips", "Ask AI", "Dental Fun Facts", "Emergency", "Find Dentist"
])
st.sidebar.markdown("💬 *Confidence begins with a healthy smile.*")

# --- Header ---
st.markdown("<h1 style='text-align: center; color:#2E86C1;'>🦷 Sakib's ConfiDent.ai</h1>", unsafe_allow_html=True)
st.markdown(f"<p style='text-align: center; font-size:18px;'>{get_greeting()}! Your pocket guide to confident dental health 💎</p>", unsafe_allow_html=True)
st.markdown("---")

# --- Pages ---
if page == "Home":
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image("https://cdn-icons-png.flaticon.com/512/2920/2920322.png", width=150)
    st.success("""
    Welcome to **Sakib's ConfiDent.ai** 🦷✨  
    This free tool helps you:  
    - 📸 Upload dental images for feedback  
    - 🗣️ Describe symptoms and get suggestions  
    - 📚 Learn essential dental hygiene tips  
    - 🤖 Chat with AI for dental-related advice  
    - 🧩 Discover fun facts and trivia  
    - 📍 Find nearby dentists  

    ⚠️ **Note:** This is a prototype. Always consult a licensed dentist for an official diagnosis.
    """)

elif page == "Upload Image":
    st.header("📸 Upload Your Dental Image")
    uploaded_file = st.file_uploader("Choose an image file", type=["jpg", "png", "jpeg"])
    if uploaded_file:
        try:
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_column_width=True)
            st.subheader("🧠 AI Feedback (Prototype):")
            st.info("Potential irregularities detected. Possible cavity or discoloration. Please consult a dentist.")
        except Exception as e:
            st.error(f"⚠️ Error loading image: {e}")

elif page == "Symptom Checker":
    st.header("🗣️ Describe Your Dental Issue")
    symptoms = st.multiselect("Select your symptoms:", [
        "Tooth Pain", "Gum Bleeding", "Tooth Sensitivity", "Swelling", "Bad Breath", "Loose Tooth"
    ])
    if symptoms:
        st.subheader("🔍 Suggested Guidance:")
        guidance = {
            "Tooth Pain": "Tooth pain may indicate cavities or nerve exposure. Consult a dentist.",
            "Gum Bleeding": "Bleeding gums suggest gingivitis. Improve brushing technique and see a dentist.",
            "Tooth Sensitivity": "Sensitivity may be enamel erosion or gum recession. Use sensitive toothpaste.",
            "Swelling": "Swelling might mean an infection. Seek urgent care.",
            "Bad Breath": "Bad breath may be caused by poor brushing or gum disease. Maintain oral hygiene.",
            "Loose Tooth": "A loose tooth in adults is not normal. Consult a dentist immediately."
        }
        for symptom in symptoms:
            st.warning(guidance[symptom])

elif page == "Dental Tips":
    st.header("📚 Dental Hygiene Tips")
    tip_category = st.selectbox("Choose a category:", ["Brushing", "Flossing", "Toothpaste", "Diet", "Lifestyle"])
    tips = {
        "Brushing": "✅ Brush twice daily with a soft-bristled brush for 2 minutes.",
        "Flossing": "✅ Floss once daily to remove plaque your toothbrush misses.",
        "Toothpaste": "✅ Use fluoride toothpaste to strengthen enamel.",
        "Diet": "✅ Avoid sugary foods & acidic drinks; eat calcium-rich foods.",
        "Lifestyle": "✅ Quit smoking & avoid excessive alcohol for healthy gums."
    }
    st.info(tips[tip_category])

elif page == "Ask AI":
    st.header("🤖 Ask Sakib's ConfiDent.ai")
    query = st.text_input("Type your dental question here:")
    if query:
        st.subheader("💡 AI Suggestion:")
        keywords = {
            "whitening": "Professional whitening by a dentist is safest. Avoid excessive DIY remedies.",
            "braces": "Orthodontic evaluation can determine if you need braces or aligners.",
            "implant": "Dental implants are great for missing teeth but require bone health check."
        }
        matched = False
        for key in keywords:
            if key in query.lower():
                st.info(keywords[key])
                matched = True
                break
        if not matched:
            st.info("Maintain regular checkups every 6 months for best results.")

elif page == "Dental Fun Facts":
    st.header("🦷 Fun Dental Facts")
    facts = [
        "🪥 The average person spends 38.5 days brushing teeth in a lifetime.",
        "😬 Enamel is the hardest substance in the human body.",
        "🍼 Babies start developing teeth before birth.",
        "🐼 Pandas, like humans, have two sets of teeth in their lifetime.",
        "💧 Chewing sugar-free gum helps increase saliva and protect enamel."
    ]
    st.success(choice(facts))

elif page == "Emergency":
    st.header("🚨 Emergency Dental Advice")
    st.warning("⚠️ For severe pain, swelling, or injury, visit an emergency dentist or hospital immediately.")
    st.write("""
    🔑 Quick tips until you reach a dentist:  
    - 🧊 Apply cold pack for swelling  
    - 🧴 Use mild saltwater rinse for bleeding  
    - 💊 OTC pain relievers may help (avoid aspirin if bleeding)  
    - 🦷 Preserve a knocked-out tooth in milk until reaching dentist  
    """)

elif page == "Find Dentist":
    st.header("📍 Find a Dentist Near You")
    st.markdown("[🔎 Search 'Dentist Near Me' on Google Maps](https://www.google.com/maps/search/dentist+near+me)")

# --- Footer ---
show_footer()


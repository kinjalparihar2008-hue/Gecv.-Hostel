import streamlit as st

# Page setup
st.set_page_config(page_title="GEC Valsad Hostel Bot", page_icon="🏫")
st.title("🏫 GEC Valsad Hostel Helpdesk")

# Language Selector in Sidebar / Top
lang = st.selectbox(
    "Choose Language / भाषा चुनें / ભાષા પસંદ કરો:",
    ["English", "हिंदी (Hindi)", "ગુજરાતી (Gujarati)"]
)

# Welcome messages per language
welcome_msgs = {
    "English": "Welcome! Ask me about hostel capacity, fees, rooms, food, in-time, or contacts.",
    "हिंदी (Hindi)": "स्वागत है! मुझसे हॉस्टल की क्षमता (capacity), फीस (fees), कमरे (rooms), खाना (food), इन-टाइम (time), या संपर्क (contact) के बारे में पूछें।",
    "ગુજરાતી (Gujarati)": "સ્વાગત છે! મને હોસ્ટેલની ક્ષમતા (capacity), ફી (fees), રૂમ (rooms), જમવાનું (food), ઇન-ટાઇમ (time) અથવા સંપર્ક (contact) વિશે પૂછો."
}

# Chatbot Brain Function
def get_bot_reply(user_text, selected_lang):
    u = user_text.lower()

    # 1. Greetings
    if any(w in u for w in ["hi", "hello", "hey", "namaste", "नमस्ते", "નમસ્તે", "કેમ છો"]):
        if selected_lang == "English":
            return "Hello! How can I help you with GEC Valsad Hostel details today?"
        elif selected_lang == "हिंदी (Hindi)":
            return "नमस्ते! आज मैं GEC वलसाड हॉस्टल की जानकारी में आपकी क्या मदद कर सकता हूँ?"
        else:
            return "નમસ્તે! આજે હું GEC વલસાડ હોસ્ટેલની માહિતીમાં તમારી શું મદદ કરી શકું?"

    # 2. Boys Hostel Capacity
    elif any(w in u for w in ["boys", "boy", "लड़कों", "बॉयज", "છોકરા", "બોયઝ"]) and any(w in u for w in ["capacity", "room", "layout", "block", "क्षमता", "कमरे", "ક્ષમતા", "રૂમ"]):
        if selected_lang == "English":
            return "**Boys Hostel:** 80 rooms across A-Block and B-Block (capacity: ~240–243 students). Includes 1 reading room, 1 TV room, 1 mess space, 2 guest rooms, and a hostel office."
        elif selected_lang == "हिंदी (Hindi)":
            return "**बॉयज हॉस्टल:** A-ब्लॉक और B-ब्लॉक में 80 कमरे हैं (क्षमता: लगभग 240–243 छात्र)। इसमें 1 रीडिंग रूम, 1 टीवी रूम, 1 मेस स्पेस, 2 गेस्ट रूम और एक हॉस्टल ऑफिस भी है।"
        else:
            return "**બોયઝ હોસ્ટેલ:** A-બ્લોક અને B-બ્લોકમાં 80 રૂમ છે (ક્ષમતા: આશરે 240–243 વિદ્યાર્થીઓ). આ ઉપરાંત 1 રીડિંગ રૂમ, 1 ટીવી રૂમ, 1 મેસ સ્પેસ, 2 ગેસ્ટ રૂમ અને હોસ્ટેલ ઓફિસ છે."

    # 3. Girls Hostel Capacity
    elif any(w in u for w in ["girls", "girl", "लड़कियों", "गर्ल्स", "છોકરી", "ગર્લ્સ"]) and any(w in u for w in ["capacity", "room", "layout", "क्षमता", "कमरे", "ક્ષમતા", "રૂમ"]):
        if selected_lang == "English":
            return "**Girls Hostel:** 32 rooms plus 1 physically handicapped (PH) room (capacity: 96 + 2 PH students), along with 1 TV room and mess space."
        elif selected_lang == "हिंदी (Hindi)":
            return "**गर्ल्स हॉस्टल:** 32 कमरे और 1 दिव्यांग (PH) कमरा है (क्षमता: 96 + 2 PH छात्राएं), साथ ही 1 टीवी रूम और मेस स्पेस भी उपलब्ध है।"
        else:
            return "**ગર્લ્સ હોસ્ટેલ:** 32 રૂમ અને 1 દિવ્યાંગ (PH) રૂમ છે (ક્ષમતા: 96 + 2 PH વિદ્યાર્થિનીઓ), સાથે 1 ટીવી રૂમ અને મેસ સ્પેસ પણ છે."

    # 4. General Capacity
    elif any(w in u for w in ["capacity", "layout", "क्षमता", "ક્ષમતા"]):
        if selected_lang == "English":
            return "• **Boys Hostel:** 80 rooms (A & B Blocks) for ~240–243 students.\n• **Girls Hostel:** 32 rooms + 1 PH room for 96 + 2 PH students."
        elif selected_lang == "हिंदी (Hindi)":
            return "• **बॉयज हॉस्टल:** 80 कमरे (A और B ब्लॉक), ~240–243 छात्रों के लिए।\n• **गर्ल्स हॉस्टल:** 32 कमरे + 1 PH कमरा, 96 + 2 PH छात्राओं के लिए।"
        else:
            return "• **બોયઝ હોસ્ટેલ:** 80 રૂમ (A અને B બ્લોક), ~240–243 વિદ્યાર્થીઓ માટે.\n• **ગર્લ્સ હોસ્ટેલ:** 32 રૂમ + 1 PH રૂમ, 96 + 2 PH વિદ્યાર્થિનીઓ માટે."

    # 5. Fees / Cost
    elif any(w in u for w in ["fee", "fees", "cost", "price", "rent", "फीस", "किराया", "ફી", "ભાડું"]):
        if selected_lang == "English":
            return "**Estimated Annual Fees:** Around **₹2,000–₹3,400 per year**, making it far cheaper than private PGs or rentals in Valsad."
        elif selected_lang == "हिंदी (Hindi)":
            return "**अनुमानित वार्षिक फीस:** लगभग **₹2,000–₹3,400 प्रति वर्ष**, जो वलसाड के प्राइवेट पीजी (PG) या किराए के कमरों से काफी सस्ता है।"
        else:
            return "**અંદાજિત વાર્ષિક ફી:** આશરે **₹2,000–₹3,400 પ્રતિ વર્ષ**, જે વલસાડમાં ખાનગી PG અથવા ભાડાના રૂમ કરતાં ઘણી સસ્તી છે."

    # 6. Room Setup & Furniture
    elif any(w in u for w in ["setup", "furniture", "ac", "room", "कमरा", "फर्नीचर", "રૂમ", "ફર્નિચર"]):
        if selected_lang == "English":
            return "**Room Setup:** Non-AC shared rooms (commonly 3 students per room) with basic furniture: beds, study tables/chairs, cupboards/wardrobes, and fans."
        elif selected_lang == "हिंदी (Hindi)":
            return "**कमरे की व्यवस्था:** नॉन-एसी (Non-AC) शेयरिंग कमरे (आमतौर पर प्रति कमरे 3 छात्र) जिनमें बेड, स्टडी टेबल/कुर्सी, अलमारी और पंखे उपलब्ध हैं।"
        else:
            return "**રૂમની વ્યવસ્થા:** નોન-એસી (Non-AC) શેરિંગ રૂમ (સામાન્ય રીતે રૂમ દીઠ 3 વિદ્યાર્થીઓ) જેમાં બેડ, સ્ટડી ટેબલ/ખુરશી, કબાટ અને પંખાની સુવિધા છે."

    # 7. In-Time / Curfew
    elif any(w in u for w in ["time", "curfew", "entry", "late", "समय", "टाइम", "સમય", "ટાઈમ"]):
        if selected_lang == "English":
            return "**Hostel In-Time Rules:**\n• **Girls Hostel:** 7:00 PM\n• **Boys Hostel:** 8:00 PM"
        elif selected_lang == "हिंदी (Hindi)":
            return "**हॉस्टल इन-टाइम नियम:**\n• **गर्ल्स हॉस्टल:** शाम 7:00 बजे\n• **बॉयज हॉस्टल:** रात 8:00 बजे"
        else:
            return "**હોસ્ટેલ ઇન-ટાઇમ નિયમો:**\n• **ગર્લ્સ હોસ્ટેલ:** સાંજે 7:00 વાગ્યે\n• **બોયઝ હોસ્ટેલ:** રાત્રે 8:00 વાગ્યે"

    # 8. Food / Canteen / Tiffin
    elif any(w in u for w in ["food", "mess", "canteen", "tiffin", "meal", "खाना", "कैंटीन", "टिफिन", "જમવાનું", "કેન્ટીન", "ટિફિન"]):
        if selected_lang == "English":
            return "**Food & Dining:**\n• College **canteen** is available during college hours.\n• Local **tiffin services** and outside mess options are also available."
        elif selected_lang == "हिंदी (Hindi)":
            return "**भोजन और कैंटीन:**\n• कॉलेज **कैंटीन** केवल कॉलेज के समय (college hours) के दौरान उपलब्ध है।\n• इसके अलावा बाहर की **टिफिन सेवाएं** और मेस के विकल्प भी उपलब्ध हैं।"
        else:
            return "**જમવાનું અને કેન્ટીન:**\n• કોલેજ **કેન્ટીન** ફક્ત કોલેજના સમય દરમિયાન જ ઉપલબ્ધ છે.\n• આ ઉપરાંત બહારની **ટિફિન સેવાઓ** અને મેસના વિકલ્પો પણ ઉપલબ્ધ છે."

    # 9. Facilities & Amenities
    elif any(w in u for w in ["facility", "facilities", "amenity", "amenities", "water", "game", "सुविधा", "पानी", "સુવિધા", "પાણી"]):
        if selected_lang == "English":
            return "**Facilities:** Indoor/outdoor games, water coolers/supply, and health center support. *(Note: Building upkeep and hot/drinking water maintenance can vary.)*"
        elif selected_lang == "हिंदी (Hindi)":
            return "**सुविधाएं:** इनडोर/आउटडोर गेम्स, वाटर कूलर/पानी की सप्लाई और हेल्थ सेंटर की सुविधा उपलब्ध है। *(नोट: बिल्डिंग के रखरखाव और गर्म/पीने के पानी की व्यवस्था में कभी-कभी बदलाव हो सकता है।)*"
        else:
            return "**સુવિધાઓ:** ઇનડોર/આઉટડોર ગેમ્સ, વોટર કુલર/પાણીનો પુરવઠો અને હેલ્થ સેન્ટરની સુવિધા ઉપલબ્ધ છે. *(નોંધ: બિલ્ડિંગની જાળવણી અને ગરમ/પીવાના પાણીની વ્યવસ્થામાં ફેરફાર થઈ શકે છે.)*"

    # 10. Contact / Rector / Address
    elif any(w in u for w in ["contact", "rector", "warden", "address", "location", "phone", "संपर्क", "पता", "ફોન", "સરનામું", "સંપર્ક"]):
        if selected_lang == "English":
            return "**Administration & Location:**\n• **Rector:** Dr. N. M. Patel (Wardens for Boys A/B Blocks & Girls Hostel are listed on the GEC Valsad Hostel Page)\n• **Address:** Valsad College Rd, Panchdev Society, Bhagdawada, Valsad, Gujarat 396030\n• **Phone:** 02632 241 960"
        elif selected_lang == "हिंदी (Hindi)":
            return "**प्रशासन और पता:**\n• **रेक्टर:** डॉ. एन. एम. पटेल (बॉयज A/B ब्लॉक और गर्ल्स हॉस्टल के वार्डन की सूची GEC वलसाड हॉस्टल पेज पर है)\n• **पता:** वलसाड कॉलेज रोड, पंचदेव सोसाइटी, भगडावाडा, वलसाड, गुजरात 396030\n• **फोन:** 02632 241 960"
        else:
            return "**વહીવટ અને સરનામું:**\n• **રેક્ટર:** ડૉ. એન. એમ. પટેલ (બોયઝ A/B બ્લોક અને ગર્લ્સ હોસ્ટેલના વોર્ડનની યાદી GEC વલસાડ હોસ્ટેલ પેજ પર છે)\n• **સરનામું:** વલસાડ કોલેજ રોડ, પંચદેવ સોસાયટી, ભગડાવાડા, વલસાડ, ગુજરાત 396030\n• **ફોન:** 02632 241 960"

    # Fallback
    else:
        if selected_lang == "English":
            return "Sorry, I didn't understand. Try asking about **Boys capacity, Girls capacity, Fees, Rooms, In-time, Food, Facilities, or Contact**."
        elif selected_lang == "हिंदी (Hindi)":
            return "माफ़ कीजिए, मैं समझ नहीं पाया। कृपया **बॉयज/गर्ल्स क्षमता, फीस, कमरे, इन-टाइम, खाना, सुविधाएं, या संपर्क (पता)** के बारे में पूछें।"
        else:
            return "માફ કરશો, હું સમજી શક્યો નહીં. કૃપા કરીને **બોયઝ/ગર્લ્સ ક્ષમતા, ફી, રૂમ, ઇન-ટાઇમ, જમવાનું, સુવિધાઓ, અથવા સંપર્ક (સરનામું)** વિશે પૂછો."

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show welcome message at the top
st.info(welcome_msgs[lang])

# Display previous chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input box at bottom of screen
if prompt := st.chat_input("Type your question here..."):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate and display bot response
    reply = get_bot_reply(prompt, lang)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)


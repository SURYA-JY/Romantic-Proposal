import streamlit as st
import streamlit.components.v1 as components

# Page Configuration
st.set_page_config(page_title="For My Jiya 💖", page_icon="🌹", layout="centered")

# Custom Romantic Aesthetic CSS & Floating Animated Hearts
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Dancing+Script:wght@700&family=Playfair+Display:ital,wght@0,600;1,400&family=Poppins:wght@300;400;600&display=swap');

    /* Deep Romantic Dark-Wine Night Theme */
    .stApp {
        background: linear-gradient(135deg, #18000b 0%, #2e0015 35%, #4a0023 70%, #15000a 100%);
        font-family: 'Poppins', sans-serif;
        color: #fff;
    }
    
    #MainMenu, footer, header {visibility: hidden;}

    /* Translucent Glassmorphic Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.07);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border-radius: 25px;
        padding: 30px;
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.6), inset 0 1px 1px rgba(255, 255, 255, 0.2);
        border: 1px solid rgba(255, 182, 193, 0.25);
        margin: 20px 0;
        text-align: center;
    }

    /* Stylish Romantic Fonts */
    .glowing-title {
        font-family: 'Great Vibes', cursive;
        font-size: 68px;
        color: #ff85a2;
        text-shadow: 0 0 15px rgba(255, 133, 162, 0.7), 0 0 30px rgba(255, 105, 180, 0.5);
        text-align: center;
        margin-bottom: 0px;
    }

    .cursive-subtitle {
        font-family: 'Dancing Script', cursive;
        font-size: 32px;
        color: #fbcfe8;
        text-align: center;
        margin-top: 5px;
    }

    .shayari-text {
        font-family: 'Playfair Display', serif;
        font-style: italic;
        font-size: 20px;
        color: #ffd1dc;
        line-height: 1.9;
        text-shadow: 0 0 10px rgba(255, 182, 193, 0.3);
    }

    /* Glowing Buttons */
    .stButton > button {
        background: linear-gradient(45deg, #ff1493, #ff4500) !important;
        color: white !important;
        border-radius: 50px !important;
        padding: 14px 35px !important;
        font-size: 18px !important;
        font-weight: 600 !important;
        border: none !important;
        box-shadow: 0 0 20px rgba(255, 20, 147, 0.6) !important;
        transition: all 0.3s ease !important;
    }

    .stButton > button:hover {
        transform: scale(1.06) !important;
        box-shadow: 0 0 30px rgba(255, 20, 147, 0.9) !important;
    }

    /* Floating Heart Keyframe Animations */
    @keyframes floatUp {
        0% { transform: translateY(100vh) scale(0.5); opacity: 0; }
        50% { opacity: 0.8; }
        100% { transform: translateY(-10vh) scale(1.2); opacity: 0; }
    }

    .heart-particle {
        position: fixed;
        color: #ff77a9;
        font-size: 22px;
        user-select: none;
        pointer-events: none;
        animation: floatUp 8s infinite linear;
        z-index: 0;
    }
    </style>

    <!-- Floating Background Animations -->
    <div class="heart-particle" style="left: 8%; animation-delay: 0s;">💖</div>
    <div class="heart-particle" style="left: 22%; animation-delay: 2s; font-size: 28px;">✨</div>
    <div class="heart-particle" style="left: 38%; animation-delay: 4s;">🌹</div>
    <div class="heart-particle" style="left: 55%; animation-delay: 1s; font-size: 32px;">💕</div>
    <div class="heart-particle" style="left: 72%; animation-delay: 3s;">💖</div>
    <div class="heart-particle" style="left: 88%; animation-delay: 5s;">✨</div>
""", unsafe_allow_html=True)

# Session States
if 'stage' not in st.session_state:
    st.session_state.stage = 'welcome'
if 'accepted' not in st.session_state:
    st.session_state.accepted = False

# ---------------- 1. WELCOME SCREEN ----------------
if st.session_state.stage == 'welcome':
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<h1 class='glowing-title'>Dearest Jiya... ✨</h1>", unsafe_allow_html=True)
    st.markdown("<p class='cursive-subtitle'>“Ek meethi si shuruat aapke naam...”</p>", unsafe_allow_html=True)
    
    st.markdown("""
        <div class='glass-card'>
            <p class='shayari-text'>
                “Kuch log zindagi me aakar waja ban jaate hain,<br>
                Har ek pal me khubsoorat fiza ban jaate hain...<br>
                Ek mahine pehle dekha tha aapko pehli baar,<br>
                Aur aap tabse dil ki har ek dua ban jaate hain.” 🌹
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Unfold My Heart 🌙", use_container_width=True):
            st.session_state.stage = 'shayari'
            st.rerun()

# ---------------- 2. SHAYARI & FEELINGS PAGE ----------------
elif st.session_state.stage == 'shayari':
    st.markdown("<h1 class='glowing-title'>Whispers For Jiya 🌸</h1>", unsafe_allow_html=True)
    
    st.markdown("""
        <div class='glass-card'>
            <p class='shayari-text'>
                ✨ <b>Shayari 1:</b><br>
                “Aapki muskurahat me wo noor hai,<br>
                Jiske aage har khushi ko manzoor hai.<br>
                Jab se dekha hai aapko college me,<br>
                Mera har ek lamha aapki yaadon me choor hai.”
            </p>
        </div>
        
        <div class='glass-card'>
            <p class='shayari-text'>
                🌷 <b>Shayari 2:</b><br>
                “Chehre par aapke sharaarat se chhai rehti hai,<br>
                In aankhon me ek anokhi gehraai rehti hai.<br>
                Socha nahi tha ek mahine me aisa hoga,<br>
                Har taraf ab bas aapki hi parchhai rehti hai.”
            </p>
        </div>

        <div class='glass-card'>
            <p class='shayari-text'>
                💭 <b>Shayari 3:</b><br>
                “Bina kahe jo dil ki baat samajh le,<br>
                Kash wo hamsafar mera ban jaaye.<br>
                Jiya... aapki ek chhoti si haan se,<br>
                Meri poori duniya me sitare chamak jaayein.”
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<p class='cursive-subtitle'>Inhi khubsoorat alfaazon ke sath, ek sawaal hai...</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Read The Proposal 💌", use_container_width=True):
            st.session_state.stage = 'proposal'
            st.rerun()

# ---------------- 3. PROPOSAL (RUNAWAY NO BUTTON) ----------------
elif st.session_state.stage == 'proposal':
    if not st.session_state.accepted:
        st.markdown("<h1 class='glowing-title'>Jiya, Will You Be Mine? 💍</h1>", unsafe_allow_html=True)
        
        st.markdown("""
            <div class='glass-card'>
                <p class='shayari-text'>
                    “Nazar ne nazar se mulakat kar li,<br>
                    Raha na kuch baaki, har baat kar li...<br>
                    Kya aap chalogi mere sath aage,<br>
                    Jaha humne apni ek nayi duniya bana li?” ❤️
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("YES! Of Course! 💖", use_container_width=True):
                st.session_state.accepted = True
                st.session_state.stage = 'celebration'
                st.rerun()

        # Runaway "NO" Button (Dodge Effect)
        no_button_html = """
        <div style="text-align: center; position: relative; height: 180px; margin-top: 20px;">
            <button id="noBtn" onmouseover="moveButton()" onclick="moveButton()" style="
                position: absolute;
                left: 38%;
                top: 20px;
                background: linear-gradient(45deg, #4a5568, #2d3748);
                color: #e2e8f0;
                border: 1px solid rgba(255,255,255,0.2);
                border-radius: 50px;
                padding: 12px 30px;
                font-size: 18px;
                font-weight: 600;
                cursor: pointer;
                transition: all 0.2s ease;
                box-shadow: 0 5px 15px rgba(0,0,0,0.5);
            ">No 🙈</button>
        </div>

        <script>
        function moveButton() {
            var btn = document.getElementById('noBtn');
            var x = Math.random() * (window.innerWidth > 300 ? 220 : 120) - 60;
            var y = Math.random() * 120 - 40;
            btn.style.transform = `translate(${x}px, ${y}px)`;
        }
        </script>
        """
        components.html(no_button_html, height=200)

# ---------------- 4. CELEBRATION ----------------
elif st.session_state.stage == 'celebration':
    st.balloons()
    st.snow()
    
    st.markdown("<h1 class='glowing-title'>JIYA SAID YES! 🎉💖</h1>", unsafe_allow_html=True)
    st.markdown("<h1 style='text-align: center; font-size: 80px; margin: 10px 0;'>🌹💍✨</h1>", unsafe_allow_html=True)
    
    st.markdown("""
        <div class='glass-card'>
            <p class='glowing-title' style='font-size: 42px;'>The Most Special Moment</p>
            <p class='shayari-text'>
                “Tere muskurane se hi meri shaam hoti hai,<br>
                Mera har lamha ab tere hi naam hoti hai...”<br><br>
                Thank you for making this journey so magical! I promise to always keep that beautiful smile on your face forever & always. ❤️
            </p>
            <hr style='border: none; border-top: 1px solid rgba(255, 182, 193, 0.3); margin: 25px 0;'>
            <p class='cursive-subtitle' style='color: #ff85a2; font-size: 26px;'>Dedicated to My Dearest Jiya 💖</p>
        </div>
    """, unsafe_allow_html=True)
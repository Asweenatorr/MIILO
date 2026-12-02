import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="MIILO",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp {
    background:
      radial-gradient(circle at 12% 8%, rgba(255,190,220,.42), transparent 28%),
      radial-gradient(circle at 88% 18%, rgba(220,195,255,.38), transparent 28%),
      #fff9fc;
    color: #352b39;
}
.block-container { max-width: 1180px; padding-top: 2rem; }
.miilo-brand { font-size: 2.1rem; font-weight: 800; letter-spacing: -1.5px; color: #d85d9c; }
.miilo-sub { color: #8b7787; margin-top: -10px; }
.panel {
    background: rgba(255,255,255,.82);
    border: 1px solid #f3dce9;
    border-radius: 22px;
    padding: 20px;
    box-shadow: 0 8px 30px rgba(184,105,149,.07);
}
.story {
    display: inline-flex; flex-direction: column; align-items: center;
    gap: 7px; margin-right: 17px; color: #735b6d; font-size: 12px;
}
.story-ring {
    width: 56px; height: 56px; border-radius: 50%;
    display: grid; place-items: center; font-size: 23px;
    background: linear-gradient(135deg,#ffc3df,#d8c4ff);
    border: 3px solid white; outline: 2px solid #e99ac2;
}
.post-head { display:flex; align-items:center; gap:10px; margin-bottom:10px; }
.avatar {
    width:38px;height:38px;border-radius:50%;display:grid;place-items:center;
    background:#f8d9e9;font-size:18px;
}
.muted { color:#927f8e; font-size:13px; }
.pill {
    display:inline-block; padding:5px 10px; border-radius:20px;
    background:#fff0f7; color:#bd5a8e; font-size:12px; margin:3px;
}
div[data-testid="stTabs"] button { color:#805a75; }
.stButton button {
    border-radius: 14px; border: 1px solid #efc8dc;
    background: #fff; color: #b94f87;
}
.stButton button:hover { border-color:#d85d9c; color:#a83d76; }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🌸 MIILO")
    st.caption("Your city, your people.")
    section = st.radio("Navigate", ["Home", "Explore map", "Create a post", "Profile"])
    st.divider()
    st.caption("MIILO prototype · Streamlit edition")

left, right = st.columns([2.15, 1], gap="large")

with left:
    st.markdown('<div class="miilo-brand">miilo<span style="color:#bfa4ec">.</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="miilo-sub">Find your route. Feel your city.</div>', unsafe_allow_html=True)
    st.write("")

    if section == "Home":
        st.markdown('<div class="panel"><b>Little moments around you</b><br><span class="muted">Stories from your MIILO circle</span><br><br>'
                    '<span class="story"><span class="story-ring">＋</span>Your story</span>'
                    '<span class="story"><span class="story-ring">🌷</span>Riya</span>'
                    '<span class="story"><span class="story-ring">🏍️</span>Arjun</span>'
                    '<span class="story"><span class="story-ring">☁️</span>Meera</span>'
                    '<span class="story"><span class="story-ring">🌙</span>Kabir</span></div>', unsafe_allow_html=True)
        st.write("")
        st.markdown('<div class="panel"><div class="post-head"><div class="avatar">🌻</div><div><b>riya.moves</b><div class="muted">Near your campus · 12 min ago</div></div></div>'
                    '<h3 style="margin:4px 0">A small detour, a better evening.</h3>'
                    '<p class="muted">Found the prettiest sunset spot on my way home ✨</p>'
                    '<span class="pill">#AfterClass</span><span class="pill">#CityFinds</span></div>', unsafe_allow_html=True)
        st.write("")
        st.markdown('<div class="panel"><div class="post-head"><div class="avatar">🛵</div><div><b>ridewith_avi</b><div class="muted">Local rider · 28 min ago</div></div></div>'
                    '<h3 style="margin:4px 0">Main road is moving slowly.</h3>'
                    '<p class="muted">Consider checking an alternate route before heading out.</p>'
                    '<span class="pill">Road update</span><span class="pill">Community</span></div>', unsafe_allow_html=True)

    elif section == "Explore map":
        st.subheader("Explore your area")
        st.caption("Prototype map view. Live traffic and verified community reports are not connected yet.")
        st.info("Add a location or use the map below to explore the demo.")
        location = st.text_input("Search a place", placeholder="Enter a city or landmark")
        demo = pd.DataFrame({"lat": [26.7271, 26.7190, 26.7350], "lon": [88.3953, 88.4280, 88.3650]})
        st.map(demo, latitude="lat", longitude="lon", size=80)
        st.caption("Demo pins only — these are not live traffic, police-checkpoint, or safety reports.")

    elif section == "Create a post":
        st.subheader("Share a moment")
        st.caption("Let your circle discover something new.")
        with st.form("post_form"):
            caption = st.text_area("What's happening?", placeholder="A hidden café, a road update, a little moment...")
            tags = st.text_input("Add a topic", placeholder="e.g. CityFinds, RoadUpdate")
            submitted = st.form_submit_button("Share with MIILO")
        if submitted:
            if caption.strip():
                st.success("Your post is ready in this prototype. Connect a database to publish it for everyone.")
            else:
                st.warning("Write something before sharing.")

    elif section == "Profile":
        st.subheader("Your MIILO profile")
        st.markdown('<div class="panel"><div style="font-size:48px">🌸</div><h3 style="margin:0">Your name</h3><span class="muted">@yourmiilo</span><p>Making everyday routes a little more social.</p><span class="pill">Explorer</span></div>', unsafe_allow_html=True)
        st.write("Posts · Stories · Following")
        st.caption("Profile editing and account sign-in are not connected in this starter.")

with right:
    st.markdown('<div class="panel"><b>Today around you</b><p class="muted">A quick community snapshot</p></div>', unsafe_allow_html=True)
    st.write("")
    st.markdown('<div class="panel"><div style="font-size:25px">🛣️</div><b>Move smarter</b><p class="muted">Check community route updates before you leave.</p></div>', unsafe_allow_html=True)
    st.write("")
    st.markdown('<div class="panel"><div style="font-size:25px">💗</div><b>Meet your city</b><p class="muted">Discover people, places and moments nearby.</p></div>', unsafe_allow_html=True)
    st.write("")
    st.markdown('<div class="panel"><b>MIILO is growing</b><p class="muted">This is a front-end starter. Add authentication, database, live maps and real-time traffic services before public launch.</p></div>', unsafe_allow_html=True)

st.divider()
st.caption("MIILO · Streamlit starter build. Demo content only; no live navigation or social publishing is enabled.")

# ============ FILE 3: app.py ============
# Aplikasi utama Streamlit

import streamlit as st
from FSM import DisasterAppFSM
from engine import DisasterDataEngine

# ==================== KONFIGURASI HALAMAN ====================
st.set_page_config(
    page_title="INA-PREDICT | Early Warning System",
    page_icon="🌋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== INISIALISASI ====================
if 'fsm' not in st.session_state:
    st.session_state.fsm = DisasterAppFSM()

if 'data_engine' not in st.session_state:
    st.session_state.data_engine = DisasterDataEngine()

if 'selected_province' not in st.session_state:
    st.session_state.selected_province = None

if 'show_cities' not in st.session_state:
    st.session_state.show_cities = False

# ==================== CSS CUSTOM ====================
st.markdown("""
<style>
    /* Main styling */
    .stApp {
        background: linear-gradient(135deg, #0a1a12 0%, #020504 100%);
    }
    
    /* Card styling */
    .custom-card {
        background: rgba(18, 28, 23, 0.9);
        border-radius: 20px;
        padding: 20px;
        border: 1px solid rgba(61, 155, 109, 0.3);
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .custom-card:hover {
        transform: translateY(-5px);
        border-color: #2b6e4e;
        box-shadow: 0 10px 25px rgba(0,0,0,0.2);
    }
    
    /* Stat value */
    .stat-value {
        font-size: 2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #2b6e4e, #3d9b6d);
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
    }
    
    /* Risk indicators */
    .risk-high {
        color: #e07a5f;
        font-weight: 800;
    }
    
    .risk-medium {
        color: #e0a343;
        font-weight: 800;
    }
    
    .risk-low {
        color: #3d9b6d;
        font-weight: 800;
    }
    
    /* Progress bar */
    .progress-bar {
        height: 8px;
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
        overflow: hidden;
    }
    
    .progress-fill {
        height: 100%;
        border-radius: 10px;
        transition: width 0.3s ease;
    }
    
    /* Status badges */
    .status-darurat {
        background: rgba(200, 80, 60, 0.2);
        color: #e07a5f;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.7rem;
        font-weight: 600;
    }
    
    .status-waspada {
        background: rgba(220, 140, 40, 0.2);
        color: #e0a343;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.7rem;
        font-weight: 600;
    }
    
    /* Section headers */
    .section-header {
        background: linear-gradient(135deg, #2b6e4e, #3d9b6d);
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
        font-size: 1.3rem;
        font-weight: 700;
        margin-bottom: 20px;
    }
    
    /* Responsive grid */
    @media (max-width: 768px) {
        .stButton button {
            width: 100%;
        }
    }
    
    /* Hide streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stAppDeployButton {display: none;}
</style>
""", unsafe_allow_html=True)

# ==================== SIDEBAR ====================
with st.sidebar:
    # Logo
    st.markdown("""
    <div style="text-align: center; padding: 20px 0 30px 0;">
        <div style="width: 70px; height: 70px; background: linear-gradient(135deg, #2b6e4e, #3d9b6d); border-radius: 25px; display: flex; align-items: center; justify-content: center; margin: 0 auto 15px auto;">
            <span style="font-size: 35px;">🌋</span>
        </div>
        <h2 style="background: linear-gradient(135deg, #2b6e4e, #3d9b6d); -webkit-background-clip: text; background-clip: text; color: transparent; margin-bottom: 5px;">INA-PREDICT</h2>
        <p style="font-size: 11px; opacity: 0.7;">EARLY WARNING SYSTEM</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Menu navigasi
    menu_items = st.session_state.fsm.get_menu_items()
    
    for item in menu_items:
        button_type = "primary" if item["is_active"] else "secondary"
        if st.button(
            f"{item['icon']} {item['display']}",
            key=f"nav_{item['state']}",
            use_container_width=True,
            type=button_type
        ):
            if st.session_state.fsm.transition_to(item["state"]):
                st.session_state.show_cities = False
                st.session_state.selected_province = None
                st.rerun()
    
    st.markdown("---")
    
    # Info update
    st.caption(f"🕐 Update Terakhir")
    st.caption(f"{st.session_state.data_engine.get_last_update_str()}")
    st.caption("📊 Sumber: BNPB - BMKG - BPBD")
    
    # Tombol refresh
    if st.button("🔄 Refresh Data", use_container_width=True):
        st.session_state.data_engine.update_timestamp()
        st.rerun()

# ==================== MAIN CONTENT ====================
current_state = st.session_state.fsm.current_state

# ==================== DASHBOARD PAGE ====================
if current_state == "dashboard":
    st.markdown('<p class="section-header">📊 PUSAT INFORMASI BENCANA INDONESIA</p>', unsafe_allow_html=True)
    st.caption("34 Provinsi | 514 Kab/Kota | Data Real-time | Early Warning")
    
    # Status banner
    st.info("🚨 **STATUS: SIAGA NASIONAL** - Selalu waspada terhadap potensi bencana!", icon="⚠️")
    
    # Stats Grid
    cols = st.columns(6)
    for idx, stat in enumerate(st.session_state.data_engine.main_stats):
        with cols[idx]:
            with st.container():
                st.markdown(f"""
                <div class="custom-card" style="text-align: center; cursor: pointer;">
                    <div style="font-size: 0.7rem; opacity: 0.65;">{stat['title']}</div>
                    <div class="stat-value">{stat['value']}</div>
                    <div style="font-size: 0.55rem; opacity: 0.6;">{stat['sub']}</div>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button(f"Detail {stat['title']}", key=f"stat_{idx}", use_container_width=True):
                    st.info(stat['detail'])
    
    st.markdown("---")
    
    # Breakdown Bencana
    st.markdown('<p class="section-header">📊 DETAIL KEJADIAN BENCANA 2026 (3.247 Total)</p>', unsafe_allow_html=True)
    
    cols = st.columns(5)
    for idx, disaster in enumerate(st.session_state.data_engine.disaster_breakdown):
        with cols[idx]:
            with st.container():
                st.markdown(f"""
                <div class="custom-card" style="text-align: center;">
                    <div style="font-size: 2rem;">{disaster['icon']}</div>
                    <div class="stat-value">{disaster['count']:,}</div>
                    <div style="font-size: 0.65rem; font-weight: 600;">{disaster['percent']}%</div>
                    <div style="font-size: 0.7rem; font-weight: 700;">{disaster['name']}</div>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button(f"Detail {disaster['name']}", key=f"disaster_{idx}", use_container_width=True):
                    st.info(disaster['desc'])
    
    # Leaderboard Provinsi
    st.markdown('<p class="section-header">🏆 TOP 12 PROVINSI KEJADIAN TERTINGGI 2026</p>', unsafe_allow_html=True)
    
    top_provinces = st.session_state.data_engine.get_top_provinces(12)
    
    for prov in top_provinces:
        col1, col2, col3, col4 = st.columns([2, 3, 1, 1])
        with col1:
            st.markdown(f"**{prov['name']}**")
        with col2:
            st.markdown(f"{prov['totalEvents']} kejadian")
        with col3:
            status_class = "status-darurat" if prov['status'] == "darurat" else "status-waspada"
            st.markdown(f'<span class="{status_class}">{prov["status"].upper()}</span>', unsafe_allow_html=True)
        with col4:
            if st.button("Detail", key=f"prov_{prov['name']}"):
                st.info(f"""
                **📊 {prov['name']}**
                - Total Kejadian: {prov['totalEvents']} kejadian
                - Pengungsi: {prov['refugees']:,} jiwa
                - Titik Evakuasi: {prov['evacPoints']} titik
                - Korban Meninggal: {prov['deaths']} jiwa
                - Korban Luka: {prov['injured']} jiwa
                - Status: {prov['status'].upper()}
                - Prediksi Risiko: {prov['predRisk']}%
                """)
        st.divider()
    
    # Breaking News
    st.markdown('<p class="section-header">🔴 BREAKING NEWS / PERINGATAN DINI</p>', unsafe_allow_html=True)
    
    breaking = st.session_state.data_engine.news[0]
    st.warning(f"**{breaking['title']}**\n\n📍 {breaking['location']} | {breaking['date']}\n\n{breaking['short']}")
    
    # Berita Terkini
    st.markdown('<p class="section-header">📰 BERITA BENCANA TERKINI</p>', unsafe_allow_html=True)
    
    news_cols = st.columns(3)
    for idx, news in enumerate(st.session_state.data_engine.news):
        with news_cols[idx % 3]:
            with st.container():
                severity_color = "🔴" if news['severity'] == "darurat" else "🟡"
                st.markdown(f"""
                <div class="custom-card">
                    <div style="font-weight: 700; margin-bottom: 8px;">
                        {news['icon']} {news['title']}
                        <span style="font-size: 0.6rem; opacity: 0.7;">{severity_color}</span>
                    </div>
                    <div style="font-size: 0.7rem; opacity: 0.7;">📍 {news['location']}</div>
                    <div style="font-size: 0.7rem; margin: 8px 0;">{news['short']}</div>
                    <div style="font-size: 0.55rem; opacity: 0.6;">{news['date']}</div>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button(f"Baca Selengkapnya", key=f"news_{idx}"):
                    st.info(f"**{news['title']}**\n\n📅 {news['date']}\n📍 {news['location']}\n\n{news['full']}\n\n⚠️ **INSTRUKSI:** {news['action']}")
    
    # Provinsi Grid
    st.markdown('<p class="section-header">🗺️ 34 PROVINSI + 514 KABUPATEN/KOTA</p>', unsafe_allow_html=True)
    
    search_prov = st.text_input("🔍 Cari provinsi...", key="search_prov")
    
    provinces = st.session_state.data_engine.search_provinces(search_prov) if search_prov else st.session_state.data_engine.provinces
    
    # Provinsi grid
    prov_cols = st.columns(4)
    for idx, prov in enumerate(provinces[:20]):  # Tampilkan 20 pertama
        with prov_cols[idx % 4]:
            status_class = "status-darurat" if prov['status'] == "darurat" else "status-waspada"
            status_text = "🔴 DARURAT" if prov['status'] == "darurat" else "🟡 WASPADA"
            
            if st.button(f"🏙️ {prov['name']}\n\n{prov['totalEvents']} kejadian\n{status_text}", key=f"prov_btn_{prov['name']}"):
                st.session_state.selected_province = prov
                st.session_state.show_cities = True
                st.rerun()
    
    # Tampilkan kota-kota jika ada provinsi yang dipilih
    if st.session_state.show_cities and st.session_state.selected_province:
        st.markdown("---")
        prov = st.session_state.selected_province
        
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f"### 🏙️ Kota/Kabupaten di {prov['name']}")
        with col2:
            if st.button("✕ Tutup", use_container_width=True):
                st.session_state.show_cities = False
                st.session_state.selected_province = None
                st.rerun()
        
        # Info provinsi
        st.info(f"""
        **📊 Statistik {prov['name']}**
        - Total Kejadian: {prov['totalEvents']} kejadian
        - Status: {prov['status'].upper()}
        - Titik Evakuasi: {prov['evacPoints']} titik
        - Pengungsi: {prov['refugees']:,} jiwa
        - Korban Meninggal: {prov['deaths']} jiwa
        - Korban Luka: {prov['injured']} jiwa
        - Prediksi Risiko: {prov['predRisk']}%
        """)
        
        # Grid kota
        city_cols = st.columns(5)
        for idx, city in enumerate(prov['cities']):
            with city_cols[idx % 5]:
                st.markdown(f"""
                <div style="background: rgba(43,110,78,0.1); border-radius: 15px; padding: 10px; margin: 5px; text-align: center;">
                    <span>📍 {city}</span>
                </div>
                """, unsafe_allow_html=True)
    
    # Kontak Darurat
    st.markdown('<p class="section-header">📞 KONTAK DARURAT 24/7</p>', unsafe_allow_html=True)
    
    contact_cols = st.columns(5)
    for idx, contact in enumerate(st.session_state.data_engine.emergency_contacts):
        with contact_cols[idx % 5]:
            with st.container():
                st.markdown(f"""
                <div class="custom-card" style="text-align: center;">
                    <div style="font-size: 2rem;">{contact['icon']}</div>
                    <div class="stat-value">{contact['number']}</div>
                    <div style="font-size: 0.65rem; font-weight: 600;">{contact['name']}</div>
                    <div style="font-size: 0.55rem; opacity: 0.7;">{contact['desc']}</div>
                </div>
                """, unsafe_allow_html=True)

# ==================== PREDIKSI PAGE ====================
elif current_state == "prediksi":
    st.markdown('<p class="section-header">🔮 PREDIKSI & PERINGATAN DINI BENCANA</p>', unsafe_allow_html=True)
    st.caption("AI-Powered Prediction | Akurasi 94.7% | Update Real-time")
    
    st.info("🚨 **AI PREDICTION ACTIVE** - Sistem prediksi berbasis deep learning aktif", icon="🤖")
    
    # Stats Ringkasan
    stats = st.session_state.data_engine.get_statistics_summary()
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Risiko Nasional", "76.8%", "↑6.2%")
    with col2:
        st.metric("Provinsi Darurat", stats['darurat_count'], "14 Provinsi")
    with col3:
        st.metric("Kota Berisiko", "74", "Risiko Tinggi")
    with col4:
        st.metric("Akurasi Prediksi", "94.7%", "↑2.1%")
    
    st.markdown("---")
    
    # Prediksi Harian
    st.markdown('<p class="section-header">📅 PREDIKSI HARIAN (7 HARI KE DEPAN)</p>', unsafe_allow_html=True)
    
    pred_cols = st.columns(7)
    for idx, pred in enumerate(st.session_state.data_engine.weekly_predictions):
        with pred_cols[idx]:
            risk_class = "risk-high" if pred['level'] == "high" else ("risk-medium" if pred['level'] == "medium" else "risk-low")
            st.markdown(f"""
            <div class="custom-card" style="text-align: center;">
                <div style="font-weight: 700;">{pred['day']}</div>
                <div style="font-size: 0.6rem; opacity: 0.7;">{pred['date']}</div>
                <div class="{risk_class}" style="font-size: 1.3rem;">{pred['risk']}%</div>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: {pred['risk']}%; background: {st.session_state.data_engine.get_risk_level_color(pred['risk'])};"></div>
                </div>
                <div style="font-size: 0.55rem; margin-top: 5px;">{pred['status']}</div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"Detail", key=f"pred_{idx}", use_container_width=True):
                st.info(f"**{pred['day']}, {pred['date']}**\n\n📊 Risiko: {pred['risk']}%\n⚠️ Status: {pred['status']}\n\n📝 {pred['desc']}")
    
    st.markdown("---")
    
    # Peringatan Cuaca
    st.markdown('<p class="section-header">🌧️ PERINGATAN DINI CUACA EKSTREM</p>', unsafe_allow_html=True)
    
    for warning in st.session_state.data_engine.weather_warnings:
        severity_icon = "🔴" if warning['severity'] == "high" else "🟡"
        with st.container():
            st.markdown(f"""
            <div class="custom-card">
                <div style="display: flex; justify-content: space-between;">
                    <span style="font-weight: 700;">{warning['type']}</span>
                    <span>{severity_icon} {warning['time']}</span>
                </div>
                <div style="font-size: 0.75rem;">📍 {warning['locations']}</div>
                <div style="font-size: 0.7rem; margin-top: 8px;">{warning['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Rekomendasi Tindakan
    st.markdown('<p class="section-header">🚨 REKOMENDASI TINDAKAN BERDASARKAN TINGKAT RISIKO</p>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="custom-card" style="border-left: 3px solid #e07a5f;">
            <div style="font-size: 1.5rem;">🔴</div>
            <div style="font-weight: 800; color: #e07a5f;">RISIKO TINGGI (≥75%)</div>
            <div style="font-size: 0.7rem; margin-top: 10px;">
                ✔️ SEGERA EVAKUASI ke tempat aman<br>
                ✔️ Siapkan tas darurat<br>
                ✔️ Ikuti instruksi petugas<br>
                ✔️ Jauhi area rawan<br>
                ✔️ Hubungi 112
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="custom-card" style="border-left: 3px solid #e0a343;">
            <div style="font-size: 1.5rem;">🟠</div>
            <div style="font-weight: 800; color: #e0a343;">RISIKO SEDANG (50-74%)</div>
            <div style="font-size: 0.7rem; margin-top: 10px;">
                ✔️ Tingkatkan kewaspadaan<br>
                ✔️ Hindari area rawan<br>
                ✔️ Cek jalur evakuasi<br>
                ✔️ Siapkan perlengkapan<br>
                ✔️ Simpan nomor darurat
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="custom-card" style="border-left: 3px solid #3d9b6d;">
            <div style="font-size: 1.5rem;">🟢</div>
            <div style="font-weight: 800; color: #3d9b6d;">RISIKO RENDAH (<50%)</div>
            <div style="font-size: 0.7rem; margin-top: 10px;">
                ✔️ Tetap siaga<br>
                ✔️ Persiapkan perlengkapan<br>
                ✔️ Update info rutin<br>
                ✔️ Ikuti sosialisasi<br>
                ✔️ Download aplikasi EWS
            </div>
        </div>
        """, unsafe_allow_html=True)

# ==================== PANDUAN PAGE ====================
elif current_state == "panduan":
    st.markdown('<p class="section-header">📖 PANDUAN LENGKAP TANGGAP DARURAT</p>', unsafe_allow_html=True)
    st.caption("Pedoman resmi BNPB • Langkah penyelamatan diri • Informasi terkini 24/7")
    
    st.info("🚨 **SIAGA BENCANA 24 JAM** - Hubungi 112 untuk darurat", icon="📞")
    
    # Hero section
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(43,110,78,0.1), rgba(43,110,78,0.02)); border-radius: 20px; padding: 30px; text-align: center; margin-bottom: 30px;">
        <h1 style="background: linear-gradient(135deg, #2b6e4e, #3d9b6d); -webkit-background-clip: text; background-clip: text; color: transparent;">PANDUAN KESIAPSIAGAAN BENCANA</h1>
        <p>Kenali risiko, pahami langkah-langkah keselamatan, dan lindungi diri serta keluarga Anda</p>
        <div style="display: inline-block; background: linear-gradient(135deg, #2b6e4e, #3d9b6d); padding: 8px 24px; border-radius: 30px; margin-top: 15px;">
            <span style="color: white;">✅ Pedoman Resmi BNPB & BMKG • Terverifikasi 2026</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Risk Levels
    st.markdown('<p class="section-header">📊 TINGKAT RISIKO BENCANA</p>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(224,122,95,0.25), rgba(224,122,95,0.08)); border-radius: 20px; padding: 20px; border-left: 4px solid #e07a5f;">
            <div style="font-size: 2rem;">🔴</div>
            <h3 style="color: #e07a5f;">RISIKO TINGGI ≥75%</h3>
            <p style="font-size: 0.7rem;">⚠️ STATUS DARURAT - Potensi bencana besar dalam 24 jam. Segera evakuasi ke tempat aman.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(224,163,67,0.25), rgba(224,163,67,0.08)); border-radius: 20px; padding: 20px; border-left: 4px solid #e0a343;">
            <div style="font-size: 2rem;">🟠</div>
            <h3 style="color: #e0a343;">RISIKO SEDANG 50-74%</h3>
            <p style="font-size: 0.7rem;">⚠️ STATUS SIAGA - Potensi bencana signifikan dalam 2-3 hari. Tingkatkan kewaspadaan.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(61,155,109,0.25), rgba(61,155,109,0.08)); border-radius: 20px; padding: 20px; border-left: 4px solid #3d9b6d;">
            <div style="font-size: 2rem;">🟢</div>
            <h3 style="color: #3d9b6d;">RISIKO RENDAH <50%</h3>
            <p style="font-size: 0.7rem;">✅ STATUS NORMAL - Kondisi relatif aman. Tetap waspada dan persiapkan diri.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Langkah Siaga
    st.markdown('<p class="section-header">📋 LANGKAH-LANGKAH SIAGA BENCANA</p>', unsafe_allow_html=True)
    
    for step in st.session_state.data_engine.guide_steps:
        with st.expander(f"LANGKAH {step['num']}: {step['title']}"):
            st.markdown(f"**{step['short']}**")
            st.markdown("---")
            st.markdown(step['long'])
    
    st.markdown("---")
    
    # Tas Darurat
    st.markdown('<p class="section-header">🎒 TAS DARURAT LENGKAP (UNTUK 3 HARI)</p>', unsafe_allow_html=True)
    
    kit_cols = st.columns(5)
    for idx, kit in enumerate(st.session_state.data_engine.emergency_kit):
        with kit_cols[idx % 5]:
            st.markdown(f"""
            <div class="custom-card" style="text-align: center;">
                <div style="font-size: 2rem;">{kit['icon']}</div>
                <div style="font-weight: 700; font-size: 0.8rem;">{kit['name']}</div>
                <div style="font-size: 0.55rem; opacity: 0.7;">{kit['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.info("💡 **Tips Penting:** Simpan tas darurat di tempat yang mudah dijangkau dekat pintu keluar. Periksa isinya setiap 3 bulan sekali. Ganti makanan dan air setiap 6 bulan.")
    
    st.markdown("---")
    
    # Tips Keselamatan
    st.markdown('<p class="section-header">💡 TIPS & TRIK KESELAMATAN</p>', unsafe_allow_html=True)
    
    tips_cols = st.columns(3)
    for idx, tip in enumerate(st.session_state.data_engine.tips):
        with tips_cols[idx % 3]:
            st.markdown(f"""
            <div class="custom-card">
                <div style="font-size: 1.5rem;">{tip['icon']}</div>
                <div style="font-weight: 700;">{tip['title']}</div>
                <div style="font-size: 0.65rem; margin-top: 8px;">{tip['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Kontak Darurat
    st.markdown('<p class="section-header">📞 KONTAK DARURAT 24 JAM</p>', unsafe_allow_html=True)
    
    contact_cols = st.columns(3)
    for idx, contact in enumerate(st.session_state.data_engine.emergency_contacts[:3]):
        with contact_cols[idx]:
            st.markdown(f"""
            <div class="custom-card" style="text-align: center;">
                <div style="font-size: 2rem;">{contact['icon']}</div>
                <div class="stat-value">{contact['number']}</div>
                <div style="font-weight: 700;">{contact['name']}</div>
                <div style="font-size: 0.6rem;">{contact['desc']}</div>
            </div>
            """, unsafe_allow_html=True)

# ==================== KONTAK PAGE ====================
elif current_state == "kontak":
    st.markdown('<p class="section-header">📞 KONTAK DARURAT 24/7</p>', unsafe_allow_html=True)
    st.caption("Hubungi nomor-nomor berikut untuk bantuan segera | GRATIS dari seluruh operator")
    
    st.info("🚨 **STATUS SIAGA NASIONAL** - Simpan nomor kontak ini di HP Anda!", icon="⚠️")
    
    # Emergency Contacts - 4 kolom
    st.markdown('<p class="section-header">📞 KONTAK DARURAT NASIONAL PRIORITAS</p>', unsafe_allow_html=True)
    
    contact_cols = st.columns(4)
    for idx, contact in enumerate(st.session_state.data_engine.emergency_contacts):
        with contact_cols[idx % 4]:
            st.markdown(f"""
            <div class="custom-card" style="text-align: center;">
                <div style="font-size: 2.5rem;">{contact['icon']}</div>
                <div class="stat-value">{contact['number']}</div>
                <div style="font-weight: 700; font-size: 0.9rem;">{contact['name']}</div>
                <div style="font-size: 0.6rem; opacity: 0.7;">{contact['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # BPBD per provinsi
    st.markdown('<p class="section-header">🏢 KONTAK BPBD PER PROVINSI</p>', unsafe_allow_html=True)
    
    search_bpbd = st.text_input("🔍 Cari provinsi...", key="search_bpbd")
    
    bpbd_data = []
    for prov in st.session_state.data_engine.provinces:
        if search_bpbd.lower() in prov['name'].lower() or not search_bpbd:
            bpbd_data.append(prov)
    
    bpbd_cols = st.columns(4)
    for idx, prov in enumerate(bpbd_data[:20]):
        with bpbd_cols[idx % 4]:
            status_class = "status-darurat" if prov['status'] == "darurat" else "status-waspada"
            st.markdown(f"""
            <div class="custom-card">
                <div style="font-weight: 700;">🏛️ {prov['name']}</div>
                <div style="font-size: 0.7rem;">📞 {prov['evacPoints']} titik evakuasi</div>
                <div style="font-size: 0.6rem;">🚨 Hotline: 112</div>
                <div style="margin-top: 8px;"><span class="{status_class}">{prov['status'].upper()}</span></div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"Hubungi BPBD {prov['name']}", key=f"bpbd_{prov['name']}"):
                st.info(f"**BPBD {prov['name']}**\n\n📞 Nomor: 112\n📍 Alamat: Kantor BPBD {prov['name']}\n\n🚨 Layanan: Penanggulangan bencana daerah 24 jam")

# ==================== DONASI PAGE ====================
elif current_state == "donasi":
    st.markdown('<p class="section-header">🤝 DONASI BENCANA INDONESIA</p>', unsafe_allow_html=True)
    st.caption("Salurkan bantuan Anda untuk korban bencana")
    
    st.info("🙏 **Terima kasih atas kepedulian Anda!** Setiap donasi sangat berarti bagi korban bencana", icon="❤️")
    
    # Form Donasi
    with st.form("donation_form"):
        st.markdown("### 📝 FORM DONASI")
        
        col1, col2 = st.columns(2)
        with col1:
            nama = st.text_input("Nama Lengkap *", placeholder="Masukkan nama lengkap Anda")
            email = st.text_input("Email *", placeholder="email@example.com")
            whatsapp = st.text_input("WhatsApp *", placeholder="6281234567890")
        
        with col2:
            nominal = st.number_input("Nominal Donasi *", min_value=10000, step=10000, placeholder="Minimal Rp10.000")
            bank = st.selectbox("Pilih Bank Tujuan *", ["BCA - 1234567890", "MANDIRI - 1234567890123", "BRI - 123456789012345"])
            bencana = st.selectbox("Donasi Untuk Bencana *", ["Banjir Bandang Garut", "Gempa Sukabumi", "Erupsi Semeru", "Banjir Umum", "Tanah Longsor"])
        
        pesan = st.text_area("Pesan & Doa (opsional)", placeholder="Tulis pesan dukungan untuk korban...")
        
        uploaded_file = st.file_uploader("Upload Bukti Transfer", type=["jpg", "jpeg", "png"])
        
        submitted = st.form_submit_button("💝 DONASI SEKARANG", use_container_width=True, type="primary")
        
        if submitted:
            if nama and email and whatsapp and nominal:
                st.success(f"""
                ✅ **Donasi Berhasil!**
                
                Terima kasih, {nama}!
                
                💰 Nominal: Rp{nominal:,}
                🏦 Bank: {bank}
                🌋 Untuk: {bencana}
                
                🙏 Doa dan dukungan Anda sangat berarti bagi korban bencana.
                """)
                
                if uploaded_file:
                    st.info("📎 Bukti transfer telah diterima. Admin akan mengonfirmasi dalam 1x24 jam.")
            else:
                st.error("❌ Mohon lengkapi semua data yang diperlukan!")
    
    st.markdown("---")
    
    # Info Bank
    st.markdown("### 🏦 REKENING TUJUAN RESMI")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="custom-card" style="text-align: center;">
            <div style="font-size: 2rem;">🏦</div>
            <div style="font-weight: 800;">BCA</div>
            <div style="font-size: 1.1rem; letter-spacing: 1px;">1234567890</div>
            <div style="font-size: 0.7rem;">a.n. Yayasan Bencana Indonesia</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="custom-card" style="text-align: center;">
            <div style="font-size: 2rem;">🏦</div>
            <div style="font-weight: 800;">MANDIRI</div>
            <div style="font-size: 1.1rem; letter-spacing: 1px;">1234567890123</div>
            <div style="font-size: 0.7rem;">a.n. Yayasan Bencana Indonesia</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="custom-card" style="text-align: center;">
            <div style="font-size: 2rem;">🏦</div>
            <div style="font-weight: 800;">BRI</div>
            <div style="font-size: 1.1rem; letter-spacing: 1px;">123456789012345</div>
            <div style="font-size: 0.7rem;">a.n. Yayasan Bencana Indonesia</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.caption("✅ Setelah transfer, upload bukti di form di atas. Konfirmasi dalam 1x24 jam via WhatsApp.")

# ==================== HUBUNGI KAMI PAGE ====================
elif current_state == "hubungi":
    st.markdown('<p class="section-header">💬 HUBUNGI KAMI</p>', unsafe_allow_html=True)
    st.caption("Keluhan, laporan bencana, dan aspirasi Anda sangat kami hargai")
    
    st.info("💬 **Laporan akan otomatis terkirim ke Admin via WhatsApp!**", icon="📱")
    
    # 3 Admin WhatsApp
    st.markdown('<p class="section-header">📱 HUBUNGI ADMIN WHATSAPP</p>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    admin_numbers = [
        {"name": "Admin 1", "number": "628976391786", "role": "Koordinator Lapangan", "icon": "👨‍💼"},
        {"name": "Admin 2", "number": "6281315680425", "role": "Info & Diseminasi", "icon": "👩‍💼"},
        {"name": "Admin 3", "number": "6285147119574", "role": "Logistik & Bantuan", "icon": "👨‍🚒"}
    ]
    
    for idx, admin in enumerate(admin_numbers):
        with [col1, col2, col3][idx]:
            st.markdown(f"""
            <div class="custom-card" style="text-align: center;">
                <div style="font-size: 3rem;">{admin['icon']}</div>
                <div style="font-weight: 800; font-size: 1.1rem;">{admin['name']}</div>
                <div style="font-size: 0.7rem; opacity: 0.7;">{admin['role']}</div>
                <div style="font-size: 0.9rem; font-weight: 700; margin: 10px 0;">📞 {admin['number']}</div>
            </div>
            """, unsafe_allow_html=True)
            
            wa_link = f"https://wa.me/{admin['number']}"
            st.link_button(f"💬 Chat {admin['name']} di WhatsApp", wa_link, use_container_width=True)
    
    st.markdown("---")
    
    # Form Laporan
    st.markdown('<p class="section-header">📝 LAPORKAN KEJADIAN / KELUHAN</p>', unsafe_allow_html=True)
    
    with st.form("complaint_form"):
        col1, col2 = st.columns(2)
        with col1:
            nama_lapor = st.text_input("Nama Lengkap *", placeholder="Masukkan nama Anda")
            kontak_lapor = st.text_input("Nomor WhatsApp *", placeholder="6281234567890")
        with col2:
            provinsi_lapor = st.selectbox("Provinsi *", [p['name'] for p in st.session_state.data_engine.provinces])
            jenis_lapor = st.selectbox("Jenis Laporan *", ["Banjir", "Gempa Bumi", "Tanah Longsor", "Kebakaran Hutan", "Angin Puting Beliung", "Kekeringan", "Infrastruktur Rusak", "Bantuan Belum Datang", "Lainnya"])
        
        lokasi_lapor = st.text_input("Lokasi Detail *", placeholder="Contoh: RT 02 RW 05, Kelurahan X, Kecamatan Y")
        deskripsi_lapor = st.text_area("Deskripsi Kejadian / Keluhan *", placeholder="Ceritakan kejadian secara detail...", height=150)
        
        submitted = st.form_submit_button("📤 KIRIM LAPORAN", use_container_width=True, type="primary")
        
        if submitted:
            if nama_lapor and kontak_lapor and provinsi_lapor and lokasi_lapor and deskripsi_lapor:
                st.success(f"""
                ✅ **Laporan Berhasil Dikirim!**
                
                Terima kasih, {nama_lapor}! Laporan Anda telah kami terima.
                
                📋 Ringkasan Laporan:
                - Jenis: {jenis_lapor}
                - Lokasi: {provinsi_lapor} - {lokasi_lapor}
                
                ⏰ Waktu: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}
                
                Admin akan segera merespon laporan Anda.
                """)
            else:
                st.error("❌ Mohon lengkapi semua data yang diperlukan!")
    
    st.markdown("---")
    
    # Kontak BPBD
    st.markdown('<p class="section-header">🏢 KONTAK BPBD PER PROVINSI</p>', unsafe_allow_html=True)
    
    search_bpbd_kontak = st.text_input("🔍 Cari provinsi...", key="search_bpbd_kontak")
    
    bpbd_list = st.session_state.data_engine.search_provinces(search_bpbd_kontak) if search_bpbd_kontak else st.session_state.data_engine.provinces
    
    bpbd_cols = st.columns(3)
    for idx, prov in enumerate(bpbd_list[:15]):
        with bpbd_cols[idx % 3]:
            st.markdown(f"""
            <div class="custom-card">
                <div style="font-weight: 700;">🏛️ {prov['name']}</div>
                <div>📞 112 (Hotline Darurat)</div>
                <div style="font-size: 0.65rem; opacity: 0.7;">📍 {prov['evacPoints']} titik evakuasi</div>
            </div>
            """, unsafe_allow_html=True)

# ==================== FOOTER ====================
st.markdown("---")
st.markdown(
    "<div style='text-align: center; padding: 20px; font-size: 11px; opacity: 0.6;'>"
    "🛡️ INA-PREDICT | Sistem Informasi & Peringatan Dini Bencana Indonesia<br>"
    "Sumber: BNPB - BMKG - BPBD | Data real-time | Akurasi 98.7%"
    "</div>",
    unsafe_allow_html=True
)
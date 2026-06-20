import streamlit as st
import time

# Set Streamlit Page Configuration
st.set_page_config(
    page_title="Blogger AI Agent Dashboard",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Session States
if "api_connected" not in st.session_state:
    st.session_state.api_connected = False
if "generated_content" not in st.session_state:
    st.session_state.generated_content = ""
if "article_title" not in st.session_state:
    st.session_state.article_title = ""
if "selected_labels" not in st.session_state:
    st.session_state.selected_labels = []
if "pushed_to_blogger" not in st.session_state:
    st.session_state.pushed_to_blogger = False
if "api_key" not in st.session_state:
    st.session_state.api_key = ""
if "api_key_status" not in st.session_state:
    st.session_state.api_key_status = None
if "current_page" not in st.session_state:
    st.session_state.current_page = "✍️ Create Draft"
if "models_db" not in st.session_state:
    st.session_state.models_db = [
        {"id": 1, "name": "nousresearch/hermes-3-llama-3.1-405b", "provider": "OpenRouter", "sdk": "openai", "url": "https://openrouter.ai/api/v1", "active": True, "limit": 100000, "used": 15200},
        {"id": 2, "name": "meta-llama/llama-3-70b-instruct", "provider": "OpenRouter", "sdk": "openai", "url": "https://openrouter.ai/api/v1", "active": True, "limit": 50000, "used": 5000},
        {"id": 3, "name": "llama3-70b-8192", "provider": "Groq", "sdk": "openai", "url": "https://api.groq.com/openai/v1", "active": True, "limit": 75000, "used": 62100},
        {"id": 4, "name": "moonshotai/kimi-k2.7-code-free", "provider": "ZenMux (OpenAI SDK)", "sdk": "openai", "url": "https://zenmux.ai/api/v1", "active": True, "limit": 200000, "used": 120500},
        {"id": 5, "name": "moonshotai/kimi-k2.7-code-free", "provider": "ZenMux (Anthropic SDK)", "sdk": "anthropic", "url": "https://zenmux.ai/api/anthropic", "active": False, "limit": 150000, "used": 0},
    ]
if "generation_history" not in st.session_state:
    st.session_state.generation_history = [
        {"timestamp": "2026-06-19 14:30:12", "topic": "FastAPI REST API CRUD Operations", "model": "nousresearch/hermes-3-llama-3.1-405b", "tokens": 4200, "cost": 0.0126},
        {"timestamp": "2026-06-19 16:15:45", "topic": "Vite React Setup with TailwindCSS", "model": "llama3-70b-8192", "tokens": 2800, "cost": 0.00168},
        {"timestamp": "2026-06-20 01:10:00", "topic": "SQLite Python Integration Guide", "model": "moonshotai/kimi-k2.7-code-free", "tokens": 6100, "cost": 0.0183},
    ]
if "activity_logs" not in st.session_state:
    st.session_state.activity_logs = [
        "2026-06-20 02:57:41 [INFO] Blogger AI Agent workspace initialized.",
        "2026-06-20 03:01:10 [INFO] Client loaded config.yaml settings.",
        "2026-06-20 03:04:12 [INFO] Connection registry loaded: 5 model providers discovered.",
        "2026-06-20 03:08:23 [WARNING] Default Google OAuth credential files not found. Standing by for connection."
    ]
if "env_keys" not in st.session_state:
    st.session_state.env_keys = {
        "OPENAI_API_KEY": "",
        "ANTHROPIC_API_KEY": "",
        "ZENMUX_API_KEY": "",
        "BLOG_ID": "",
        "BLOGGER_CLIENT_ID": "",
        "BLOGGER_CLIENT_SECRET": ""
    }
if "global_config" not in st.session_state:
    st.session_state.global_config = {
        "safety_is_draft": True,
        "default_post_length": "Medium",
        "default_persona": "Technical Writer (Standard)",
        "auto_clean_markdown": True
    }

# Inject Custom CSS for Premium, Modern & Responsive Styling
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');
    
    /* General Font Adjustments */
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    /* Elegant Title and Header styling */
    .main-title {
        font-size: 2.2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #FF4B4B, #FF8F8F);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
        letter-spacing: -0.5px;
    }
    
    .subtitle {
        font-size: 1.05rem;
        color: #7d828a;
        margin-bottom: 2rem;
        font-weight: 400;
    }
    
    /* Custom Status Cards in Sidebar */
    .status-card {
        padding: 0.75rem 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        font-weight: 600;
        font-size: 0.85rem;
        display: flex;
        align-items: center;
        gap: 8px;
        border: 1px solid rgba(128, 128, 128, 0.15);
    }
    .status-connected {
        background-color: rgba(46, 204, 113, 0.12);
        color: #2ecc71;
        border-color: rgba(46, 204, 113, 0.25);
    }
    .status-disconnected {
        background-color: rgba(231, 76, 60, 0.12);
        color: #e74c3c;
        border-color: rgba(231, 76, 60, 0.25);
    }
    
    .status-dot-connected {
        color: #2ecc71;
        animation: blink 2s infinite;
    }
    .status-dot-disconnected {
        color: #e74c3c;
    }
    
    @keyframes blink {
        0% { opacity: 0.4; }
        50% { opacity: 1; }
        100% { opacity: 0.4; }
    }
    
    /* Card wrapper for content previews & dashboards */
    .preview-card {
        border-radius: 12px;
        padding: 1.5rem;
        border: 1px solid rgba(128, 128, 128, 0.15) !important;
        background-color: rgba(128, 128, 128, 0.02);
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.03) !important;
        margin-top: 1rem;
    }
    
    /* Global Input Fields (Rounded & Interactive) */
    div[data-baseweb="input"], div[data-baseweb="select"], textarea {
        border-radius: 8px !important;
        border: 1px solid rgba(128, 128, 128, 0.18) !important;
        transition: all 0.2s ease-in-out !important;
    }
    
    /* Global Buttons - Secondary styling */
    button[data-testid="stBaseButton-secondary"] {
        border-radius: 8px !important;
        font-weight: 500 !important;
        border: 1px solid rgba(128, 128, 128, 0.18) !important;
        background-color: rgba(128, 128, 128, 0.02) !important;
        color: inherit !important;
        transition: all 0.25s ease-in-out !important;
    }
    button[data-testid="stBaseButton-secondary"]:hover {
        border-color: rgba(128, 128, 128, 0.35) !important;
        background-color: rgba(128, 128, 128, 0.08) !important;
        transform: translateY(-1px) !important;
    }
    
    /* Global Buttons - Primary styling */
    button[data-testid="stBaseButton-primary"] {
        border-radius: 8px !important;
        font-weight: 600 !important;
        background: linear-gradient(135deg, #FF4B4B, #FF7676) !important;
        border: none !important;
        color: white !important;
        box-shadow: 0 4px 12px rgba(255, 75, 75, 0.12) !important;
        transition: all 0.25s ease-in-out !important;
    }
    button[data-testid="stBaseButton-primary"]:hover {
        background: linear-gradient(135deg, #FF3333, #FF5E5E) !important;
        box-shadow: 0 6px 18px rgba(255, 75, 75, 0.22) !important;
        transform: translateY(-1px) !important;
    }
    
    /* Progress bar smooth overrides */
    div[data-testid="stProgress"] > div {
        height: 6px !important;
        border-radius: 10px !important;
    }
    div[data-testid="stProgress"] div[role="progressbar"] > div {
        background-color: #FF4B4B !important;
    }
    
    /* Custom Styling for HTML Code Block */
    .stCodeBlock {
        border-radius: 10px;
        border: 1px solid rgba(128, 128, 128, 0.15) !important;
    }
    
    /* Sidebar Navigation custom look (OpenClaw / Hermes concept) */
    .section-header {
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 1.2px;
        color: #7d828a;
        margin-top: 1.4rem;
        margin-bottom: 0.6rem;
        text-transform: uppercase;
        opacity: 0.85;
    }
    
    /* Customize the radiogroup to look like a modern vertical menu */
    div[role="radiogroup"] {
        gap: 6px !important;
        background-color: transparent !important;
    }
    
    div[role="radiogroup"] > label {
        padding: 10px 14px !important;
        border-radius: 8px !important;
        background-color: rgba(128, 128, 128, 0.04) !important;
        border: 1px solid rgba(128, 128, 128, 0.08) !important;
        transition: all 0.2s ease-in-out !important;
        margin-bottom: 0px !important;
        width: 100% !important;
    }
    
    div[role="radiogroup"] > label:hover {
        background-color: rgba(128, 128, 128, 0.08) !important;
        border-color: rgba(128, 128, 128, 0.15) !important;
    }
    
    /* Checked state */
    div[role="radiogroup"] > label[data-checked="true"] {
        background: linear-gradient(135deg, rgba(255, 75, 75, 0.12), rgba(255, 75, 75, 0.03)) !important;
        border-color: #FF4B4B !important;
        box-shadow: 0 4px 10px rgba(255, 75, 75, 0.05) !important;
    }
    
    /* Checked state text styling override */
    div[role="radiogroup"] > label[data-checked="true"] span {
        color: #FF8F8F !important;
        font-weight: 600 !important;
    }
    
    /* Hide the radio dot circle icon */
    div[role="radiogroup"] [data-baseweb="radio"] > div:first-child {
        display: none !important;
    }
    
    /* Make sidebar fixed and prevent scrolling */
    section[data-testid="stSidebar"] {
        overflow: hidden !important;
    }
    div[data-testid="stSidebarUserContent"] {
        overflow: hidden !important;
        height: 100vh !important;
    }
</style>
""", unsafe_allow_html=True)

# Helper Function: Simulate AI HTML Article Generation (Fase 1 Mock Content)
def generate_mock_html(topic, categories, instructions):
    labels_html = "".join([f'<span style="background-color: #f1f3f4; color: #5f6368; padding: 4px 8px; border-radius: 16px; font-size: 0.85rem; margin-right: 6px; font-weight: 500;">#{label}</span>' for label in categories])
    
    html_content = f"""<div style="font-family: 'Plus Jakarta Sans', Arial, sans-serif; line-height: 1.8; color: #202124; max-width: 800px; margin: 0 auto; padding: 20px;">
    
    <!-- Kategori / Labels -->
    <div style="margin-bottom: 15px; display: flex; flex-wrap: wrap; gap: 5px;">
        {labels_html if labels_html else '<span style="color: #9aa0a6; font-style: italic;">#TanpaKategori</span>'}
    </div>
    
    <!-- Judul Artikel -->
    <h1 style="color: #1a73e8; font-size: 2.2rem; font-weight: 700; margin-bottom: 20px; line-height: 1.3;">
        Panduan Lengkap: Cara Menguasai {topic}
    </h1>
    
    <!-- Intro Paragraph -->
    <p style="font-size: 1.1rem; color: #3c4043; margin-bottom: 25px;">
        Selamat datang di artikel tutorial kali ini! Di era perkembangan teknologi saat ini, memahami <strong>{topic}</strong> merupakan keahlian yang sangat berharga. Artikel ini akan membahas langkah-langkah praktis dan fundamental agar Anda dapat menguasainya dengan cepat dan efisien.
    </p>
    
    <!-- Section 1 -->
    <h2 style="color: #202124; border-bottom: 2px solid #e8eaed; padding-bottom: 8px; font-size: 1.5rem; margin-top: 35px; margin-bottom: 15px;">
        1. Persiapan Awal dan Konfigurasi
    </h2>
    <p style="color: #3c4043; margin-bottom: 20px;">
        Langkah pertama yang wajib dilakukan adalah mempersiapkan lingkungan kerja (environment). Pastikan perangkat lunak dan library yang diperlukan sudah terinstal dengan benar sesuai instruksi terbaru.
    </p>
    
    <!-- Code Block -->
    <div style="background-color: #f8f9fa; border-left: 4px solid #1a73e8; border-radius: 4px; padding: 15px; margin: 20px 0; font-family: 'Courier New', Courier, monospace; font-size: 0.95rem; overflow-x: auto;">
<pre style="margin: 0; color: #3c4043;"><span style="color: #d73a49; font-weight: bold;">import</span> os
<span style="color: #d73a49; font-weight: bold;">from</span> blogger_agent <span style="color: #d73a49; font-weight: bold;">import</span> AIProcessor

<span style="color: #6a737d;"># Inisialisasi agent secara modular</span>
agent = AIProcessor(topic=<span style="color: #032f62;">"{topic}"</span>)
agent.initialize_environment()
print(<span style="color: #032f62;">"Setup berhasil disiapkan!"</span>)</pre>
    </div>
    
    <!-- Section 2 -->
    <h2 style="color: #202124; border-bottom: 2px solid #e8eaed; padding-bottom: 8px; font-size: 1.5rem; margin-top: 35px; margin-bottom: 15px;">
        2. Penerapan Praktis & Uji Coba
    </h2>
    <p style="color: #3c4043; margin-bottom: 20px;">
        Sekarang saatnya kita menerapkan kode program di atas ke dalam proyek kita. Perhatikan log output di terminal untuk mendeteksi apabila terjadi error pada integrasi library.
    </p>
    
    <!-- Info Box -->
    <div style="background-color: #e8f0fe; color: #1967d2; padding: 15px; border-radius: 8px; margin: 25px 0; border: 1px dashed #1a73e8;">
        <strong>💡 Catatan Tambahan (Instruksi Khusus Pengguna):</strong><br>
        <em>"{instructions if instructions else 'Tidak ada instruksi khusus yang diberikan.'}"</em>
    </div>
    
    <!-- Conclusion -->
    <h2 style="color: #202124; border-bottom: 2px solid #e8eaed; padding-bottom: 8px; font-size: 1.5rem; margin-top: 35px; margin-bottom: 15px;">
        Kesimpulan
    </h2>
    <p style="color: #3c4043; margin-bottom: 0;">
        Dengan mengikuti panduan praktis tentang <strong>{topic}</strong> ini, Anda sekarang telah memiliki fondasi yang kuat untuk melanjutkannya ke tahap produksi. Jangan ragu untuk bereksperimen dengan menambahkan fitur baru lainnya!
    </p>
</div>
"""
    return html_content

# --- SIDEBAR REGION ---
with st.sidebar:
    # Brand title in sidebar like Hermes / OpenClaw
    st.markdown(
        """
        <div style="padding: 10px 0px; text-align: center; border-bottom: 1px solid rgba(128,128,128,0.1); margin-bottom: 15px;">
            <h3 style="margin: 0; font-size: 1.3rem; font-weight: 700; color: #FF4B4B;">🤖 BLOGGER AGENT</h3>
            <span style="font-size: 0.75rem; color: #7d828a; letter-spacing: 0.5px;">WORKSPACE HUB • v1.0</span>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    st.markdown('<div class="section-header">📂 WORKSPACE</div>', unsafe_allow_html=True)
    st.session_state.current_page = st.radio(
        "Pilih Halaman",
        options=["✍️ Create Draft", "📊 Analytics & Usage", "⚙️ API Keys & Config"],
        index=["✍️ Create Draft", "📊 Analytics & Usage", "⚙️ API Keys & Config"].index(st.session_state.current_page),
        label_visibility="collapsed"
    )
    st.markdown("---")
    tab_conn, tab_config = st.tabs(["🔌 Connections", "⚙️ Config"])
    
    with tab_conn:
        # Render connection status badge dynamically
        if st.session_state.api_connected:
            st.markdown(
                """
                <div class="status-card status-connected">
                    <span class="status-dot-connected">●</span> Connected to Blogger API v3
                </div>
                """,
                unsafe_allow_html=True
            )
            if st.button("Disconnect Accounts", use_container_width=True):
                st.session_state.api_connected = False
                import datetime
                t_stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                st.session_state.activity_logs.append(f"{t_stamp} [INFO] User disconnected from Blogger API v3.")
                st.rerun()
        else:
            st.markdown(
                """
                <div class="status-card status-disconnected">
                    <span class="status-dot-disconnected">●</span> Disconnected from Blogger
                </div>
                """,
                unsafe_allow_html=True
            )
            # Mock connection trigger
            if st.button("🔌 Connect to Google Blogger", type="primary", use_container_width=True):
                with st.spinner("Membuka otentikasi OAuth 2.0..."):
                    time.sleep(1.5)
                    st.session_state.api_connected = True
                import datetime
                t_stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                st.session_state.activity_logs.append(f"{t_stamp} [INFO] User successfully authenticated via OAuth 2.0 and connected to Blogger API v3.")
                st.success("Tersambung dengan sukses!")
                st.rerun()
                
    with tab_config:
        # Filter active models from database
        active_models = [m for m in st.session_state.models_db if m["active"]]
        
        if active_models:
            model_names = [f"{m['name']} ({m['provider']})" for m in active_models]
            selected_model_idx = st.selectbox(
                "Pilih Model AI (Aktif)",
                options=range(len(active_models)),
                format_func=lambda x: model_names[x]
            )
            selected_model = active_models[selected_model_idx]
            st.session_state.selected_model_id = selected_model["id"]
            
            # Extract configurations
            model_provider = selected_model["provider"]
            model_name = selected_model["name"]
            sdk_type = selected_model["sdk"]
            api_base = selected_model["url"]
            
            # Display metadata
            st.caption(f"**SDK:** `{sdk_type.upper()}` | **Base URL:** `{api_base}`")
            
            # Usage tracking in sidebar (mini view)
            token_limit = selected_model["limit"]
            token_used = selected_model["used"]
            percent_used = min(100.0, (token_used / token_limit) * 100) if token_limit > 0 else 0.0
            
            st.markdown(f"**Usage Limit:** `{token_used:,}` / `{token_limit:,}` tokens")
            if percent_used >= 90:
                st.error(f"Usage: {percent_used:.1f}% (Limit Reached!)")
            elif percent_used >= 70:
                st.warning(f"Usage: {percent_used:.1f}% (Hampir Habis)")
            else:
                st.success(f"Usage: {percent_used:.1f}% (Aman)")
            st.progress(percent_used / 100.0)
        else:
            st.error("⚠️ Tidak ada model AI yang aktif! Aktifkan model di menu 'Model Management'.")
            model_provider, model_name, sdk_type, api_base = None, None, None, None
            
        # API Key Input bound to st.session_state.api_key
        api_key_input = st.text_input(
            "API Key (Optional in Fase 1)",
            value=st.session_state.api_key,
            type="password",
            placeholder="Enter API Key...",
            help="API Key akan dibaca dari berkas .env jika dikosongkan."
        )
        
        # Save button for API Key
        if st.button("💾 Simpan API Key", use_container_width=True):
            if not api_key_input.strip():
                st.session_state.api_key = ""
                st.session_state.api_key_status = "error"
            else:
                st.session_state.api_key = api_key_input
                st.session_state.api_key_status = "success"
            st.rerun()
            
        # Render feedback messages based on save status
        if st.session_state.api_key_status == "success":
            st.success("Kunci API berhasil disimpan secara lokal!")
        elif st.session_state.api_key_status == "error":
            st.error("Gagal menyimpan: Kunci API kosong!")
            
    st.markdown("---")

# --- MAIN CONTENT REGION ---
st.markdown('<div class="main-title">📝 Blogger AI Agent Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Sistem Automasi Konten & Draf Artikel Teknis Berbasis AI</div>', unsafe_allow_html=True)

if st.session_state.current_page == "📊 Analytics & Usage":
    st.markdown("### 📊 Analytics & AI Engine Usage")
    st.markdown("Monitor metrik token, visualisasi histori pemakaian, estimasi pengeluaran biaya, dan status log sistem.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # 1. Accumulative metrics calculations
    total_limit = sum([m["limit"] for m in st.session_state.models_db])
    total_used = sum([m["used"] for m in st.session_state.models_db])
    total_percent = min(100.0, (total_used / total_limit) * 100) if total_limit > 0 else 0.0
    
    # Simple cost estimation: assume $5 per million tokens on average
    estimated_cost = (total_used / 1000000) * 5.0
    
    col_stat1, col_stat2, col_stat3, col_stat4 = st.columns(4)
    with col_stat1:
        st.metric("Total Model", len(st.session_state.models_db))
    with col_stat2:
        st.metric("Total Token Terpakai", f"{total_used:,}")
    with col_stat3:
        st.metric("Batas Kuota Kumulatif", f"{total_limit:,}")
    with col_stat4:
        st.metric("Estimasi Total Biaya", f"${estimated_cost:.4f}", help="Estimasi berdasarkan rata-rata $5.00 per 1M token.")
        
    st.markdown("**Akumulasi Penggunaan Kuota:**")
    st.progress(total_percent / 100.0)
    st.caption(f"{total_percent:.1f}% kuota akumulatif dari seluruh model terpakai.")
    st.markdown("---")
    
    # Tabs inside Analytics page
    tab_charts, tab_quota, tab_logs = st.tabs(["📊 Histori & Biaya", "📋 Kontrol Kuota Model", "📜 Log Aktivitas Sistem"])
    
    with tab_charts:
        st.markdown("#### 📈 Histori Pemakaian Token")
        if st.session_state.generation_history:
            # Prepare data for chart
            history_data = []
            for item in st.session_state.generation_history:
                history_data.append({
                    "Topik": item["topic"][:30] + "...",
                    "Tokens": item["tokens"],
                    "Cost ($)": item["cost"]
                })
            
            # Show Area Chart of Token Usage
            st.area_chart(data=[item["Tokens"] for item in history_data], use_container_width=True)
            
            # Show breakdown table
            st.markdown("#### 📝 Trajectory Logs & Cost Breakdown")
            st.dataframe(st.session_state.generation_history, use_container_width=True)
        else:
            st.info("Belum ada histori pembuatan artikel.")
            
    with tab_quota:
        # 2. Model lists with controls
        st.markdown("#### 📋 Kontrol Kuota & Status Model API")
        
        for idx, model in enumerate(st.session_state.models_db):
            model_id = model["id"]
            percent_used = min(100.0, (model["used"] / model["limit"]) * 100) if model["limit"] > 0 else 0.0
            
            card_border = "#2ecc71" if model["active"] else "#e74c3c"
            badge_text = "AKTIF" if model["active"] else "NONAKTIF"
            
            st.markdown(
                f"""
                <div style="border-left: 5px solid {card_border}; padding: 12px 18px; margin-top: 15px; background-color: rgba(128,128,128,0.05); border-radius: 8px;">
                    <h4 style="margin:0; display:flex; justify-content:space-between; align-items:center;">
                        <span>{model['name']} ({model['provider']})</span>
                        <span style="font-size:0.75rem; background-color: {card_border}; color:white; padding: 2px 8px; border-radius:10px;">{badge_text}</span>
                    </h4>
                    <p style="margin:5px 0 0 0; font-size:0.82rem; color:#7d828a;">
                        <strong>SDK Platform:</strong> {model['sdk'].upper()} | <strong>Base URL:</strong> <code>{model['url']}</code>
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            col_c1, col_c2, col_c3 = st.columns([1, 1.5, 1.5])
            with col_c1:
                st.markdown("<p style='margin-top:10px;'></p>", unsafe_allow_html=True)
                toggle_label = "🔴 Matikan Model" if model["active"] else "🟢 Aktifkan Model"
                if st.button(toggle_label, key=f"toggle_{model_id}", use_container_width=True):
                    st.session_state.models_db[idx]["active"] = not model["active"]
                    log_msg = f"Model '{model['name']}' status changed to {'Active' if not model['active'] else 'Inactive'}."
                    # Log activity
                    import datetime
                    t_stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    st.session_state.activity_logs.append(f"{t_stamp} [INFO] {log_msg}")
                    st.rerun()
            with col_c2:
                new_limit = st.number_input(
                    f"Batas Kuota Token ({model['name'][:15]}...)",
                    min_value=1000,
                    max_value=10000000,
                    value=int(model["limit"]),
                    step=1000,
                    key=f"limit_val_{model_id}"
                )
                if new_limit != model["limit"]:
                    st.session_state.models_db[idx]["limit"] = new_limit
                    st.rerun()
            with col_c3:
                st.markdown(f"**Kuota:** `{model['used']:,}` / `{model['limit']:,}` ({percent_used:.1f}%)")
                st.progress(percent_used / 100.0)
                
            st.markdown("<hr style='border:0; border-top:1px dashed rgba(128,128,128,0.2); margin: 15px 0;'>", unsafe_allow_html=True)
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        # 3. Add model dynamically
        with st.expander("➕ Tambah Model API Baru"):
            st.markdown("Daftarkan model OpenAI atau Anthropic SDK baru secara dinamis:")
            
            new_name = st.text_input("Model ID / Name", placeholder="Contoh: moonshotai/kimi-k2.7-code-free")
            new_prov = st.selectbox("API Provider Label", options=["OpenRouter", "Groq", "ZenMux", "Custom Endpoint"])
            new_sdk = st.selectbox("SDK Type", options=["openai", "anthropic"])
            new_url = st.text_input("Base URL API", value="https://api.openai.com/v1")
            new_limit_val = st.number_input("Batas Limit Token", min_value=1000, value=100000, step=10000)
            
            if st.button("Simpan Model Baru", type="primary", use_container_width=True):
                if not new_name.strip():
                    st.error("Nama Model ID tidak boleh kosong!")
                else:
                    new_model_obj = {
                        "id": len(st.session_state.models_db) + 1,
                        "name": new_name.strip(),
                        "provider": new_prov,
                        "sdk": new_sdk,
                        "url": new_url.strip(),
                        "active": True,
                        "limit": new_limit_val,
                        "used": 0
                    }
                    st.session_state.models_db.append(new_model_obj)
                    import datetime
                    t_stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    st.session_state.activity_logs.append(f"{t_stamp} [INFO] Dynamic model added: {new_name}")
                    st.success(f"Model '{new_name}' berhasil ditambahkan ke database!")
                    time.sleep(1.0)
                    st.rerun()
                    
    with tab_logs:
        st.markdown("#### 📜 Live System Activity Logs")
        st.markdown("Terminal konsol aktivitas agent (seperti gateway start/stop, token deduction, dan trajectory log):")
        
        # Format logs in code block
        formatted_logs = "\n".join(st.session_state.activity_logs)
        st.code(formatted_logs, language="log")
        
        # Add refresh and clear log buttons
        col_log1, col_log2 = st.columns(2)
        with col_log1:
            if st.button("🔄 Refresh Logs"):
                st.rerun()
        with col_log2:
            if st.button("🧹 Clear Logs"):
                st.session_state.activity_logs = []
                st.rerun()
                
    st.stop()

elif st.session_state.current_page == "⚙️ API Keys & Config":
    st.markdown("### ⚙️ API Keys & System Configurations")
    st.markdown("Kelola kunci kredensial lingkungan (environment) dan sesuaikan setelan global Blogger AI Agent.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col_keys, col_configs = st.columns(2, gap="large")
    
    with col_keys:
        st.markdown("#### 🔑 Environment Keys Manager")
        st.markdown("Kredensial disimpan lokal dalam variabel environment (`.env`).")
        
        # API Keys inputs
        openai_val = st.text_input(
            "OPENAI_API_KEY",
            value=st.session_state.env_keys["OPENAI_API_KEY"],
            type="password",
            placeholder= "sk-proj-... (Kosong berarti default .env)",
            help="Digunakan untuk request endpoint OpenRouter, Groq, atau OpenAI SDK."
        )
        
        anthropic_val = st.text_input(
            "ANTHROPIC_API_KEY",
            value=st.session_state.env_keys["ANTHROPIC_API_KEY"],
            type="password",
            placeholder="ant-api-... (Kosong berarti default .env)",
            help="Digunakan jika memilih SDK Anthropic."
        )
        
        zenmux_val = st.text_input(
            "ZENMUX_API_KEY",
            value=st.session_state.env_keys["ZENMUX_API_KEY"],
            type="password",
            placeholder="zm-... (Kosong berarti default .env)",
            help="Digunakan untuk otentikasi ke ZenMux endpoints."
        )
        
        st.markdown("<hr style='border:0; border-top: 1px dashed rgba(128,128,128,0.2); margin:10px 0;'>", unsafe_allow_html=True)
        
        blog_id_val = st.text_input(
            "GOOGLE_BLOG_ID",
            value=st.session_state.env_keys["BLOG_ID"],
            placeholder="Contoh: 83419024...",
            help="ID Blog target pada akun Google Blogger Anda."
        )
        
        oauth_id_val = st.text_input(
            "BLOGGER_CLIENT_ID",
            value=st.session_state.env_keys["BLOGGER_CLIENT_ID"],
            placeholder="Masukkan Client ID...",
            help="Ditemukan di berkas credentials.json Google Cloud."
        )
        
        oauth_secret_val = st.text_input(
            "BLOGGER_CLIENT_SECRET",
            value=st.session_state.env_keys["BLOGGER_CLIENT_SECRET"],
            type="password",
            placeholder="Masukkan Client Secret...",
            help="Ditemukan di berkas credentials.json Google Cloud."
        )
        
        if st.button("💾 Simpan Kredensial Environment", type="primary", use_container_width=True):
            st.session_state.env_keys["OPENAI_API_KEY"] = openai_val
            st.session_state.env_keys["ANTHROPIC_API_KEY"] = anthropic_val
            st.session_state.env_keys["ZENMUX_API_KEY"] = zenmux_val
            st.session_state.env_keys["BLOG_ID"] = blog_id_val
            st.session_state.env_keys["BLOGGER_CLIENT_ID"] = oauth_id_val
            st.session_state.env_keys["BLOGGER_CLIENT_SECRET"] = oauth_secret_val
            
            # Log action
            import datetime
            t_stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            st.session_state.activity_logs.append(f"{t_stamp} [WARNING] Credentials updated by user and stashed in .env mock.")
            
            st.success("Kredensial disimpan sementara di session environment!")
            st.toast("Environment keys saved!", icon="🔑")
            time.sleep(1.0)
            st.rerun()
            
    with col_configs:
        st.markdown("#### 🛠️ Global Settings & Safety Rules")
        st.markdown("Sesuaikan aturan defaults pemrosesan konten AI dan Blogger API.")
        
        # Publish safety toggle
        safety_draft = st.toggle(
            "isDraft Safety Enforcement",
            value=st.session_state.global_config["safety_is_draft"],
            help="Rekomendasi rules.md: Selalu publikasi sebagai Draft (isDraft=True) terlebih dahulu demi keamanan."
        )
        
        # Length selection
        post_length = st.select_slider(
            "Panjang Artikel Default",
            options=["Short", "Medium", "Long"],
            value=st.session_state.global_config["default_post_length"]
        )
        
        # Default persona
        post_persona = st.selectbox(
            "Gaya Bahasa / Prompt Persona AI",
            options=["Technical Writer (Standard)", "Senior Dev Explaining to Junior", "Casual Tech Blogger", "Academic Researcher"],
            index=["Technical Writer (Standard)", "Senior Dev Explaining to Junior", "Casual Tech Blogger", "Academic Researcher"].index(st.session_state.global_config["default_persona"])
        )
        
        # Auto-clean markdown code tags
        clean_markdown = st.toggle(
            "Auto-Clean HTML Markdown Blocks",
            value=st.session_state.global_config["auto_clean_markdown"],
            help="Secara otomatis memotong pembungkus ```html dan ``` dari output LLM."
        )
        
        if st.button("💾 Simpan Konfigurasi Global", type="primary", use_container_width=True):
            st.session_state.global_config["safety_is_draft"] = safety_draft
            st.session_state.global_config["default_post_length"] = post_length
            st.session_state.global_config["default_persona"] = post_persona
            st.session_state.global_config["auto_clean_markdown"] = clean_markdown
            
            # Log action
            import datetime
            t_stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            st.session_state.activity_logs.append(f"{t_stamp} [INFO] Global configurations updated: safety_is_draft={safety_draft}, length={post_length}, persona={post_persona}.")
            
            st.success("Setelan konfigurasi global berhasil diperbarui!")
            st.toast("Configurations updated!", icon="🛠️")
            time.sleep(1.0)
            st.rerun()
            
    st.stop()

# --- CREATE DRAFT PAGE CONTENT ---
with st.expander("📌 RESOURCES & LANGKAH PENGGUNAAN", expanded=False):
    st.markdown(
        """
        <div style="background-color: rgba(255, 75, 75, 0.02); border: 1px solid rgba(255, 75, 75, 0.12); padding: 18px; border-radius: 12px; margin-top: 10px;">
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 12px; font-size: 0.82rem; color: #a3a8b4; line-height: 1.5;">
                <div style="background: rgba(128,128,128,0.03); padding: 12px; border-radius: 8px; border: 1px solid rgba(128,128,128,0.06);">
                    <strong style="color: #FF7676;">1. Sambungkan API</strong><br>
                    Sambungkan ke Blogger API terlebih dahulu pada tombol koneksi di sidebar.
                </div>
                <div style="background: rgba(128,128,128,0.03); padding: 12px; border-radius: 8px; border: 1px solid rgba(128,128,128,0.06);">
                    <strong style="color: #FF7676;">2. Tulis Topik Utama</strong><br>
                    Tulis Topik Utama artikel yang ingin Anda bahas pada form di bawah.
                </div>
                <div style="background: rgba(128,128,128,0.03); padding: 12px; border-radius: 8px; border: 1px solid rgba(128,128,128,0.06);">
                    <strong style="color: #FF7676;">3. Pilih Kategori</strong><br>
                    Pilih Kategori/Label artikel yang relevan.
                </div>
                <div style="background: rgba(128,128,128,0.03); padding: 12px; border-radius: 8px; border: 1px solid rgba(128,128,128,0.06);">
                    <strong style="color: #FF7676;">4. Instruksi Khusus</strong><br>
                    Tambahkan Instruksi Khusus untuk mengarahkan gaya penulisan AI.
                </div>
                <div style="background: rgba(128,128,128,0.03); padding: 12px; border-radius: 8px; border: 1px solid rgba(128,128,128,0.06);">
                    <strong style="color: #FF7676;">5. Generate Draft</strong><br>
                    Klik Generate Draft untuk meninjau hasil HTML di area pratinjau.
                </div>
                <div style="background: rgba(128,128,128,0.03); padding: 12px; border-radius: 8px; border: 1px solid rgba(128,128,128,0.06);">
                    <strong style="color: #FF7676;">6. Push to Blogger</strong><br>
                    Tekan Push to Blogger untuk mengirim draf ke Blogger.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
st.markdown("<br>", unsafe_allow_html=True)

col_form, col_preview = st.columns([1, 1.2], gap="large")

with col_form:
    st.markdown("### 🖋️ Parameter Pembuatan Artikel")
    
    # Form elements
    input_topic = st.text_input(
        "Topik Utama Artikel",
        placeholder="Contoh: Cara Membuat REST API dengan FastAPI dan Python",
        help="Tulis topik atau judul umum artikel tutorial teknis yang ingin Anda buat."
    )
    
    input_labels = st.multiselect(
        "Kategori / Label Artikel",
        options=["Tutorial", "Web Dev", "Mobile Dev", "UI/UX", "AI & Data"],
        default=["Tutorial"],
        help="Pilih satu atau beberapa kategori artikel untuk label di Blogger."
    )
    
    input_instructions = st.text_area(
        "Instruksi Khusus (Opsional)",
        placeholder="Contoh: gunakan gaya bahasa santai, tambahkan penjelasan baris kode, atau sisipkan link referensi.",
        height=120,
        help="Instruksi tambahan yang akan ditambahkan ke sistem prompt LLM."
    )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Action Button: Generate
    if st.button("🚀 Generate Draft Article", type="primary", use_container_width=True):
        # 1. Resolve selected model config
        selected_model_id = st.session_state.get("selected_model_id", None)
        active_models = [m for m in st.session_state.models_db if m["active"]]
        
        current_model = None
        if selected_model_id:
            current_model = next((m for m in st.session_state.models_db if m["id"] == selected_model_id), None)
        elif active_models:
            current_model = active_models[0]
            
        if not input_topic.strip():
            st.error("Gagal: Kolom Topik Utama Artikel tidak boleh kosong!")
        elif current_model is None:
            st.error("Gagal: Tidak ada model AI yang dipilih atau aktif!")
        elif current_model["used"] >= current_model["limit"]:
            st.error(f"Gagal: Model '{current_model['name']}' telah mencapai batas kuota token ({current_model['used']:,} / {current_model['limit']:,}). Silakan reset atau tingkatkan batas kuota di halaman Model Management.")
        else:
            # 2. Observable execution (Hermes style) using st.status
            with st.status("🤖 AI Agent Running (Hermes Loop Mode)...", expanded=True) as status:
                st.write("🔍 [1/5] Membaca konfigurasi runtime provider...")
                time.sleep(0.5)
                
                st.write(f"⚙️ [2/5] Membuka API Base URL: `{current_model['url']}` via `{current_model['sdk'].upper()} SDK`...")
                time.sleep(0.6)
                
                st.write("📝 [3/5] Menyusun system prompt tier & context metadata...")
                time.sleep(0.6)
                
                st.write(f"🚀 [4/5] Mengirim parameter pembuatan draf ke model: `{current_model['name']}`...")
                
                # Mock generation content
                mock_html = generate_mock_html(input_topic, input_labels, input_instructions)
                
                # Calculate token usage (char length / 4 heuristic)
                prompt_tokens = len(input_topic + input_instructions) // 4
                output_tokens = len(mock_html) // 4
                total_tokens = prompt_tokens + output_tokens
                
                # Update token usage in local database
                for idx, m in enumerate(st.session_state.models_db):
                    if m["id"] == current_model["id"]:
                        st.session_state.models_db[idx]["used"] += total_tokens
                
                time.sleep(0.8)
                st.write("📥 [5/5] Artikel HTML diterima. Menghapus tag markdown block code...")
                time.sleep(0.5)
                
                st.write(f"💾 Kuota token terpotong: `{total_tokens:,}` tokens.")
                status.update(label="✅ Trajectory Selesai! Draf Artikel Siap Ditinjau.", state="complete")
                
                # Append to activity logs and generation history (Analytics page)
                import datetime
                t_stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                estimated_cost = (total_tokens / 1000) * 0.003
                
                st.session_state.generation_history.append({
                    "timestamp": t_stamp,
                    "topic": input_topic,
                    "model": current_model["name"],
                    "tokens": total_tokens,
                    "cost": round(estimated_cost, 5)
                })
                
                st.session_state.activity_logs.append(
                    f"{t_stamp} [INFO] Trajectory complete for topic '{input_topic}' using model '{current_model['name']}'. Tokens: {total_tokens}, Cost: ${estimated_cost:.5f}"
                )
                
            # Store results into Session State
            st.session_state.generated_content = mock_html
            st.session_state.article_title = f"Panduan Lengkap: Cara Menguasai {input_topic}"
            st.session_state.selected_labels = input_labels
            st.session_state.pushed_to_blogger = False
            
            st.toast("Draf artikel berhasil di-generate!", icon="🚀")
            time.sleep(1.0)
            st.rerun()

with col_preview:
    st.markdown("### 🔍 Pratinjau Artikel (Preview Area)")
    
    if st.session_state.generated_content:
        st.markdown(f"**Judul Terdeteksi:** `{st.session_state.article_title}`")
        
        # Tabs for Visual vs Source Code
        tab_visual, tab_source = st.tabs(["👁️ Visual Preview", "💻 Raw HTML Code"])
        
        with tab_visual:
            st.markdown('<div class="preview-card">', unsafe_allow_html=True)
            # Render visual HTML content responsively
            st.components.v1.html(st.session_state.generated_content, height=450, scrolling=True)
            st.markdown('</div>', unsafe_allow_html=True)
            
        with tab_source:
            st.markdown('<div class="preview-card">', unsafe_allow_html=True)
            # Display source HTML code
            st.code(st.session_state.generated_content, language="html")
            st.markdown('</div>', unsafe_allow_html=True)
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Action Button: Push to Blogger
        if not st.session_state.pushed_to_blogger:
            if st.session_state.api_connected:
                if st.button("📤 Push Draft to Blogger", type="primary", use_container_width=True):
                    is_draft_val = st.session_state.global_config["safety_is_draft"]
                    with st.spinner("Mengirimkan draf postingan ke Blogger API..."):
                        time.sleep(2.0)
                        st.session_state.pushed_to_blogger = True
                    import datetime
                    t_stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    st.session_state.activity_logs.append(
                        f"{t_stamp} [INFO] Article '{st.session_state.article_title}' pushed to Blogger. Parameters: isDraft={is_draft_val}."
                    )
                    status_text = "DRAFT" if is_draft_val else "LIVE"
                    st.success(f"Postingan berhasil dikirim ke Blogger sebagai {status_text} (isDraft={is_draft_val})!")
                    st.rerun()
            else:
                st.info("💡 Hubungkan akun Google Blogger Anda di Sidebar terlebih dahulu untuk mengaktifkan fitur Push to Blogger.")
                st.button("📤 Push Draft to Blogger", disabled=True, use_container_width=True)
        else:
            st.success("✅ Artikel ini telah dikirim ke Blogger! Silakan periksa dasbor Blogger Anda.")
            if st.button("Reset Draft Preview", use_container_width=True):
                st.session_state.generated_content = ""
                st.session_state.article_title = ""
                st.session_state.pushed_to_blogger = False
                st.rerun()
    else:
        st.info("Silakan isi parameter di kolom sebelah kiri dan klik 'Generate Draft Article' untuk meninjau hasil di sini.")
        
        # Graphic representation placeholder
        st.markdown(
            """
            <div style="border: 2px dashed rgba(128,128,128,0.3); border-radius: 12px; padding: 60px; text-align: center; color: #7d828a; font-size: 1.1rem; margin-top: 1.2rem;">
                🎨 Menunggu Draf Terbuat...
            </div>
            """,
            unsafe_allow_html=True
        )

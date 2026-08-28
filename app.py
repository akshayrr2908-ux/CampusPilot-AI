import streamlit as st
import storage
import ai_engine
import pypdf
import io
import os
from datetime import datetime, date

# --- Page Config & Custom CSS Styling ---
st.set_page_config(
    page_title="CampusPilot AI - Student Copilot & Academic Hub",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for high-polish Hackathon UI
st.markdown("""
<style>
    /* Global Clean Font & Background overrides */
    .stApp {
        background-color: #F8FAFC;
    }
    
    /* Headers & Branding */
    .main-title {
        font-size: 2.5rem;
        font-weight: 800;
        letter-spacing: -0.025em;
        background: linear-gradient(135deg, #3B82F6 0%, #1D4ED8 50%, #06B6D4 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        color: #64748B;
        font-size: 1.05rem;
        font-weight: 400;
        margin-bottom: 1.5rem;
    }
    
    /* Modern Metric Cards */
    .metric-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 20px 16px;
        box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05);
        text-align: center;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px 0 rgba(0, 0, 0, 0.08);
    }
    .metric-value {
        font-size: 2.4rem;
        font-weight: 800;
        color: #2563EB;
        line-height: 1.1;
    }
    .metric-label {
        font-size: 0.85rem;
        color: #64748B;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-top: 6px;
    }
    
    /* Urgent Task Banner Card */
    .urgent-banner {
        background: linear-gradient(135deg, #FEF2F2 0%, #FFF5F5 100%);
        border-left: 6px solid #EF4444;
        border-radius: 10px;
        padding: 16px 20px;
        margin-bottom: 20px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    
    /* Action Card Styles */
    .notice-card {
        background: #FFFFFF;
        border-radius: 12px;
        padding: 18px 20px;
        margin-bottom: 14px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        border: 1px solid #E2E8F0;
        border-left: 5px solid #3B82F6;
    }
    .notice-card.card-high {
        border-left-color: #EF4444 !important;
        background: #FFFFFF;
    }
    .notice-card.card-med {
        border-left-color: #F59E0B !important;
    }
    .notice-card.card-low {
        border-left-color: #10B981 !important;
    }

    /* Badges */
    .badge {
        display: inline-block;
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.03em;
        text-transform: uppercase;
    }
    .badge-exam { background: #FEE2E2; color: #991B1B; }
    .badge-assignment { background: #FEF3C7; color: #92400E; }
    .badge-event { background: #E0E7FF; color: #3730A3; }
    .badge-prio-high { background: #DC2626; color: #FFFFFF; }
    .badge-prio-med { background: #F59E0B; color: #FFFFFF; }

    /* Source Doc Citation Badge */
    .citation-box {
        background-color: #F1F5F9;
        border: 1px solid #CBD5E1;
        border-radius: 8px;
        padding: 10px 14px;
        margin-top: 10px;
        font-size: 0.85rem;
        color: #334155;
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #E2E8F0;
    }
</style>
""", unsafe_allow_html=True)


# --- Load Application Data ---
app_data = storage.load_data()


# --- Sidebar Navigation ---
st.sidebar.markdown("""
<div style="text-align: center; padding-top: 10px; padding-bottom: 15px;">
    <span style="font-size: 3.5rem;">🎓</span>
    <h2 style="margin: 0; color: #1E293B; font-weight: 800;">CampusPilot AI</h2>
    <span style="font-size: 0.8rem; background-color: #DBEAFE; color: #1E40AF; padding: 2px 8px; border-radius: 10px; font-weight: 600;">BuildSprint 2026 MVP</span>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

nav_choice = st.sidebar.radio(
    "NAVIGATION MENU",
    [
        "📊 Dashboard",
        "⚡ What Did I Miss?",
        "🤖 Ask My College AI",
        "📂 Documents & Notices",
        "📅 Calendar & Events"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 🧑‍🎓 Student Profile")
st.sidebar.markdown("""
<div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 10px; padding: 12px; font-size: 0.88rem;">
    <strong style="color: #1E293B;">Alex Chen</strong><br/>
    <span style="color: #64748B;">ID: 2024-CS-0492</span><br/>
    <span style="color: #64748B;">B.Tech Computer Science (Sem 5)</span><br/>
    <span style="color: #3B82F6; font-weight: 600;">Metropolitan University</span>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("<br/>", unsafe_allow_html=True)
if st.sidebar.button("🔄 Reset Demo Data Baseline", use_container_width=True):
    app_data = storage.reset_to_initial()
    st.sidebar.success("Reset data store to default demo seed!")
    st.rerun()


# ==========================================
# 1. DASHBOARD VIEW
# ==========================================
if nav_choice == "📊 Dashboard":
    st.markdown('<div class="main-title">Academic Command Center</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Instant overview of urgent deadlines, exam schedules, and processed college notices</div>', unsafe_allow_html=True)
    
    # Calculate Urgent High Priority Event
    sorted_events = sorted(app_data['events'], key=lambda x: x['date'])
    high_prio_events = [e for e in sorted_events if e['priority'] == 'High']
    next_urgent = high_prio_events[0] if high_prio_events else (sorted_events[0] if sorted_events else None)
    
    # Urgent Highlight Banner
    if next_urgent:
        st.markdown(f"""
        <div class="urgent-banner">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <span class="badge badge-prio-high">🚨 MOST URGENT TASK</span>
                    <h3 style="margin: 8px 0 4px 0; color: #991B1B;">{next_urgent['title']}</h3>
                    <p style="margin: 0; color: #7F1D1D; font-size: 0.95rem;">{next_urgent['description']}</p>
                </div>
                <div style="text-align: right; min-width: 140px;">
                    <div style="font-size: 1.3rem; font-weight: 800; color: #991B1B;">📅 {next_urgent['date']}</div>
                    <div style="font-size: 0.85rem; color: #B91C1C;">Time: {next_urgent['time']}</div>
                    <div style="font-size: 0.8rem; color: #4B5563; margin-top: 4px;">Source: {next_urgent['source_doc']}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    # Quick Metrics Row
    c1, c2, c3, c4 = st.columns(4)
    
    exams_count = sum(1 for e in app_data['events'] if e['category'] == 'Exam')
    assignments_count = sum(1 for e in app_data['events'] if e['category'] == 'Assignment')
    docs_count = len(app_data['documents'])
    updates_count = len(app_data['updates'])
    
    with c1:
        st.markdown(f'<div class="metric-card"><div class="metric-value">{exams_count}</div><div class="metric-label">Upcoming Exams</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="metric-card"><div class="metric-value">{assignments_count}</div><div class="metric-label">Pending Assignments</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="metric-card"><div class="metric-value">{docs_count}</div><div class="metric-label">Processed Notices</div></div>', unsafe_allow_html=True)
    with c4:
        st.markdown(f'<div class="metric-card"><div class="metric-value">{updates_count}</div><div class="metric-label">Unread Updates</div></div>', unsafe_allow_html=True)

    st.markdown("###")
    
    # 2-Column Dashboard Main Layout
    col_left, col_right = st.columns([3, 2])
    
    with col_left:
        st.markdown("### ⏰ Priority Deadlines & Schedule")
        if not sorted_events:
            st.info("No upcoming deadlines or events registered yet. Upload a notice PDF to get started!")
        else:
            for evt in sorted_events:
                prio_class = "card-high" if evt['priority'] == "High" else ("card-med" if evt['priority'] == "Medium" else "card-low")
                badge_class = "badge-exam" if evt['category'] == "Exam" else ("badge-assignment" if evt['category'] == "Assignment" else "badge-event")
                prio_badge = "badge-prio-high" if evt['priority'] == "High" else "badge-prio-med"
                
                st.markdown(f"""
                <div class="notice-card {prio_class}">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div>
                            <span class="badge {badge_class}">{evt['category']}</span>
                            <span class="badge {prio_badge}">{evt['priority']} Priority</span>
                        </div>
                        <strong style="color: #2563EB; font-size: 0.95rem;">🗓️ {evt['date']} ({evt['time']})</strong>
                    </div>
                    <h4 style="margin: 8px 0 4px 0; color: #1E293B;">{evt['title']}</h4>
                    <p style="margin: 0; color: #475569; font-size: 0.9rem;">{evt['description']}</p>
                    <div style="margin-top: 8px; font-size: 0.8rem; color: #64748B; background: #F8FAFC; padding: 4px 8px; border-radius: 4px; display: inline-block;">
                        📄 Source Document: <strong>{evt['source_doc']}</strong>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
    with col_right:
        st.markdown("### 📢 Active College Circulars")
        if not app_data['documents']:
            st.info("No documents stored.")
        else:
            for doc in app_data['documents']:
                with st.expander(f"📄 {doc['filename']}", expanded=False):
                    st.caption(f"📅 Uploaded: {doc['upload_date']} | Category: {doc['category']}")
                    st.markdown(f"**AI Summary:**\n{doc['summary']}")
                    if st.button("💬 Ask AI about this file", key=f"dash_ask_{doc['id']}", use_container_width=True):
                        st.session_state['selected_doc'] = doc['filename']
                        st.session_state['user_input'] = f"What are the main instructions in {doc['filename']}?"
                        st.info("Navigate to 'Ask My College AI' tab to view response!")


# ==========================================
# 2. WHAT DID I MISS? VIEW
# ==========================================
elif nav_choice == "⚡ What Did I Miss?":
    st.markdown('<div class="main-title">What Did I Miss?</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Smart recap of all college circulars, schedules, and deadlines posted since your last session</div>', unsafe_allow_html=True)
    
    last_visit = app_data.get("last_visit", "2026-08-25T10:00:00")
    formatted_visit = last_visit.replace('T', ' ')[:16]
    
    col_info, col_btn = st.columns([3, 1])
    with col_info:
        st.info(f"🕒 **Last Visit Baseline:** `{formatted_visit}` | Showing newly extracted notices and changes.")
    with col_btn:
        if st.button("✔️ Mark All Catch-Up Read", use_container_width=True, type="primary"):
            storage.update_last_visit()
            st.success("Updated visit baseline! You are completely caught up.")
            st.rerun()
            
    st.markdown("### 🆕 Newly Extracted Updates & Announcements")
    
    if not app_data['updates']:
        st.success("🎉 You are completely caught up! No new notices uploaded.")
    else:
        for upd in app_data['updates']:
            prio = upd.get('priority', 'Medium')
            prio_badge = "badge-prio-high" if prio == "High" else "badge-prio-med"
            cat_badge = "badge-exam" if upd['category'] == "Exam Schedule" else ("badge-assignment" if upd['category'] == "Assignment" else "badge-event")
            
            st.markdown(f"""
            <div style="background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 10px; padding: 18px; margin-bottom: 14px; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                    <div>
                        <span class="badge {cat_badge}">{upd['category']}</span>
                        <span class="badge {prio_badge}">{prio} Priority</span>
                    </div>
                    <span style="color: #64748B; font-size: 0.85rem; font-weight: 600;">⏱️ Posted: {upd['timestamp']}</span>
                </div>
                <h4 style="margin: 0 0 6px 0; color: #1E293B;">🔔 {upd['title']}</h4>
                <p style="margin: 0 0 10px 0; color: #475569; font-size: 0.92rem;">{upd['summary']}</p>
                <div class="citation-box">
                    📁 <strong>Source Document:</strong> <code>{upd['doc_name']}</code>
                </div>
            </div>
            """, unsafe_allow_html=True)


# ==========================================
# 3. ASK MY COLLEGE AI VIEW
# ==========================================
elif nav_choice == "🤖 Ask My College AI":
    st.markdown('<div class="main-title">Ask My College AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">RAG-powered Assistant trained on your official uploaded college PDFs and circulars</div>', unsafe_allow_html=True)
    
    # Initialize Chat History
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello Alex! I am CampusPilot AI. Ask me anything about your exam schedules, project deadlines, hackathons, or university notices!",
                "sources": []
            }
        ]
        
    st.markdown("**💡 Quick Prompt Shortcuts:**")
    c1, c2, c3 = st.columns(3)
    if c1.button("📅 When are my midterm exams?", use_container_width=True):
        st.session_state.user_input = "When are my midterm exams?"
    if c2.button("📝 What is the AI assignment deadline?", use_container_width=True):
        st.session_state.user_input = "What is the AI assignment deadline?"
    if c3.button("🏆 How do I register for the hackathon?", use_container_width=True):
        st.session_state.user_input = "How do I register for the hackathon?"

    st.markdown("---")

    # Render previous conversation with clear Source Badges
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message.get("sources"):
                st.markdown(f"""
                <div class="citation-box">
                    🔍 <strong>Verified Answer Source Documents:</strong><br/>
                    {" ".join([f'<span style="background: #DBEAFE; color: #1E40AF; padding: 2px 8px; border-radius: 6px; font-weight: 600; font-size: 0.8rem; margin-right: 6px;">📄 {s}</span>' for s in message["sources"]])}
                </div>
                """, unsafe_allow_html=True)

    # User Query Input
    query = st.chat_input("Ask a question about your college documents...")
    if "user_input" in st.session_state and st.session_state.user_input:
        query = st.session_state.user_input
        del st.session_state.user_input

    if query:
        st.session_state.messages.append({"role": "user", "content": query, "sources": []})
        with st.chat_message("user"):
            st.markdown(query)

        # AI Answer Generation
        with st.spinner("🔍 Indexing uploaded documents & extracting verified answer..."):
            response = ai_engine.query_college_ai(query, app_data['documents'])
            answer_text = response['answer']
            sources = response.get('sources', [])
                
        st.session_state.messages.append({"role": "assistant", "content": answer_text, "sources": sources})
        st.rerun()


# ==========================================
# 4. DOCUMENTS & NOTICES VIEW
# ==========================================
elif nav_choice == "📂 Documents & Notices":
    st.markdown('<div class="main-title">Document & Notice Repository</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Upload official college PDFs or paste notice text for automatic AI event & deadline extraction</div>', unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["📤 Upload & Extract Document", "📚 Stored Document Library"])
    
    with tab1:
        st.subheader("Upload PDF Circular or Notice")
        uploaded_file = st.file_uploader("Choose a PDF or TXT file", type=["pdf", "txt"], help="Upload official exam schedules, assignment PDFs, or notice circulars.")
        
        doc_category = st.selectbox(
            "Select Document Category",
            ["Exam Schedule", "Assignment", "Announcement", "Timetable", "General Notice"]
        )
        
        st.markdown("**OR Paste Circular Text Directly:**")
        pasted_text = st.text_area("Notice Text", height=120, placeholder="Paste email announcement, notice board message, or WhatsApp circular text here...")
        
        if st.button("🚀 Process & Extract Events with AI", type="primary", use_container_width=True):
            extracted_text = ""
            filename = ""
            error_occurred = False
            
            # Validation
            if uploaded_file is None and not pasted_text.strip():
                st.error("⚠️ Please upload a PDF file or paste notice text before clicking process.")
            else:
                with st.spinner("⏳ Extracting text, analyzing category, and generating action items..."):
                    if uploaded_file is not None:
                        filename = uploaded_file.name
                        if uploaded_file.type == "application/pdf":
                            try:
                                reader = pypdf.PdfReader(io.BytesIO(uploaded_file.read()))
                                if len(reader.pages) == 0:
                                    st.error("❌ Failed to process PDF: File appears to have no pages.")
                                    error_occurred = True
                                else:
                                    for page in reader.pages:
                                        extracted_text += page.extract_text() or ""
                                    if not extracted_text.strip():
                                        st.warning("⚠️ Text extraction returned empty text. PDF might be a scanned image.")
                            except Exception as e:
                                st.error(f"❌ Error processing PDF file '{filename}': {str(e)}")
                                error_occurred = True
                        else:
                            try:
                                extracted_text = uploaded_file.read().decode("utf-8")
                            except Exception as e:
                                st.error(f"❌ Error reading text file: {str(e)}")
                                error_occurred = True
                    elif pasted_text.strip():
                        filename = f"Notice_{datetime.now().strftime('%b%d_%H%M')}.txt"
                        extracted_text = pasted_text.strip()

                    if not error_occurred and extracted_text.strip():
                        extracted_meta = ai_engine.extract_metadata_and_events(extracted_text, filename)
                        
                        # Save document
                        doc = storage.add_document(
                            filename=filename,
                            text=extracted_text,
                            category=doc_category,
                            summary=extracted_meta['summary']
                        )
                        
                        # Save extracted events
                        storage.add_events(extracted_meta['events'])
                        
                        st.success(f"🎉 Successfully processed **{filename}**!")
                        
                        st.markdown("---")
                        st.markdown("### ✨ AI Extraction Results Summary")
                        c_a, c_b = st.columns([1, 2])
                        with c_a:
                            st.info(f"**Category:** {extracted_meta['category']}")
                        with c_b:
                            st.write(f"**Generated Summary:** {extracted_meta['summary']}")
                            
                        st.markdown("#### 📅 Extracted Action Items & Calendar Events:")
                        for evt in extracted_meta['events']:
                            st.markdown(f"""
                            <div style="background: #F0FDF4; border-left: 4px solid #16A34A; padding: 10px 14px; border-radius: 6px; margin-bottom: 8px;">
                                <strong style="color: #15803D;">📌 {evt['title']}</strong><br/>
                                <span style="font-size: 0.85rem; color: #166534;">Date: <strong>{evt['date']}</strong> at {evt['time']} | Priority: <strong>{evt['priority']}</strong></span>
                            </div>
                            """, unsafe_allow_html=True)
                            
                        st.balloons()

    with tab2:
        st.subheader("Stored College Documents")
        if not app_data['documents']:
            st.info("No documents uploaded yet.")
        else:
            for doc in app_data['documents']:
                st.markdown(f"""
                <div style="background: #FFFFFF; border: 1px solid #CBD5E1; border-radius: 10px; padding: 16px; margin-bottom: 12px;">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <h4 style="margin: 0; color: #1E293B;">📄 {doc['filename']}</h4>
                        <span style="background: #E2E8F0; color: #334155; padding: 2px 10px; border-radius: 12px; font-size: 0.8rem; font-weight: 600;">{doc['category']}</span>
                    </div>
                    <p style="margin: 8px 0; color: #475569; font-size: 0.9rem;"><strong>Summary:</strong> {doc['summary']}</p>
                    <span style="font-size: 0.8rem; color: #94A3B8;">Uploaded on: {doc['upload_date']}</span>
                </div>
                """, unsafe_allow_html=True)
                with st.expander(f"🔍 View Extracted Text for {doc['filename']}"):
                    st.text(doc['text'])


# ==========================================
# 5. CALENDAR & EVENTS VIEW
# ==========================================
elif nav_choice == "📅 Calendar & Events":
    st.markdown('<div class="main-title">Calendar & Academic Schedule</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Chronological timeline of extracted deadlines, exams, and campus events</div>', unsafe_allow_html=True)
    
    # Priority Filter
    col_f1, col_f2 = st.columns([2, 2])
    with col_f1:
        category_filter = st.multiselect(
            "Filter by Category",
            options=["Exam Schedule", "Assignment", "Announcement", "Timetable", "General Notice"],
            default=["Exam Schedule", "Assignment", "Announcement", "Timetable", "General Notice"]
        )
    with col_f2:
        priority_filter = st.multiselect(
            "Filter by Priority",
            options=["High", "Medium", "Low"],
            default=["High", "Medium", "Low"]
        )
        
    st.markdown("---")
    
    # Filter Events
    filtered_events = [
        e for e in app_data['events']
        if (e.get('category') in category_filter or any(c.lower() in e.get('category', '').lower() for c in category_filter))
        and e.get('priority', 'Medium') in priority_filter
    ]
    
    if not filtered_events:
        st.warning("No events match the selected filters.")
    else:
        # Group by Date
        events_by_date = {}
        for evt in filtered_events:
            d = evt['date']
            if d not in events_by_date:
                events_by_date[d] = []
            events_by_date[d].append(evt)
            
        sorted_dates = sorted(events_by_date.keys())
        
        for d in sorted_dates:
            st.markdown(f"#### 🗓️ {d}")
            for evt in events_by_date[d]:
                prio_color = "#DC2626" if evt['priority'] == "High" else "#F59E0B"
                badge_class = "badge-exam" if evt['category'] == "Exam" else ("badge-assignment" if evt['category'] == "Assignment" else "badge-event")
                
                st.markdown(f"""
                <div style="background: #FFFFFF; border: 1px solid #E2E8F0; border-left: 5px solid {prio_color}; border-radius: 8px; padding: 14px 18px; margin-bottom: 10px;">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div>
                            <span class="badge {badge_class}">{evt['category']}</span>
                            <strong style="color: {prio_color}; font-size: 0.8rem; text-transform: uppercase;">[{evt['priority']} Priority]</strong>
                        </div>
                        <span style="font-weight: 700; color: #2563EB;">⏰ {evt['time']}</span>
                    </div>
                    <h4 style="margin: 6px 0 4px 0; color: #1E293B;">{evt['title']}</h4>
                    <p style="margin: 0; color: #475569; font-size: 0.9rem;">{evt['description']}</p>
                    <div style="margin-top: 6px; font-size: 0.8rem; color: #64748B;">📄 Document Source: <em>{evt['source_doc']}</em></div>
                </div>
                """, unsafe_allow_html=True)

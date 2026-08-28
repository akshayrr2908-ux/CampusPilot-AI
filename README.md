# CampusPilot AI 🎓
> Intelligent Academic Hub & Document AI Assistant for College Students | BuildSprint 2026

**CampusPilot AI** solves information fragmentation for college students by aggregating scattered PDF notices, exam timetables, project assignments, and announcements into an organized, AI-powered central dashboard.

---

## 🌟 Key Features

1. **📊 Academic Command Dashboard**: Quick overview of upcoming exams, urgent deadlines, pending assignments, and notice feeds.
2. **⚡ "What Did I Miss?" Catch-Up**: Highlights newly posted notices, schedule changes, and announcements uploaded since the student's last visit.
3. **🤖 Ask My College AI**: RAG-powered interactive Q&A assistant that answers questions based on uploaded campus documents with cited references.
4. **📂 Document Upload & Auto-Extraction**: PDF and text notice parser that automatically extracts deadlines, event titles, categories, and summaries using intelligent NLP heuristics.
5. **📅 Interactive Calendar & Timeline**: Chronological view of all extracted academic events sorted by date and priority.

---

## 🛠️ Technology Stack

- **Frontend / UI**: Streamlit (Responsive, custom CSS styling)
- **Backend / Storage**: Python 3.14, JSON Storage Layer (`storage.py`)
- **Document Processing**: `pypdf` PDF text extraction engine
- **AI Engine**: Custom RAG & Heuristics NLP parser (`ai_engine.py`)

---

## 🚀 How to Run the Project locally

### 1. Prerequisites
Ensure Python 3.10+ is installed on your system.

### 2. Install Dependencies
```bash
python -m pip install streamlit pypdf
```

### 3. Generate Sample Notices (Optional)
```bash
python generate_samples.py
```

### 4. Launch Application
```bash
streamlit run app.py
```

The application will launch in your web browser at `http://localhost:8501`.

---

## 📸 Hackathon Demo Walkthrough
1. **Dashboard**: View high-priority exam alerts (CS301, CS302, CS303) and assignments.
2. **What Did I Miss?**: Review updates uploaded since August 25.
3. **Ask My College AI**: Try asking *"When are my midterm exams?"* or *"What is the AI assignment deadline?"*.
4. **Documents**: Upload sample files from `samples/` directory or paste notice text.

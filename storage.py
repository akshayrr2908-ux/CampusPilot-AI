import json
import os
import uuid
from datetime import datetime, date

DATA_FILE = os.path.join(os.path.dirname(__file__), "data_store.json")

INITIAL_DATA = {
    "last_visit": datetime.now().isoformat(),
    "documents": [
        {
            "id": "doc_1",
            "filename": "Midterm_Exam_Schedule_Fall2026.pdf",
            "upload_date": "2026-08-26 09:30",
            "category": "Exam Schedule",
            "summary": "Official Midterm Examination dates and seating arrangements for Semester 5 Computer Science & IT students.",
            "text": """
            METROPOLITAN UNIVERSITY - DEPARTMENT OF COMPUTER SCIENCE
            FALL 2026 MIDTERM EXAMINATION NOTICE
            Date of Issue: August 26, 2026
            
            All B.Tech CS/IT 3rd Year students are hereby notified that Midterm Exams are scheduled as below:
            - CS301 Database Systems: Sept 5, 2026 at 10:00 AM in Hall A
            - CS302 Operating Systems: Sept 7, 2026 at 02:00 PM in Hall B
            - CS303 Artificial Intelligence: Sept 10, 2026 at 10:00 AM in Lab 3
            - CS304 Computer Networks: Sept 12, 2026 at 02:00 PM in Hall A
            
            Important Guidelines:
            1. Carry College ID card to all exam halls.
            2. Minimum attendance requirement of 75% is strictly enforced.
            3. Admit cards can be downloaded from student portal starting Sept 1, 2026.
            """
        },
        {
            "id": "doc_2",
            "filename": "CS303_AI_Project_Assignment_1.pdf",
            "upload_date": "2026-08-27 14:15",
            "category": "Assignment",
            "summary": "Guidelines and submission requirements for AI Project 1: Machine Learning Classifier.",
            "text": """
            DEPARTMENT OF COMPUTER SCIENCE - CS303 ARTIFICIAL INTELLIGENCE
            ASSIGNMENT 1: ML Model Building & Evaluation
            Issued Date: August 27, 2026
            Submission Deadline: September 4, 2026 by 11:59 PM (GitHub / LMS portal)
            
            Task Overview:
            Implement a random forest classifier on the provided dataset and achieve >85% accuracy.
            Submit a 4-page PDF report along with Jupyter notebook link.
            Late submission penalty: 10% mark deduction per day late.
            Viva date: September 6, 2026 during lab session.
            """
        },
        {
            "id": "doc_3",
            "filename": "Annual_TechSymposium_Hackathon_2026.pdf",
            "upload_date": "2026-08-28 08:00",
            "category": "Announcement",
            "summary": "Invitation for InnovateX 2026 Annual Hackathon with $5,000 prize pool.",
            "text": """
            CAMPUS EVENT ANNOUNCEMENT - INNOVATEX 2026 HACKATHON
            Date: August 28, 2026
            
            The Innovation Cell announces InnovateX 2026 36-hour hackathon!
            Registration Deadline: September 2, 2026
            Event Date: September 15 - September 16, 2026
            Venue: Student Activity Center (SAC Auditorium)
            Prize Pool: $5,000 + Internship opportunities at top tech firms!
            Team size: 2 to 4 students per team.
            Register online at campus-hack.edu/innovatex2026.
            """
        }
    ],
    "events": [
        {
            "id": "evt_1",
            "title": "CS303 AI Assignment 1 Submission",
            "date": "2026-09-04",
            "time": "23:59",
            "category": "Assignment",
            "priority": "High",
            "source_doc": "CS303_AI_Project_Assignment_1.pdf",
            "description": "Submit 4-page report and Jupyter notebook link on LMS portal."
        },
        {
            "id": "evt_2",
            "title": "CS301 Database Systems Midterm Exam",
            "date": "2026-09-05",
            "time": "10:00",
            "category": "Exam Schedule",
            "priority": "High",
            "source_doc": "Midterm_Exam_Schedule_Fall2026.pdf",
            "description": "Midterm Exam at Hall A. Bring College ID."
        },
        {
            "id": "evt_3",
            "title": "CS303 AI Project Lab Viva",
            "date": "2026-09-06",
            "time": "11:00",
            "category": "Exam Schedule",
            "priority": "Medium",
            "source_doc": "CS303_AI_Project_Assignment_1.pdf",
            "description": "Lab session viva presentation for ML classifier."
        },
        {
            "id": "evt_4",
            "title": "CS302 Operating Systems Midterm Exam",
            "date": "2026-09-07",
            "time": "14:00",
            "category": "Exam Schedule",
            "priority": "High",
            "source_doc": "Midterm_Exam_Schedule_Fall2026.pdf",
            "description": "Midterm Exam at Hall B. Seating per roll number."
        },
        {
            "id": "evt_5",
            "title": "CS303 AI Midterm Exam",
            "date": "2026-09-10",
            "time": "10:00",
            "category": "Exam Schedule",
            "priority": "High",
            "source_doc": "Midterm_Exam_Schedule_Fall2026.pdf",
            "description": "Midterm Exam at Lab 3."
        },
        {
            "id": "evt_6",
            "title": "InnovateX Hackathon Registration Deadline",
            "date": "2026-09-02",
            "time": "23:59",
            "category": "Announcement",
            "priority": "Medium",
            "source_doc": "Annual_TechSymposium_Hackathon_2026.pdf",
            "description": "Last date to register teams (2-4 students) for InnovateX hackathon."
        }
    ],
    "updates": [
        {
            "id": "upd_1",
            "title": "InnovateX 2026 Hackathon Registration Open",
            "timestamp": "2026-08-28 08:00",
            "category": "Announcement",
            "priority": "Medium",
            "doc_name": "Annual_TechSymposium_Hackathon_2026.pdf",
            "summary": "36-hr Hackathon with $5,000 cash prizes announced. Team registrations close Sept 2."
        },
        {
            "id": "upd_2",
            "title": "CS303 AI Assignment 1 Guidelines Released",
            "timestamp": "2026-08-27 14:15",
            "category": "Assignment",
            "priority": "High",
            "doc_name": "CS303_AI_Project_Assignment_1.pdf",
            "summary": "ML classifier project deadline set for Sept 4, 11:59 PM. Viva scheduled Sept 6."
        },
        {
            "id": "upd_3",
            "title": "Fall 2026 Midterm Exam Dates Published",
            "timestamp": "2026-08-26 09:30",
            "category": "Exam Schedule",
            "priority": "High",
            "doc_name": "Midterm_Exam_Schedule_Fall2026.pdf",
            "summary": "B.Tech CS/IT exams scheduled from Sept 5 to Sept 12. Hall tickets active Sept 1."
        }
    ]
}

def load_data():
    if not os.path.exists(DATA_FILE):
        save_data(INITIAL_DATA)
        return INITIAL_DATA
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            # Integrity verification
            if "documents" not in data: data["documents"] = []
            if "events" not in data: data["events"] = []
            if "updates" not in data: data["updates"] = []
            if "last_visit" not in data: data["last_visit"] = datetime.now().isoformat()
            return data
    except Exception:
        return INITIAL_DATA

def save_data(data):
    tmp_file = f"{DATA_FILE}.tmp_{uuid.uuid4().hex}"
    with open(tmp_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    os.replace(tmp_file, DATA_FILE)

def add_document(filename, text, category="General Notice", summary=""):
    data = load_data()
    doc_id = f"doc_{uuid.uuid4().hex[:8]}"
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    doc = {
        "id": doc_id,
        "filename": filename,
        "upload_date": now_str,
        "category": category,
        "summary": summary if summary else (text[:150] + "..." if len(text) > 150 else text),
        "text": text
    }
    data["documents"].append(doc)
    
    # Add update alert
    update = {
        "id": f"upd_{uuid.uuid4().hex[:8]}",
        "title": f"New Circular Uploaded: {filename}",
        "timestamp": now_str,
        "category": category,
        "priority": "High" if ("exam" in category.lower() or "assignment" in category.lower()) else "Medium",
        "doc_name": filename,
        "summary": summary if summary else (text[:120] + "..." if len(text) > 120 else text)
    }
    data["updates"].insert(0, update)
    
    save_data(data)
    return doc

def add_events(events_list):
    data = load_data()
    for evt in events_list:
        evt["id"] = f"evt_{uuid.uuid4().hex[:8]}"
        data["events"].append(evt)
    save_data(data)

def update_last_visit():
    data = load_data()
    data["last_visit"] = datetime.now().isoformat()
    save_data(data)

def reset_to_initial():
    initial = dict(INITIAL_DATA)
    initial["last_visit"] = datetime.now().isoformat()
    save_data(initial)
    return initial

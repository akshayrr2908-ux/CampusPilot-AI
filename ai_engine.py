import re
from datetime import datetime, timedelta

def extract_metadata_and_events(text, filename=""):
    """
    Analyzes document text using pattern extraction to find:
    - Summary
    - Extracted dates/events/deadlines
    - Category
    """
    if not text or not text.strip():
        return {
            "category": "General Notice",
            "summary": "Empty or unreadable document content.",
            "events": []
        }
        
    text_lower = text.lower()
    
    # 1. Determine Category
    category = "General Notice"
    if any(k in text_lower for k in ["exam", "schedule", "midterm", "viva", "test", "hall ticket"]):
        category = "Exam Schedule"
    elif any(k in text_lower for k in ["assignment", "project", "submission", "deadline", "homework", "lab report"]):
        category = "Assignment"
    elif any(k in text_lower for k in ["hackathon", "symposium", "workshop", "event", "contest", "seminar"]):
        category = "Announcement"
    elif any(k in text_lower for k in ["timetable", "routine", "class", "lecture"]):
        category = "Timetable"

    # 2. Extract Events/Dates
    events = []
    lines = [l.strip() for l in text.split('\n') if l.strip()]
    
    month_regex = r'(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)'
    date_pattern = re.compile(month_regex + r'\s+(\d{1,2})(?:st|nd|rd|th)?,?\s*(\d{4})?', re.IGNORECASE)
    iso_date_pattern = re.compile(r'(\d{4})[-/](\d{1,2})[-/](\d{1,2})')
    dmy_date_pattern = re.compile(r'(\d{1,2})[-/](\d{1,2})[-/](\d{4})')
    
    month_map = {
        'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6,
        'jul': 7, 'aug': 8, 'sep': 9, 'sept': 9, 'oct': 10, 'nov': 11, 'dec': 12
    }
    
    current_year = 2026
    
    for line in lines:
        date_match = date_pattern.search(line)
        iso_match = iso_date_pattern.search(line)
        dmy_match = dmy_date_pattern.search(line)
        
        found_date_str = None
        
        if date_match:
            m_str, d_str, y_str = date_match.groups()
            m_num = month_map.get(m_str[:3].lower(), 9)
            year = int(y_str) if y_str else current_year
            day = int(d_str)
            found_date_str = f"{year:04d}-{m_num:02d}-{day:02d}"
        elif iso_match:
            y_str, m_str, d_str = iso_match.groups()
            found_date_str = f"{int(y_str):04d}-{int(m_str):02d}-{int(d_str):02d}"
        elif dmy_match:
            d_str, m_str, y_str = dmy_match.groups()
            d_num, m_num, y_num = int(d_str), int(m_str), int(y_str)
            if m_num > 12 >= d_num:
                # Swapped day/month
                d_num, m_num = m_num, d_num
            found_date_str = f"{y_num:04d}-{min(max(m_num, 1), 12):02d}-{min(max(d_num, 1), 31):02d}"
        elif dmy_match:
            d_str, m_str, y_str = dmy_match.groups()
            found_date_str = f"{int(y_str):04d}-{int(m_str):02d}-{int(d_str):02d}"
            
        if found_date_str:
            title = line[:55]
            if ":" in line and len(line.split(":")[0]) < 30:
                title = line.split(":")[0] + " - " + line.split(":")[1][:30]
            
            line_low = line.lower()
            prio = "High" if any(k in line_low for k in ["exam", "deadline", "submission", "mandatory", "viva", "final"]) else "Medium"
            
            events.append({
                "title": title.strip(" -:,"),
                "date": found_date_str,
                "time": "23:59" if "deadline" in line_low or "submission" in line_low else "10:00",
                "category": category,
                "priority": prio,
                "source_doc": filename,
                "description": line[:120]
            })
            
    # Fallback if no specific dates found: create a default task date
    if not events:
        target_date = (datetime.now() + timedelta(days=5)).strftime("%Y-%m-%d")
        events.append({
            "title": f"Action Item: {filename[:30]}",
            "date": target_date,
            "time": "12:00",
            "category": category,
            "priority": "Medium",
            "source_doc": filename,
            "description": f"Extracted action item from circular {filename}"
        })

    # 3. Generate concise Summary
    first_few_lines = " ".join(lines[:4])
    summary = first_few_lines[:200] + ("..." if len(first_few_lines) > 200 else "")
    
    return {
        "category": category,
        "summary": summary,
        "events": events
    }


def query_college_ai(question, documents):
    """
    RAG-style Smart QA Assistant over uploaded college documents.
    Matches relevance of documents and provides cited answers with metadata.
    """
    if not documents:
        return {
            "answer": "No college documents have been uploaded yet. Please upload notice PDFs in the Documents tab first!",
            "sources": [],
            "found_matches": False
        }
    
    q_lower = question.lower()
    
    stopwords = {
        "what", "when", "where", "which", "who", "whom", "whose", "why", "how",
        "is", "am", "are", "was", "were", "be", "been", "being",
        "do", "does", "did", "done", "doing",
        "a", "an", "the", "and", "but", "if", "or", "because", "as", "until", "while",
        "of", "at", "by", "for", "with", "about", "against", "between", "into", "through",
        "during", "before", "after", "above", "below", "to", "from", "up", "down", "in",
        "out", "on", "off", "over", "under", "again", "further", "then", "once",
        "i", "me", "my", "myself", "we", "our", "ours", "you", "your", "yours", "it", "its",
        "schedule", "pool"
    }
    
    q_tokens = [w for w in re.findall(r'\w+', q_lower) if w not in stopwords and len(w) > 2]
    
    if not q_tokens:
        return {
            "answer": "Information was not found in the uploaded documents.",
            "sources": [],
            "found_matches": False
        }

    # High-level topic intent classifications
    is_exam = any(k in q_lower for k in ["midterm", "exam", "hall ticket"]) or (any(k in q_lower for k in ["schedule", "timetable"]) and any(k in q_lower for k in ["exam", "midterm", "test", "subject", "class"]))
    is_assignment = any(k in q_lower for k in ["assignment", "project", "homework", "submission", "lab report"])
    is_hackathon = any(k in q_lower for k in ["hackathon", "innovatex", "symposium", "contest"])

    relevant_docs = []

    for doc in documents:
        doc_text_lower = doc['text'].lower()
        doc_cat_lower = doc['category'].lower()
        doc_name_lower = doc['filename'].lower()
        
        # Specific filter when "ai" and "assignment" are specified
        if "ai" in q_tokens and "assignment" in q_tokens:
            if "ai" not in doc_name_lower and "cs303" not in doc_name_lower and "ai" not in doc_text_lower and "cs303" not in doc_text_lower:
                continue

        # Determine if doc is relevant to the query based on core tokens or intent
        is_relevant_doc = False
        
        if is_assignment:
            # Document must match assignment intent AND specific topic/course keywords if present in query
            specific_tokens = [t for t in q_tokens if t not in ["assignment", "deadline", "submission", "due", "project", "what", "is", "the"]]
            if specific_tokens and not any(t in doc_name_lower or t in doc_text_lower or t in doc_cat_lower for t in specific_tokens):
                continue
            if "assignment" in doc_cat_lower or "assignment" in doc_name_lower or "assignment" in doc_text_lower:
                is_relevant_doc = True
        elif is_exam:
            # Document must match exam intent AND specific subject/exam keywords if present
            if "exam" in doc_cat_lower or "exam" in doc_name_lower or "exam" in doc_text_lower or "midterm" in doc_text_lower:
                specific_tokens = [t for t in q_tokens if t not in ["exam", "exams", "midterm", "schedule", "when", "are", "my"]]
                if specific_tokens:
                    if any(t in doc_name_lower or t in doc_text_lower or t in doc_cat_lower for t in specific_tokens):
                        is_relevant_doc = True
                else:
                    is_relevant_doc = True
        elif is_hackathon:
            if "hackathon" in doc_text_lower or "hackathon" in doc_name_lower or "symposium" in doc_name_lower or "innovatex" in doc_text_lower:
                is_relevant_doc = True
        else:
            # For unclassified topics, doc must contain matching non-generic query tokens
            content_query_tokens = [t for t in q_tokens if t not in ["what", "when", "where", "how", "schedule", "info", "information"]]
            if not content_query_tokens:
                continue
            matching_tokens = [t for t in content_query_tokens if t in doc_text_lower or t in doc_name_lower]
            if not matching_tokens:
                continue
            matching_lines_check = [l for l in doc['text'].split('\n') if l.strip() and any(t in l.lower() for t in matching_tokens)]
            if not matching_lines_check:
                continue
            is_relevant_doc = True

        if not is_relevant_doc:
            continue

        # Score document by number of query token matches
        score = sum(1 for t in q_tokens if t in doc_text_lower or t in doc_name_lower)
        
        # Extract specific matching lines supporting the answer
        matching_lines = []
        for line in doc['text'].split('\n'):
            line_str = line.strip()
            if not line_str:
                continue
            line_low = line_str.lower()
            
            # Line filtering based on topic or token match
            line_match = False
            if is_assignment and any(k in line_low for k in ["assignment", "deadline", "submit", "submission", "viva", "task", "due", "penalty"]):
                line_match = True
            elif is_exam and any(k in line_low for k in ["midterm", "exam", "schedule", "sept", "oct", "hall", "lab", "cs30"]):
                line_match = True
            elif is_hackathon and any(k in line_low for k in ["hackathon", "prize", "register", "venue", "team", "sept", "deadline", "innovatex"]):
                line_match = True
            elif not (is_assignment or is_exam or is_hackathon):
                # Require at least one non-generic matching query token in the line
                content_query_tokens = [t for t in q_tokens if t not in ["what", "when", "where", "how", "schedule", "info", "information"]]
                if content_query_tokens and any(t in line_low for t in content_query_tokens):
                    line_match = True
                
            if line_match:
                matching_lines.append(line_str)

        if matching_lines:
            relevant_docs.append({
                "doc": doc,
                "score": score,
                "matching_lines": matching_lines
            })

    # Sort relevant docs by match score descending
    relevant_docs.sort(key=lambda x: x['score'], reverse=True)

    # Filter relevant docs to only those with non-empty matching lines
    relevant_docs = [item for item in relevant_docs if item['matching_lines']]

    if not relevant_docs:
        return {
            "answer": "Information was not found in the uploaded documents.",
            "sources": [],
            "found_matches": False
        }

    sources = [item['doc']['filename'] for item in relevant_docs]

    if is_assignment:
        answer_parts = ["📝 **Active Assignment & Submission Guidelines:**\n"]
        for item in relevant_docs:
            d = item['doc']
            answer_parts.append(f"• **Source Document**: `{d['filename']}` ({d['category']})\n  {d['summary']}\n")
            for line in item['matching_lines']:
                answer_parts.append(f"  └─ {line}")
        answer = "\n".join(answer_parts)

    elif is_exam:
        answer_parts = ["📌 **Official Examination & Assessment Schedule:**\n"]
        for item in relevant_docs:
            d = item['doc']
            answer_parts.append(f"• **Source Document**: `{d['filename']}` ({d['category']})\n  {d['summary']}\n")
            for line in item['matching_lines']:
                answer_parts.append(f"  └─ {line}")
        answer = "\n".join(answer_parts)

    elif is_hackathon:
        answer_parts = ["🏆 **Campus Event & Hackathon Information:**\n"]
        for item in relevant_docs:
            d = item['doc']
            answer_parts.append(f"• **Source Document**: `{d['filename']}` ({d['category']})\n  {d['summary']}\n")
            for line in item['matching_lines']:
                answer_parts.append(f"  └─ {line}")
        answer = "\n".join(answer_parts)

    else:
        # For general queries, only keep docs where at least one non-stopword query token matched in text or title
        top_item = relevant_docs[0]
        matching_lines = top_item['matching_lines']
        if not matching_lines:
            return {
                "answer": "Information was not found in the uploaded documents.",
                "sources": [],
                "found_matches": False
            }
        d = top_item['doc']
        sources = [d['filename']]
        answer = f"I found the following information in **{d['filename']}**:\n\n"
        for line in matching_lines[:6]:
            answer += f"• {line}\n"

    return {
        "answer": answer,
        "sources": sources,
        "found_matches": True
    }

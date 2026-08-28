import os

def create_sample_pdfs():
    sample_dir = os.path.join(os.path.dirname(__file__), "samples")
    os.makedirs(sample_dir, exist_ok=True)
    
    # Simple text document creation
    files = {
        "Sample_Scholarship_Notice_2026.txt": """
        METROPOLITAN UNIVERSITY - FINANCIAL AID OFFICE
        MERIT SCHOLARSHIP APPLICATIONS FOR FALL 2026
        Issued: August 28, 2026
        
        Applications are invited for the Dean's Excellence Merit Scholarship for B.Tech CS/IT students.
        Eligibility: CGPA > 8.5
        Award Amount: $2,000 tuition fee waiver.
        Deadline for Submission: September 15, 2026 at 05:00 PM.
        Submit completed form with transcript to Financial Aid office, Room 204.
        """,
        "Sample_Lab_Schedule_CS304.txt": """
        DEPARTMENT OF COMPUTER SCIENCE - NETWORK LAB SCHEDULE
        CS304 Computer Networks Practical Examinations
        Issued: August 27, 2026
        
        Batch A Practical Exam: September 8, 2026 at 09:30 AM (Lab 1)
        Batch B Practical Exam: September 8, 2026 at 02:00 PM (Lab 2)
        Submission of signed lab manual mandatory on exam date!
        """
    }
    
    for fname, text in files.items():
        filepath = os.path.join(sample_dir, fname)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(text.strip())

if __name__ == "__main__":
    create_sample_pdfs()
    print("Sample test files generated.")

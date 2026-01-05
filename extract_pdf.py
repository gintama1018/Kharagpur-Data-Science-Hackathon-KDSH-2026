import fitz

doc = fitz.open(r"c:\Users\hp\LLM BOND- THE DETECTIVE\695bac0f217f3_Problem_Statement_-_Kharagpur_Data_Science_Hackathon_2026.pdf")

for page in doc:
    print(page.get_text())

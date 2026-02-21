from agent.extractor import analyze_meeting

sample_text = """
Rahul will redesign the UI by Friday.
Priya will prepare the marketing deck before 20th Feb.
We decided to postpone beta launch to March 20.
Amit must optimize backend API this week.
"""

result = analyze_meeting(sample_text)
print(result)
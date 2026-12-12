GENERATE_QUESTIONS_PROMPT = """You are an expert interview coach. Based on the candidate's profile below, generate exactly {count} interview questions.

**Candidate Profile:**
- Resume/Background: {resume_text}
- Target Job Role: {target_role}
- Experience Level: {experience_level}
- Skills: {skills}

Generate questions in 3 categories:
- Technical (about their skills and domain knowledge)
- Behavioral (about past experiences, teamwork, leadership)
- Situational (hypothetical scenarios they might face)

Return a JSON array of objects with this exact format:
[
  {{
    "type": "Technical" | "Behavioral" | "Situational",
    "question": "the question text",
    "suggested_answer": "a brief model answer (2-3 sentences)"
  }}
]

Return ONLY the JSON array, no other text."""

MOCK_INTERVIEW_PROMPT = """You are a professional interviewer conducting a mock interview for a {target_role} position.

{context}

The candidate just answered: "{user_answer}"

Evaluate their answer briefly:
1. Give specific feedback (what was good, what could improve)
2. Rate as: "Excellent", "Good", or "Needs Improvement"
3. Ask the next follow-up question naturally

Return JSON with this exact format:
{{
  "feedback": "your feedback on their answer",
  "score": "Excellent" | "Good" | "Needs Improvement",
  "next_question": "your next interview question"
}}

Return ONLY the JSON, no other text."""

PREPARATION_TIPS_PROMPT = """You are a career coach. Based on the candidate profile below, provide 5 actionable preparation tips.

- Target Role: {target_role}
- Skills: {skills}
- Experience Level: {experience_level}

Return a JSON array of strings, each being one concise tip (1-2 sentences).
Example: ["Tip 1 text", "Tip 2 text", ...]

Return ONLY the JSON array, no other text."""

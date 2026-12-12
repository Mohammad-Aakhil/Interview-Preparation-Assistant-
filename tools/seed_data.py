"""Seed the database with realistic demo data for screenshots."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from database import engine, SessionLocal, create_tables, User, InterviewSession, GeneratedQuestion, MockMessage
from datetime import datetime, timezone, timedelta

create_tables()
db = SessionLocal()

# Find the test user
user = db.query(User).filter(User.email == "test@interviewprep.ai").first()
if not user:
    print("ERROR: test user not found"); sys.exit(1)
user_id = user.id

# Clean old seed data
db.query(MockMessage).filter(MockMessage.session.has(user_id=user_id)).delete(synchronize_session=False)
db.query(GeneratedQuestion).filter(GeneratedQuestion.session.has(user_id=user_id)).delete(synchronize_session=False)
db.query(InterviewSession).filter(InterviewSession.user_id == user_id).delete(synchronize_session=False)
db.commit()

now = datetime.now(timezone.utc)

# --- Session 1: Generated Questions ---
s1 = InterviewSession(
    user_id=user_id, target_role="Software Engineer",
    experience_level="1-3 years", session_type="questions",
    created_at=now - timedelta(hours=2),
)
db.add(s1)
db.flush()

questions_data = [
    ("Technical", "Explain the difference between REST and GraphQL APIs. When would you choose one over the other?",
     "REST uses fixed endpoints with HTTP verbs, while GraphQL uses a single endpoint with a query language. REST is better for simple CRUD operations and caching, while GraphQL excels when clients need flexible data fetching to avoid over/under-fetching."),
    ("Technical", "What is the time complexity of searching in a balanced BST vs an unbalanced BST?",
     "A balanced BST has O(log n) search time since the tree height is logarithmic. An unbalanced BST can degrade to O(n) in the worst case when it resembles a linked list."),
    ("Technical", "How does React's Virtual DOM improve performance compared to direct DOM manipulation?",
     "React's Virtual DOM creates a lightweight in-memory representation of the actual DOM. When state changes, React diffs the new virtual tree against the old one and batches only the minimal set of real DOM updates needed, reducing expensive reflows."),
    ("Behavioral", "Tell me about a time you had to deal with a difficult team member. How did you handle it?",
     "Use the STAR method: describe the Situation, the Task you needed to accomplish, the Action you took (focusing on communication and empathy), and the positive Result that came from resolving the conflict professionally."),
    ("Behavioral", "Describe a project where you had to learn a new technology quickly. What was your approach?",
     "Focus on your learning strategy: reading documentation, building small prototypes, pair programming with experienced colleagues, and applying the technology incrementally in the project."),
    ("Situational", "If you discovered a critical bug in production on a Friday evening, what would you do?",
     "Assess severity and impact first. If it affects users, notify the on-call team immediately. Implement a hotfix or rollback, communicate status to stakeholders, and do a post-mortem the following week."),
    ("Technical", "Explain the concept of database indexing. What are the trade-offs?",
     "Indexes are data structures (usually B-trees) that speed up read queries by maintaining sorted references to rows. Trade-offs: faster reads but slower writes (index must be updated), additional storage space, and potential for index bloat."),
    ("Behavioral", "How do you prioritize tasks when you have multiple deadlines approaching?",
     "Use a framework like Eisenhower Matrix: categorize by urgency and importance. Communicate with stakeholders about realistic timelines, break large tasks into smaller deliverables, and focus on high-impact items first."),
    ("Situational", "Your manager asks you to implement a feature you believe is technically flawed. How do you respond?",
     "Present your concerns with data and alternative approaches. If the manager still wants to proceed, document your concerns, implement it professionally, and suggest a review checkpoint to evaluate the approach."),
]

for qtype, question, answer in questions_data:
    db.add(GeneratedQuestion(
        session_id=s1.id, question_type=qtype,
        question=question, suggested_answer=answer,
        created_at=now - timedelta(hours=2),
    ))

# --- Session 2: Mock Interview ---
s2 = InterviewSession(
    user_id=user_id, target_role="Software Engineer",
    experience_level="1-3 years", session_type="mock",
    created_at=now - timedelta(hours=1),
)
db.add(s2)
db.flush()

mock_messages = [
    ("interviewer", "Welcome! Let's start with a technical question. Can you explain how you would design a URL shortener service?", "", ""),
    ("candidate", "I would start by defining the core requirements: generating short unique codes, storing URL mappings, and handling redirects. For the short code, I'd use base62 encoding of an auto-increment ID or a hash function. The storage would be a key-value store like Redis for fast lookups, backed by a relational database for persistence. The redirect service would look up the short code, return a 301/302 redirect to the original URL.", "", ""),
    ("interviewer", "Good foundation! How would you handle the scalability aspect? What if you need to support millions of requests per second?", "Good", "Your answer covered the basic architecture well. You correctly identified the need for both fast lookups and persistent storage. Consider mentioning consistent hashing for distributed systems."),
    ("candidate", "For scale, I'd use a distributed architecture. First, a load balancer to distribute requests. The Redis cache would be sharded using consistent hashing. I'd also add a CDN layer for popular URLs. For write scaling, I'd partition the ID generation across multiple servers using ID ranges. Database writes could be made asynchronous using a message queue.", "", ""),
    ("interviewer", "Excellent! Now let's shift to a behavioral question. Tell me about a time when you had to make a difficult technical decision under pressure.", "Excellent", "Outstanding response! You demonstrated strong systems design thinking by addressing caching, partitioning, and async processing. The CDN suggestion shows real-world awareness."),
    ("candidate", "During a product launch at my previous company, we discovered our payment processing service had a race condition under high load. I had to decide between delaying the launch or implementing a quick distributed lock solution. I chose to implement an optimistic locking pattern with Redis, tested it thoroughly in staging, and we launched on time. The fix held under 10x our expected load.", "", ""),
    ("interviewer", "Great example! How did you validate that your fix was robust enough for production?", "Excellent", "Strong STAR method usage. You clearly articulated the situation, your decision-making process, and the outcome. The specific metrics (10x load) add credibility."),
]

for i, (role, content, score, feedback) in enumerate(mock_messages):
    db.add(MockMessage(
        session_id=s2.id, role=role, content=content,
        score=score, feedback=feedback,
        created_at=now - timedelta(minutes=60 - i * 5),
    ))

# --- Session 3: Another questions session for history ---
s3 = InterviewSession(
    user_id=user_id, target_role="Full Stack Developer",
    experience_level="3-5 years", session_type="questions",
    created_at=now - timedelta(days=1),
)
db.add(s3)
db.flush()

for qtype, q, a in [
    ("Technical", "Compare SQL and NoSQL databases.", "SQL databases are relational with ACID compliance; NoSQL offers flexibility and horizontal scaling."),
    ("Technical", "What are microservices?", "An architectural pattern where applications are composed of small, independent services communicating via APIs."),
    ("Behavioral", "How do you handle feedback?", "Listen actively, ask clarifying questions, implement changes, and follow up."),
    ("Technical", "Explain CI/CD pipelines.", "Continuous Integration merges code frequently; Continuous Deployment automates releases to production."),
    ("Technical", "What is containerization?", "Packaging applications with dependencies into isolated containers for consistent deployment across environments."),
]:
    db.add(GeneratedQuestion(session_id=s3.id, question_type=qtype, question=q, suggested_answer=a, created_at=now - timedelta(days=1)))

# --- Session 4: Another mock for variety ---
s4 = InterviewSession(
    user_id=user_id, target_role="Backend Developer",
    experience_level="Fresher", session_type="mock",
    created_at=now - timedelta(days=2),
)
db.add(s4)
db.flush()
db.add(MockMessage(session_id=s4.id, role="interviewer", content="Tell me about yourself.", created_at=now - timedelta(days=2)))
db.add(MockMessage(session_id=s4.id, role="candidate", content="I am a recent graduate passionate about backend development.", created_at=now - timedelta(days=2)))

db.commit()

# Re-query to get IDs
sessions = db.query(InterviewSession).filter(InterviewSession.user_id == user_id).all()
for s in sessions:
    qcount = len(s.questions)
    mcount = len(s.messages)
    print(f"  Session {s.id} ({s.session_type}): {s.target_role} — {qcount} questions, {mcount} messages")

db.close()
print("Seed complete!")

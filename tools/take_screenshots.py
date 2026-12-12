"""
Take screenshots of every UI page/state for the project report.
Uses Playwright headless Chromium at 1280x884 @2x (device_scale_factor=2).
"""
import os, sys, json, time
from playwright.sync_api import sync_playwright

BASE_URL = "http://localhost:5173"
SCREENSHOT_DIR = os.path.join(os.path.dirname(__file__), "docs", "screenshots")
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

# Get a fresh JWT token
import urllib.request
login_data = json.dumps({"email": "test@interviewprep.ai", "password": "test123456"}).encode()
req = urllib.request.Request(
    f"{BASE_URL}/api/login",
    data=login_data,
    headers={"Content-Type": "application/json"},
    method="POST",
)
resp = urllib.request.urlopen(req)
token = json.loads(resp.read())["access_token"]
print(f"Got JWT token: {token[:20]}...")

# Seed questions and mock data into React state via localStorage + page evaluate
# We'll load the seeded DB data from the API

SAMPLE_QUESTIONS = [
    {"type": "Technical", "question": "Explain the difference between REST and GraphQL APIs. When would you choose one over the other?", "suggested_answer": "REST uses fixed endpoints with HTTP verbs, while GraphQL uses a single endpoint with a query language. REST is better for simple CRUD operations and caching, while GraphQL excels when clients need flexible data fetching to avoid over/under-fetching."},
    {"type": "Technical", "question": "What is the time complexity of searching in a balanced BST vs an unbalanced BST?", "suggested_answer": "A balanced BST has O(log n) search time since the tree height is logarithmic. An unbalanced BST can degrade to O(n) in the worst case when it resembles a linked list."},
    {"type": "Technical", "question": "How does React's Virtual DOM improve performance compared to direct DOM manipulation?", "suggested_answer": "React's Virtual DOM creates a lightweight in-memory representation of the actual DOM. When state changes, React diffs the new virtual tree against the old one and batches only the minimal set of real DOM updates needed, reducing expensive reflows."},
    {"type": "Behavioral", "question": "Tell me about a time you had to deal with a difficult team member. How did you handle it?", "suggested_answer": "Use the STAR method: describe the Situation, the Task you needed to accomplish, the Action you took, and the positive Result."},
    {"type": "Behavioral", "question": "Describe a project where you had to learn a new technology quickly. What was your approach?", "suggested_answer": "Focus on your learning strategy: reading documentation, building small prototypes, pair programming with experienced colleagues."},
    {"type": "Situational", "question": "If you discovered a critical bug in production on a Friday evening, what would you do?", "suggested_answer": "Assess severity and impact first. If it affects users, notify the on-call team immediately. Implement a hotfix or rollback."},
    {"type": "Technical", "question": "Explain the concept of database indexing. What are the trade-offs?", "suggested_answer": "Indexes are data structures (usually B-trees) that speed up read queries. Trade-offs: faster reads but slower writes, additional storage space."},
    {"type": "Behavioral", "question": "How do you prioritize tasks when you have multiple deadlines approaching?", "suggested_answer": "Use a framework like Eisenhower Matrix: categorize by urgency and importance."},
    {"type": "Situational", "question": "Your manager asks you to implement a feature you believe is technically flawed. How do you respond?", "suggested_answer": "Present your concerns with data and alternative approaches. If the manager still wants to proceed, document your concerns and implement professionally."},
]


def screenshot(page, name, desc):
    path = os.path.join(SCREENSHOT_DIR, f"{name}.png")
    page.screenshot(path=path, full_page=False)
    print(f"  [{name}] {desc} -> {path}")


with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(
        viewport={"width": 1280, "height": 884},
        device_scale_factor=2,
    )

    # =========================================================
    # Fig 8.1: Login Page (not logged in)
    # =========================================================
    page = context.new_page()
    page.goto(BASE_URL)
    page.wait_for_selector("text=Sign In", timeout=10000)
    time.sleep(1)
    # Fill in some example data so the form looks realistic
    page.fill('input[type="email"]', "john.doe@example.com")
    page.fill('input[type="password"]', "MyPassword123")
    screenshot(page, "fig_8_1_login_page", "Login Page")

    # =========================================================
    # Fig 8.2: Registration Page (toggle to Create Account)
    # =========================================================
    page.click("text=Create Account")
    page.wait_for_selector("text=Create Account")
    time.sleep(0.5)
    # Clear and fill registration form
    page.fill('input[type="email"]', "new.user@example.com")
    page.fill('input[type="password"]', "SecurePass456")
    screenshot(page, "fig_8_2_registration_page", "Registration Page")
    page.close()

    # =========================================================
    # Login and set up authenticated session
    # =========================================================
    page = context.new_page()
    # Set the auth token before navigating
    page.goto(BASE_URL)
    page.evaluate(f"() => localStorage.setItem('auth_token', '{token}')")
    page.reload()
    page.wait_for_load_state("networkidle")
    time.sleep(2)

    # =========================================================
    # Fig 8.3: Dashboard
    # =========================================================
    page.goto(BASE_URL)
    page.wait_for_load_state("networkidle")
    time.sleep(2)
    screenshot(page, "fig_8_3_dashboard", "Dashboard")

    # =========================================================
    # Fig 8.8: Session History on Dashboard (same page, scroll to history)
    # =========================================================
    # The dashboard already shows session history from our seeded data
    page.evaluate("() => document.querySelector('.space-y-2')?.scrollIntoView({behavior: 'instant'})")
    time.sleep(0.5)
    screenshot(page, "fig_8_8_session_history", "Session History on Dashboard")

    # =========================================================
    # Fig 8.4: Profile Setup Page
    # =========================================================
    page.goto(f"{BASE_URL}/profile")
    page.wait_for_load_state("networkidle")
    time.sleep(1)
    # Fill in profile data for a realistic screenshot
    page.fill('textarea', "Experienced software engineer with 2 years of experience in full-stack web development. Proficient in React, Node.js, Python, and PostgreSQL. Built scalable microservices handling 10K+ RPM. Strong background in data structures, algorithms, and system design. Led a team of 3 developers on an e-commerce platform rewrite.")
    page.fill('input[placeholder="e.g. Software Engineer"]', "Software Engineer")
    page.select_option('select', "1-3 years")
    time.sleep(0.5)
    # Add some skill tags by typing and pressing Enter
    skill_input = page.query_selector('input[placeholder*="skill" i], input[placeholder*="Add" i], input[type="text"]:not([placeholder*="Software"])')
    if skill_input:
        for skill in ["React", "Python", "Node.js", "PostgreSQL", "System Design"]:
            skill_input.fill(skill)
            skill_input.press("Enter")
            time.sleep(0.2)
    screenshot(page, "fig_8_4_profile_setup", "Profile Setup Page")

    # =========================================================
    # Fig 8.5: Generated Questions Page
    # =========================================================
    # Inject questions into React state via page context
    page.goto(f"{BASE_URL}/questions")
    page.wait_for_load_state("networkidle")
    time.sleep(1)

    # The questions page reads from AppContext. Since we don't have real AI-generated
    # questions in state, we need to inject them. We'll do this by:
    # 1. Going to profile page and triggering generate (but AI call would fail)
    # 2. OR: directly manipulate React state via __REACT_DEVTOOLS hook
    # 3. OR: use a simpler approach - navigate with state already set

    # Let's inject state via a script that manipulates the React fiber tree
    # Actually, the simplest approach: override the fetch to return mock data
    page.goto(BASE_URL)
    page.wait_for_load_state("networkidle")
    time.sleep(1)

    # Intercept the generate-questions API to return our sample data
    page.route("**/api/generate-questions", lambda route: route.fulfill(
        status=200,
        content_type="application/json",
        body=json.dumps({"session_id": 1, "questions": SAMPLE_QUESTIONS}),
    ))
    page.route("**/api/preparation-tips", lambda route: route.fulfill(
        status=200,
        content_type="application/json",
        body=json.dumps({"tips": [
            "Focus on explaining your thought process clearly during technical questions.",
            "Practice the STAR method for behavioral questions: Situation, Task, Action, Result.",
            "Research the company's tech stack and recent projects before the interview.",
            "Prepare 2-3 thoughtful questions to ask the interviewer about the team and role.",
        ]}),
    ))

    # Navigate to profile, fill form, and click Generate
    page.goto(f"{BASE_URL}/profile")
    page.wait_for_load_state("networkidle")
    time.sleep(1)
    page.fill('textarea', "Experienced software engineer with 2 years of experience in full-stack development.")
    page.fill('input[placeholder="e.g. Software Engineer"]', "Software Engineer")
    page.select_option('select', "1-3 years")

    # Add skills
    skill_input = page.query_selector('input[placeholder*="skill" i], input[placeholder*="Add" i], input[type="text"]:not([placeholder*="Software"])')
    if skill_input:
        for skill in ["React", "Python", "Node.js"]:
            skill_input.fill(skill)
            skill_input.press("Enter")
            time.sleep(0.2)

    # Click Generate Questions button
    page.click("text=Generate Questions")
    page.wait_for_url("**/questions", timeout=10000)
    time.sleep(2)
    screenshot(page, "fig_8_5_generated_questions", "Generated Questions Page")

    # =========================================================
    # Fig 8.6: Mock Interview Chat Interface
    # =========================================================
    # Intercept mock interview API
    mock_call_count = [0]
    def handle_mock_interview(route):
        mock_call_count[0] += 1
        route.fulfill(
            status=200,
            content_type="application/json",
            body=json.dumps({
                "session_id": 2,
                "feedback": "Great answer! You demonstrated strong understanding of system design principles. Your approach to using Redis for caching and consistent hashing for distribution shows practical knowledge. Consider also mentioning monitoring and observability.",
                "score": "Excellent",
                "next_question": "How would you handle data consistency in a distributed URL shortener service? What if two servers generate the same short code?",
            }),
        )
    page.route("**/api/mock-interview", handle_mock_interview)

    # Click "Start Mock Interview" button on Questions page
    page.click("text=Start Mock Interview")
    page.wait_for_url("**/mock", timeout=10000)
    time.sleep(2)

    # Type a user message and send it to get the AI response
    page.fill('textarea', "For a URL shortener, I would use a distributed ID generator with Redis for fast lookups. The short code would be base62 encoded from the unique ID. For scalability, I'd use consistent hashing to distribute the load across multiple Redis nodes, with a CDN layer for frequently accessed URLs.")
    page.click('button:has(span:text("send"))')
    time.sleep(3)  # Wait for mock response

    screenshot(page, "fig_8_6_mock_interview_chat", "Mock Interview Chat Interface")

    # =========================================================
    # Fig 8.7: Live Coaching Sidebar
    # =========================================================
    # Focus on the sidebar area - take a cropped screenshot
    # First, let's get a full page screenshot that shows the sidebar prominently
    # We can scroll the sidebar into prominent view
    sidebar = page.query_selector("aside")
    if sidebar:
        sidebar.scroll_into_view_if_needed()
    time.sleep(0.5)
    screenshot(page, "fig_8_7_live_coaching_sidebar", "Live Coaching Sidebar")

    # =========================================================
    # Done!
    # =========================================================
    browser.close()
    print("\nAll screenshots saved to docs/screenshots/")
    print("Files:")
    for f in sorted(os.listdir(SCREENSHOT_DIR)):
        if f.endswith(".png"):
            size_kb = os.path.getsize(os.path.join(SCREENSHOT_DIR, f)) // 1024
            print(f"  {f} ({size_kb} KB)")

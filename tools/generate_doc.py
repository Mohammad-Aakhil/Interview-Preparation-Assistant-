"""
Generate MCA Project Report for InterviewPrep AI
Run: python generate_doc.py
Output: Project_Report.docx
"""

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
import os

doc = Document()

# ============================================================
# Page Setup
# ============================================================
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1.5)
    section.right_margin = Inches(1)

# ============================================================
# Helper Functions
# ============================================================

def set_font(run, name='Times New Roman', size=12, bold=False, italic=False, color=None):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = RGBColor(*color)
    r = run._element
    r.rPr.rFonts.set(qn('w:eastAsia'), name)

def add_heading_text(text, level=1, size=14):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.space_before = Pt(12)
    p.space_after = Pt(6)
    run = p.add_run(text.upper())
    set_font(run, size=size, bold=True)
    p.paragraph_format.line_spacing = 1.5
    return p

def add_subheading(text, size=12):
    p = doc.add_paragraph()
    p.space_before = Pt(8)
    p.space_after = Pt(4)
    run = p.add_run(text)
    set_font(run, size=size, bold=True)
    p.paragraph_format.line_spacing = 1.5
    return p

def add_body(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    set_font(run, size=12)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(6)
    return p

def add_bullet(text):
    p = doc.add_paragraph(style='List Bullet')
    p.clear()
    run = p.add_run(text)
    set_font(run, size=12)
    p.paragraph_format.line_spacing = 1.5
    return p

def add_numbered(text):
    p = doc.add_paragraph(style='List Number')
    p.clear()
    run = p.add_run(text)
    set_font(run, size=12)
    p.paragraph_format.line_spacing = 1.5
    return p

def add_code_block(label, code):
    p = doc.add_paragraph()
    run = p.add_run(label)
    set_font(run, size=10, bold=True, italic=True, color=(100, 100, 100))
    p.paragraph_format.space_after = Pt(2)

    p2 = doc.add_paragraph()
    run2 = p2.add_run(code)
    set_font(run2, name='Courier New', size=9)
    p2.paragraph_format.line_spacing = 1.0
    p2.paragraph_format.space_after = Pt(8)
    # Light gray background shading
    shading = p2.paragraph_format.element.get_or_add_pPr()
    shd = shading.makeelement(qn('w:shd'), {
        qn('w:val'): 'clear',
        qn('w:color'): 'auto',
        qn('w:fill'): 'F2F2F2'
    })
    shading.append(shd)
    return p2

def add_table(headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Header row
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ''
        run = cell.paragraphs[0].add_run(h)
        set_font(run, size=11, bold=True)
        # Gray header bg
        shading = cell._element.get_or_add_tcPr()
        shd = shading.makeelement(qn('w:shd'), {
            qn('w:val'): 'clear', qn('w:color'): 'auto', qn('w:fill'): 'D9E2F3'
        })
        shading.append(shd)
    # Data rows
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = ''
            run = cell.paragraphs[0].add_run(str(val))
            set_font(run, size=10)
    doc.add_paragraph()  # spacing
    return table

def add_placeholder(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    set_font(run, size=11, italic=True, color=(128, 128, 128))
    p.paragraph_format.space_before = Pt(20)
    p.paragraph_format.space_after = Pt(20)
    return p

def page_break():
    doc.add_page_break()

def add_centered(text, size=12, bold=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    set_font(run, size=size, bold=bold)
    p.paragraph_format.line_spacing = 1.5
    return p


# ============================================================
# TITLE PAGE
# ============================================================

for _ in range(4):
    doc.add_paragraph()

add_centered('INTERVIEWPREP AI', size=24, bold=True)
add_centered('An AI-Powered Interview Preparation Assistant', size=14, bold=True)
doc.add_paragraph()
add_centered('A Project Report', size=14)
add_centered('Submitted in Partial Fulfillment of the Requirements for the Degree of', size=12)
doc.add_paragraph()
add_centered('MASTER OF COMPUTER APPLICATIONS (MCA)', size=14, bold=True)
doc.add_paragraph()
doc.add_paragraph()
add_centered('Submitted By', size=12)
add_centered('[STUDENT NAME]', size=14, bold=True)
add_centered('Roll No: [ROLL NUMBER]', size=12)
doc.add_paragraph()
add_centered('Under the Guidance of', size=12)
add_centered('[GUIDE NAME]', size=14, bold=True)
add_centered('[DESIGNATION]', size=12)
doc.add_paragraph()
doc.add_paragraph()
add_centered('[DEPARTMENT NAME]', size=12, bold=True)
add_centered('[COLLEGE NAME]', size=12, bold=True)
add_centered('[UNIVERSITY NAME]', size=12)
add_centered('[YEAR]', size=12)

page_break()

# ============================================================
# CERTIFICATE PAGE
# ============================================================

add_centered('CERTIFICATE', size=16, bold=True)
doc.add_paragraph()
doc.add_paragraph()
add_body(
    'This is to certify that the project report entitled "InterviewPrep AI - An AI-Powered Interview '
    'Preparation Assistant" is a bonafide record of the project work carried out by [STUDENT NAME], '
    'Roll No: [ROLL NUMBER], in partial fulfillment of the requirements for the award of the degree '
    'of Master of Computer Applications (MCA) from [UNIVERSITY NAME] during the academic year [YEAR].'
)
doc.add_paragraph()
add_body(
    'The project has been completed under my guidance and supervision, and the results embodied '
    'in this report have not been submitted to any other university or institution for the award '
    'of any degree or diploma.'
)
for _ in range(6):
    doc.add_paragraph()

p = doc.add_paragraph()
run = p.add_run('Guide\t\t\t\t\t\tHead of Department')
set_font(run, size=12, bold=True)

p2 = doc.add_paragraph()
run2 = p2.add_run('[GUIDE NAME]\t\t\t\t\t[HOD NAME]')
set_font(run2, size=12)

p3 = doc.add_paragraph()
run3 = p3.add_run('[DESIGNATION]\t\t\t\t\t[DESIGNATION]')
set_font(run3, size=12)

page_break()

# ============================================================
# DECLARATION PAGE
# ============================================================

add_centered('DECLARATION', size=16, bold=True)
doc.add_paragraph()
doc.add_paragraph()
add_body(
    'I, [STUDENT NAME], hereby declare that the project work entitled "InterviewPrep AI - An AI-Powered '
    'Interview Preparation Assistant" submitted to [UNIVERSITY NAME] in partial fulfillment of the '
    'requirements for the award of the degree of Master of Computer Applications (MCA) is a record '
    'of original work done by me under the supervision and guidance of [GUIDE NAME], [DESIGNATION], '
    '[DEPARTMENT NAME], [COLLEGE NAME].'
)
doc.add_paragraph()
add_body(
    'I further declare that this project work has not been submitted to any other university '
    'or institution for the award of any degree or diploma.'
)
for _ in range(6):
    doc.add_paragraph()

p = doc.add_paragraph()
run = p.add_run('Place: [CITY]')
set_font(run, size=12)
p2 = doc.add_paragraph()
run2 = p2.add_run('Date: [DATE]')
set_font(run2, size=12)
doc.add_paragraph()
doc.add_paragraph()
p3 = doc.add_paragraph()
p3.alignment = WD_ALIGN_PARAGRAPH.RIGHT
run3 = p3.add_run('[STUDENT NAME]\nRoll No: [ROLL NUMBER]')
set_font(run3, size=12, bold=True)

page_break()

# ============================================================
# ACKNOWLEDGEMENT
# ============================================================

add_centered('ACKNOWLEDGEMENT', size=16, bold=True)
doc.add_paragraph()
doc.add_paragraph()
add_body(
    'I would like to express my sincere gratitude to my project guide [GUIDE NAME], [DESIGNATION], '
    'for their invaluable guidance, constant encouragement, and constructive suggestions throughout '
    'the course of this project. Their expertise and insights were instrumental in shaping this work.'
)
add_body(
    'I am deeply thankful to [HOD NAME], Head of the Department of [DEPARTMENT NAME], for providing '
    'the necessary infrastructure and support for the successful completion of this project.'
)
add_body(
    'I extend my heartfelt thanks to the Principal of [COLLEGE NAME] for providing an excellent '
    'academic environment and all the facilities required for this project.'
)
add_body(
    'I also wish to acknowledge the open-source communities behind FastAPI, React, SQLAlchemy, '
    'Tailwind CSS, and OpenRouter, whose tools and documentation made this project possible.'
)
add_body(
    'Finally, I would like to thank my family, friends, and classmates for their unwavering support '
    'and encouragement throughout this academic journey.'
)
for _ in range(4):
    doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
run = p.add_run('[STUDENT NAME]')
set_font(run, size=12, bold=True)

page_break()

# ============================================================
# TABLE OF CONTENTS
# ============================================================

add_centered('TABLE OF CONTENTS', size=16, bold=True)
doc.add_paragraph()

toc_items = [
    ('Abstract', 'i'),
    ('Chapter 1: Introduction', '1'),
    ('   1.1 Scope of the Project', '2'),
    ('   1.2 Purpose of the Project', '3'),
    ('   1.3 Problem Statement', '4'),
    ('Chapter 2: Objectives of the Project', '5'),
    ('   2.1 Existing System', '5'),
    ('   2.2 Proposed System', '6'),
    ('   2.3 Modules Description', '7'),
    ('Chapter 3: System Analysis', '10'),
    ('   3.1 Feasibility Study', '10'),
    ('   3.2 Software Requirement Specifications', '13'),
    ('   3.3 SDLC Methodology', '16'),
    ('Chapter 4: System Design', '18'),
    ('   4.1 System Architecture', '18'),
    ('   4.2 Database Design', '19'),
    ('   4.3 UML Diagrams', '22'),
    ('   4.4 API Endpoints', '24'),
    ('Chapter 5: Technology Description', '25'),
    ('Chapter 6: Implementation / Coding', '30'),
    ('Chapter 7: Testing', '37'),
    ('Chapter 8: Screenshots / Output', '42'),
    ('Chapter 9: Future Enhancements', '46'),
    ('Chapter 10: Conclusion', '49'),
    ('References', '50'),
]

for item, pg in toc_items:
    p = doc.add_paragraph()
    run = p.add_run(f'{item}')
    set_font(run, size=12, bold=item.startswith('Chapter') or item in ('Abstract', 'References'))
    # Tab stop for page number
    run2 = p.add_run(f'\t{pg}')
    set_font(run2, size=12)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(5.5), alignment=WD_ALIGN_PARAGRAPH.RIGHT, leader=1)

page_break()

# ============================================================
# LIST OF FIGURES
# ============================================================

add_centered('LIST OF FIGURES', size=16, bold=True)
doc.add_paragraph()

figures = [
    ('Fig 4.1', 'System Architecture Diagram'),
    ('Fig 4.2', 'Entity-Relationship Diagram'),
    ('Fig 4.3', 'Use Case Diagram - User Authentication'),
    ('Fig 4.4', 'Use Case Diagram - Interview Preparation'),
    ('Fig 4.5', 'Sequence Diagram - Question Generation Flow'),
    ('Fig 4.6', 'Sequence Diagram - Mock Interview Flow'),
    ('Fig 4.7', 'Activity Diagram - User Registration and Login'),
    ('Fig 4.8', 'Activity Diagram - Mock Interview Session'),
    ('Fig 4.9', 'Class Diagram'),
    ('Fig 4.10', 'State Machine Diagram - Interview Session Lifecycle'),
    ('Fig 8.1', 'Login Page'),
    ('Fig 8.2', 'Registration Page'),
    ('Fig 8.3', 'Dashboard'),
    ('Fig 8.4', 'Profile Setup'),
    ('Fig 8.5', 'Generated Questions'),
    ('Fig 8.6', 'Mock Interview Chat'),
    ('Fig 8.7', 'Live Coaching Sidebar'),
    ('Fig 8.8', 'Session History'),
]

for fig_no, fig_title in figures:
    p = doc.add_paragraph()
    run = p.add_run(f'{fig_no}: {fig_title}')
    set_font(run, size=12)
    p.paragraph_format.line_spacing = 1.5

page_break()

# ============================================================
# LIST OF TABLES
# ============================================================

add_centered('LIST OF TABLES', size=16, bold=True)
doc.add_paragraph()

tables_list = [
    ('Table 3.1', 'Functional Requirements'),
    ('Table 3.2', 'Non-Functional Requirements'),
    ('Table 3.3', 'Software Requirements'),
    ('Table 3.4', 'Hardware Requirements'),
    ('Table 4.1', 'Users Table Schema'),
    ('Table 4.2', 'Interview Sessions Table Schema'),
    ('Table 4.3', 'Generated Questions Table Schema'),
    ('Table 4.4', 'Mock Messages Table Schema'),
    ('Table 4.5', 'API Endpoints'),
    ('Table 7.1', 'Authentication Test Cases'),
    ('Table 7.2', 'Question Generation Test Cases'),
    ('Table 7.3', 'Mock Interview Test Cases'),
    ('Table 7.4', 'Session Management Test Cases'),
    ('Table 7.5', 'Integration Test Cases'),
]

for t_no, t_title in tables_list:
    p = doc.add_paragraph()
    run = p.add_run(f'{t_no}: {t_title}')
    set_font(run, size=12)
    p.paragraph_format.line_spacing = 1.5

page_break()


# ############################################################
# CHAPTER: ABSTRACT
# ############################################################

add_heading_text('ABSTRACT', level=1, size=16)
doc.add_paragraph()

add_body(
    'InterviewPrep AI is a full-stack web application designed to help job seekers prepare for '
    'technical, behavioral, and situational interviews using artificial intelligence. The application '
    'leverages Large Language Models (LLMs) through the OpenRouter API to generate personalized '
    'interview questions based on a candidate\'s resume, target job role, experience level, and '
    'key skills. It further provides an interactive mock interview feature where the AI acts as '
    'a professional interviewer, evaluates candidate responses in real time, and offers constructive '
    'coaching feedback with performance scores.'
)

add_body(
    'The system is built using a modern technology stack comprising FastAPI (Python) for the backend '
    'REST API, React 18 with React Router for the single-page application frontend, SQLAlchemy ORM '
    'with SQLite for persistent data storage, and Tailwind CSS for responsive UI styling. '
    'Authentication is implemented using JWT (JSON Web Tokens) with bcrypt password hashing, '
    'ensuring secure per-user data isolation. All interview sessions, generated questions, and mock '
    'conversation histories are persisted in the database, enabling users to review their preparation '
    'history across sessions.'
)

add_body(
    'The application features six distinct pages: a combined Login/Registration page, a Dashboard '
    'with session statistics, a Profile setup form, a Questions page with category filters, '
    'an interactive Mock Interview chat interface with a live coaching sidebar, and session history. '
    'The backend exposes eight RESTful API endpoints covering user authentication, AI-powered '
    'question generation, mock interviews, preparation tips, session history, and aggregate statistics. '
    'A comprehensive test suite of 32 automated tests validates authentication flows, data persistence, '
    'per-user isolation, and end-to-end functionality.'
)

add_body(
    'Keywords: Artificial Intelligence, Interview Preparation, Large Language Models, FastAPI, React, '
    'JWT Authentication, Mock Interview, Natural Language Processing, Full-Stack Development, REST API.'
)

page_break()


# ############################################################
# CHAPTER 1: INTRODUCTION
# ############################################################

add_heading_text('CHAPTER 1: INTRODUCTION', level=1, size=16)
doc.add_paragraph()

add_body(
    'Job interviews remain one of the most critical and stressful stages in the employment process. '
    'Candidates must demonstrate technical expertise, behavioral maturity, and situational awareness '
    'within a short interaction window. Despite the availability of generic interview preparation '
    'resources online, most candidates lack access to personalized, adaptive coaching that mirrors '
    'the dynamics of a real interview. Traditional preparation methods such as reading frequently '
    'asked questions or watching video tutorials provide passive learning experiences that fail to '
    'simulate the interactive nature of actual interviews.'
)

add_body(
    'InterviewPrep AI addresses this gap by providing an intelligent, interactive interview '
    'preparation platform that adapts to each candidate\'s unique profile. By leveraging Large '
    'Language Models (LLMs), the system generates tailored interview questions, conducts realistic '
    'mock interviews with real-time feedback, and provides actionable preparation tips. The '
    'application stores all interaction data persistently, allowing candidates to track their '
    'progress and revisit previous sessions. The system is designed as a full-stack web application '
    'with a FastAPI backend and React frontend, following modern software engineering practices '
    'including JWT authentication, RESTful API design, and comprehensive automated testing.'
)

# 1.1 Scope
add_subheading('1.1 Scope of the Project')

add_body('The project encompasses the following functional areas:')
add_bullet('User registration and authentication with JWT-based security')
add_bullet('Profile-based personalization using resume text, target role, experience level, and skills')
add_bullet('AI-powered generation of Technical, Behavioral, and Situational interview questions')
add_bullet('Interactive mock interview with real-time AI feedback and performance scoring')
add_bullet('AI-generated preparation tips tailored to the candidate\'s profile')
add_bullet('Persistent storage of all sessions, questions, and conversation histories per user')
add_bullet('Dashboard with aggregate statistics and session history')
add_bullet('Responsive single-page application with Material Design-inspired UI')

add_body('The following areas are outside the scope of this project:')
add_bullet('Video or audio-based interview simulation')
add_bullet('Multi-language support (English only)')
add_bullet('Role-based access control or admin panel')
add_bullet('Resume parsing from PDF/DOCX files (manual text input only)')
add_bullet('Payment integration or subscription-based access')

# 1.2 Purpose
add_subheading('1.2 Purpose of the Project')

add_body('The primary purposes of this project are:')
add_numbered('To provide candidates with personalized interview questions generated by AI based on their professional profile.')
add_numbered('To simulate realistic mock interview sessions where candidates receive immediate, constructive feedback on their responses.')
add_numbered('To enable candidates to track their preparation progress across multiple sessions through persistent data storage.')
add_numbered('To demonstrate a production-grade full-stack web application architecture using modern technologies including FastAPI, React, SQLAlchemy, and JWT authentication.')
add_numbered('To offer an accessible, web-based alternative to expensive professional interview coaching services.')

# 1.3 Problem Statement
add_subheading('1.3 Problem Statement')

add_body(
    'Current interview preparation tools suffer from several limitations. Generic question banks '
    'provide one-size-fits-all content that does not account for a candidate\'s specific background, '
    'skills, or target role. Video tutorials and blog posts offer passive learning without interactive '
    'practice. Professional coaching services, while effective, are expensive and not accessible to '
    'most job seekers. Furthermore, most existing tools do not maintain session history, making it '
    'impossible for candidates to track their improvement over time.'
)

add_body(
    'There is a clear need for an affordable, intelligent interview preparation system that: '
    '(a) generates questions tailored to a specific candidate profile, (b) provides interactive '
    'mock interview practice with real-time AI-driven feedback and scoring, (c) persists all '
    'session data for progress tracking, and (d) is accessible through a modern web browser '
    'without requiring any installation. InterviewPrep AI addresses all of these requirements '
    'through a combination of LLM-powered AI and full-stack web technologies.'
)

page_break()


# ############################################################
# CHAPTER 2: OBJECTIVES OF THE PROJECT
# ############################################################

add_heading_text('CHAPTER 2: OBJECTIVES OF THE PROJECT', level=1, size=16)
doc.add_paragraph()

# 2.1 Existing System
add_subheading('2.1 Existing System')

add_body(
    'Several interview preparation platforms exist in the market, each with their own approach. '
    'Websites like LeetCode and HackerRank focus exclusively on coding challenges without '
    'addressing behavioral or situational interview components. Platforms like Glassdoor provide '
    'user-submitted questions but lack personalization or feedback mechanisms. Professional '
    'coaching services like Pramp and interviewing.io offer human-to-human mock interviews '
    'but are limited in availability and often require paid subscriptions.'
)

add_body('Disadvantages of the existing system:')
add_bullet('Generic question banks that do not adapt to individual candidate profiles')
add_bullet('No real-time feedback mechanism during practice sessions')
add_bullet('Limited or no support for behavioral and situational interview preparation')
add_bullet('Expensive professional coaching services inaccessible to many candidates')
add_bullet('No persistent session history or progress tracking across preparation sessions')
add_bullet('Static content that does not leverage AI for dynamic question generation')
add_bullet('Fragmented tools requiring candidates to use multiple platforms for comprehensive preparation')

# 2.2 Proposed System
add_subheading('2.2 Proposed System')

add_body(
    'The proposed InterviewPrep AI system addresses the above limitations by providing an '
    'integrated, AI-powered interview preparation platform. The system uses Large Language Models '
    'to generate personalized content and simulate realistic interview experiences.'
)

add_body('Key Features:')
add_bullet('AI-powered question generation across three categories: Technical, Behavioral, and Situational')
add_bullet('Profile-based personalization using resume text, target role, experience level, and skills')
add_bullet('Interactive mock interview with conversational AI that evaluates responses and asks follow-up questions')
add_bullet('Real-time performance scoring (Excellent, Good, Needs Improvement) with detailed feedback')
add_bullet('AI-generated preparation tips tailored to the candidate\'s target role and skill set')
add_bullet('Persistent per-user storage of all sessions, questions, and conversation histories')
add_bullet('Secure JWT-based authentication with bcrypt password hashing')
add_bullet('Modern, responsive single-page application with intuitive navigation')

add_body('Advantages:')
add_bullet('Personalized preparation experience adapted to each candidate\'s unique profile')
add_bullet('Interactive practice that simulates real interview dynamics')
add_bullet('Immediate AI-driven feedback eliminates the need for expensive human coaches')
add_bullet('All data persisted in a database for long-term progress tracking')
add_bullet('Free and accessible through any modern web browser')
add_bullet('Secure per-user data isolation ensures privacy')

# 2.3 Modules Description
add_subheading('2.3 Modules Description')

add_subheading('2.3.1 User Authentication Module')
add_body(
    'This module handles user registration and login functionality. New users register with '
    'an email address and password (minimum 6 characters). Passwords are securely hashed using '
    'the bcrypt algorithm before storage. Upon successful login, the system generates a JWT '
    '(JSON Web Token) with a 60-minute expiration period. The token is sent in the Authorization '
    'header of all subsequent API requests. The module enforces unique email constraints and '
    'validates credentials against the stored bcrypt hash. All protected endpoints use a '
    'dependency injection function that decodes the JWT and retrieves the authenticated user.'
)

add_subheading('2.3.2 Profile Management Module')
add_body(
    'The profile module allows users to input their professional details through a structured '
    'form interface. Users provide their resume or background description as free text, specify '
    'their target job role, select their experience level from predefined options (Fresher, 1-3 '
    'years, 3-5 years, 5+ years), and add multiple skill tags. This profile data is maintained '
    'in the frontend application state and sent to the backend with each AI-powered request, '
    'enabling personalized question generation and coaching. The module includes an interactive '
    'skill tag component that supports adding skills via Enter key or button click, with duplicate '
    'prevention and individual tag removal.'
)

add_subheading('2.3.3 AI Question Generation Module')
add_body(
    'This module generates personalized interview questions by sending the candidate\'s profile '
    'data to a Large Language Model via the OpenRouter API. The system constructs a detailed prompt '
    'that includes the candidate\'s resume, target role, experience level, and skills, instructing '
    'the LLM to produce questions across three categories: Technical, Behavioral, and Situational. '
    'Each question includes a suggested model answer. The generated questions and their session '
    'metadata are persisted in the database as an InterviewSession with associated GeneratedQuestion '
    'records. The frontend displays questions with category-based color coding and collapsible '
    'answer panels.'
)

add_subheading('2.3.4 Mock Interview Module')
add_body(
    'The mock interview module provides an interactive chat-based interview simulation. The AI '
    'acts as a professional interviewer, evaluating the candidate\'s responses and generating '
    'follow-up questions that maintain conversational continuity. Each exchange is scored as '
    '"Excellent," "Good," or "Needs Improvement," with specific feedback highlighting strengths '
    'and areas for improvement. The module maintains conversation context by sending the last '
    'six messages to the LLM, either from the frontend state or reconstructed from database '
    'records. All messages (both candidate and interviewer) are persisted with their scores and '
    'feedback, enabling post-session review. A live coaching sidebar displays the latest score '
    'and feedback in real time.'
)

add_subheading('2.3.5 Dashboard and Analytics Module')
add_body(
    'The dashboard module provides users with an overview of their preparation activity. It '
    'displays three aggregate statistics: total questions generated, number of mock interview '
    'sessions conducted, and total sessions count. These statistics are computed from the database '
    'in real time, filtered to show only the authenticated user\'s data. The module also displays '
    'a chronological list of recent sessions with their type (questions or mock), target role, '
    'and question/message count, enabling quick navigation to past preparation sessions.'
)

add_subheading('2.3.6 Session Persistence Module')
add_body(
    'This module manages the persistent storage of all user interaction data in the SQLite '
    'database. Every question generation request creates an InterviewSession record linked to '
    'the authenticated user, with all generated questions stored as child GeneratedQuestion records. '
    'Mock interview sessions similarly create InterviewSession records with child MockMessage '
    'records capturing both candidate and interviewer messages, along with scores and feedback. '
    'The session detail endpoint allows retrieval of complete session data including all nested '
    'records. Ownership validation ensures that users can only access their own sessions, '
    'providing strict per-user data isolation.'
)

page_break()


# ############################################################
# CHAPTER 3: SYSTEM ANALYSIS
# ############################################################

add_heading_text('CHAPTER 3: SYSTEM ANALYSIS', level=1, size=16)
doc.add_paragraph()

# 3.1 Feasibility
add_subheading('3.1 Feasibility Study')

add_subheading('3.1.1 Technical Feasibility')
add_bullet('Python 3.12 provides robust support for asynchronous web frameworks and ORM libraries.')
add_bullet('FastAPI is a production-ready framework with built-in request validation, dependency injection, and async support.')
add_bullet('React 18 is the industry-standard frontend library with excellent ecosystem support.')
add_bullet('SQLAlchemy 2.0 provides mature ORM capabilities with support for SQLite, PostgreSQL, and MySQL.')
add_bullet('OpenRouter API provides access to multiple LLM providers through a unified interface.')
add_bullet('JWT and bcrypt are well-established standards for web authentication.')
add_bullet('All technologies used are open-source and well-documented.')
add_body('Conclusion: The project is technically feasible with all required technologies being mature and readily available.')

add_subheading('3.1.2 Economic Feasibility')
add_bullet('All development tools and frameworks used are open-source with no licensing costs.')
add_bullet('SQLite database requires no separate server infrastructure, reducing operational costs.')
add_bullet('OpenRouter provides free-tier LLM models (e.g., stepfun/step-3.5-flash:free) for development and testing.')
add_bullet('The application can be hosted on minimal infrastructure (single server for both backend and frontend).')
add_bullet('Development effort is manageable by a single developer within an academic semester timeline.')
add_body('Conclusion: The project is economically feasible with minimal to zero infrastructure costs during development.')

add_subheading('3.1.3 Operational Feasibility')
add_bullet('The web-based interface requires no software installation from end users.')
add_bullet('Intuitive UI with clear navigation reduces the learning curve for new users.')
add_bullet('The system operates independently without requiring external human intervention.')
add_bullet('JWT-based authentication provides secure, stateless session management.')
add_bullet('The application can be deployed on any platform supporting Python and Node.js.')
add_body('Conclusion: The project is operationally feasible with straightforward deployment and minimal maintenance requirements.')

# 3.2 SRS
add_subheading('3.2 Software Requirement Specifications')

add_subheading('3.2.1 Functional Requirements')
add_table(
    ['Req ID', 'Requirement', 'Priority'],
    [
        ['FR-01', 'Users shall be able to register with email and password', 'High'],
        ['FR-02', 'Users shall be able to login and receive a JWT access token', 'High'],
        ['FR-03', 'System shall validate unique email during registration', 'High'],
        ['FR-04', 'System shall enforce minimum 6-character password length', 'Medium'],
        ['FR-05', 'Users shall be able to input resume, target role, experience, and skills', 'High'],
        ['FR-06', 'System shall generate interview questions in 3 categories using AI', 'High'],
        ['FR-07', 'Each generated question shall include a suggested model answer', 'Medium'],
        ['FR-08', 'Users shall be able to filter questions by category', 'Medium'],
        ['FR-09', 'System shall provide interactive mock interview with AI', 'High'],
        ['FR-10', 'Mock interview shall score responses and provide feedback', 'High'],
        ['FR-11', 'System shall persist all sessions and questions in database', 'High'],
        ['FR-12', 'Users shall be able to view session history on dashboard', 'Medium'],
        ['FR-13', 'System shall display aggregate statistics per user', 'Medium'],
        ['FR-14', 'Users shall be able to view detailed session data', 'Low'],
        ['FR-15', 'System shall generate AI-powered preparation tips', 'Medium'],
        ['FR-16', 'Protected endpoints shall reject requests without valid JWT', 'High'],
        ['FR-17', 'Users shall only access their own session data', 'High'],
    ]
)

add_subheading('3.2.2 Non-Functional Requirements')
add_table(
    ['Req ID', 'Requirement', 'Category'],
    [
        ['NFR-01', 'API response time shall be under 2 seconds (excluding LLM latency)', 'Performance'],
        ['NFR-02', 'Passwords shall be hashed using bcrypt before storage', 'Security'],
        ['NFR-03', 'JWT tokens shall expire after 60 minutes', 'Security'],
        ['NFR-04', 'Application shall be accessible via modern web browsers', 'Compatibility'],
        ['NFR-05', 'UI shall be responsive across desktop screen sizes', 'Usability'],
        ['NFR-06', 'System shall handle concurrent users without data leakage', 'Reliability'],
        ['NFR-07', 'Frontend shall provide loading indicators during API calls', 'Usability'],
        ['NFR-08', 'Database shall support migration to PostgreSQL without code changes', 'Portability'],
    ]
)

add_subheading('3.2.3 Software Requirements')
add_table(
    ['Component', 'Technology', 'Version'],
    [
        ['Backend Framework', 'FastAPI', '0.115.0'],
        ['ASGI Server', 'Uvicorn', '0.30.0'],
        ['ORM', 'SQLAlchemy', '2.0.36'],
        ['Database', 'SQLite', '3.x (built-in)'],
        ['Authentication', 'python-jose (JWT)', '3.3.0'],
        ['Password Hashing', 'passlib (bcrypt)', '1.7.4'],
        ['HTTP Client', 'httpx', '0.27.0'],
        ['Data Validation', 'Pydantic', '2.10.3'],
        ['Frontend Framework', 'React', '18.3.1'],
        ['Routing', 'React Router', '6.28.0'],
        ['Build Tool', 'Vite', '6.0.3'],
        ['CSS Framework', 'Tailwind CSS', '3.4.16'],
        ['Programming Language (Backend)', 'Python', '3.12'],
        ['Programming Language (Frontend)', 'JavaScript (ES2022)', '-'],
        ['LLM Provider', 'OpenRouter API', '-'],
        ['LLM Model', 'stepfun/step-3.5-flash:free', '-'],
        ['Testing Framework', 'pytest + pytest-asyncio', '8.3.4 / 0.24.0'],
    ]
)

add_subheading('3.2.4 Hardware Requirements')
add_table(
    ['Component', 'Minimum Requirement'],
    [
        ['Processor', 'Intel Core i3 or equivalent'],
        ['RAM', '4 GB'],
        ['Hard Disk', '500 MB free space'],
        ['Network', 'Internet connection (for LLM API calls)'],
        ['Display', '1366 x 768 resolution or higher'],
    ]
)

# 3.3 SDLC
add_subheading('3.3 SDLC Methodology')

add_body(
    'The project followed an Agile development methodology with iterative sprints. '
    'Each sprint focused on delivering a working increment of the application, starting with '
    'the core backend and progressively adding frontend features, authentication, and data '
    'persistence.'
)

add_subheading('Sprint 1: Project Scaffolding and Core Backend')
add_bullet('Set up FastAPI project structure with CORS middleware')
add_bullet('Implemented LLM integration via OpenRouter API (ai.py, prompts.py)')
add_bullet('Created API endpoints for question generation, mock interview, and tips')
add_bullet('In-memory session storage for rapid prototyping')

add_subheading('Sprint 2: Frontend Development')
add_bullet('Scaffolded Vite + React + Tailwind CSS project')
add_bullet('Built component hierarchy: Layout, Sidebar, TopBar, SkillTags, QuestionCard')
add_bullet('Implemented all 4 pages: Dashboard, Profile, Questions, Mock Interview')
add_bullet('Created centralized API client and React Context for state management')
add_bullet('Configured Vite proxy for seamless backend communication')

add_subheading('Sprint 3: Authentication and Security')
add_bullet('Added User model with SQLAlchemy and SQLite')
add_bullet('Implemented JWT authentication with bcrypt password hashing')
add_bullet('Created registration and login endpoints')
add_bullet('Protected all existing endpoints with JWT dependency')
add_bullet('Built Login/Register page on frontend with auth state management')

add_subheading('Sprint 4: Data Persistence and Testing')
add_bullet('Designed and implemented InterviewSession, GeneratedQuestion, and MockMessage models')
add_bullet('Migrated all endpoints from in-memory storage to database persistence')
add_bullet('Added session detail and history endpoints with per-user isolation')
add_bullet('Created comprehensive test suite with 32 automated tests')
add_bullet('Configured in-memory SQLite with StaticPool for test isolation')

page_break()


# ############################################################
# CHAPTER 4: SYSTEM DESIGN
# ############################################################

add_heading_text('CHAPTER 4: SYSTEM DESIGN', level=1, size=16)
doc.add_paragraph()

# 4.1 Architecture
add_subheading('4.1 System Architecture')

add_body(
    'InterviewPrep AI follows a client-server architecture with a clear separation between the '
    'frontend presentation layer and the backend API layer. The frontend is a React 18 single-page '
    'application that communicates with the backend exclusively through RESTful HTTP endpoints. '
    'The backend is a FastAPI application that handles authentication, business logic, database '
    'operations, and external LLM API calls. Data is persisted in a SQLite database accessed '
    'through SQLAlchemy ORM. External AI capabilities are provided by the OpenRouter API, which '
    'routes requests to the configured LLM model.'
)

add_body(
    'During development, the Vite dev server proxies /api/* requests to the FastAPI server on '
    'port 8000. In production, the FastAPI server serves the compiled React build from its /dist '
    'directory, acting as both the API server and the static file server. Authentication is '
    'stateless using JWT tokens stored in the browser\'s localStorage.'
)

add_placeholder('[INSERT SYSTEM ARCHITECTURE DIAGRAM HERE \u2014 Fig 4.1]')

# 4.2 Database Design
add_subheading('4.2 Database Design')

add_body('The database consists of four tables with foreign key relationships enforcing referential integrity.')

add_placeholder('[INSERT ENTITY-RELATIONSHIP DIAGRAM HERE \u2014 Fig 4.2]')

add_subheading('Table 4.1: Users Table')
add_table(
    ['Column', 'Type', 'Constraints', 'Description'],
    [
        ['id', 'Integer', 'PRIMARY KEY, AUTO INCREMENT, INDEXED', 'Unique user identifier'],
        ['email', 'String', 'UNIQUE, NOT NULL, INDEXED', 'User email address for login'],
        ['hashed_password', 'String', 'NOT NULL', 'Bcrypt-hashed password'],
        ['created_at', 'DateTime', 'DEFAULT UTC NOW', 'Account creation timestamp'],
    ]
)

add_subheading('Table 4.2: Interview Sessions Table')
add_table(
    ['Column', 'Type', 'Constraints', 'Description'],
    [
        ['id', 'Integer', 'PRIMARY KEY, AUTO INCREMENT, INDEXED', 'Unique session identifier'],
        ['user_id', 'Integer', 'FOREIGN KEY (users.id), NOT NULL, INDEXED', 'Owner user reference'],
        ['target_role', 'String', 'NOT NULL', 'Target job role for this session'],
        ['experience_level', 'String', 'DEFAULT "Fresher"', 'Candidate experience level'],
        ['session_type', 'String', 'NOT NULL', 'Type: "questions" or "mock"'],
        ['created_at', 'DateTime', 'DEFAULT UTC NOW', 'Session creation timestamp'],
    ]
)

add_subheading('Table 4.3: Generated Questions Table')
add_table(
    ['Column', 'Type', 'Constraints', 'Description'],
    [
        ['id', 'Integer', 'PRIMARY KEY, AUTO INCREMENT, INDEXED', 'Unique question identifier'],
        ['session_id', 'Integer', 'FOREIGN KEY (interview_sessions.id), NOT NULL, INDEXED', 'Parent session reference'],
        ['question_type', 'String', 'NOT NULL', 'Category: Technical/Behavioral/Situational'],
        ['question', 'Text', 'NOT NULL', 'The interview question text'],
        ['suggested_answer', 'Text', 'DEFAULT ""', 'AI-generated model answer'],
        ['created_at', 'DateTime', 'DEFAULT UTC NOW', 'Question creation timestamp'],
    ]
)

add_subheading('Table 4.4: Mock Messages Table')
add_table(
    ['Column', 'Type', 'Constraints', 'Description'],
    [
        ['id', 'Integer', 'PRIMARY KEY, AUTO INCREMENT, INDEXED', 'Unique message identifier'],
        ['session_id', 'Integer', 'FOREIGN KEY (interview_sessions.id), NOT NULL, INDEXED', 'Parent session reference'],
        ['role', 'String', 'NOT NULL', 'Message sender: "interviewer" or "candidate"'],
        ['content', 'Text', 'NOT NULL', 'Message text content'],
        ['score', 'String', 'DEFAULT ""', 'Performance rating for candidate messages'],
        ['feedback', 'Text', 'DEFAULT ""', 'Detailed feedback on candidate response'],
        ['created_at', 'DateTime', 'DEFAULT UTC NOW', 'Message timestamp'],
    ]
)

# 4.3 UML Diagrams
add_subheading('4.3 UML Diagrams')

add_placeholder('[INSERT USE CASE DIAGRAM (USER AUTHENTICATION) \u2014 Fig 4.3]')
add_body('The user authentication use case diagram illustrates the registration and login flows. Actors include the User and the System. Use cases include Register (with email validation and password hashing), Login (with credential verification and JWT generation), and Access Protected Resource (with token validation).')

add_placeholder('[INSERT USE CASE DIAGRAM (INTERVIEW PREPARATION) \u2014 Fig 4.4]')
add_body('The interview preparation use case diagram shows the core application flows. The authenticated User can: Set Up Profile, Generate Questions, Start Mock Interview, View Session History, and View Statistics. The System actor interacts with the OpenRouter LLM API for AI-powered features.')

add_placeholder('[INSERT SEQUENCE DIAGRAM (QUESTION GENERATION FLOW) \u2014 Fig 4.5]')
add_body('The sequence diagram for question generation shows the interaction between the User, React Frontend, FastAPI Backend, OpenRouter API, and SQLite Database. The flow includes: User submits profile \u2192 Frontend sends POST /api/generate-questions with JWT \u2192 Backend validates token \u2192 Backend constructs prompt and calls OpenRouter \u2192 LLM returns JSON \u2192 Backend parses and persists session + questions \u2192 Response returned to frontend.')

add_placeholder('[INSERT SEQUENCE DIAGRAM (MOCK INTERVIEW FLOW) \u2014 Fig 4.6]')
add_body('The mock interview sequence diagram shows the conversational loop: User sends answer \u2192 Frontend sends POST /api/mock-interview with session_id \u2192 Backend loads conversation context from DB \u2192 Backend calls LLM \u2192 LLM returns feedback + score + next question \u2192 Backend persists both messages \u2192 Frontend updates chat UI and coaching sidebar.')

add_placeholder('[INSERT ACTIVITY DIAGRAM (USER REGISTRATION AND LOGIN) \u2014 Fig 4.7]')
add_body('The activity diagram shows the branching logic in the authentication flow: Start \u2192 Choose Register/Login \u2192 [Register] Enter email + password \u2192 Validate uniqueness \u2192 Hash password \u2192 Store user \u2192 Auto-login \u2192 Dashboard. [Login] Enter credentials \u2192 Verify against DB \u2192 Generate JWT \u2192 Dashboard. Error states include duplicate email, short password, and invalid credentials.')

add_placeholder('[INSERT ACTIVITY DIAGRAM (MOCK INTERVIEW SESSION) \u2014 Fig 4.8]')
add_body('The activity diagram for a mock interview session shows: Start \u2192 Load questions from generation session \u2192 Display first question \u2192 User types answer \u2192 Send to AI \u2192 Receive feedback + score \u2192 Display in coaching sidebar \u2192 Display next question \u2192 Loop until user navigates away. Parallel activities include: persist messages to DB and update message count.')

add_placeholder('[INSERT CLASS DIAGRAM \u2014 Fig 4.9]')
add_body('The class diagram represents the four SQLAlchemy ORM models (User, InterviewSession, GeneratedQuestion, MockMessage) with their attributes, types, and relationships. User has a one-to-many relationship with InterviewSession. InterviewSession has one-to-many relationships with both GeneratedQuestion and MockMessage, with cascade delete enabled.')

add_placeholder('[INSERT STATE MACHINE DIAGRAM (SESSION LIFECYCLE) \u2014 Fig 4.10]')
add_body('The state machine diagram illustrates the lifecycle of an InterviewSession: Created \u2192 Active (questions being generated or mock in progress) \u2192 Completed (stored in DB). For mock sessions, sub-states include: Awaiting Answer \u2192 Processing (LLM call) \u2192 Feedback Displayed \u2192 Awaiting Answer (loop).')

# 4.4 API Endpoints
add_subheading('4.4 API Endpoints')

add_table(
    ['Method', 'Endpoint', 'Auth', 'Description'],
    [
        ['POST', '/api/register', 'Public', 'Register a new user with email and password'],
        ['POST', '/api/login', 'Public', 'Authenticate user and return JWT access token'],
        ['POST', '/api/generate-questions', 'JWT Required', 'Generate AI interview questions based on profile'],
        ['POST', '/api/mock-interview', 'JWT Required', 'Send answer, receive AI feedback and next question'],
        ['POST', '/api/preparation-tips', 'JWT Required', 'Generate AI preparation tips for target role'],
        ['GET', '/api/history', 'JWT Required', 'Get last 50 sessions for authenticated user'],
        ['GET', '/api/sessions/{id}', 'JWT Required', 'Get full detail of a specific session'],
        ['GET', '/api/stats', 'JWT Required', 'Get aggregate statistics for authenticated user'],
    ]
)

page_break()


# ############################################################
# CHAPTER 5: TECHNOLOGY DESCRIPTION
# ############################################################

add_heading_text('CHAPTER 5: TECHNOLOGY DESCRIPTION', level=1, size=16)
doc.add_paragraph()

add_subheading('5.1 Python')
add_body(
    'Python is a high-level, interpreted programming language known for its readability, extensive '
    'standard library, and vibrant ecosystem. In this project, Python 3.12 serves as the backend '
    'programming language, powering the FastAPI web framework, SQLAlchemy ORM, and all server-side '
    'business logic. Python\'s async/await syntax enables efficient handling of concurrent HTTP '
    'requests and external API calls. Its dynamic typing and concise syntax accelerated development '
    'while libraries like passlib and python-jose provided battle-tested implementations for '
    'security-critical authentication operations.'
)

add_subheading('5.2 FastAPI')
add_body(
    'FastAPI is a modern, high-performance Python web framework for building APIs. It is built on '
    'Starlette for the web layer and Pydantic for data validation. Key features leveraged in this '
    'project include: automatic request/response validation using Pydantic models, dependency '
    'injection for authentication (get_current_user) and database sessions (get_db), native '
    'async/await support for non-blocking LLM API calls, automatic OpenAPI documentation generation, '
    'and CORS middleware for cross-origin frontend communication. FastAPI was chosen for its '
    'performance, developer productivity, and built-in validation capabilities.'
)

add_subheading('5.3 React')
add_body(
    'React is a JavaScript library for building user interfaces through composable components. '
    'This project uses React 18 with functional components and hooks (useState, useEffect, useRef, '
    'useContext). The component architecture includes reusable UI elements (QuestionCard, SkillTags), '
    'layout components (Layout, Sidebar, TopBar), and page-level components (Dashboard, Profile, '
    'Questions, MockInterview, Login). React Context provides global state management without '
    'external dependencies. React was chosen for its component model, large ecosystem, and '
    'excellent developer tooling.'
)

add_subheading('5.4 React Router')
add_body(
    'React Router v6 provides declarative, component-based routing for the single-page application. '
    'The project uses BrowserRouter with nested Route components, NavLink for active navigation '
    'styling, and the Outlet component for layout-based route rendering. The useNavigate hook '
    'enables programmatic navigation after question generation and mock interview initiation. '
    'React Router was chosen for its tight integration with React and support for nested layouts.'
)

add_subheading('5.5 SQLAlchemy')
add_body(
    'SQLAlchemy is the de facto Python SQL toolkit and Object-Relational Mapper. This project uses '
    'SQLAlchemy 2.0 with the declarative mapping pattern to define four database models (User, '
    'InterviewSession, GeneratedQuestion, MockMessage). Key features used include: Column type '
    'definitions with constraints, foreign key relationships with cascade deletes, relationship() '
    'for ORM-level associations, and sessionmaker with dependency injection via FastAPI\'s Depends. '
    'SQLAlchemy was chosen for its maturity, database portability (SQLite in development, easily '
    'switchable to PostgreSQL), and Pythonic API.'
)

add_subheading('5.6 SQLite')
add_body(
    'SQLite is a self-contained, serverless SQL database engine that stores the entire database '
    'as a single file. It requires no configuration, no separate server process, and is included '
    'in Python\'s standard library. In this project, SQLite serves as the primary data store for '
    'user accounts, interview sessions, generated questions, and mock conversation messages. '
    'SQLite was chosen for its zero-configuration setup, making it ideal for development and '
    'single-server deployment scenarios. The SQLAlchemy ORM layer ensures that migration to a '
    'production database like PostgreSQL requires only a connection string change.'
)

add_subheading('5.7 Tailwind CSS')
add_body(
    'Tailwind CSS is a utility-first CSS framework that provides low-level utility classes for '
    'building custom designs. The project uses a custom Tailwind configuration with an extensive '
    'Material Design 3-inspired color palette featuring over 30 custom color tokens (primary, '
    'surface, on-surface, error, etc.). The @tailwindcss/forms plugin normalizes form element '
    'styling across browsers. Custom CSS classes complement Tailwind for glassmorphism effects, '
    'gradient backgrounds, and loading spinners. Tailwind was chosen for its rapid styling '
    'capabilities and design consistency without writing custom CSS.'
)

add_subheading('5.8 Vite')
add_body(
    'Vite is a next-generation frontend build tool that provides instant dev server startup with '
    'Hot Module Replacement (HMR) and optimized production builds. The project\'s Vite configuration '
    'includes the @vitejs/plugin-react for JSX transformation and a proxy configuration that '
    'forwards /api/* requests to the FastAPI backend during development. Vite was chosen over '
    'webpack-based alternatives for its superior development speed and zero-configuration React '
    'support.'
)

add_subheading('5.9 JWT (JSON Web Tokens)')
add_body(
    'JWT provides a compact, URL-safe means of representing claims between parties. In this project, '
    'JWTs are generated upon successful login containing the user\'s ID and email as claims, signed '
    'with an HMAC-SHA256 algorithm using a server-side secret key. Tokens expire after 60 minutes. '
    'The python-jose library handles JWT encoding and decoding, while FastAPI\'s HTTPBearer security '
    'scheme extracts tokens from the Authorization header. JWT was chosen for its stateless nature, '
    'eliminating the need for server-side session storage.'
)

add_subheading('5.10 OpenRouter API')
add_body(
    'OpenRouter is a unified API gateway that provides access to multiple Large Language Model '
    'providers (OpenAI, Meta, Google, Anthropic, etc.) through a single API interface. The project '
    'uses OpenRouter to route AI requests to the configured model (stepfun/step-3.5-flash:free). '
    'The httpx async HTTP client sends requests to OpenRouter\'s chat completions endpoint with '
    'the candidate\'s profile-enriched prompts. OpenRouter was chosen for its model flexibility, '
    'free-tier availability, and OpenAI-compatible API format that simplifies integration.'
)

page_break()


# ############################################################
# CHAPTER 6: IMPLEMENTATION / CODING
# ############################################################

add_heading_text('CHAPTER 6: IMPLEMENTATION / CODING', level=1, size=16)
doc.add_paragraph()

add_body(
    'This chapter presents key code snippets from the actual project source files, illustrating '
    'the implementation of core features across the backend and frontend.'
)

# Code 1: Database Models
add_code_block('File: backend/database.py — Database Models', '''from sqlalchemy import create_engine, Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import sessionmaker, declarative_base, relationship
from datetime import datetime, timezone

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    sessions = relationship("InterviewSession", back_populates="user")

class InterviewSession(Base):
    __tablename__ = "interview_sessions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    target_role = Column(String, nullable=False)
    session_type = Column(String, nullable=False)  # "questions" or "mock"
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    questions = relationship("GeneratedQuestion", back_populates="session",
                           cascade="all, delete-orphan")
    messages = relationship("MockMessage", back_populates="session",
                          cascade="all, delete-orphan", order_by="MockMessage.created_at")''')

# Code 2: Auth
add_code_block('File: backend/auth.py — JWT Authentication', '''from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
bearer_scheme = HTTPBearer()

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

def create_access_token(user_id: int, email: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=60)
    payload = {"sub": str(user_id), "email": email, "exp": expire}
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db),
) -> User:
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        user_id = int(payload.get("sub"))
    except (JWTError, ValueError, TypeError):
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user''')

# Code 3: Register/Login
add_code_block('File: backend/main.py — Registration and Login Endpoints', '''@app.post("/api/register", response_model=UserResponse)
def register(req: RegisterRequest, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == req.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    if len(req.password) < 6:
        raise HTTPException(status_code=400,
                          detail="Password must be at least 6 characters")
    user = User(email=req.email, hashed_password=hash_password(req.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@app.post("/api/login", response_model=TokenResponse)
def login(req: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == req.email).first()
    if not user or not verify_password(req.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    token = create_access_token(user.id, user.email)
    return {"access_token": token, "token_type": "bearer"}''')

# Code 4: Question Generation
add_code_block('File: backend/main.py — AI Question Generation with Persistence', '''@app.post("/api/generate-questions")
async def generate_questions(
    req: GenerateRequest, request: Request,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    api_key = request.headers.get("X-API-Key", "")
    prompt = GENERATE_QUESTIONS_PROMPT.format(
        count=req.count, resume_text=req.resume_text or "Not provided",
        target_role=req.target_role, experience_level=req.experience_level,
        skills=", ".join(req.skills) if req.skills else "Not specified",
    )
    raw = await call_llm(prompt, api_key=api_key)
    questions = parse_json_response(raw)

    session = InterviewSession(user_id=current_user.id,
        target_role=req.target_role, session_type="questions")
    db.add(session)
    db.flush()
    for q in questions:
        db.add(GeneratedQuestion(session_id=session.id,
            question_type=q.get("type", "Technical"),
            question=q.get("question", ""),
            suggested_answer=q.get("suggested_answer", "")))
    db.commit()
    return {"session_id": session.id, "questions": questions}''')

# Code 5: Mock Interview
add_code_block('File: backend/main.py — Mock Interview with Message Persistence', '''@app.post("/api/mock-interview")
async def mock_interview(
    req: MockInterviewRequest, request: Request,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    session = None
    if req.session_id:
        session = db.query(InterviewSession).filter(
            InterviewSession.id == req.session_id,
            InterviewSession.user_id == current_user.id).first()
    if not session:
        session = InterviewSession(user_id=current_user.id,
            target_role=req.target_role, session_type="mock")
        db.add(session)
        db.flush()
    # ... LLM call and response parsing ...
    db.add(MockMessage(session_id=session.id,
        role="candidate", content=req.user_answer))
    db.add(MockMessage(session_id=session.id,
        role="interviewer", content=result.get("next_question", ""),
        score=result.get("score", ""), feedback=result.get("feedback", "")))
    db.commit()
    return {"session_id": session.id, **result}''')

# Code 6: LLM Client
add_code_block('File: backend/ai.py — OpenRouter LLM Client', '''import httpx

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

async def call_llm(prompt: str, api_key: str = "") -> str:
    key = api_key or OPENROUTER_API_KEY
    if not key:
        raise ValueError("No OpenRouter API key configured.")
    headers = {"Authorization": f"Bearer {key}",
               "Content-Type": "application/json"}
    payload = {"model": OPENROUTER_MODEL,
               "messages": [{"role": "user", "content": prompt}],
               "temperature": 0.7}
    async with httpx.AsyncClient(timeout=60) as client:
        resp = await client.post(OPENROUTER_URL, json=payload, headers=headers)
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]

def parse_json_response(text: str):
    text = text.strip()
    if text.startswith("```"):
        lines = [l for l in text.split("\\n") if not l.strip().startswith("```")]
        text = "\\n".join(lines)
    return json.loads(text)''')

# Code 7: Frontend API Client
add_code_block('File: frontend/src/api.js — Frontend API Client with Auth Headers', '''function authHeaders() {
  const headers = { 'Content-Type': 'application/json' }
  const token = getToken()
  if (token) headers['Authorization'] = `Bearer ${token}`
  const apiKey = getApiKey()
  if (apiKey) headers['X-API-Key'] = apiKey
  return headers
}

async function loginUser({ email, password }) {
  const resp = await fetch('/api/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password }),
  })
  if (!resp.ok) {
    const err = await resp.json().catch(() => ({ detail: 'Login failed' }))
    throw new Error(err.detail || 'Login failed')
  }
  const data = await resp.json()
  setToken(data.access_token)
  return data
}''')

# Code 8: React Context
add_code_block('File: frontend/src/context/AppContext.jsx — Global State Management', '''import { createContext, useContext, useState } from 'react'
import { getApiKey, setApiKey as saveApiKey, getToken, logout as apiLogout } from '../api'

const AppContext = createContext(null)

export function AppProvider({ children }) {
  const [isLoggedIn, setIsLoggedIn] = useState(() => !!getToken())
  const [questions, setQuestions] = useState([])
  const [mockHistory, setMockHistory] = useState([])
  const [mockSessionId, setMockSessionId] = useState(null)

  function onLogout() {
    apiLogout()
    setIsLoggedIn(false)
    setQuestions([])
    setMockHistory([])
    setMockSessionId(null)
  }

  return <AppContext.Provider value={{
    isLoggedIn, onLogin: () => setIsLoggedIn(true), onLogout,
    questions, setQuestions, mockHistory, setMockHistory,
    mockSessionId, setMockSessionId, /* ... */
  }}>{children}</AppContext.Provider>
}''')

# Code 9: Mock Interview Chat Component
add_code_block('File: frontend/src/pages/MockInterview.jsx — Chat UI with Session Tracking', '''async function handleSend() {
  const text = input.trim()
  if (!text || loading) return
  setInput(\\'\\')
  setMessages(prev => [...prev, { sender: \\'user\\', text, time }])
  setMockMessageCount(prev => prev + 1)
  setLoading(true)

  const data = await fetchMockResponse({
    targetRole: role, sessionId: mockSessionId,
    question: mockHistory.length ? mockHistory[mockHistory.length - 1].content : \\'\\',
    userAnswer: text, context: contextSummary,
  })

  if (data.session_id && !mockSessionId) setMockSessionId(data.session_id)
  setScore(data.score || \\'\\u2014\\')
  setCoaching({ title: data.score, body: data.feedback })
  setMessages(prev => [...prev, { sender: \\'ai\\', text: reply, time: replyTime }])
  setMockHistory(prev => [...prev,
    { role: \\'candidate\\', content: text },
    { role: \\'interviewer\\', content: data.next_question }])
}''')

# Code 10: Test Setup
add_code_block('File: tests/conftest.py — Test Configuration with In-Memory Database', '''import database
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

database.engine = create_engine("sqlite://",
    connect_args={"check_same_thread": False}, poolclass=StaticPool)
database.SessionLocal = sessionmaker(
    autocommit=False, autoflush=False, bind=database.engine)

@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def mock_llm():
    async def fake_call_llm(prompt, api_key=""):
        if "generate" in prompt.lower():
            return json.dumps(MOCK_QUESTIONS)
        elif "interviewer" in prompt.lower():
            return json.dumps(MOCK_INTERVIEW_RESPONSE)
        elif "career coach" in prompt.lower():
            return json.dumps(MOCK_TIPS)
    with patch("main.call_llm", side_effect=fake_call_llm):
        yield''')

page_break()


# ############################################################
# CHAPTER 7: TESTING
# ############################################################

add_heading_text('CHAPTER 7: TESTING', level=1, size=16)
doc.add_paragraph()

add_body(
    'The project employs a comprehensive automated testing strategy using pytest with pytest-asyncio. '
    'All 32 tests execute against an in-memory SQLite database with a StaticPool configuration for '
    'thread safety. LLM API calls are mocked using unittest.mock.patch to ensure tests are '
    'deterministic, fast, and do not depend on external services. The test suite covers four primary '
    'areas: authentication, data persistence, per-user isolation, and end-to-end integration.'
)

add_subheading('7.1 Testing Strategy')
add_bullet('Unit Testing: Individual endpoint behavior validation with mocked dependencies')
add_bullet('Integration Testing: Multi-endpoint flows verifying data persistence across requests')
add_bullet('Security Testing: Authentication enforcement, token validation, and ownership isolation')
add_bullet('Regression Testing: Full end-to-end flow from registration through question generation and mock interview')

add_subheading('7.2 Test Environment')
add_bullet('Database: In-memory SQLite with StaticPool (reset per test)')
add_bullet('LLM: Mocked via unittest.mock.patch with deterministic JSON responses')
add_bullet('HTTP Client: httpx.AsyncClient with ASGITransport (no network I/O)')
add_bullet('Framework: pytest 8.3.4 + pytest-asyncio 0.24.0')

add_subheading('Table 7.1: Authentication Test Cases')
add_table(
    ['TC ID', 'Test Case', 'Input', 'Expected Output', 'Result'],
    [
        ['TC-01', 'Register with valid email and password', 'email: user@test.com, password: pass1234', '200 OK, returns {id, email}', 'Pass'],
        ['TC-02', 'Register with duplicate email', 'Same email registered twice', '400, "already registered"', 'Pass'],
        ['TC-03', 'Register with short password', 'password: abc (3 chars)', '400, "at least 6"', 'Pass'],
        ['TC-04', 'Register with invalid email format', 'email: not-an-email', '422 Validation Error', 'Pass'],
        ['TC-05', 'Login with valid credentials', 'Registered email + correct password', '200, returns {access_token, token_type}', 'Pass'],
        ['TC-06', 'Login with wrong password', 'Registered email + wrong password', '401, "Invalid"', 'Pass'],
        ['TC-07', 'Login with non-existent user', 'Unregistered email', '401 Unauthorized', 'Pass'],
    ]
)

add_subheading('Table 7.2: Question Generation Test Cases')
add_table(
    ['TC ID', 'Test Case', 'Input', 'Expected Output', 'Result'],
    [
        ['TC-08', 'Generate questions without auth', 'No Authorization header', '403 Forbidden', 'Pass'],
        ['TC-09', 'Generate questions with invalid token', 'Bearer totally-invalid-token', '401 Unauthorized', 'Pass'],
        ['TC-10', 'Generate questions with valid auth', 'Valid JWT + profile data', '200, returns session_id + 3 questions', 'Pass'],
        ['TC-11', 'Questions persist in history', 'Generate then GET /api/history', 'Session appears with correct type/count', 'Pass'],
        ['TC-12', 'Generate with default values', 'Empty JSON body + valid JWT', '200, returns session_id + questions', 'Pass'],
    ]
)

add_subheading('Table 7.3: Mock Interview Test Cases')
add_table(
    ['TC ID', 'Test Case', 'Input', 'Expected Output', 'Result'],
    [
        ['TC-13', 'Mock interview without auth', 'No Authorization header', '403 Forbidden', 'Pass'],
        ['TC-14', 'Mock interview returns session_id', 'Valid JWT + user_answer', '200, returns session_id + feedback + score', 'Pass'],
        ['TC-15', 'Mock interview reuses session', 'Second call with session_id', 'Same session_id returned', 'Pass'],
        ['TC-16', 'Messages persist in session detail', 'Send mock + GET /api/sessions/:id', '2 messages (candidate + interviewer)', 'Pass'],
    ]
)

add_subheading('Table 7.4: Session Management Test Cases')
add_table(
    ['TC ID', 'Test Case', 'Input', 'Expected Output', 'Result'],
    [
        ['TC-17', 'Session detail with questions', 'GET /api/sessions/:id (questions session)', 'Returns questions array with type/text/answer', 'Pass'],
        ['TC-18', 'Session not found', 'GET /api/sessions/9999', '404 Not Found', 'Pass'],
        ['TC-19', 'Cross-user session access blocked', 'User B tries to GET User A session', '404 Not Found (ownership enforced)', 'Pass'],
        ['TC-20', 'Stats reflect question count', 'Generate 2 sessions, GET /api/stats', 'total_sessions: 2, questions_generated: 6', 'Pass'],
        ['TC-21', 'Stats count mock sessions', 'Create mock, GET /api/stats', 'mock_sessions: 1', 'Pass'],
        ['TC-22', 'Stats empty for new user', 'New user, GET /api/stats', 'All zeros', 'Pass'],
        ['TC-23', 'History returns user sessions', 'Generate + mock, GET /api/history', '2 sessions, both types present', 'Pass'],
        ['TC-24', 'History isolated per user', 'User A generates, User B checks history', 'User B sees 0 sessions', 'Pass'],
    ]
)

add_subheading('Table 7.5: Integration Test Cases')
add_table(
    ['TC ID', 'Test Case', 'Input', 'Expected Output', 'Result'],
    [
        ['TC-25', 'Session detail no auth', 'GET /api/sessions/1 without token', '403 Forbidden', 'Pass'],
        ['TC-26', 'Stats with bad token', 'Bearer garbage', '401 Unauthorized', 'Pass'],
        ['TC-27', 'Preparation tips authenticated', 'Valid JWT + profile data', '200, returns tips array', 'Pass'],
        ['TC-28', 'Full flow: register \u2192 generate \u2192 mock', 'Complete user journey', 'All endpoints return 200, stats correct', 'Pass'],
        ['TC-29', 'Multiple independent users', 'Two users register + login', 'Different tokens, independent data', 'Pass'],
        ['TC-30', 'History no auth', 'GET /api/history without token', '403 Forbidden', 'Pass'],
        ['TC-31', 'Stats no auth', 'GET /api/stats without token', '403 Forbidden', 'Pass'],
        ['TC-32', 'Mock interview no auth', 'POST /api/mock-interview without token', '403 Forbidden', 'Pass'],
    ]
)

page_break()


# ############################################################
# CHAPTER 8: SCREENSHOTS / OUTPUT
# ############################################################

add_heading_text('CHAPTER 8: SCREENSHOTS / OUTPUT', level=1, size=16)
doc.add_paragraph()

screenshots = [
    ('Fig 8.1: Login Page',
     'The login page displays a centered card with the InterviewPrep AI branding, email and password '
     'input fields, a "Sign In" button, and a toggle link to switch to the registration form. '
     'The page uses a clean, minimal design with the project\'s indigo color scheme.'),
    ('Fig 8.2: Registration Page',
     'The registration page shares the same layout as the login page but with the heading changed to '
     '"Create Account" and a toggle link to switch back to "Sign In." Both email and password fields '
     'include client-side validation (email format and minimum 6-character password). Error messages '
     'from the backend (e.g., "Email already registered") are displayed in a red error container.'),
    ('Fig 8.3: Dashboard',
     'The dashboard displays three statistics cards at the top showing Questions Generated, Mock '
     'Sessions, and Total Sessions counts. Below the stats, a Recent Sessions section lists all '
     'past sessions with their target role, session type (questions/mock), and question or message '
     'count. The sidebar on the left provides navigation to all pages, and the "Start New Session" '
     'button navigates to the Profile page.'),
    ('Fig 8.4: Profile Setup Page',
     'The profile page features a two-column layout. The left column contains a form with: a large '
     'textarea for resume/background input, text input for target job role, a dropdown select for '
     'experience level (Fresher through 5+ years), and an interactive skill tags component where '
     'users can add skills by typing and pressing Enter. The right column shows AI Preparation Tips '
     '(populated after question generation) and two decorative cards. A prominent "Generate Questions" '
     'button triggers the AI question generation process.'),
    ('Fig 8.5: Generated Questions Page',
     'The questions page displays a filter tab bar (All, Technical, Behavioral, Situational) followed '
     'by a list of generated question cards. Each card shows a zero-padded number, a color-coded '
     'category badge (indigo for Technical, purple for Behavioral, orange for Situational), the '
     'question text, and a "Show Answer" toggle button. Clicking the toggle reveals the AI-generated '
     'suggested answer with an indigo left border. A sticky bottom bar provides "Regenerate" and '
     '"Start Mock Interview" action buttons.'),
    ('Fig 8.6: Mock Interview Chat Interface',
     'The mock interview page has a two-panel layout. The left panel is a full-height chat interface '
     'with alternating AI (left-aligned, gray background) and user (right-aligned, indigo background) '
     'message bubbles. Each bubble shows the sender label and timestamp. A multi-line text input area '
     'with a send button is anchored at the bottom. A loading spinner appears while waiting for the '
     'AI response.'),
    ('Fig 8.7: Live Coaching Sidebar',
     'The right sidebar of the mock interview page contains three sections: (1) Live Coaching card '
     'showing the latest AI feedback with a score title and detailed coaching text, highlighted by an '
     'indigo accent bar; (2) Last Score grid showing the current performance rating and total message '
     'count; (3) Targeting card displaying the current target job role with a briefcase icon.'),
    ('Fig 8.8: Session History on Dashboard',
     'The Recent Sessions section on the dashboard shows a list of past sessions. Each entry displays '
     'an icon (quiz icon for question sessions, video chat icon for mock sessions), the target role, '
     'session type label, and a badge showing the question count or message count. Sessions are '
     'ordered by most recent first.'),
]

for fig_title, description in screenshots:
    add_subheading(fig_title)
    add_placeholder(f'[INSERT SCREENSHOT HERE \u2014 {fig_title}]')
    add_body(description)

page_break()


# ############################################################
# CHAPTER 9: FUTURE ENHANCEMENTS
# ############################################################

add_heading_text('CHAPTER 9: FUTURE ENHANCEMENTS', level=1, size=16)
doc.add_paragraph()

enhancements = [
    ('9.1 Resume PDF/DOCX Upload and Parsing',
     'Implement file upload functionality to parse resumes from PDF and DOCX formats using libraries '
     'like PyPDF2 or python-docx. This would eliminate the need for manual text input and enable '
     'automatic extraction of skills, experience, and education from structured resume documents.'),
    ('9.2 Voice-Based Mock Interviews',
     'Integrate the Web Speech API for speech-to-text input and text-to-speech output, enabling '
     'hands-free mock interview sessions that more closely simulate real interview dynamics. This '
     'would require WebSocket support for real-time audio streaming.'),
    ('9.3 Video Interview Simulation',
     'Add webcam-based video recording with facial expression analysis using libraries like face-api.js '
     'to provide feedback on non-verbal communication, eye contact, and body language during mock '
     'interviews.'),
    ('9.4 Interview Performance Analytics Dashboard',
     'Build a comprehensive analytics dashboard showing performance trends over time, category-wise '
     'strengths and weaknesses, score distribution charts, and personalized improvement recommendations '
     'based on historical session data.'),
    ('9.5 Multi-Language Support',
     'Add internationalization (i18n) support to enable the application in multiple languages. This '
     'would involve translating the UI, supporting multilingual LLM prompts, and allowing users to '
     'practice interviews in their preferred language.'),
    ('9.6 Company-Specific Interview Preparation',
     'Allow users to specify a target company and generate company-specific questions based on '
     'publicly available interview data, company culture information, and recent news. This would '
     'leverage web scraping or structured data sources.'),
    ('9.7 Collaborative Interview Practice',
     'Implement a real-time collaborative mode using WebSockets where two users can conduct mock '
     'interviews with each other while the AI provides coaching feedback to both parties. This '
     'would add a social dimension to interview preparation.'),
    ('9.8 PostgreSQL Migration and Cloud Deployment',
     'Migrate from SQLite to PostgreSQL for production scalability and deploy the application on '
     'cloud platforms like AWS, GCP, or Vercel. The SQLAlchemy ORM layer already supports this '
     'migration with minimal configuration changes.'),
    ('9.9 OAuth Social Login Integration',
     'Add Google and GitHub OAuth authentication using libraries like Authlib, allowing users to '
     'sign in with their existing accounts without creating new credentials.'),
    ('9.10 Adaptive Difficulty Levels',
     'Implement an adaptive difficulty system that automatically adjusts question complexity based '
     'on the user\'s historical performance scores. Users who consistently score "Excellent" would '
     'receive progressively harder questions to maintain challenge.'),
]

for title, description in enhancements:
    add_subheading(title)
    add_body(description)

page_break()


# ############################################################
# CHAPTER 10: CONCLUSION
# ############################################################

add_heading_text('CHAPTER 10: CONCLUSION', level=1, size=16)
doc.add_paragraph()

add_body(
    'InterviewPrep AI successfully demonstrates the development of a full-stack, AI-powered web '
    'application that addresses real-world challenges in interview preparation. The project '
    'integrates modern technologies across the entire development stack: FastAPI for a high-performance '
    'Python backend, React 18 for a responsive single-page application frontend, SQLAlchemy with '
    'SQLite for persistent data storage, and JWT with bcrypt for secure authentication.'
)

add_body(
    'The application achieves its primary objectives by providing personalized, AI-driven interview '
    'preparation through three core features: intelligent question generation tailored to candidate '
    'profiles, interactive mock interviews with real-time AI coaching and performance scoring, and '
    'comprehensive session history with progress tracking. All user data is persisted in the database '
    'with strict per-user isolation, ensuring both privacy and continuity across sessions.'
)

add_body(
    'From a software engineering perspective, the project demonstrates several important practices: '
    'clean separation of concerns through a modular architecture, RESTful API design with proper '
    'HTTP semantics, dependency injection for authentication and database access, and comprehensive '
    'automated testing. The 32-test suite validates authentication flows, data persistence, ownership '
    'isolation, and end-to-end functionality using in-memory databases and mocked LLM responses, '
    'achieving reliable and fast test execution without external dependencies.'
)

add_body(
    'The development process followed Agile methodology with iterative sprints, progressing from '
    'a monolithic HTML prototype to a fully separated React frontend, then adding JWT authentication '
    'and finally implementing persistent per-user data storage. Each iteration produced a working '
    'increment that could be independently demonstrated and tested.'
)

add_body(
    'Key learnings from this project include: effective use of Large Language Models for generating '
    'structured educational content, stateless authentication patterns using JWT, SQLAlchemy ORM '
    'for data persistence with relationship management, React Context as a lightweight state '
    'management solution, and the importance of comprehensive automated testing in maintaining '
    'code quality across iterative development cycles.'
)

page_break()


# ############################################################
# REFERENCES
# ############################################################

add_heading_text('REFERENCES', level=1, size=16)
doc.add_paragraph()

references = [
    'FastAPI Official Documentation. Available: https://fastapi.tiangolo.com/',
    'React Official Documentation. Available: https://react.dev/',
    'SQLAlchemy 2.0 Documentation. Available: https://docs.sqlalchemy.org/',
    'Tailwind CSS Documentation. Available: https://tailwindcss.com/docs',
    'Vite Official Documentation. Available: https://vitejs.dev/',
    'React Router v6 Documentation. Available: https://reactrouter.com/',
    'Python-Jose: JavaScript Object Signing and Encryption. Available: https://github.com/mpdavis/python-jose',
    'Passlib Password Hashing Library. Available: https://passlib.readthedocs.io/',
    'OpenRouter API Documentation. Available: https://openrouter.ai/docs',
    'Pydantic V2 Documentation. Available: https://docs.pydantic.dev/',
    'Uvicorn ASGI Server. Available: https://www.uvicorn.org/',
    'HTTPX: Async HTTP Client for Python. Available: https://www.python-httpx.org/',
    'pytest Documentation. Available: https://docs.pytest.org/',
    'JSON Web Token (JWT) RFC 7519. Available: https://datatracker.ietf.org/doc/html/rfc7519',
    'Material Design 3 Color System. Available: https://m3.material.io/styles/color/overview',
]

for i, ref in enumerate(references, 1):
    p = doc.add_paragraph()
    run = p.add_run(f'[{i}] {ref}')
    set_font(run, size=11)
    p.paragraph_format.line_spacing = 1.5


# ============================================================
# SAVE DOCUMENT
# ============================================================

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Project_Report.docx')
doc.save(output_path)
print(f'Document saved to: {output_path}')
print(f'Total paragraphs: {len(doc.paragraphs)}')

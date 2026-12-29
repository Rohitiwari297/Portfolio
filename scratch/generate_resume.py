import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_RIGHT, TA_JUSTIFY


def generate_pdf(filename):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=34,
        bottomMargin=32,
    )

    styles = getSampleStyleSheet()
    accent = colors.HexColor('#0F172A')
    muted = colors.HexColor('#374151')
    body_color = colors.HexColor('#1F2937')
    link_color = '#0369A1'

    name_style = ParagraphStyle(
        'NameStyle', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=21, leading=24,
        textColor=accent, alignment=TA_LEFT
    )
    role_style = ParagraphStyle(
        'RoleStyle', parent=styles['Normal'],
        fontName='Helvetica', fontSize=10.5, leading=14,
        textColor=muted, alignment=TA_LEFT
    )
    contact_style = ParagraphStyle(
        'ContactStyle', parent=styles['Normal'],
        fontName='Helvetica', fontSize=8.7, leading=12.5,
        textColor=muted, alignment=TA_RIGHT
    )
    section_heading = ParagraphStyle(
        'SectionHeading', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=10.5, leading=13,
        textColor=accent, spaceBefore=9, spaceAfter=2
    )
    body_style = ParagraphStyle(
        'BodyStyle', parent=styles['Normal'],
        fontName='Helvetica', fontSize=8.9, leading=12.5,
        textColor=body_color, alignment=TA_JUSTIFY, spaceAfter=2
    )
    skill_label_style = ParagraphStyle(
        'SkillLabel', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=8.6, leading=11.5,
        textColor=accent
    )
    skill_val_style = ParagraphStyle(
        'SkillVal', parent=styles['Normal'],
        fontName='Helvetica', fontSize=8.5, leading=11.5,
        textColor=body_color
    )
    job_left_style = ParagraphStyle(
        'JobLeft', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=9.6, leading=13,
        textColor=accent
    )
    job_right_style = ParagraphStyle(
        'JobRight', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=8.8, leading=13,
        textColor=muted, alignment=TA_RIGHT
    )
    project_title_style = ParagraphStyle(
        'ProjectTitle', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=9.2, leading=12.2,
        textColor=accent, spaceBefore=5, spaceAfter=1
    )
    meta_style = ParagraphStyle(
        'MetaStyle', parent=styles['Normal'],
        fontName='Helvetica', fontSize=8.1, leading=10.8,
        textColor=muted, spaceAfter=2
    )
    bullet_style = ParagraphStyle(
        'BulletStyle', parent=styles['Normal'],
        fontName='Helvetica', fontSize=8.7, leading=12,
        textColor=body_color, leftIndent=12, firstLineIndent=-8,
        spaceAfter=1.8
    )

    story = []

    # 1. HEADER
    left_cell = [
        Paragraph("Rohit Kumar Tiwari", name_style),
        Paragraph("Full Stack &amp; GenAI Developer", role_style),
    ]
    right_cell = Paragraph(
        f"tripathirohit297@gmail.com  |  +91-7052515866  |  Delhi, India<br/>"
        f"<a href='https://linkedin.com/in/rohit-kumar-tiwari-9996ba237' color='{link_color}'>linkedin.com/in/rohit-kumar-tiwari-9996ba237</a>  |  "
        f"<a href='https://github.com/Rohitiwari297' color='{link_color}'>github.com/Rohitiwari297</a><br/>"
        f"<a href='https://rohit-tiwari.netlify.app/' color='{link_color}'>rohit-tiwari.netlify.app</a>",
        contact_style
    )
    header_table = Table([[left_cell, right_cell]], colWidths=[230, 310])
    header_table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(header_table)

    def add_section_header(title):
        story.append(Paragraph(title.upper(), section_heading))
        story.append(HRFlowable(width="100%", thickness=0.75, color=accent, spaceBefore=0, spaceAfter=4))

    def add_job_header(title, dates):
        t = Table([[Paragraph(title, job_left_style), Paragraph(dates, job_right_style)]], colWidths=[430, 110])
        t.setStyle(TableStyle([
            ('LEFTPADDING', (0, 0), (-1, -1), 0),
            ('RIGHTPADDING', (0, 0), (-1, -1), 0),
            ('TOPPADDING', (0, 0), (-1, -1), 1),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
        ]))
        story.append(t)

    # 2. SUMMARY
    add_section_header("SUMMARY")
    story.append(Paragraph(
        "Full Stack Developer specializing in JavaScript (ES6+), TypeScript, React.js, Next.js, Node.js, and Express.js "
        "with MongoDB and SQL databases. Experienced in building low-latency RESTful APIs, implementing Redis caching and "
        "Nginx load balancing, and deploying scalable applications across AWS EC2, Linux VPS, and cPanel environments. "
        "Hands-on with Generative AI integrations—building RAG pipelines using LangChain.js, Pinecone, and Groq LLMs—"
        "alongside CI/CD best practices to accelerate feature delivery and solve complex engineering problems.",
        body_style
    ))

    # 3. TECHNICAL SKILLS (2-column compact grid matching live PDF)
    add_section_header("TECHNICAL SKILLS")
    skill_pairs = [
        (
            ("Programming Languages", "JavaScript (ES6+), TypeScript, HTML5, CSS3, SQL, C"),
            ("Front-End Development", "React.js, Next.js, Redux Toolkit, Responsive Web Design, Mobile Compatibility, UI/UX Collaboration, Tailwind CSS, Bootstrap"),
        ),
        (
            ("Back-End Development", "Node.js, Express.js, RESTful APIs, Web Services, Data Integration, Redis Caching, Nginx (Reverse Proxy & Load Balancing)"),
            ("Cloud & Hosting Platforms", "AWS EC2 (Instance Setup & Security Groups), Linux VPS, Hostinger, Hosting Raja, cPanel Hosting, Netlify, Basic Docker"),
        ),
        (
            ("Databases & Storage", "MongoDB, Mongoose, SQL / MySQL"),
            ("Generative AI & LLM Integration", "LangChain.js, RAG (Retrieval-Augmented Generation), Pinecone (Vector DB), Groq LLM, Embeddings, Prompt Engineering, ChatGPT, Claude AI"),
        ),
        (
            ("Version Control & Tools", "Git, GitHub, Postman, VS Code, Bash"),
            ("Engineering Practices", "Troubleshooting & Debugging, Performance Optimization, Web Security (JWT, Role-Based Access, Rate Limiting), Agile Teamwork"),
        ),
    ]
    rows = []
    for (l_title, l_val), (r_title, r_val) in skill_pairs:
        rows.append([
            [Paragraph(l_title, skill_label_style), Paragraph(l_val, skill_val_style)],
            [Paragraph(r_title, skill_label_style), Paragraph(r_val, skill_val_style)],
        ])
    skills_table = Table(rows, colWidths=[265, 275])
    skills_table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (0, -1), 12),
        ('RIGHTPADDING', (1, 0), (1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 1),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(skills_table)

    # 4. PROFESSIONAL EXPERIENCE
    add_section_header("PROFESSIONAL EXPERIENCE")
    add_job_header("Junior Full Stack Developer — RSS Infotech Pvt. Ltd.", "04/2025 – Present")

    gh = "https://github.com/Rohitiwari297"

    # Project 1: ERP System (Branch-Wise Management) — MOVED TO #1
    story.append(Paragraph("1. ERP System (Branch-Wise Management)", project_title_style))
    story.append(Paragraph(
        f"Live: <a href='https://api.shantielectricals.tech/login' color='{link_color}'>https://api.shantielectricals.tech/login</a> | "
        f"GitHub: <a href='{gh}/ERP_SYSTEM_BRANCH_WISE' color='{link_color}'>ERP_SYSTEM_BRANCH_WISE</a> | "
        f"Tech Stack: JavaScript, TypeScript, Node.js, Express.js, Redis, MongoDB, RESTful APIs",
        meta_style
    ))
    for pt in [
        "Architected and implemented enterprise resource management backend APIs using Node.js, Express, and MongoDB.",
        "Designed multi-branch data isolation, inventory tracking, role-based access, and financial reporting RESTful services.",
    ]:
        story.append(Paragraph(f"• {pt}", bullet_style))

    # Project 2: Multi-Vendor Grocery Platform – Palace of Flavours
    story.append(Paragraph("2. Multi-Vendor Grocery Platform – Palace of Flavours (Frontend & Backend)", project_title_style))
    story.append(Paragraph(
        f"Live: <a href='https://palaceofflavours.com.au/' color='{link_color}'>https://palaceofflavours.com.au/</a> | "
        f"GitHub: <a href='{gh}/backend-node-grocery-api' color='{link_color}'>backend-node-grocery-api</a> | "
        f"Tech Stack: JavaScript, React.js, Node.js, Express.js, MongoDB, Redis, Nginx, AWS EC2, RESTful APIs, Git",
        meta_style
    ))
    for pt in [
        "Engineered full-stack web application features using React.js and Node.js for a multi-vendor grocery e-commerce platform.",
        "Built RESTful APIs and integrated MongoDB database services with role-based access control, OTP authentication, and HTTP-only JWT cookies.",
        "Configured server environments and hosted application services on AWS EC2 instances using Nginx reverse proxying and PM2.",
        "Implemented Redis rate-limiting and Nginx reverse proxying to troubleshoot latency and optimize web application performance.",
    ]:
        story.append(Paragraph(f"• {pt}", bullet_style))

    # Project 3: Freedom Voyages
    story.append(Paragraph("3. Freedom Voyages – Tour & Travel Platform (Complete Backend & Admin Panel Frontend)", project_title_style))
    story.append(Paragraph(
        f"Live: <a href='https://freedomvoyages.com/' color='{link_color}'>https://freedomvoyages.com/</a> | "
        f"GitHub: <a href='{gh}/BACKEND_FREEDOM_VOYAGES_-tours_-_travels-' color='{link_color}'>BACKEND_FREEDOM_VOYAGES</a> | "
        f"Tech Stack: JavaScript, React.js, Node.js, Express.js, MongoDB, RESTful APIs, Git",
        meta_style
    ))
    for pt in [
        "Developed complete Node.js backend services and responsive React.js Admin Panel for tour and travel booking platform.",
        "Integrated backend data with custom React UI components, enabling real-time package updates and user trip management.",
    ]:
        story.append(Paragraph(f"• {pt}", bullet_style))

    # Project 4: Learning Management System (LMS)
    lms_block = [
        Paragraph("4. Learning Management System (LMS)", project_title_style),
        Paragraph(
            f"Hosted on: cPanel Server | Live: <a href='https://rssindia.in.net/lms-plateform/' color='{link_color}'>https://rssindia.in.net/lms-plateform/</a> | "
            f"GitHub: <a href='{gh}/LMS-E' color='{link_color}'>github.com/Rohitiwari297/LMS-E</a> | "
            f"Tech Stack: JavaScript, React.js, Tailwind CSS, Redux Toolkit, Node.js, MongoDB, RESTful APIs",
            meta_style
        ),
    ]
    for pt in [
        "Built an end-to-end Learning Management System from scratch using React and Node.js/Express, delivering a responsive interface for course browsing, enrollment, and progress tracking.",
        "Developed RESTful APIs and designed structured database schemas in MongoDB to efficiently manage user profiles, course modules, and learning content.",
        "Implemented secure user authentication (JWT/OAuth) and Role-Based Access Control (RBAC) to enforce distinct permissions across Admin, Instructor, and Student dashboards.",
    ]:
        lms_block.append(Paragraph(f"• {pt}", bullet_style))
    story.append(KeepTogether(lms_block))

    # Project 5: Wedlock
    story.append(Paragraph("5. Wedlock – Matrimonial Application (Backend & Admin Panel)", project_title_style))
    story.append(Paragraph(
        f"Live: <a href='https://wedlock.com.au/' color='{link_color}'>https://wedlock.com.au/</a> | "
        f"GitHub: <a href='{gh}/Backend---Aura-Matrimonial-App-' color='{link_color}'>Backend-Aura-Matrimonial-App</a> | "
        f"Tech Stack: JavaScript, TypeScript, Node.js, Express.js, Redis, AWS EC2 / VPS, RESTful APIs, Nginx",
        meta_style
    ))
    for pt in [
        "Architected scalable backend microservices for matrimonial user onboarding, profile matching, search filters, and chat APIs.",
        "Integrated JWT authentication, Redis caching, rate-limiting, and deployed Node.js backend on AWS EC2 / VPS cloud environment.",
    ]:
        story.append(Paragraph(f"• {pt}", bullet_style))

    story.append(Spacer(1, 5))
    add_job_header("React.js Developer Intern — Drishtee Development & Communication Limited", "10/2024 – 03/2025")
    for pt in [
        "Developed and implemented high-quality front-end features using JavaScript, React.js, HTML, and CSS for the Drishtee Kiosk Portal.",
        "Collaborated with UX/UI designers to craft user-friendly, responsive interfaces optimized for mobile and desktop compatibility.",
        "Integrated data from backend RESTful services and databases to streamline document verification workflows for internal users.",
        "Troubleshot and debugged front-end web application issues, improving UI responsiveness and user productivity by 35%.",
    ]:
        story.append(Paragraph(f"• {pt}", bullet_style))

    # 5. GENERATIVE AI / PERSONAL PROJECTS
    add_section_header("GENERATIVE AI PROJECTS")
    story.append(Paragraph("RAG Document Q&amp;A Pipeline (HR Policy Assistant)", project_title_style))
    story.append(Paragraph(
        f"GitHub: <a href='{gh}' color='{link_color}'>github.com/Rohitiwari297</a> | "
        f"Tech Stack: Node.js, LangChain.js, Pinecone, Groq LLM (ChatGroq), pdf-parse, Embeddings",
        meta_style
    ))
    for pt in [
        "Built an end-to-end Retrieval-Augmented Generation (RAG) ingestion pipeline using PDFLoader and RecursiveCharacterTextSplitter (500-char chunks, 100-char overlap) to index PDF documents into Pinecone vector storage with namespaces.",
        "Implemented top-k similarity search (k=3) and context-grounded prompting with ChatGroq (temperature: 0) to minimize hallucinations and deliver accurate document-based answers.",
        "Designed modular Node.js services separating vector database management, ingestion, retrieval, and LLM invocation for clean REST API extension.",
    ]:
        story.append(Paragraph(f"• {pt}", bullet_style))

    # 6. EDUCATION
    add_section_header("EDUCATION")
    add_job_header("Master of Computer Science (CS) — Veer Bahadur Singh Purvanchal University", "Uttar Pradesh")
    for pt in [
        "Specialized in Full-Stack Web Development (MERN Stack: React.js, Node.js, JavaScript).",
        "Coursework in Software Engineering, Web Development, Database Management, and Data Structures.",
    ]:
        story.append(Paragraph(f"• {pt}", bullet_style))

    # 7. KEY STRENGTHS
    add_section_header("KEY STRENGTHS")
    for pt in [
        "<b>Problem-Solving & Debugging:</b> Efficient root-cause diagnosis and code optimization.",
        "<b>Cross-Functional Collaboration:</b> Seamless teamwork with UI/UX designers, backend developers, and product teams.",
        "<b>Adaptability:</b> Fast learner staying continuously updated with emerging web technologies, cloud infrastructure, and AI tools.",
    ]:
        story.append(Paragraph(f"• {pt}", bullet_style))

    # 8. CERTIFICATIONS
    add_section_header("CERTIFICATIONS")
    for pt in [
        "Full-Stack Web Development Bootcamp — Physics Wallah",
        "JavaScript & Backend — Physics Wallah",
        "System Design — Physics Wallah",
    ]:
        story.append(Paragraph(f"• {pt}", bullet_style))

    # 9. LANGUAGES
    add_section_header("LANGUAGES")
    story.append(Paragraph("English, Hindi", body_style))

    doc.build(story)
    print(f"Successfully generated resume at: {filename}")


if __name__ == '__main__':
    base_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(base_dir, "..", "public")
    os.makedirs(out_dir, exist_ok=True)
    pdf_path = os.path.join(out_dir, "Rohit_Kumar_Tiwari_Resume.pdf")
    generate_pdf(pdf_path)

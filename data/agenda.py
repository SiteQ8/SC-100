"""The shape of the course, and the times it has been given.

Time follows the weight of the exam. The two heaviest domains get a full day
each, and the two lighter ones share the rest with the opening and the session
on exam strategy.

The agenda carries day numbers and no dates. A date belongs to a cohort, so a
student from September and a student from next year read the same four days and
find their own dates in COHORTS. Add an entry there when the course is given.

Each session names the topic ids it covers. The build stops when a session names
a topic that does not exist.
"""

COURSE = {
    "code": "SC-100",
    "title": "Microsoft Cybersecurity Architect",
    "titleAr": "مهندس الأمن السيبراني من مايكروسوفت",
    "days": 4,
    "delivery": "Instructor-led",
    "audience": "Security professionals who hold SC-200, SC-300 or SC-500 and work on design.",
    "audienceAr": "العاملون في الأمن ممن يحملون SC-200 أو SC-300 أو SC-500 وعملهم التصميم لا الإعداد.",
}

# Every course given, oldest first. The build checks that each one spans the four
# days, and marks a course that ended before the current blueprint date, because
# the exam has been revised since those students sat in the room.
COHORTS = [
    {
        "label": "September 2026",
        "labelAr": "سبتمبر 2026",
        "from": "2026-09-14",
        "to": "2026-09-17",
    },
]

# Recurring shape of a teaching day, so students and the room know the rhythm.
RHYTHM = [
    ("09:00", "10:30", "Session 1"),
    ("10:30", "10:45", "Break"),
    ("10:45", "12:15", "Session 2"),
    ("12:15", "13:15", "Lunch"),
    ("13:15", "14:45", "Session 3"),
    ("14:45", "15:00", "Break"),
    ("15:00", "16:30", "Session 4"),
]

AGENDA = [
    {
        "day": 1,
        "theme": "Framing, frameworks and priorities",
        "themeAr": "طريقة الاختبار والأطر والأولويات",
        "sessions": [
            {"slot": 1, "title": "How this exam thinks",
             "titleAr": "كيف يفكر هذا الاختبار", "topics": [],
             "aim": "Every question is an architecture decision under constraints. We walk through one full case study before any content.",
             "aimAr": "كل سؤال قرار معماري له قيود ولا يطلب منك تذكر إعداد، ونبدأ بحالة كاملة قبل أي محتوى."},
            {"slot": 2, "title": "Resiliency and ransomware",
             "titleAr": "الصمود وبرمجيات الفدية", "topics": ["D1.T1"],
             "aim": "Ranking the business-critical assets, then BCDR, then the link with privileged access that protects the restore itself.",
             "aimAr": "ترتيب الأصول الحرجة، ثم استمرارية الأعمال والتعافي، ثم صلتهما بالصلاحيات الحساسة التي تحمي الاستعادة نفسها."},
            {"slot": 3, "title": "MCRA, MCSB and Zero Trust",
             "titleAr": "MCRA وMCSB وانعدام الثقة", "topics": ["D1.T2"],
             "aim": "Reading MCRA as integration points between systems, and putting Zero Trust where it now belongs, inside this objective. Older material describes it as a domain of its own.",
             "aimAr": "قراءة المعمارية المرجعية على أنها نقاط ربط بين الأنظمة، ووضع انعدام الثقة في مكانه الصحيح داخل هذا الهدف لا في محور مستقل كما تصفه المادة القديمة."},
            {"slot": 4, "title": "CAF, WAF, landing zones and DevSecOps",
             "titleAr": "CAF وWAF والبيئة التأسيسية وDevSecOps", "topics": ["D1.T3"],
             "aim": "Telling CAF from WAF with a worked example, then secure AI adoption as a question of strategy.",
             "aimAr": "التفريق بين CAF وWAF بمثال، ثم تبني الذكاء الاصطناعي بأمان بوصفه سؤالا في الاستراتيجية."},
        ],
    },
    {
        "day": 2,
        "theme": "Operations, identity and compliance",
        "themeAr": "العمليات والهوية والامتثال",
        "sessions": [
            {"slot": 1, "title": "SIEM, XDR and coverage",
             "titleAr": "SIEM وXDR ومدى التغطية", "topics": ["D2.T1"],
             "aim": "What Sentinel answers and what Defender XDR answers, then coverage measured against the Enterprise, Mobile and ICS matrices.",
             "aimAr": "ما الذي يجيب عنه Sentinel وما الذي يجيب عنه Defender XDR، ثم قياس التغطية على مصفوفات Enterprise وMobile وICS."},
            {"slot": 2, "title": "Identity and access, including agent identity",
             "titleAr": "الهوية والوصول وهوية الوكيل", "topics": ["D2.T2"],
             "aim": "Conditional access as a statement of what the policy wants, and agent identity as a case of its own, built on the service principal and governed apart from it.",
             "aimAr": "الوصول المشروط بوصفه تعبيرا عما تريده السياسة، ثم هوية الوكيل وهي حالة قائمة بذاتها مبنية على حساب الخدمة ولها حوكمتها."},
            {"slot": 3, "title": "Privileged access",
             "titleAr": "الصلاحيات الحساسة", "topics": ["D2.T3"],
             "aim": "The enterprise access model in Microsoft's current words, with PIM, entitlement management and access reviews as governance.",
             "aimAr": "شرح enterprise access model بمصطلحات مايكروسوفت الحالية، ثم PIM وإدارة الاستحقاقات ومراجعات الوصول على أنها من الحوكمة."},
            {"slot": 4, "title": "Regulatory compliance",
             "titleAr": "الامتثال التنظيمي", "topics": ["D2.T4"],
             "aim": "Practice in turning an obligation into a specific control and then into evidence, on a local regulation the room knows.",
             "aimAr": "تمرين على تحويل الالتزام إلى ضابط محدد ثم إلى دليل، على إطار محلي يعرفه الحاضرون."},
        ],
    },
    {
        "day": 3,
        "theme": "Infrastructure",
        "themeAr": "البنية التحتية",
        "sessions": [
            {"slot": 1, "title": "Posture management",
             "titleAr": "إدارة الوضع الأمني", "topics": ["D3.T1"],
             "aim": "Telling Secure Score, posture management in Defender for Cloud and Exposure Management apart on one worked example, with attack paths and initiatives.",
             "aimAr": "التفريق بين Secure Score وإدارة الوضع الأمني في Defender for Cloud وExposure Management على بيئة واحدة، مع مسارات الهجوم والمبادرات."},
            {"slot": 2, "title": "Servers, clients, IoT and OT",
             "titleAr": "الخوادم وأجهزة المستخدمين وإنترنت الأشياء والأنظمة الصناعية", "topics": ["D3.T2"],
             "aim": "Baselines for each platform, and Defender for IoT for OT and ICS. For many people in the Gulf this is the session closest to their daily work.",
             "aimAr": "الإعدادات الأساسية الآمنة لكل نظام، وDefender for IoT للأنظمة الصناعية، وهي أقرب الجلسات إلى العمل اليومي لكثير من الحاضرين في الخليج العربي."},
            {"slot": 3, "title": "SaaS, PaaS, IaaS, containers and AI services",
             "titleAr": "SaaS وPaaS وIaaS والحاويات وخدمات الذكاء الاصطناعي", "topics": ["D3.T3"],
             "aim": "Requirements for each service model. Containers and their orchestration are treated separately, because the exam separates them.",
             "aimAr": "المتطلبات بحسب نوع الخدمة، والحاويات وإدارتها منفصلتان لأن الاختبار يفصل بينهما."},
            {"slot": 4, "title": "Network security and Security Service Edge",
             "titleAr": "أمن الشبكات وSecurity Service Edge", "topics": ["D3.T4"],
             "aim": "Entra Internet Access and Entra Private Access. This objective replaced the older network content that some students may have studied.",
             "aimAr": "Entra Internet Access وEntra Private Access، وقد أخذ هذا الهدف مكان محتوى الشبكات القديم الذي ربما درسه بعض الطلاب."},
        ],
    },
    {
        "day": 4,
        "theme": "Applications, data and exam strategy",
        "themeAr": "التطبيقات والبيانات وطريقة دخول الاختبار",
        "sessions": [
            {"slot": 1, "title": "Securing Microsoft 365 and Copilot",
             "titleAr": "تأمين Microsoft 365 وCopilot", "topics": ["D4.T1"],
             "aim": "Defender for Office 365, Defender for Cloud Apps, Intune and Purview, then the data controls in Copilot, evaluated on their own.",
             "aimAr": "Defender for Office 365 وDefender for Cloud Apps وIntune وPurview، ثم ضوابط البيانات في Copilot وتقييمها وحدها."},
            {"slot": 2, "title": "Application security across the lifecycle",
             "titleAr": "أمن التطبيقات في دورة حياتها", "topics": ["D4.T2"],
             "aim": "Threat modelling, lifecycle strategy, API security and the web application firewall, then workload identity compared with agent identity.",
             "aimAr": "نمذجة التهديدات وأمن دورة الحياة وواجهات البرمجة وجدار حماية التطبيقات، ثم المقارنة بين هوية حمل العمل وهوية الوكيل."},
            {"slot": 3, "title": "Data security, including AI workloads",
             "titleAr": "أمن البيانات وتطبيقات الذكاء الاصطناعي", "topics": ["D4.T3"],
             "aim": "Classification before controls, then encryption, Key Vault, the Azure data platforms and the data that AI uses.",
             "aimAr": "التصنيف قبل الضوابط، ثم التشفير وKey Vault ومنصات البيانات في Azure والبيانات التي يستعملها الذكاء الاصطناعي."},
            {"slot": 4, "title": "Case studies and exam strategy",
             "titleAr": "دراسات الحالة وطريقة دخول الاختبار", "topics": [],
             "aim": "Two timed case studies, then how to eliminate options in scenario questions and how the pass mark works.",
             "aimAr": "حالتان بوقت محدد، ثم طريقة استبعاد الخيارات في الأسئلة المبنية على موقف وكيف تحسب درجة النجاح."},
        ],
    },
]

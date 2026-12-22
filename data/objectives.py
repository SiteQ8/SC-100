"""The objectives of SC-100, from the official skills measured.

The reference is the study guide on Microsoft Learn, at the date in SOURCE. The
wording here is for teaching and is not a copy of Microsoft's list, so students
are sent to the guide itself.

Several study sites still describe a domain called "Design a Zero Trust strategy
and architecture (30-35%)". It no longer exists.
"""

SOURCE = {
    "title": "Study guide for Exam SC-100: Microsoft Cybersecurity Architect",
    "url": "https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-100",
    "skills_measured_as_of": "2026-10-21",
    "checked": "2026-12-22",
    "next_revision": "2027-01-19",
    "pass_score": 700,
    "prerequisite": "The Expert credential also needs an active SC-200, SC-300 or SC-500 certification. AZ-500, which older material names, was retired on 31 August 2026.",
    "prerequisiteAr": "تلزم لشهادة الخبير أيضا شهادة سارية من SC-200 أو SC-300 أو SC-500، أما AZ-500 التي تذكرها المواد الأقدم فقد أوقفتها مايكروسوفت في 31 أغسطس 2026.",
}

# What entered the exam in 2026, or took a new name in it. Each was looked for in
# two older copies of the objectives and is in neither:
#   from 22 July 2024   https://charbelnemnom.com/sc-100-microsoft-cybersecurity-architect-expert/
#   from 27 April 2026  https://aguidetocloud-revamp.pages.dev/cert-tracker/sc-100/
# Both copies already name Windows LAPS, Purview Audit, the ATT&CK matrices for
# Mobile and ICS, Security Exposure Management, Security Service Edge and Azure AI
# services security, so those are not news.
NEW_IN_2026 = [
    ("Agent identity", "هوية الوكيل", "D2.T2",
     "Entra Agent ID gives software agents identities of their own, under conditional access. No older course covers it, and it is the change most likely to turn up in a scenario question.",
     "تمنح Entra Agent ID الوكلاء البرمجيين هويات خاصة بهم تخضع للوصول المشروط، وهذا موضوع جديد لا تغطيه المقررات الأقدم، وهو الأرجح ظهورا في سؤال مبني على موقف."),
    ("Secure AI adoption", "تبني الذكاء الاصطناعي بأمان", "D1.T3",
     "It is now an objective of its own in the strategy domain. Expect to be asked to justify an adoption approach.",
     "صار هدفا قائما بذاته في محور الاستراتيجية، فتوقع أن يطلب منك تبرير طريقة التبني لا وصف منتج."),
    ("AI against the cloud benchmark", "الذكاء الاصطناعي ومعيار أمن السحابة", "D1.T2",
     "Designing AI solutions that follow MCSB. Version 2 of the benchmark, still in preview, has a domain of its own for AI with seven controls.",
     "تصميم حلول الذكاء الاصطناعي بما يوافق معيار MCSB، وفي نسخته الثانية التي ما زالت تجريبية باب خاص بالذكاء الاصطناعي فيه سبعة ضوابط."),
    ("The Zero Trust adoption framework", "إطار تبني انعدام الثقة", "D1.T2",
     "It took the place of the Rapid Modernization Plan (RaMP) in this objective. The framework starts from a business goal, such as meeting a regulation, and takes it through the stages of adoption.",
     "جاء في هذا الهدف بدل خطة التحديث السريع (RaMP)، ويبدأ من غاية تريدها المؤسسة، كتلبية متطلب تنظيمي، ثم يمضي بها في مراحل التبني."),
    ("Data in AI workloads", "بيانات تطبيقات الذكاء الاصطناعي", "D4.T3",
     "Securing the data that AI workloads use. It is listed apart from data at rest and in transit.",
     "أمن البيانات التي تستعملها تطبيقات الذكاء الاصطناعي، ويذكره الدليل منفصلا عن أمن البيانات المخزنة والمنقولة."),
    ("Copilot under a new name", "Copilot باسم جديد", "D4.T1",
     "The objective on the data security and compliance controls in Copilot is older. In the October revision its product became Microsoft 365 Copilot, so material that says Copilot for Microsoft 365 was written before that.",
     "هدف تقييم ضوابط أمن البيانات والامتثال في Copilot أقدم من ذلك، لكن اسم المنتج فيه صار Microsoft 365 Copilot في تنقيح أكتوبر، فالمادة التي تكتب Copilot for Microsoft 365 كتبت قبله."),
]

DOMAINS = [
    {
        "id": "D1",
        "weight": "20-25%",
        "title": "Solutions that align with security best practices and priorities",
        "titleAr": "حلول توافق الممارسات الأمنية الموصى بها والأولويات",
        "framing": "It tests frameworks and judgement more than products. Every question describes a business situation and asks which approach fits it.",
        "framingAr": "يختبر هذا المحور معرفتك بالأطر وحسن حكمك لا معرفتك بالمنتجات، فكل سؤال فيه يصف وضعا في مؤسسة ويسأل أي طريقة تناسبه.",
        "topics": [
            {
                "id": "D1.T1",
                "title": "Resiliency against ransomware and other attacks",
                "titleAr": "الصمود أمام برمجيات الفدية وغيرها من الهجمات",
                "teach": [
                    "Prioritising threats to business-critical assets",
                    "Business continuity and disaster recovery across hybrid and multicloud, with backup and restore that still work after an attack",
                    "Why privileged access and BCDR are prioritised together in the ransomware guidance",
                    "Evaluating how security updates are delivered and verified",
                ],
                "trap": "Students start from a backup product. The exam asks about order: which asset comes back first, what follows it, and which privileged access boundary protects it.",
                "trapAr": "يبدأ الطلاب بمنتج للنسخ الاحتياطي، والاختبار يسأل عن الترتيب: أي أصل يستعاد أولا، وما الذي يليه، وأي حدود للصلاحيات الحساسة تحميه.",
            },
            {
                "id": "D1.T2",
                "title": "MCRA and the Microsoft Cloud Security Benchmark",
                "titleAr": "المعمارية المرجعية MCRA ومعيار أمن السحابة MCSB",
                "teach": [
                    "Reading MCRA as a map of the points where systems integrate",
                    "Best-practice controls for insider, external and supply chain attacks",
                    "Aligning an AI solution to MCSB",
                    "Using the Zero Trust adoption framework to decide what comes first",
                ],
                "trap": "Zero Trust is no longer a domain of its own. It is applied inside this objective, and anyone who studied the older blueprint expects a third of the exam on it.",
                "trapAr": "لم يعد انعدام الثقة محورا مستقلا، وصار طريقة تفكير تطبق داخل هذا الهدف، ومن درس المخطط القديم يتوقع أن يأخذ ثلث الاختبار.",
            },
            {
                "id": "D1.T3",
                "title": "Cloud Adoption Framework and Well-Architected Framework",
                "titleAr": "إطار تبني السحابة CAF وإطار التصميم الجيد WAF",
                "teach": [
                    "A strategy for secure AI adoption",
                    "Evaluating an existing governance strategy against CAF and WAF",
                    "Azure landing zones as the unit of governed deployment",
                    "A DevSecOps process that follows CAF",
                ],
                "trap": "Students mix the two up. CAF covers the move to the cloud, and WAF the quality of a single workload. A question usually names one and expects you to rule out the other.",
                "trapAr": "يخلط الطلاب بين الإطارين، فإطار CAF يصف مراحل الانتقال إلى السحابة، وإطار WAF يصف جودة نظام بعينه، وتسمي الأسئلة أحدهما في العادة وتنتظر منك أن تستبعد الآخر.",
            },
        ],
    },
    {
        "id": "D2",
        "weight": "25-30%",
        "title": "Security operations, identity, and compliance capabilities",
        "titleAr": "قدرات العمليات الأمنية والهوية والامتثال",
        "framing": "With infrastructure, this is the largest domain. Identity weighs most in it, and privileged access is what students prepare least.",
        "framingAr": "هو مع محور البنية التحتية أكبر المحاور، والهوية أثقل ما فيه، والصلاحيات الحساسة أكثر ما يهمل الطلاب الاستعداد له.",
        "topics": [
            {
                "id": "D2.T1",
                "title": "Security operations",
                "titleAr": "العمليات الأمنية",
                "teach": [
                    "XDR and SIEM together: what Defender XDR answers, what Sentinel answers, and why both appear",
                    "Centralised logging and auditing, including Purview Audit",
                    "Monitoring across hybrid and multicloud",
                    "SOAR as security orchestration, automation and response, with incident workflows, threat hunting and incident management",
                    "Detection coverage measured against ATT&CK Enterprise, Mobile and ICS matrices",
                ],
                "trap": "The ICS and Mobile matrices are named in the objective. A course that stops at the Enterprise matrix leaves a gap, because the exam names all three.",
                "trapAr": "مصفوفتا ICS وMobile مذكورتان بالاسم في الهدف، فالمقرر الذي يقف عند مصفوفة Enterprise يترك فجوة.",
            },
            {
                "id": "D2.T2",
                "title": "Identity and access management",
                "titleAr": "إدارة الهوية والوصول",
                "teach": [
                    "Agent identities using Entra Agent ID with conditional access",
                    "Access design across SaaS, PaaS, IaaS, on-premises and multicloud",
                    "Entra ID in hybrid and multicloud environments",
                    "External identities, B2B and decentralised identity",
                    "Modern authentication: conditional access, continuous access evaluation, risk scoring, protected actions",
                    "Checking that conditional access policies match the Zero Trust strategy",
                    "Hardening AD DS, and managing secrets, keys and certificates",
                ],
                "trap": "Agent identity is new. It is built on the service principal but is an object of its own, with a blueprint, a sponsor and its own entries in the logs. Microsoft advises against an ordinary service principal or a user account for an agent, so do not choose one of those.",
                "trapAr": "هوية الوكيل جديدة، وهي مبنية على حساب الخدمة (service principal) لكنها كائن قائم بذاته له مخطط (blueprint) وشخص مسؤول عنه (sponsor) وسجلات خاصة به، ولا تنصح مايكروسوفت بحساب خدمة عادي ولا بحساب مستخدم للوكيل، فلا تختر أحدهما.",
            },
            {
                "id": "D2.T3",
                "title": "Securing privileged access",
                "titleAr": "تأمين الصلاحيات الحساسة",
                "teach": [
                    "The enterprise access model for assigning and delegating privileged roles",
                    "PIM, entitlement management and access reviews as parts of governance",
                    "AD DS security and its resilience to the common attack paths",
                    "Administering cloud tenants securely across SaaS and multicloud",
                    "Cloud infrastructure entitlement management, which is now part of Defender for Cloud",
                    "Secure workstations for privileged access, including remote",
                ],
                "trap": "The enterprise access model grew out of the old tier model and speaks of planes: control, management, and data and workload. If you think in tiers, translate first. Tier 0 became the control plane.",
                "trapAr": "تطور enterprise access model من نموذج الطبقات القديم، وصار يتكلم عن control plane وmanagement plane وdata/workload plane، فإن كنت تفكر بالطبقات فترجمها أولا، فالطبقة Tier 0 صارت control plane.",
            },
            {
                "id": "D2.T4",
                "title": "Regulatory compliance",
                "titleAr": "الامتثال التنظيمي",
                "teach": [
                    "Translating a compliance requirement into a specific technical control",
                    "Purview for addressing compliance obligations",
                    "Azure Policy for enforcement and for evidence",
                    "Validating alignment against standards and benchmarks in Defender for Cloud",
                ],
                "trap": "The question gives a regulation and wants a control, not the name of a product. Practise turning one into the other.",
                "trapAr": "يذكر السؤال لائحة ويطلب ضابطا لا اسم منتج، فتدرب على تحويل متطلبات اللائحة إلى ضوابط.",
            },
        ],
    },
    {
        "id": "D3",
        "weight": "25-30%",
        "title": "Security solutions for infrastructure",
        "titleAr": "الحلول الأمنية للبنية التحتية",
        "framing": "Most of it is posture management and endpoints. The network part has been rewritten around Security Service Edge.",
        "framingAr": "أكثر هذا المحور في إدارة الوضع الأمني ونقاط النهاية، أما أمن الشبكات فيه فصار مبنيا على Security Service Edge.",
        "topics": [
            {
                "id": "D3.T1",
                "title": "Posture management across hybrid and multicloud",
                "titleAr": "إدارة الوضع الأمني في البيئات الهجينة والسحب المتعددة",
                "teach": [
                    "Defender for Cloud posture, including MCSB",
                    "Secure Score, and what it does and does not measure",
                    "Integrated posture across hybrid and multicloud",
                    "Choosing among the cloud workload protection plans",
                    "Azure Arc for reaching systems outside Azure",
                    "Defender External Attack Surface Management",
                    "Security Exposure Management: attack paths, attack surface reduction, insights and initiatives",
                ],
                "trap": "Students merge three different things into one: Secure Score, posture management in Defender for Cloud, and Exposure Management, which now shows the findings of the other two in one place. Separate them early with a worked example.",
                "trapAr": "يخلط الطلاب بين ثلاثة أشياء: Secure Score وإدارة الوضع الأمني في Defender for Cloud وExposure Management الذي صار يعرض نتائج الاثنين الآخرين في مكان واحد، ففرق بينها من البداية بمثال تعمل عليه.",
            },
            {
                "id": "D3.T2",
                "title": "Server and client endpoints",
                "titleAr": "نقاط النهاية من خوادم وأجهزة مستخدمين",
                "teach": [
                    "Requirements for servers across multiple platforms and operating systems",
                    "Mobile devices and clients: endpoint protection, hardening, configuration",
                    "IoT devices and embedded systems",
                    "OT and ICS through Defender for IoT",
                    "Security baselines for both server and client",
                    "Evaluating Windows LAPS",
                ],
                "trap": "OT and ICS appear here and again in the ATT&CK objective. Learn them properly once and come back to them, because many students in the Gulf work in sectors where this is the daily job.",
                "trapAr": "تظهر الأنظمة الصناعية هنا وتعود في هدف ATT&CK، فأتقنها مرة وارجع إليها، لأن كثيرا من طلاب الخليج العربي يعملون في قطاعات هذا عملها اليومي.",
            },
            {
                "id": "D3.T3",
                "title": "SaaS, PaaS and IaaS requirements",
                "titleAr": "متطلبات SaaS وPaaS وIaaS",
                "teach": [
                    "Baselines per service model",
                    "IoT workloads and web workloads",
                    "Containers and container orchestration as separate requirements",
                    "Azure AI services security. Microsoft now calls these services Foundry Tools",
                ],
                "trap": "Containers and their orchestration are listed separately on purpose. Expect a question whose answer is in the orchestration layer and not in the image.",
                "trapAr": "ذكرت الحاويات وإدارتها منفصلتين عن قصد، فتوقع سؤالا جوابه في طبقة إدارة الحاويات لا في صورة الحاوية.",
            },
            {
                "id": "D3.T4",
                "title": "Network security and Security Service Edge",
                "titleAr": "أمن الشبكات وSecurity Service Edge",
                "teach": [
                    "Evaluating a network design against stated security requirements",
                    "Entra Internet Access as a secure web gateway",
                    "Entra Internet Access for Microsoft services, including cross-tenant",
                    "Entra Private Access",
                ],
                "trap": "Most of this objective is now Security Service Edge. Courses built on older material spend their time on network security groups and firewalls, and miss what is assessed.",
                "trapAr": "صار أكثر هذا الهدف في Security Service Edge، والمقررات المبنية على مادة قديمة تنفق وقتها على مجموعات أمان الشبكة وجدران الحماية ويفوتها ما يقاس فعلا.",
            },
        ],
    },
    {
        "id": "D4",
        "weight": "20-25%",
        "title": "Security solutions for applications and data",
        "titleAr": "الحلول الأمنية للتطبيقات والبيانات",
        "framing": "Microsoft 365, the application lifecycle and data protection. AI now appears in the data objective and in the productivity one.",
        "framingAr": "يغطي Microsoft 365 ودورة حياة التطبيقات وحماية البيانات، ويظهر الذكاء الاصطناعي فيه الآن من جهة البيانات ومن جهة أدوات العمل.",
        "topics": [
            {
                "id": "D4.T1",
                "title": "Securing Microsoft 365",
                "titleAr": "تأمين Microsoft 365",
                "teach": [
                    "Posture of productivity and collaboration workloads, measured with Secure Score",
                    "Defender for Office 365 and Defender for Cloud Apps",
                    "Intune for device management",
                    "Purview for securing data inside Microsoft 365",
                    "Data security and compliance controls in Microsoft 365 Copilot",
                ],
                "trap": "Students assume that the labels they already have in Purview cover Copilot, and stop there. The objective asks you to evaluate the controls in Copilot itself.",
                "trapAr": "يظن الطلاب أن التصنيف الموجود في Purview يغطي Copilot فيقفون عنده، والهدف يطلب تقييم الضوابط داخل Copilot نفسه.",
            },
            {
                "id": "D4.T2",
                "title": "Securing applications",
                "titleAr": "تأمين التطبيقات",
                "teach": [
                    "Assessing the posture of an existing application portfolio",
                    "Threat modelling business-critical applications",
                    "A full lifecycle application security strategy",
                    "Standards and practices for the development process",
                    "Mapping technologies onto application security requirements",
                    "Workload identities for authenticating to Azure resources",
                    "API management and security",
                    "Azure Web Application Firewall",
                ],
                "trap": "Workload identity and agent identity are both in the exam now, and they are not the same thing. Compare them side by side.",
                "trapAr": "هوية حمل العمل وهوية الوكيل كلتاهما في الاختبار الآن وليستا شيئا واحدا، فقارن بينهما.",
            },
            {
                "id": "D4.T3",
                "title": "Securing organisational data",
                "titleAr": "تأمين بيانات المؤسسة",
                "teach": [
                    "Data discovery and classification",
                    "Prioritising which data threats to mitigate first",
                    "Encryption at rest and in transit, Key Vault, infrastructure encryption",
                    "Security for data used in AI workloads",
                    "Azure SQL, Synapse Analytics and Cosmos DB",
                    "Azure Storage, with Defender for Storage and Defender for Databases",
                ],
                "trap": "Discovery and classification come before controls. A question that opens with an encryption option is often testing whether you classify first.",
                "trapAr": "اكتشاف البيانات وتصنيفها قبل ضوابطها، والسؤال الذي يبدأ بخيار تشفير يختبر في الغالب هل تصنف أولا.",
            },
        ],
    },
]

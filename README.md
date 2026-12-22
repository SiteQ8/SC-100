<!-- logo -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="about/logo-dark.svg">
    <img src="about/logo.svg" height="84" alt="SC-100">
  </picture>
</p>
<!-- /logo -->

# SC-100

The study site for the students of my course on SC-100, the Microsoft Cybersecurity Architect exam. It holds the 14 objectives of the exam in four domains, what changed in them in 2026, where students go wrong and what to read, in English and Arabic.

Open it at https://siteq8.github.io/SC-100/. The authority on the exam is Microsoft's [official study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-100), and this site does not replace it.

![The objectives on the SC-100 page](about/shot-en.webp)

## Check the age of your material first

The site follows the skills measured as of 21 October 2026, compared with the study guide on 22 December 2026. Microsoft has announced the next revision of the exam for 19 January 2027.

| Domain | Weight |
| --- | --- |
| Design solutions that align with security best practices and priorities | 20 to 25% |
| Design security operations, identity, and compliance capabilities | 25 to 30% |
| Design security solutions for infrastructure | 25 to 30% |
| Design security solutions for applications and data | 20 to 25% |

Older material describes a domain called Design a Zero Trust strategy and architecture, at 30 to 35%. It no longer exists, and Zero Trust is now part of the first domain.

Five subjects entered the exam in 2026: agent identity in Entra Agent ID, secure AI adoption, AI solutions that follow the cloud security benchmark, the data that AI workloads use, and the Zero Trust adoption framework, which took the place of the Rapid Modernization Plan. The October revision left the domains and weights as they were and changed two names: Copilot for Microsoft 365 became Microsoft 365 Copilot, and SOAR is spelled out as security orchestration, automation and response.

The Expert credential needs one more certification besides this exam: an active SC-200, SC-300 or SC-500. AZ-500 was retired on 31 August 2026 and is no longer on [Microsoft's list](https://learn.microsoft.com/en-us/credentials/certifications/cybersecurity-architect-expert/).

## Using the site

- **All objectives** lists the 14 objectives. Open one to see what it covers, where students go wrong and what to read. A tick marks it as covered and is kept in your browser.
- **What changed** lists the five new subjects of 2026 and the one that took a new name. If your material is older than that, start there.
- **Agenda** shows the four days of the course, session by session, and the dates it was given.

An address such as https://siteq8.github.io/SC-100/#D2.T3 opens one objective. Titles, explanations and change notes are in both languages. The points inside each objective stay in English on purpose, because the exam and the product names are in English.

## The files

| File | What it holds |
| --- | --- |
| `data/objectives.py` | The domains and objectives, what changed in 2026, and where students go wrong |
| `data/agenda.py` | The four days, and the dates of each course given |
| `data/links.txt` | The reading links, one a line, with the objective each belongs to |
| `data/course.json` | The three together, written by `scripts/build.py` |
| `src/index.template.html` | The page |

To correct a sentence, change it in the source and rebuild the page. To add a course, add an entry to `COHORTS` in `data/agenda.py`.

```
python3 scripts/build_site.py   rebuild the page from the sources
python3 scripts/build.py        fetch every link, check the data, write data/course.json
```

Both need Python 3 and nothing else. A workflow runs them every day.

## What the build checks

- Every link is fetched. One that has moved is recorded at its new address, and one that is dead is left out and reported. With `--strict` the build stops instead.
- Every session of the agenda names objectives that exist, and every objective is taught in some session, or the build stops.
- The dates of a course are real, in order, and span the four days.
- Every title, explanation and change note has its Arabic, or the page is not built.
- The build warns when 45 days have passed since the blueprint was last compared with the study guide, or when the date of an announced revision has come, and stops after 90 days.

<!-- about -->
## The author and the book

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="360" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

SC-100 is by [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait who leads security architecture at one of the largest financial institutions in the country and chairs cybersecurity risk committees in the financial sector in Kuwait and the Arabian Gulf.

Its information is used to update his textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/). Microsoft revises this exam more than once a year. What it added in 2026, agent identity for one, is now expected of a security architect, and so of the chapters on architecture and identity in their next edition. It adds:

- The design questions behind an architecture exam: which framework fits the case and which control meets the requirement (chapter 11, Security Architecture in Practice)
- Where zero trust sits in Microsoft’s current blueprint, with links to its documentation (chapter 12, Zero Trust Architecture)
- What an advanced certificate asks of a security architect, objective by objective (chapter 21, People, Culture and Workforce)

The [About page](https://siteq8.github.io/SC-100/about/) shows where each of these lands in the book.

<br clear="both">

<div dir="rtl">

## عن الأداة والكتاب

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="360" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

موقع للاستعداد لاختبار SC-100 أعده علي العنزي لطلاب دورته، وفيه أهداف الاختبار الأربعة عشر وما تغير فيها عام 2026 وأين يخطئ الطلاب.

الأداة من إعداد [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات يقود هندسة الأمن في إحدى كبرى المؤسسات المالية في الكويت، ويرأس لجانا لمخاطر الأمن السيبراني في القطاع المالي في الكويت والخليج العربي.

تستخدم معلومات الأداة في تحديث كتابه [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/).

تنقح مايكروسوفت هذا الاختبار أكثر من مرة في العام، وما أضافته إليه في 2026، كهوية الوكلاء البرمجيين، صار مطلوبا من مهندس الأمن ومن فصلي المعمارية والهوية في الطبعة القادمة.

- أسئلة التصميم التي يقوم عليها اختبار المعمارية: أي إطار يناسب الحالة وأي ضابط يلبي المتطلب (الفصل 13، المعمارية الأمنية)
- موضع انعدام الثقة في مخطط مايكروسوفت الحالي مع روابط وثائقه (الفصل 13، المعمارية الأمنية)
- ما تطلبه شهادة متقدمة من مهندس الأمن، هدفا هدفا (الفصل 19، المسيرة المهنية في أمن المعلومات)

في [صفحة عن الأداة](https://siteq8.github.io/SC-100/about/ar/) موضع كل إضافة من فصول الكتاب.

<br clear="both">

</div>
<!-- /about -->

## Licence

MIT for the course material. The exam and its objectives belong to Microsoft.

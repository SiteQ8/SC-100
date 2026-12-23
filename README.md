# <img src="about/mark.svg" width="36" height="36" alt="" align="center"> SC-100

<!-- film -->
![Ten seconds of the SC-100 site: what changed in 2026, then the objective on identity and where students go wrong in it](about/flow.gif)

The objectives of the SC-100 exam with my notes: what changed, and where my students go wrong.

**[Open it](https://siteq8.github.io/SC-100/)** | [How it works](https://siteq8.github.io/SC-100/about/) | [بالعربية](#بالعربية)
<!-- /film -->

I made this site for the students of my course on SC-100, the Microsoft Cybersecurity Architect exam. It has the 14 objectives in four domains, with what to read for each, in English and Arabic. The authority on the exam is Microsoft's [official study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-100), and this site does not replace it.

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

- **All objectives** lists the 14 objectives. Open one and read where students go wrong first, then what it covers and what to read. A tick marks it as covered and is kept in your browser.
- **What changed** lists the five new subjects of 2026 and the one that took a new name. If your material is older than that, start there.
- **Agenda** shows the four days of the course, session by session, and the dates it was given.

An address such as https://siteq8.github.io/SC-100/#D2.T3 opens one objective, and `?lang=ar` opens the site in Arabic. Titles, explanations and change notes are in both languages. The points inside each objective stay in English on purpose, because the exam and the product names are in English.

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
## In my textbook

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="280" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

The chapter on security architecture in practice in my textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/), trains the same judgement: which framework fits the case, and which control meets the requirement. What Microsoft adds to the exam goes into its next edition.

SC-100 is the work of [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait. [My other tools](https://github.3li.info/)

<br clear="both">

<div dir="rtl">

## بالعربية

<!-- film-ar -->
![عشر ثوان من موقع SC-100، ما تغير في 2026 ثم هدف الهوية وما يخطئ فيه الطلاب](about/flow-ar.gif)

أهداف اختبار SC-100 بملاحظاتي، ما الذي تغير فيها وأين يخطئ طلابي.

**[افتحها](https://siteq8.github.io/SC-100/)** | [شرحها](https://siteq8.github.io/SC-100/about/ar/)
<!-- /film-ar -->

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="280" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

فصل المعمارية الأمنية في كتابي [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/) يدرب على السؤالين نفسيهما، أي إطار يناسب الحالة وأي ضابط يلبي المتطلب، وما تضيفه مايكروسوفت إلى الاختبار يدخل طبعته القادمة.

&rlm;SC-100 من عمل [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات في الكويت، و[هذه بقية أدواتي](https://github.3li.info/ar/).

<br clear="both">

</div>
<!-- /about -->

## Licence

MIT for the course material. The exam and its objectives belong to Microsoft.

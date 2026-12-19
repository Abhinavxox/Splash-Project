Prepared with Claude (AI) from abstracts and introductions; Shrijana Karki must check each entry against the paper.

# Reading notes: Shrijana Karki, papers #30 to #57 (28 papers)

Source list: `docs/paper-reading-division.md`. Themes: video, lectures and labs (R1); blind students and blind people in computing (problem); studies of blind students' experiences (reused from the reading list).

How this was prepared (Dec 19, 2026):
- **#55 and #57** were read from the PDFs (abstract, introduction, methods and discussion or conclusion) with `pdftotext`.
- **The other 26** were read at abstract level only: the publisher abstract through the OpenAlex or Crossref record (#30-#43, #46, #47), the ERIC record (#48-#54, #55), the NEADS executive summary page (#44), the Europe PMC record (#56; the PubMed Central page itself showed a browser check, which was not bypassed), and for #45 a search summary of the University of Calgary PRISM record (the PRISM page was not opened directly and the ucalgary.ca news link was down). Nothing below goes beyond what those texts say.
- Affiliations come from the OpenAlex record or the paper itself and may be the authors' later affiliation. Where a number is not in the abstract it says "not stated in abstract".
- **Strength rule used** (an extension of the definitions in `paper-reading-division.md`): strong = peer-reviewed study with blind or low vision (BLV) participants, 8 or more; medium = peer-reviewed with fewer than 8 BLV participants, BLV involvement not confirmed in the abstract, or a thesis or dissertation (not journal peer-reviewed); weak = preprint, position paper or opinion.

---

## Theme 1: Video, lectures and labs (R1)

### #30 What Makes Videos Accessible to Blind and Visually Impaired People? (2021)
- Authors and affiliation (who): Xingyu Liu, Patrick Carrington, Xiang 'Anthony' Chen, Amy Pavel (Carnegie Mellon University; UCLA for Chen, per OpenAlex)
- Where: CHI Conference on Human Factors in Computing Systems (ACM); context not tied to a country in the abstract
- Link / DOI: https://doi.org/10.1145/3411764.3445233
- Type: peer-reviewed user study
- Participants / data: BVI people in formative studies, a dataset of BVI accessibility ratings of videos, and a search-interface test; numbers not stated in abstract
- Read: abstract only from publisher page
- Key findings:
  - BVI people finding accessible videos used a slow trial-and-error approach (click, watch a bit, leave, repeat).
  - They reported heuristics for what makes a video accessible; 7 were turned into automatic metrics (2 audio, 2 video, 3 audio-visual).
  - The metrics correlated with BVI ratings (adjusted R2 = 0.642), and a search interface using them let BVI people pick an accessible video more efficiently.
- Relevance to us: R1 (what visual material is understandable without extra description); supports the idea that visual content needs description, but concerns online video, not slides.
- Strength: strong

### #31 Rescribe: Authoring and Automatically Editing Audio Descriptions (2020)
- Authors and affiliation (who): Amy Pavel, Gabriel Reyes, Jeffrey P. Bigham (OpenAlex lists Apple, probably a later affiliation; check)
- Where: ACM Symposium on User Interface Software and Technology (UIST)
- Link / DOI: https://doi.org/10.1145/3379337.3415864
- Type: peer-reviewed user study (tool with evaluation)
- Participants / data: interviews with blind and visually impaired audio description users, plus novice authors; numbers not stated in abstract
- Read: abstract only from publisher page
- Key findings:
  - Audio descriptions must fit into gaps in the existing audio, which is hard for novices.
  - Rescribe takes an author's draft and uses dynamic programming to trade off description length against shortening and lengthening the source track.
  - Novices produced audio descriptions with fewer placement errors using Rescribe than with another tool; BLV users gave feedback on its results.
- Relevance to us: R1; background on describing visuals in audio and on timing limits (relevant to our optional voice narration P-C); does not test accuracy of AI descriptions.
- Strength: strong

### #32 Toward Automatic Audio Description Generation for Accessible Videos (2021)
- Authors and affiliation (who): Yujia Wang, Wei Ge Liang, Haikun Huang, Yongqi Zhang, Dingzeyu Li, Lap-Fai Yu (Beijing Institute of Technology; George Mason University; UMass Boston; Adobe, per OpenAlex)
- Where: CHI Conference on Human Factors in Computing Systems (ACM)
- Link / DOI: https://doi.org/10.1145/3411764.3445347
- Type: peer-reviewed user study (system with qualitative study)
- Participants / data: 20 sighted users and 12 users who were blind or visually impaired; five video types
- Read: abstract only from publisher page
- Key findings:
  - The system predicts where a description fits, generates it and optimizes it (three modules).
  - Audio description preferences varied with user type and video type.
  - The authors give recommendations for future audio description generation.
- Relevance to us: R1; supports automatic description of visuals, and its finding that preferences differ by user suggests a single description style will not suit everyone (a caution for us).
- Strength: strong

### #33 Say It All: Feedback for Improving Non-Visual Presentation Accessibility (2021)
- Authors and affiliation (who): Yi-Hao Peng, JiWoong Jang, Jeffrey P. Bigham, Amy Pavel (Carnegie Mellon University)
- Where: CHI Conference on Human Factors in Computing Systems (ACM)
- Link / DOI: https://doi.org/10.1145/3411764.3445572
- Type: peer-reviewed user study (video analysis plus system evaluation with presenters)
- Participants / data: 90 presentation videos with 610 visual elements; presenters used the system (number not stated in abstract); BLV users not named as participants in the abstract
- Read: abstract only from publisher page
- Key findings:
  - 72% of 610 visual elements in 90 presentation videos were insufficiently described.
  - The system "Presentation A11y" gives real-time and after-talk feedback on which slide elements need more description.
  - Presenters using it described more of their slide content and found 3.26 times more accessibility problems to fix.
- Relevance to us: problem and R1; the closest paper in my set to our setting (slides with undescribed visuals). It supports the problem, and it fixes the speaker's side, where we fix the material side.
- Strength: medium (no BLV participants stated in the abstract)

### #34 AVscript: Accessible Video Editing with Audio-Visual Scripts (2023)
- Authors and affiliation (who): Mina Huh, Saelyne Yang, Yi-Hao Peng, Xiang 'Anthony' Chen, Young-Ho Kim, Amy Pavel (UT Austin; KAIST; CMU; UCLA; NAVER Cloud, per OpenAlex)
- Where: CHI Conference on Human Factors in Computing Systems (ACM)
- Link / DOI: https://doi.org/10.1145/3544548.3581494
- Type: peer-reviewed user study
- Participants / data: comparison study N = 12 BLV creators; exploratory study N = 3 BLV creators
- Read: abstract only from publisher page
- Key findings:
  - A formative study found that video editing tools make it hard for BLV creators to access visual content, judge visual quality and navigate the timeline.
  - AVscript is a text-based editor whose script embeds visual content, visual errors and speech.
  - In the comparison study it significantly lowered BLV creators' mental demand and raised confidence and independence.
- Relevance to us: R1 (turning visual content into text a blind person can work with); about creators, not students, so only indirect support.
- Strength: strong

### #35 Human-in-the-Loop Machine Learning to Increase Video Accessibility for Visually Impaired and Blind Users (2020)
- Authors and affiliation (who): Beste F. Yuksel, Pooyan Fazli, Umang Mathur, Vaishali Bisht, Soo-Jeong Kim, Joshua Junhee Lee, Seung Jung Jin, Yue-Ting Siu (University of San Francisco; San Francisco State University; University of Washington, per OpenAlex)
- Where: ACM Designing Interactive Systems Conference (DIS)
- Link / DOI: https://doi.org/10.1145/3357236.3395433
- Type: peer-reviewed user study
- Participants / data: first-time video describers and BVI raters; numbers not stated in abstract
- Read: abstract only from publisher page
- Key findings:
  - Professional video descriptions are costly and slow; volunteer descriptions vary in quality.
  - A human-in-the-loop machine learning approach automates text generation and scene splitting and lets a person edit.
  - It was significantly faster and easier for first-time describers than human-only work, and BVI users rated the resulting descriptions' quality and topic understanding significantly higher.
- Relevance to us: R1; supports our design of AI draft plus human review, and is evidence that human editing of machine descriptions helps.
- Strength: strong

### #36 The Efficacy of Collaborative Authoring of Video Scene Descriptions (2021)
- Authors and affiliation (who): Rosiana Natalie, Jolene Loh, Huei Suen Tan, Joshua Tseng, Ian Luke Yi-Ren Chan, Ebrima Jarjue, Hernisa Kacorri, Kotaro Hara (Singapore Management University; University of Maryland)
- Where: ACM SIGACCESS Conference on Computers and Accessibility (ASSETS)
- Link / DOI: https://doi.org/10.1145/3441852.3471201
- Type: peer-reviewed user study
- Participants / data: N = 60 participants in a mixed-design study; sighted novice authors with sighted or blind reviewers; the number of blind reviewers is not stated in abstract
- Read: abstract only from publisher page
- Key findings:
  - With the ViScene tool, novices produced descriptions rated Descriptive, Objective, Referable and Clear.
  - Cost was US$2.81 to US$5.48 per video minute, 54% to 96% lower than the professional service.
  - The descriptions fell short on other dimensions such as "learning" (how well they convey the intended message), and the authors say professional describers remain the gold standard.
- Relevance to us: R1; a limit on quality: cheap descriptions miss the message of the material, which supports our accuracy checking and cuts against trusting unreviewed descriptions.
- Strength: medium (blind participant count not stated)

### #37 Using Adaptive Tools and Techniques To Teach a Class of Students Who Are Blind or Low-Vision (2009)
- Authors and affiliation (who): Cary A. Supalo, Thomas E. Mallouk, Christeallia Amorosi, James Lanouette, H. David Wohlers, Kathleen McEnnis (Pennsylvania State University; Truman State University; UMass Amherst)
- Where: Journal of Chemical Education; a 2007 National Federation of the Blind (NFB) Jernigan Institute Youth Slam chemistry track (a science camp), USA
- Link / DOI: https://doi.org/10.1021/ed086p587
- Type: case study (overview of one camp course)
- Participants / data: 200 blind and low-vision students took the chemistry track; no study data in abstract
- Read: abstract only from publisher page
- Key findings:
  - For many students this was their first hands-on lab chemistry.
  - Several new BLV-accessible lab technologies were debuted successfully.
  - Modified standard experiments are described; the tools give more freedom and independence in science classes.
- Relevance to us: problem (labs are a barrier and accessible tools help); not about lecture slides or description, so weak link to R1.
- Strength: medium (peer-reviewed, but a descriptive overview with no measured results in the abstract)

### #38 Techniques To Enhance Instructors' Teaching Effectiveness with Chemistry Students Who Are Blind or Visually Impaired (2005)
- Authors and affiliation (who): Cary A. Supalo (Pennsylvania State University)
- Where: Journal of Chemical Education, USA (high school and postsecondary chemistry)
- Link / DOI: https://doi.org/10.1021/ed082p1513
- Type: position paper (practitioner report)
- Participants / data: none stated
- Read: abstract only from publisher page
- Key findings:
  - Describes techniques developed as solutions to problems met when teaching BLV students in chemistry.
  - States that a sound student-instructor relationship is critical to the success of a plan for these students.
- Relevance to us: problem; the instructor-student relationship point supports keeping a human (instructor or support office) in the loop; thin evidence.
- Strength: weak

---

## Theme 2: Blind students and blind people in computing (problem)

### #39 Experiences of visually impaired students in higher education: bodily perspectives on inclusive education (2016)
- Authors and affiliation (who): Heidi Lourens (University of Johannesburg), Leslie M. Swartz (Stellenbosch University)
- Where: Disability & Society; one university (South African authors; country of study not stated in abstract)
- Link / DOI: https://doi.org/10.1080/09687599.2016.1158092
- Type: interview study
- Participants / data: 15 visually impaired students at one university (blind versus low vision split not stated in abstract)
- Read: abstract only from publisher page
- Key findings:
  - In-depth interviews showed how students experience disability and the built environment in their bodies (lost, fearful, shameful and aching bodies).
  - These stories reveal gaps in provision for disabled students on campus.
  - The authors make recommendations to improve campus life for these students.
- Relevance to us: problem; the focus is the physical campus rather than course material, so it adds context, not support for R1 to R3.
- Strength: strong

### #40 In the shadow of misperception: assistive technology use and social interactions (2011)
- Authors and affiliation (who): Kristen Shinohara, Jacob O. Wobbrock (University of Washington)
- Where: CHI Conference on Human Factors in Computing Systems (ACM)
- Link / DOI: https://doi.org/10.1145/1978942.1979044
- Type: interview study
- Participants / data: 20 individuals who use assistive technology; blind or low vision share not stated in abstract
- Read: abstract only from publisher page
- Key findings:
  - Some assistive devices marked their users as disabled, but functional access took priority over feeling self-conscious.
  - Two misperceptions were common: devices can functionally eliminate a disability, and people with disabilities are helpless without them.
  - The authors argue accessibility should be built into mainstream technologies, and that assistive devices should be designed for social acceptability.
- Relevance to us: problem; goes partly AGAINST a stand-alone tool: it favours accessibility built into mainstream technology. It also warns against overclaiming that our tool "solves" blindness barriers.
- Strength: medium (BLV share of the 20 not confirmed)

### #41 Accessible Web Development: Opportunities to Improve the Education and Practice of Web Development with a Screen Reader (2021)
- Authors and affiliation (who): Claire Ferrari, Amy K. Hurst (New York University)
- Where: ACM Transactions on Accessible Computing
- Link / DOI: https://doi.org/10.1145/3458024
- Type: interview study (with a comprehensive literature review)
- Participants / data: 12 blind programmers interviewed, plus a literature review that produced five issue categories
- Read: abstract only from publisher page
- Key findings:
  - The literature review found five issue categories: visual information without an accessible equivalent, orienting, navigating, lack of support, and knowledge and use of supportive technologies.
  - Interviews confirmed these and found that demonstrations, explanations of design concepts, wireframing software and CSS verification are inaccessible.
  - Strategies include seeking alternative materials, using CSS frameworks, working with sighted colleagues, and avoiding design and front-end work. The authors point to AI and tactile graphics as future directions.
- Relevance to us: problem and R1; "visual information without an accessible equivalent" is the first issue category, which supports our core problem in a computing-education setting.
- Strength: strong

### #42 StructJumper: A Tool to Help Blind Programmers Navigate and Understand the Structure of Code (2015)
- Authors and affiliation (who): Catherine M. Baker, Lauren R. Milne, Richard E. Ladner (University of Washington)
- Where: CHI Conference on Human Factors in Computing Systems (ACM)
- Link / DOI: https://doi.org/10.1145/2702123.2702589
- Type: peer-reviewed user study (tool evaluation)
- Participants / data: 7 blind programmers, 3 tasks with and without the tool
- Read: abstract only from publisher page
- Key findings:
  - Blind developers cannot skim large amounts of code as easily as sighted ones.
  - StructJumper is an Eclipse plugin that shows a tree of the Java class structure.
  - Users said they would use it, and there was a trend (not a clear result) toward faster task completion.
- Relevance to us: problem; shows structure (overview first) helps blind navigation, which loosely supports our "overview, then parts" description order; little else.
- Strength: medium (n = 7, trend not significant)

### #43 An exploratory study of blind software developers (2012)
- Authors and affiliation (who): Sean P. Mealin, Emerson R. Murphy-Hill (North Carolina State University)
- Where: IEEE Symposium on Visual Languages and Human-Centric Computing (VL/HCC)
- Link / DOI: https://doi.org/10.1109/VLHCC.2012.6344485
- Type: interview study
- Participants / data: 8 blind software developers
- Read: abstract only from publisher page
- Key findings:
  - The authors call it the first exploratory empirical study of blind developers.
  - Blind developers face challenges, for example when using screen readers to look up information while writing code.
  - They need more support in discovering relevant development tools.
- Relevance to us: problem; background only, since it is about programming work rather than course material.
- Strength: strong (small n but 8 blind participants and peer reviewed)

---

## Theme 3: Studies of blind students' experiences (reused from the reading list)

### #44 Access to Academic Materials for Post-Secondary Students with Print Disabilities, NEADS final report (2005, per the division list; the page states a 16-month project from December 2003 and gives no report year)
- Authors and affiliation (who): National Educational Association of Disabled Students (NEADS), Canada; individual authors not stated on the page
- Where: project report funded by the Government of Canada's Social Development Partnerships Program; Canadian post-secondary institutions
- Link / DOI: https://neads.ca/en/about/projects/atam/executive_summary.php
- Type: survey study (report)
- Participants / data: questionnaires from 197 people: 130 students with print disabilities and 67 post-secondary service providers; students with print disabilities include but are not limited to BLV students
- Read: abstract only from publisher page (the executive summary page)
- Key findings:
  - A steering committee of students, service providers, librarians and NGOs guided the 16-month project, which combined consultation, research and a survey.
  - Recommendations: students should get materials in the format of their choice, on time, on a level playing field.
  - Students are entitled to the complete book including graphs, charts and tables, and disability service centres need enough staff, resources and technology.
- Relevance to us: problem; Canadian evidence that service providers carry the work and that graphs, charts and tables must be included, which fits SAS-first and R1.
- Strength: medium (large Canadian survey, but a non-peer-reviewed report and not limited to BLV students)

### #45 A narrative inquiry into the experiences of university students with visual impairments (2016)
- Authors and affiliation (who): Chris Ostrowski, University of Calgary (MA thesis)
- Where: University of Calgary PRISM repository (thesis title: "...: The Effects of People, Institutions, and Technology in Supporting Learning"), Canada
- Link / DOI: https://ucalgary.ca/news/conversations-accessible-education (news page, which was down when checked); thesis record at https://prism.ucalgary.ca/handle/11023/3147 (DOI 10.11575/PRISM/24837, per search summary)
- Type: thesis
- Participants / data: 6 Canadian university students with visual impairments, narrative inquiry
- Read: abstract only from publisher page (repository abstract, seen only through a search summary; the page itself was not opened)
- Key findings:
  - Three themes: social interactions, instructors and institutions, and technology.
  - Instructors' and institutions' attitudes toward vision loss determined how much support students got.
  - Technology helped only where course material and websites were accessible.
- Relevance to us: problem and R1; the Canadian setting and the point that technology depends on accessible course material both support our work. Dialogue between students, instructors and staff is stressed.
- Strength: medium

### #46 "Everyone Is Normal, and Everyone Has a Disability": Narratives of University Students with Visual Impairment (2018)
- Authors and affiliation (who): Nitsan Almog (Ono Academic College and Bar-Ilan University, Israel)
- Where: Social Inclusion, vol. 6 no. 4 (open access); four Israeli universities
- Link / DOI: https://cogitatiopress.com/socialinclusion/article/view/1697 (DOI 10.17645/si.v6i4.1697, from the page)
- Type: interview study (longitudinal)
- Participants / data: 16 students, all legally blind, interviewed over 2 years
- Read: abstract only from publisher page
- Key findings:
  - Students face academic and social barriers and must develop their own techniques and strategies.
  - They used two narratives while shaping their identity, managing when and where to perform being disabled and being a student.
  - The paper makes recommendations to help support services improve inclusion.
- Relevance to us: problem; about identity and inclusion more than course material, so only background.
- Strength: strong

### #47 The experiences of young people with vision impairment making the transition into Higher Education (2020)
- Authors and affiliation (who): Rachel Hewett (University of Birmingham, School of Education; PhD thesis; funders include RNIB, Nuffield Foundation, Thomas Pocklington Trust)
- Where: University of Birmingham e-theses, UK (England, Scotland and Wales)
- Link / DOI: https://etheses.bham.ac.uk/id/eprint/10219
- Type: thesis
- Participants / data: 39 participants with vision impairment in a longitudinal qualitative study (interviews and case studies)
- Read: abstract only from publisher page
- Key findings:
  - It examines how well supported students were into higher education, how inclusive it was, and how prepared they were to study independently.
  - It proposes two models: a Bioecological Model of Inclusive Higher Education, and a Balanced Model of support.
  - The Balanced Model weighs inclusive practice, individual adjustments and individual agency, with progressive mutual accommodations.
- Relevance to us: problem; the largest BLV sample in my set (39), supports the idea that support needs a balance of institutional and individual action, but says nothing specific about R1 to R3 in the abstract.
- Strength: medium (thesis)

### #48 Experiences of Students with Visual Impairments in Higher Education: Barriers and Facilitators (2021)
- Authors and affiliation (who): Tahsin Firat (affiliation not in the ERIC record)
- Where: British Journal of Special Education (peer reviewed per ERIC); country not stated in the ERIC abstract
- Link / DOI: https://eric.ed.gov/?id=EJ1311659
- Type: interview study
- Participants / data: 6 university students with visual impairments and 8 academics who teach them
- Read: abstract only from publisher page (ERIC record)
- Key findings:
  - Students reported barriers: lack of materials, difficulty getting lecture notes, poor academic support, reader problems, insufficient library sources, and access to and within the university.
  - Facilitators were mainly personal factors, plus peer and academic support.
  - The academics showed limited awareness of the barriers and the support available was insufficient.
- Relevance to us: problem and R1; "lack of materials" and "difficulty obtaining lecture notes" support the need for accessible course material, and academics' low awareness supports building for support staff.
- Strength: medium (6 student participants, below the strong threshold)

### #49 Experiences of Visually Impaired Students in Community College Math Courses (2017)
- Authors and affiliation (who): S. Tomeka Swan (doctoral dissertation; institution not in the ERIC record)
- Where: ProQuest dissertation (ERIC ED577960); three community colleges in one Mid-Atlantic US state
- Link / DOI: https://eric.ed.gov/?id=ED577960
- Type: thesis
- Participants / data: 6 blind and visually impaired students (5 in developmental math, 1 in college-level math), interviews
- Read: abstract only from publisher page (ERIC record)
- Key findings:
  - Math is hard for these students because of its visual and interactive nature and the way it is taught.
  - Students need accommodating instructors, tutorial support, assistive technology and an inclusive environment to succeed.
- Relevance to us: problem and R3 (math access); supports that math is a distinct difficulty but gives nothing on braille math output.
- Strength: medium (thesis, n = 6)

### #50 Accessibility Challenges of Online Learning Affecting Successful Degree Completion among Visually Impaired Undergraduate/Graduate Students: An Exploratory Case Study (2022)
- Authors and affiliation (who): Heidi Lynn Riley-Ancar (doctoral dissertation; institution not in the ERIC record)
- Where: ProQuest dissertation (ERIC ED648895); country not stated in the ERIC abstract
- Link / DOI: https://eric.ed.gov/?id=ED648895
- Type: thesis
- Participants / data: 10 visually impaired college students with at least one online course, interviewed over Zoom
- Read: abstract only from publisher page (ERIC record)
- Key findings:
  - Five themes of challenge: incompatibility with assistive technology and websites; poor communication with professors; problems with the accommodations process; need for disability awareness training; trouble accessing online campus services.
  - Challenges were related to preferred learning style, instructional design delivery and personality style.
  - The author suggests disability services, professors and instructional designers re-evaluate accessibility in the virtual classroom.
- Relevance to us: problem and R1; online course material incompatible with assistive technology is the situation Lectern's HTML output addresses.
- Strength: medium (thesis)

### #51 Digital Classrooms: A Multiple Case Study of Four Visually Impaired College Students' Challenges and Opportunities (2017)
- Authors and affiliation (who): Jo Ann Malone (doctoral dissertation; institution not in the ERIC record)
- Where: ProQuest dissertation (ERIC ED579435); country not stated in the ERIC abstract
- Link / DOI: https://eric.ed.gov/?id=ED579435
- Type: thesis
- Participants / data: 4 blind or visually impaired college students (multiple case study)
- Read: abstract only from publisher page (ERIC record)
- Key findings:
  - As electronic textbooks, forms and hyperlinks replace paper, the shift to technology can increase exclusion for people who use assistive technology.
  - Recurring themes: need for strong support systems, professional development for university staff, and self-motivation and self-advocacy.
- Relevance to us: problem; supports that the move to digital material is not automatically accessible and that staff training matters.
- Strength: medium (thesis, n = 4)

### #52 Barriers and Enablers for Visually Impaired Students at a UK Higher Education Institution (2011)
- Authors and affiliation (who): Daniel Bishop, Daniel J. A. Rhind (affiliation not in the ERIC record)
- Where: British Journal of Visual Impairment (peer reviewed per ERIC); one UK higher education institution
- Link / DOI: https://eric.ed.gov/?id=EJ938451
- Type: interview study
- Participants / data: 9 visually impaired students
- Read: abstract only from publisher page (ERIC record)
- Key findings:
  - Interpretative phenomenological analysis gave four themes: the student's attitude, institutional provision, external support, and others' attitudes.
  - Institutional provision included campus navigability, central services support and school-level support.
  - The findings are discussed for how institutions can improve the experience of all students.
- Relevance to us: problem; mostly institutional and attitudinal, so little on R1 to R3.
- Strength: strong

### #53 Exploring the Academic and Social Integration of Students Who Are Blind and Visually Impaired Attending a Saudi Arabian University (2022)
- Authors and affiliation (who): Roqayah Ajaj (doctoral dissertation; institution not in the ERIC record)
- Where: ProQuest dissertation (ERIC ED648664); a public university in Saudi Arabia
- Link / DOI: https://eric.ed.gov/?id=ED648664
- Type: thesis
- Participants / data: 18 semi-structured interviews: 14 BVI students and 4 administrators (interviews in Arabic, translated)
- Read: abstract only from publisher page (ERIC record)
- Key findings:
  - Disability centres provided academic and social services, but male students faced greater barriers than female students.
  - Reported barriers included inaccessible course materials, inaccessible lectures, inaccessible physical environment and inaccessible social events.
  - Administrators knew of the barriers; the author calls for awareness training for students and faculty.
- Relevance to us: problem and R1; "inaccessible course materials" and "inaccessible lectures" appear again, in a very different country.
- Strength: medium (thesis)

### #54 Barriers to Effective Learning for Students with Visual Impairments at an Inclusive-Education University in Nigeria (2024)
- Authors and affiliation (who): Kingsley Chinaza Nwosu, Chiamaka Orizu, William Emeka Obiozor, Anthony A. Apiti (affiliations not in the ERIC record)
- Where: British Journal of Special Education (peer reviewed per ERIC); a Nigerian university
- Link / DOI: https://eric.ed.gov/?id=EJ1454285
- Type: interview study
- Participants / data: 11 undergraduate students living with blindness (7 male, 4 female)
- Read: abstract only from publisher page (ERIC record)
- Key findings:
  - Students meet challenges from peers, lecturers, the university and their families.
  - Different contexts shape learning outcomes, so the authors call for more comprehensive intervention programmes.
- Relevance to us: problem; adds a developing-country view, with few details on materials in the abstract.
- Strength: strong

### #55 The Impact of Transition Services in Facilitating College Degree Completion for Students with Visual Impairments: Post-Bachelor's Degree Perspectives (2018)
- Authors and affiliation (who): Paige R. Mask (Stephen F. Austin State University), Vicki DePountis (Austin Independent School District per the paper's footnote; the author note says Texas Education Agency)
- Where: Journal of Postsecondary Education and Disability, 31(1), 5-15; Texas, USA
- Link / DOI: https://eric.ed.gov/?id=EJ1182379
- Type: interview study
- Participants / data: 2 functionally blind graduates (one man, one woman), two video interviews of about 75 minutes each; both prefer audio (one uses JAWS)
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Themes: access to the general education and expanded core curriculum, career awareness, support systems, self-advocacy, independent living, social skills and internships.
  - Both met barriers to accessible course material in college (inaccessible online assignments, printed handouts), which forced continued self-advocacy with the disability support office; the authors recommend that support offices speed up readers and books on tape and that faculty get accessibility training.
  - The authors state the sample (N = 2) and purposeful sampling as delimitations.
- Relevance to us: problem; supports that barriers to course material are real and that the disability support office carries part of the load (our SAS-first choice); with N = 2 it motivates but does not measure the problem.
- Strength: medium (n = 2)

### #56 The Influence of a Blind Professor in a Bioengineering Course (the "Minkara team paper", 2021)
- Authors and affiliation (who): B. R. Greenvall, A. L. Tiano, A. Chandani, M. S. Minkara (Department of Bioengineering, Northeastern University)
- Where: Biomedical Engineering Education (journal, per Crossref); Northeastern University, USA
- Link / DOI: https://pmc.ncbi.nlm.nih.gov/articles/PMC8169403 (DOI 10.1007/s43683-021-00052-1)
- Type: case study
- Participants / data: one blind professor and a team of access assistants; student feedback from an end-of-term survey (number not stated in abstract); the students were mostly sighted
- Read: abstract only from publisher page (Europe PMC record; the PMC page was blocked by a browser check and not bypassed)
- Key findings:
  - The account describes how a blind professor and access assistants made a largely visual course accessible, using alternative text, braille and text-to-speech.
  - End-of-term student feedback showed the professor's visual impairment changed students' perceptions about blindness in education.
  - Students were overwhelmingly in favour of more blind educators in STEM.
- Relevance to us: R1 and problem; shows access assistants plus alt text, braille and text-to-speech working in a STEM course, which supports human support plus accessible formats; the evidence is about perceptions, not learning.
- Strength: medium

### #57 Understanding the Practice, Perception, and Challenge of Blind or Low Vision Students Learning through Accessible Technologies in Non-Inclusive 'Blind Colleges' (2025)
- Authors and affiliation (who): Xiuqi Tommy Zhu, Ziyue Qiu, Ye Wei, Jianhao Wang, Yang Jiao (The Future Lab, Tsinghua University, Beijing; with Northeastern, UCL, Carnegie Mellon and Tufts listed for individual authors)
- Where: arXiv:2501.07736 (cs.HC), submitted Jan 13, 2025 as an ACM-format preprint; two Chinese "Blind Colleges"
- Link / DOI: https://arxiv.org/abs/2501.07736
- Type: preprint (observation study plus interview study)
- Participants / data: observation study N = 9 (8 totally blind, 1 low vision; 4 male, 5 female); interview study N = 20 (8 male, 12 female, varying degrees of visual impairment); overlap between the two groups is not stated; also a formative visit to two special education schools
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Students mainly use computers and smartphones with screen readers; they also use mostly small refreshable braille displays, though participants said braille displays are gradually falling out of use as e-learning resources grow.
  - One interviewee said accessible technology covered about 90% of her learning needs, except graphics and visual information; inaccessible graphical learning information was a main challenge.
  - Low accuracy of accessibility tools (for example OCR errors that scramble text order) interrupted learning.
- Relevance to us: R1 (graphics are the gap) and N1 (errors interrupt learning) are supported; it goes partly AGAINST R3: some participants say braille displays are falling out of use. Different country and college type, so only supporting evidence.
- Strength: weak (preprint)

---

## Summary

### Counts by type (28 papers)
| Type | Count | Papers |
|---|---|---|
| peer-reviewed user study | 8 | #30, #31, #32, #33, #34, #35, #36, #42 |
| interview study | 9 | #39, #40, #41, #43, #46, #48, #52, #54, #55 |
| survey study | 1 | #44 |
| case study | 2 | #37, #56 |
| thesis | 6 | #45, #47, #49, #50, #51, #53 |
| position paper | 1 | #38 |
| preprint | 1 | #57 |
| benchmark/dataset, system paper (no users), literature review | 0 | none (#41 includes a literature review but is counted as an interview study) |

### Counts by read level
| Read level | Count | Papers |
|---|---|---|
| abstract + introduction (+ conclusion) from PDF | 2 | #55, #57 |
| abstract only from publisher page (or repository record) | 26 | all others (#45 through a search summary of the repository record) |
| no access | 0 | none |

### Counts by strength
| Strength | Count | Papers |
|---|---|---|
| strong | 11 | #30, #31, #32, #34, #35, #39, #41, #43, #46, #52, #54 |
| medium | 15 | #33, #36, #37, #40, #42, #44, #45, #47, #48, #49, #50, #51, #53, #55, #56 |
| weak | 2 | #38, #57 |

### Counts by relevance (main tag per paper)
| Relevance | Count | Papers |
|---|---|---|
| R1 | 9 | #30, #31, #32, #33, #34, #35, #36, #41, #56 |
| problem | 18 | #37, #38, #39, #40, #42, #43, #44, #45, #46, #47, #48, #50, #51, #52, #53, #54, #55, #57 |
| R3 | 1 | #49 (math, weak link) |
| R2 | 0 | none |

Many papers also touch R1 as a second tag: #33, #41, #44, #45, #48, #50, #53, #56, #57.

### Participants (user, interview and survey studies and theses)
- Stated BLV or visually impaired participants: about 221 at most: journal articles 113 (#32: 12, #34: 12 + 3, #42: 7, #39: 15, #41: 12, #43: 8, #46: 16, #48: 6 students, #52: 9, #54: 11, #55: 2); theses 79 (#45: 6, #47: 39, #49: 6, #50: 10, #51: 4, #53: 14); preprint #57: up to 29 (9 observed + 20 interviewed, overlap not stated).
- Participants not counted above because BLV status or number is not stated: #44 (130 students with print disabilities and 67 service providers), #40 (20 assistive technology users), #36 (60 participants, some blind reviewers), #30, #31, #33, #35 (numbers not in abstract), #32 (20 sighted users as well), #48 and #53 (8 academics and 4 administrators), #37 (200 BLV camp students, not a study), #56 (student survey, number not stated).

### What my reading established for the project
1. **Visuals in presentations are mostly left undescribed, which supports the core problem and R1.** In 90 presentation videos, 72% of 610 visual elements were insufficiently described (#33); in a Chinese blind college, accessible technology met "about 90%" of one student's needs except graphics and visual information (#57); "visual information without an accessible equivalent" is the first category of issues for blind programmers (#41).
2. **Inaccessible or late course material recurs across countries.** Lack of materials and lecture notes (#48), inaccessible course materials and lectures (#53), incompatible online tools and websites (#50), inaccessible assignments and printed handouts (#55), technology useful only when course material is accessible (#45), and the right to graphs, charts and tables (#44).
3. **Support offices carry much of the load, which supports building for SAS first.** Disability support offices needed to speed up readers and books (#55), service providers were half of the Canadian survey (#44), disability centres delivered the services in Saudi Arabia (#53), and academics knew little of the barriers (#48, #55).
4. **Human review of AI descriptions is supported.** Human-in-the-loop description was faster and rated higher by BVI users (#35); cheap novice descriptions still missed the message, and professionals stay the gold standard (#36); preferences differ by user and video type (#32).
5. **Against us (R3):** participants in #57 said braille displays are gradually falling out of use, and the only R3-related paper in my set (#49, math) says nothing about braille output. My theme gives R3 no support.
6. **Against us (stand-alone tool):** #40 argues accessibility should be built into mainstream technology, and warns of the misperception that devices eliminate a disability, so we should not claim Lectern removes the barrier; #36 says descriptions lacking the learning dimension are a risk.
7. **Gaps:** none of my 28 papers tests a question-and-answer tutor (R2) or spoken narration of slides (R4), so those requirements have no support from my reading. Almost all studies are small (most have fewer than 20 BLV participants), interview-based and report experiences, not measured learning outcomes.
8. **Canadian and local evidence is thin:** only #44 (national survey) and #45 (Calgary thesis, 6 students) are Canadian, and both were read at abstract or summary level, so local evidence still depends on the SAS interview and the two survey replies.

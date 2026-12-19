# Reading notes: Khemraj Adhikari, papers #88 to #116 (29 papers)

Prepared with Claude (AI) from abstracts and introductions; Khemraj Adhikari must check each entry against the paper.

Source of the list, DOIs and strength definitions: `docs/paper-reading-division.md` (Khemraj's themes: conversational and question-answering systems for blind users; screen readers and data visualisation; scholarly PDF accessibility; requirements R2 and R1). Read date: Dec 19, 2026.

**How each paper was read.**
- 9 papers: PDF from the reading folder, read for abstract, introduction, conclusion (and participant sections where the abstract gave only a count). Marked `abstract + introduction (+ conclusion) from PDF`.
- 19 papers: the PDF was not downloadable. Only the public abstract was read, taken from the DOI landing records (Semantic Scholar, OpenAlex, Crossref, or the publisher page). Marked `abstract only`. Authors are the first authors listed in `paper-reading-division.md`, plus names shown on the records; affiliations are given only where a PDF or landing page shows them.
- 1 paper (#116): no abstract exists on the page; one section (Section C) of the web report was read. Marked `no access`.
- Key findings below are limited to what the abstract, introduction, conclusion or (for #116) the page section says. A few numbers from a paper's results section are marked "(body)".

**Strength** (from the division file): strong = peer-reviewed study with real blind or low-vision (BLV) users; medium = peer-reviewed with no BLV users, or small n; weak = preprint, position paper, opinion. Where a PDF is an arXiv preprint whose venue I could not confirm from the PDF, I say so and do not give "strong".

---

## Theme A: Conversational and question-answering systems for blind users (R2)

### #88 TADA: Making Node-link Diagrams Accessible to Blind and Low-Vision People (2023 arXiv; CHI 2024)
- Authors and affiliation (who): Yichun Zhao, Miguel A. Nacenta, Mahadeo A. Sukhai, Sowmya Somanath. University of Victoria; Sukhai at the Canadian National Institute for the Blind.
- Where: CHI '24 (Honolulu, USA); authors based in Canada. PDF is the arXiv v4 of the CHI paper.
- Link / DOI: https://arxiv.org/abs/2311.04502 ; CHI DOI printed in the PDF: 10.1145/3613904.3642222
- Type: peer-reviewed user study (interview study with 15, then a system evaluated with 25)
- Participants / data: 15 interviewees (9 totally blind, 6 legally blind or low vision); 25 evaluation participants, all legally blind (20 could not see the tablet, 5 had some vision). All BLV.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Node-link diagrams (taxonomies, mind maps, networks) are common in textbooks and hard for BLV people; the authors say they knew of no earlier empirical evidence on how important the problem is.
  - The interview study found diagram inaccessibility is a frequent problem; existing workarounds (alt-text, asking other people, finding other sources) are "insufficient or costly in time, effort and social capital".
  - Conclusion: a "ladder of diagram access" from not knowing a diagram exists up to using it as a representation better than text. TADA (tablet, touch plus tones plus speech) was found useful for getting different perspectives on diagram information.
- Relevance to us: R1; supports us, because slide diagrams need description beyond alt-text and the "not knowing a diagram exists" step is a barrier before description quality. It is a touch system, not a question-answering one.
- Strength: strong

### #89 VizWiz Grand Challenge: Answering Visual Questions from Blind People (2018)
- Authors and affiliation (who): Danna Gurari, Qing Li, Abigale J. Stangl, Anhong Guo, Chi Lin, Kristen Grauman, Jiebo Luo, Jeffrey P. Bigham. University of Texas at Austin, USTC, University of Colorado Boulder, Carnegie Mellon, University of Rochester.
- Where: arXiv (v4, May 2018); the PDF does not name a conference. Data collected through a mobile app used by blind people (USA-based research groups).
- Link / DOI: https://arxiv.org/abs/1802.08218
- Type: benchmark/dataset
- Participants / data: over 31,000 visual questions (photo + spoken question) from blind people, 10 crowdsourced answers each. No participants studied directly.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - VizWiz is the first goal-oriented visual-question-answering dataset from a natural setting: images are often poor quality, questions are spoken and conversational, and often the question cannot be answered.
  - Modern algorithms for answering, and for deciding if a question is answerable, find it a challenging dataset.
  - The intro says relying on humans to answer is costly, slow (minutes) and raises privacy issues, which motivates automatic answers.
  - (body) 28.63% of visual questions were unanswerable; existing models scored about 0.14 accuracy against 0.75 for humans.
- Relevance to us: R2; supports us, since real follow-up questions are conversational and some cannot be answered, which fits Ask refusing when the slide lacks the answer. The models tested are from 2018 and are not comparable to current ones.
- Strength: medium (data from real blind users, but no user study, and arXiv version only)

### #90 VizWiz: nearly real-time answers to visual questions (2010)
- Authors and affiliation (who): Bigham, Jayant, Ji, Little, Miller, Miller and others (first authors in the division list; affiliations not checked).
- Where: ACM UIST 2010.
- Link / DOI: https://doi.org/10.1145/1866029.1866080
- Type: peer-reviewed user study (system plus field deployment)
- Participants / data: field deployment with 11 blind participants.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - VizWiz is a talking phone app that gets answers to visual questions in nearly real time by asking several people on the web; quikTurkit recruits workers in advance so they are available.
  - The abstract says current automatic access technology is "error-prone, limited in scope, and quite expensive".
  - The field deployment showed blind people can use it to answer questions cheaply in daily life, and highlighted issues automatic approaches would need to address.
- Relevance to us: R2; supports us as early evidence that blind people want to ask follow-up questions about visual things. It uses humans, not AI, so it does not test our approach.
- Strength: strong

### #91 Toward Scalable Social Alt Text: Conversational Crowdsourcing as a Tool for Refining Vision-to-Language Technology for the Blind (2017)
- Authors and affiliation (who): Salisbury, Kamar, Morris and others (affiliations not checked).
- Where: AAAI HCOMP 2017.
- Link / DOI: https://doi.org/10.1609/hcomp.v5i1.13301
- Type: peer-reviewed user study (crowdsourcing experiments; number of participants not in the abstract)
- Participants / data: not stated in the abstract; whether blind users took part is not stated.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - Studies how crowdsourcing can evaluate automatic captioning and support blind users reading social-media images.
  - Shows that shortcomings of AI image captioning often hinder a user's understanding "to a degree that even clarifying conversations with sighted assistants cannot correct".
  - Analysis of the clarifying conversations led to designs that help in a scalable way without real-time interaction.
- Relevance to us: R2; goes partly AGAINST us, as a warning that follow-up conversation does not fix a wrong first description, so the first description must be accurate (our accuracy-first rule N1).
- Strength: medium (BLV involvement not confirmed from the abstract)

### #92 "Siri Talks at You": An Empirical Investigation of Voice-Activated Personal Assistant (VAPA) Usage by Individuals Who Are Blind (2018)
- Authors and affiliation (who): Abdolrahmani, Kuber, Branham (affiliations not checked).
- Where: ACM ASSETS 2018.
- Link / DOI: https://doi.org/10.1145/3234695.3236344
- Type: interview study
- Participants / data: 14 legally blind adults with experience of home or mobile voice assistants.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - Participants valued access that voice assistants gave to inaccessible apps and services.
  - Challenges concerned input, responses from the assistant, and control of the information presented; behaviour varied with context.
  - Design implications include privacy and situational factors, trust, and synchronising visual and non-visual cues.
- Relevance to us: R2; mixed, since it supports voice or conversational access but warns that responses and control of information are pain points, which matters for how Ask answers.
- Strength: strong

### #93 "Accessibility Came by Accident": Use of Voice-Controlled Intelligent Personal Assistants by People with Disabilities (2018)
- Authors and affiliation (who): Pradhan, Mehta, Findlater (affiliations not checked).
- Where: ACM CHI 2018.
- Link / DOI: https://doi.org/10.1145/3173574.3174033
- Type: interview study (with a content analysis of reviews)
- Participants / data: content analysis of 346 Amazon Echo reviews; interviews with 16 current users with visual impairments.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - Users with a range of disabilities use the Echo, including unexpected uses such as speech therapy and caregiver support.
  - Some accessibility challenges exist; richer voice-based applications and support for discoverability would be particularly useful to users with visual impairments.
- Relevance to us: R2; supports us (voice-first question and answer is used by BLV people) and flags discoverability: users may not know what they can ask.
- Strength: strong

### #94 Reading Between the Guidelines: How Commercial Voice Assistant Guidelines Hinder Accessibility for Blind Users (2019)
- Authors and affiliation (who): Branham, Mukkath Roy (affiliations not checked).
- Where: ACM ASSETS 2019.
- Link / DOI: https://doi.org/10.1145/3308561.3353797
- Type: position paper (qualitative document review of vendor guidelines)
- Participants / data: guidelines from Amazon, Google, Microsoft, Apple and Alibaba; no participants.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - The guidelines share an assumption that voice assistants should be modelled on human-human conversation.
  - Drawing on earlier work on the needs of people with visual impairments, the authors critique that metaphor and propose amendments to the guidelines.
- Relevance to us: R2; goes partly AGAINST a naive chat design for Ask, because the human-conversation metaphor may not suit blind users. It is a critique, not a user test.
- Strength: medium (peer-reviewed, no BLV users)

### #95 VizAbility: Enhancing Chart Accessibility with LLM-based Conversational Interaction (2023 arXiv; UIST 2024)
- Authors and affiliation (who): Joshua Gorniak, Yoon Kim, Donglai Wei, Nam Wook Kim. Boston College and MIT, USA.
- Where: UIST '24 (Pittsburgh, USA); PDF is arXiv v4.
- Link / DOI: https://arxiv.org/abs/2310.09611 ; DOI printed in the PDF: 10.1145/3654777.3676414
- Type: peer-reviewed user study (system, benchmark and a small usability study)
- Participants / data: dataset of 979 real BLV user questions plus 48 synthetic navigation queries; usability study with 6 BLV participants (3 women, 3 men, recruited through the National Institute for the Blind); one blind participant consulted during development.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Adds natural-language questions to keyboard chart navigation, answered by an LLM pipeline using chart data and encoding, the user's navigation position, and web knowledge.
  - Query classification accuracy 87.39%; in human evaluation 77.36% of responses were rated "Very Good" and 5.14% "Good" (82.50% together).
  - As a baseline, GPT-4 with vision on the same test data got only 27.96% "Very Good" and 10.10% "Good" (judged by GPT-4).
  - Six BLV users could learn the system, but telling the query types apart without guidance was hard; the conclusion plans to add vision "to bridge the current performance gaps".
- Relevance to us: R2; mostly supports us (Q and A on a visual) but goes AGAINST an image-only approach: answering from structured chart data beat a vision model alone by a wide margin, while our Ask answers from the slide image and description only.
- Strength: medium (peer-reviewed, small n = 6)

### #96 SeeChart: Enabling Accessible Visualizations Through Interactive Natural Language Interface For People with Visual Impairments (2023)
- Authors and affiliation (who): Md Zubair Ibne Alam, Shehnaz Islam, Enamul Hoque. York University, Canada.
- Where: IUI '23 (Sydney, Australia); PDF is the preprint version.
- Link / DOI: https://arxiv.org/abs/2302.07742 ; DOI printed in the PDF: 10.1145/3581641.3584099
- Type: peer-reviewed user study (interviews, then a system evaluated)
- Participants / data: 15 blind interviewees (needfinding; 9 women, 6 men); 14 blind participants in the evaluation.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Interviewees said alt text on charts gives little insight; requirements were a textual summary with patterns, trends and outliers, navigation through data points, and summarising a selected subset.
  - SeeChart extracts D3 charts from web pages and gives a summary plus keyboard and voice-search exploration.
  - The evaluation with 14 blind users suggests it helped them understand key insights, with less time and cognitive burden.
  - The conclusion adds that the authors chose template-based summaries over neural text generation, because neural models suffer from hallucinations and factual errors and participants preferred factually correct insights.
  - The intro quotes earlier work: screen-reader users extract 61.48% less accurate information from web visualisations after 210.96% more time.
- Relevance to us: R1 (and R2 through voice search); supports us on needing richer descriptions, and goes partly AGAINST free generation because blind users preferred factual correctness over richness.
- Strength: strong

### #97 Exploring Chart Question Answering for Blind and Low Vision Users (2023)
- Authors and affiliation (who): Jiho Kim, Arjun Srinivasan, Nam Wook Kim, Yea-Seul Kim (affiliations not checked).
- Where: ACM CHI 2023.
- Link / DOI: https://doi.org/10.1145/3544548.3581532
- Type: peer-reviewed user study (Wizard of Oz)
- Participants / data: 24 BLV participants; 979 queries about four visualisations.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - Retrieving a value and finding an extremum were the most common tasks.
  - Participants often made complex queries and used visual references, and the data topic notably influenced the queries.
  - The authors list design considerations for accessible chart question-answering systems and release the question corpus.
- Relevance to us: R2; supports us directly, since it describes what BLV users actually ask about a chart. The 979 queries are the dataset reused in #95.
- Strength: strong

### #98 When Refreshable Tactile Displays Meet Conversational Agents: Investigating Accessible Data Presentation and Analysis with Touch and Speech (2024)
- Authors and affiliation (who): Samuel Reinders, Matthew Butler, Ingrid Zukerman, Bongshin Lee, Lizhen Qu, Kim Marriott. Monash University, Australia (Lee at Yonsei University, Korea).
- Where: arXiv v2 (Jan 2025), in IEEE TVCG manuscript format; final venue not confirmed from the PDF.
- Link / DOI: https://arxiv.org/abs/2408.04806
- Type: user study (Wizard of Oz); status preprint
- Participants / data: 11 BLV participants; line charts, bar charts and isarithmic maps.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Nine distinct interaction patterns were identified; modality choice depended on task type and prior tactile experience.
  - Participants strongly preferred the combination of tactile display plus speech to a single modality.
  - More tactile-experienced participants said tactile images gave deeper engagement and independent interpretation; the conclusion says all participants blended modalities.
- Relevance to us: R2 (with a link to R3); supports us, since a conversational agent alongside a tactile or braille-like output was preferred. It needs a refreshable tactile display, which we do not have.
- Strength: medium (11 BLV users, but preprint)

## Theme B: Screen readers, data visualisation and the web (R1, R2)

### #99 Rich Screen Reader Experiences for Accessible Data Visualization (2022)
- Authors and affiliation (who): Jonathan Zong, Crystal Lee, Alan Lundgard, JiWoong Jang, Daniel Hajas, Arvind Satyanarayan (affiliations not checked).
- Where: Computer Graphics Forum, 2022.
- Link / DOI: https://doi.org/10.1111/cgf.14519
- Type: peer-reviewed user study (co-design plus mixed-methods study)
- Participants / data: 13 blind and visually impaired readers.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - Co-design identified three dimensions for screen reader access to charts: structure, navigation and description.
  - The designs helped users think about data spatially, attend to data at different levels of detail, and feel in control of their analysis.
- Relevance to us: R1; supports us, because description should be layered (overview then detail) rather than one block.
- Strength: strong

### #100 Accessible Visualization: Design Space, Opportunities, and Challenges (2021)
- Authors and affiliation (who): Nam Wook Kim, Shakila Cherise S. Joyner, Amalia Riegelhuth, Yea-Seul Kim.
- Where: Computer Graphics Forum, 2021.
- Link / DOI: https://doi.org/10.1111/cgf.14298
- Type: literature review
- Participants / data: papers from the last 20 years on visualisation accessibility; no participants.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - Maps a design space with seven dimensions (user group, literacy task, chart type, interaction, information granularity, sensory modality, assistive technology).
  - Describes the current knowledge gap and a preliminary accessibility model.
- Relevance to us: R1; a map of what exists. It does not test anything with users.
- Strength: medium (peer-reviewed, no BLV users)

### #101 Understanding Screen-Reader Users' Experiences with Online Data Visualizations (2021)
- Authors and affiliation (who): Ather Sharif, Sanjana Chintalapati, Jacob O. Wobbrock, Katharina Reinecke (first authors per record).
- Where: ACM ASSETS 2021.
- Link / DOI: https://doi.org/10.1145/3441852.3471202
- Type: peer-reviewed user study (qualitative plus quantitative)
- Participants / data: qualitative study with 9 screen-reader users; quantitative study with 36 screen-reader and 36 non-screen-reader users (81 in total).
- Read: abstract only from publisher/aggregator page
- Key findings:
  - Screen-reader users extracted information 61.48% less accurately and spent 210.96% more time than non-screen-reader users.
  - Online visualisations were commonly not discoverable by screen readers.
  - Users suggested tabular and textual representations as improvements.
- Relevance to us: problem; supports us with measured evidence of the gap that R1 addresses; useful baseline numbers.
- Strength: strong

### #102 VoxLens: Making Online Data Visualizations Accessible with an Interactive JavaScript Plug-In (2022)
- Authors and affiliation (who): Sharif, Wang, Muongchan, Reinecke, Wobbrock.
- Where: ACM CHI 2022.
- Link / DOI: https://doi.org/10.1145/3491102.3517431
- Type: peer-reviewed user study (task experiments plus interviews)
- Participants / data: 21 screen-reader users.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - A one-line open-source plug-in gives a summary, sonification and voice-activated "drill-down" interaction.
  - The abstract reports it improved accuracy of information extraction and interaction time by 122% and 36% over conventional interaction.
  - Interviewees called it a "game-changer".
- Relevance to us: R1 and R2; supports us, because voice-command drill-down on a visual is in the same family as our Ask. It works on charts built by a developer, not on slides.
- Strength: strong

### #103 Umwelt: Accessible Structured Editing of Multimodal Data Representations (2024)
- Authors and affiliation (who): Jonathan Zong, Isabella Pedraza Pineros, Mengzhu (Katie) Chen, Daniel Hajas, Arvind Satyanarayan. MIT, USA; Hajas at the Global Disability Innovation Hub, UK.
- Where: CHI '24 (Honolulu, USA); PDF is arXiv v2.
- Link / DOI: https://arxiv.org/abs/2403.00106 ; DOI printed in the PDF: 10.1145/3613904.3641996
- Type: peer-reviewed user study (authoring tool, small study)
- Participants / data: 5 blind or low-vision expert users.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Visualisation, sonification and text description are treated as equal views generated from one shared data model, instead of converting from a visual first.
  - Participants found the views gave complementary overview and detail and moved fluidly between them.
  - The discussion notes that BLV users' access needs sit in a social context, such as taking part in discussions with sighted colleagues.
- Relevance to us: R1; supports us, because one source description feeding several outputs (HTML, braille, narration) is the same idea. n = 5 experts, and it is for authors, not students.
- Strength: medium (small n)

### #104 The Accessibility of Data Visualizations on the Web for Screen Reader Users: Practices and Experiences During COVID-19 (2022/2023)
- Authors and affiliation (who): Danyang Fan, Alexa Fay Siu, Hrishikesh Rao, Gene S.-H. Kim, Xavier Vazquez, Lucy Greco and others.
- Where: ACM Transactions on Accessible Computing (the list gives 2023; the record shows 2022).
- Link / DOI: https://doi.org/10.1145/3557899
- Type: survey study (mixed methods)
- Participants / data: accessibility audit of 87 web visualisations; online survey of 127 screen-reader users; contextual inquiry with 12 of the survey respondents.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - Widespread accessibility issues across online data visualisations.
  - Data accessibility inequities have a real impact on blind and visually impaired users, who sought access through several routes and need better data literacy, confidence and richer methods of access.
- Relevance to us: problem; supports us with a large survey of screen-reader users.
- Strength: strong

### #105 What Frustrates Screen Reader Users on the Web: A Study of 100 Blind Users (2007)
- Authors and affiliation (who): Lazar, Allen, Kleinman, Malarkey.
- Where: International Journal of Human-Computer Interaction, 2007.
- Link / DOI: https://doi.org/10.1080/10447310709336964
- Type: survey study (time diaries)
- Participants / data: 100 blind users recorded frustrations in time diaries.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - Top frustrations: confusing page layout, screen reader and application conflicts, unlabeled forms, no alt text for pictures, and (tied) misleading links, inaccessible PDFs and screen reader crashes.
  - Blind users reported losing on average 30.4% of their time to these frustrations.
- Relevance to us: problem; supports us, since inaccessible PDFs and missing alt text are named causes. It is from 2007, so the specific tools are dated.
- Strength: strong

### #106 The Effects of "Not Knowing What You Don't Know" on Web Accessibility for Blind Web Users (2017)
- Authors and affiliation (who): Bigham, Lin, Savage.
- Where: ACM ASSETS 2017.
- Link / DOI: https://doi.org/10.1145/3132525.3132533
- Type: peer-reviewed user study
- Participants / data: 30 sighted and 30 blind web users.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - Blind users often do not know whether missing information is inaccessible, hard to find, or not there at all.
  - The study shows this uncertainty causes frustration and wastes time.
- Relevance to us: R2; supports us, since it argues for an Ask that says clearly "this is not in the slide" rather than staying silent or guessing.
- Strength: strong

### #107 Guidelines are only half of the story: accessibility problems encountered by blind users on the web (2012)
- Authors and affiliation (who): Power, Freire, Petrie, Swallow.
- Where: ACM CHI 2012.
- Link / DOI: https://doi.org/10.1145/2207676.2207736
- Type: peer-reviewed user study
- Participants / data: 32 blind users; 16 websites; 1,383 problem instances.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - Only 50.4% of the problems users met were covered by WCAG 2.0 success criteria.
  - For problems that WCAG did cover, on 16.7% of websites the recommended techniques were implemented but did not solve the problem.
  - Few developers implement WCAG, and even where they do, blind users may not encounter fewer problems.
- Relevance to us: problem; supports us, because meeting a checklist (tags, alt text) does not guarantee usable material, so accuracy and user testing matter.
- Strength: strong

### #108 What Do We Mean by "Accessibility Research"? A Literature Survey of Accessibility Papers in CHI and ASSETS from 1994 to 2019 (2021)
- Authors and affiliation (who): Mack, McDonnell, Jain, Wang, Froehlich, Findlater.
- Where: ACM CHI 2021.
- Link / DOI: https://doi.org/10.1145/3411764.3445412
- Type: literature review
- Participants / data: 506 papers coded in depth (2010-2019); 836 papers counted over 26 years.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - Over 43% of papers in the past 10 years concern blind and low-vision people.
  - Study characteristics: a median sample of 13 for participant groups with disabilities and older adults.
  - The authors reflect on gaps and offer guidance for future work.
- Relevance to us: problem and validation; goes against our plan to rely on very few testers: our user test plan (`docs/weekly-report-weeks1-11.md`) has 3 to 5 BLV students, below this median of 13.
- Strength: medium (peer-reviewed, no BLV participants of its own)

## Theme C: Scholarly PDF accessibility, math and print-disability services

### #109 Uncovering the New Accessibility Crisis in Scholarly PDFs (2024)
- Authors and affiliation (who): Anukriti Kumar, Lucy Lu Wang. University of Washington, USA.
- Where: ASSETS '24 (St. John's, Canada); PDF is arXiv v1.
- Link / DOI: https://arxiv.org/abs/2410.03022 ; DOI printed in the PDF: 10.1145/3663548.3675634
- Type: benchmark/dataset (large-scale audit of PDFs; manual screen-reader checks as a robustness step)
- Participants / data: 20,000 open and closed access PDFs (2014 to 2023), 19 fields, 766 subfields; six criteria.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Less than 3.2% of PDFs meet all six criteria; 74.9% meet none.
  - Compliance has dropped since 2019, largely among open access papers.
  - Fields of study, creation platforms and publishing model are associated with accessibility; the authors call for better tools, author education and publishing change.
- Relevance to us: problem; supports us, since it shows the research-paper side of the problem is getting worse. Our product is aimed at lecture PDFs, and papers are a "Should" in R5.
- Strength: medium (peer-reviewed, no BLV user study)

### #110 Improving the Accessibility of Scientific Documents: Current State, User Needs, and a System Solution to Enhance Scientific PDF Accessibility for Blind and Low Vision Users (2021)
- Authors and affiliation (who): Lucy Lu Wang, Isabel Cachola, Jonathan Bragg and others. Allen Institute for AI, Johns Hopkins University, University of Washington.
- Where: arXiv preprint (April 2021); a journal or conference venue is not stated in the PDF.
- Link / DOI: https://arxiv.org/abs/2105.00076
- Type: user study (document audit, system, and a qualitative user study); status preprint
- Participants / data: 11,397 PDFs (2010 to 2019) audited; 6 BLV users interviewed (2 pilot, 4 main study), compensated with a USD $150 gift card.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Only 2.4% of the sampled PDFs satisfied all accessibility criteria.
  - SciA11y renders PDFs as accessible HTML; 87% of renders had no or only some readability issues (intrinsic evaluation).
  - All users said they would be likely to use it, and some said it would become their main workflow; the paper gives five design recommendations.
  - The conclusion states SciA11y is not a full solution and the extraction is imperfect.
- Relevance to us: problem and R1; supports us, because accessible HTML is a sound output (our Oct 25 decision) and users liked navigation features. The user study is 6 people.
- Strength: medium (real BLV users but n = 6, preprint)

### #111 Mathematical Content Browsing for Print-disabled Readers Based on Virtual-world Exploration and Audio-visual Sensory Substitution (2023)
- Authors and affiliation (who): Kruger, De Wet, Niesler (affiliations not checked).
- Where: ACM Transactions on Accessible Computing (the list gives 2023; the record shows 2022).
- Link / DOI: https://doi.org/10.1145/3584365
- Type: peer-reviewed user study
- Participants / data: 11 blind and 14 sighted participants; 12 equations taken from PDF documents.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - Equations in untagged PDFs cannot be read by a screen reader; the approach represents the equation as a virtual world to navigate, with speech for text and sound for graphical elements.
  - Equations were identified fully correctly in 78% of cases (74% blind, 83% sighted).
  - Blind users said the method lets them discover spatial information and graphical detail.
- Relevance to us: R1 (math); supports us on the problem (untagged PDF equations), but the solution is sound-based, not braille, so it does not confirm R3.
- Strength: strong

### #112 Towards More Accessible Scientific PDFs for People with Visual Impairments: Step-by-Step PDF Remediation to Improve Tag Accuracy (2025)
- Authors and affiliation (who): Felix M. Schmitt-Koopmann, Elaine M. Huang, Hans-Peter Hutter, Alireza Darvishy. ZHAW and University of Zurich, Switzerland.
- Where: arXiv preprint (March 2025), "Preprint, compiled March 31, 2025"; venue not stated.
- Link / DOI: https://arxiv.org/abs/2503.22216
- Type: user study (remediation tool compared to Adobe Acrobat Pro); status preprint
- Participants / data: 19 participants (novice and experienced PDF remediators). The PDF does not say they are BLV; the paper notes the tool itself should be made accessible to low-vision or blind users.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - An eight-step process (PAVE 2.0) with AI-made alt text for math formulas, compared against Adobe Acrobat Pro.
  - Tag scores rose from 42.0% to 80.1% (experienced users) and from 39.2% to 75.2% (novice users).
  - 15 of 19 participants would prefer PAVE 2.0 in future; all would recommend it to novices.
  - The introduction says 2.4% of the US population cannot easily read most scientific PDFs [as the authors cite it], and laws (Section 508, EU Accessibility Act) require access.
- Relevance to us: problem; mixed. It shows tagging a PDF remains hard even with a tool (supports the HTML-first choice), but it targets authors, not students.
- Strength: medium (preprint; participants are not BLV users)

### #113 Screen-Reader Based Contextual Exploration of Mathematical Formulas in Brazilian Portuguese: Design, User Evaluation and Teaching Scenario in the Context of Numerical Analysis (Access8Math-NavMatBR) (2023)
- Authors and affiliation (who): Hérlon Manollo C. Guedes, Paula C. Figueira Cardoso, Evelise Roman Corbalan Góis Freire, Willian M. Watanabe, André Pimenta Freire. Universidade Federal de Lavras and Universidade Tecnológica Federal do Paraná, Brazil.
- Where: Journal on Interactive Systems, vol. 14, issue 1, pp. 546 to 561 (published 17 Oct 2023); Brazil.
- Link / DOI: https://journals-sol.sbc.org.br/index.php/jis/article/view/3325 ; DOI on the page: 10.5753/jis.2023.3325
- Type: peer-reviewed user study (usability tests of an NVDA add-on)
- Participants / data: 6 people with visual disabilities.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - An NVDA add-on based on Access8Math lets users explore formulas by context, with Brazilian Portuguese support.
  - Results showed better understanding of formulas and better access to specific elements.
  - The evaluation found 52 issues, in commands and interaction, screen reader verbalisation, and platform structure.
- Relevance to us: R1 (math); supports us that formula reading in screen readers is a real problem, and shows a non-English case. n = 6.
- Strength: medium (peer-reviewed, small n)

### #114 Students with disabilities in higher education: challenges and tactile solutions (2009)
- Authors and affiliation (who): Petrie, Power, Swallow (affiliations not checked).
- Where: Art Libraries Journal, vol. 34, issue 2, pp. 35 to 40 (2009); international surveys.
- Link / DOI: https://www.cambridge.org/core/journals/art-libraries-journal/article/students-with-disabilities-in-higher-education-challenges-and-tactile-solutions/7712B42AE0F5ACF880295B2099161305 ; DOI on the page: 10.1017/S030747220001587X
- Type: survey study
- Participants / data: international online surveys of students with disabilities and of professionals who work with them; counts not in the abstract.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - The number of students with disabilities in higher education is increasing.
  - Provision of alternative-format and enhanced materials is "less than ideal"; provision of tactile versions of images and graphics is "very poor".
  - Methods for producing such materials for blind and low-vision students are discussed.
- Relevance to us: problem; supports us (images and graphics are the least provided format). It is from 2009.
- Strength: medium (peer-reviewed; counts and BLV share not stated)

### #115 Alternate Format Production Service in Nova Scotia: A University and Community College Collaborative Study (2007)
- Authors and affiliation (who): Cheryl Stenstrom. The project was started by the Atlantic Centre of Research, Access and Support for Students with Disabilities at Saint Mary's University.
- Where: Collections 2007 conference presentation, St. John's, Newfoundland, 23 May 2007; unpublished and not refereed (E-LIS record). Nova Scotia, Canada.
- Link / DOI: https://eprints.rclis.org/3849/ (no DOI)
- Type: case study (feasibility study)
- Participants / data: interviews with disability services staff, library representatives and organisations in Nova Scotia; reviews of services in BC, Manitoba and Ontario; a stakeholder roundtable. No number stated.
- Read: abstract only from publisher/aggregator page
- Key findings:
  - Students with print disabilities face challenges getting post-secondary credentials; supports can raise their chance of success.
  - Provision of alternate-format material in Nova Scotia is "problematic": students do not get consistent service and efficiencies are not realised.
  - The study proposed a consortial model for a province-wide service.
- Relevance to us: problem; supports us (a Canadian case of slow, uneven alternate-format production), but it is 19 years old and not peer-reviewed.
- Strength: weak (unrefereed presentation, 2007)

### #116 Access to Academic Materials for Post-Secondary Students with Print Disabilities: Service Provider Survey, Section C (NEADS)
- Authors and affiliation (who): NEADS (the page names the organisation, not individual authors).
- Where: NEADS web report, Canada; year not stated on the page.
- Link / DOI: https://neads.ca/en/about/projects/atam/provider_details_C.php
- Type: survey study
- Participants / data: disability service providers and librarians in Canada; the number of respondents is not stated on the section I read.
- Read: no access (there is no abstract; I read only Section C of the report as a web page)
- Key findings (from the page text only):
  - Almost exactly three-quarters of respondents say barriers prevent them from maximizing their services to students with print disabilities.
  - Funding and equipment are the biggest barriers, with delays next; instructors choosing reading material late is a common cause.
  - 77% of responding institutions produce alternate-format materials in-house, and about 60% rate their own knowledge of production as "needs improvement" or average.
- Relevance to us: problem; supports us (the delays and manual work behind hypotheses H2 and H3 are what R1 would reduce). Not peer-reviewed, and I read one section only.
- Strength: weak (organisation report, not peer-reviewed, one section read)

---

## Summary

### Counts

| By type | n | Papers |
|---|---|---|
| peer-reviewed user study | 17 | 88, 90, 91, 95, 96, 97, 98, 99, 101, 102, 103, 106, 107, 110, 111, 112, 113 |
| interview study | 2 | 92, 93 |
| survey study | 4 | 104, 105, 114, 116 |
| case study | 1 | 115 |
| benchmark/dataset | 2 | 89, 109 |
| system paper (no users) | 0 | none |
| literature review | 2 | 100, 108 |
| thesis | 0 | none |
| position paper | 1 | 94 |
| preprint (as a type) | 0 | none; four papers I read as PDF were arXiv preprints with no venue stated: 89, 98, 110, 112 |
| **Total** | **29** | |

| By read level | n | Papers |
|---|---|---|
| abstract + introduction (+ conclusion) from PDF | 9 | 88, 89, 95, 96, 98, 103, 109, 110, 112 |
| abstract only from publisher or aggregator page | 19 | 90 to 94, 97, 99 to 102, 104 to 108, 111, 113, 114, 115 |
| no access | 1 | 116 (one web section read, no abstract) |

| By strength | n | Papers |
|---|---|---|
| strong | 14 | 88, 90, 92, 93, 96, 97, 99, 101, 102, 104, 105, 106, 107, 111 |
| medium | 13 | 89, 91, 94, 95, 98, 100, 103, 108, 109, 110, 112, 113, 114 |
| weak | 2 | 115, 116 |

| By main relevance | n | Papers |
|---|---|---|
| R1 | 8 | 88, 96, 99, 100, 102, 103, 111, 113 |
| R2 | 9 | 89, 90, 91, 92, 93, 94, 95, 97, 98 |
| R3 | 0 | none as the main topic (#98 and #114 touch tactile output) |
| problem | 12 | 101, 104, 105, 106, 107, 108, 109, 110, 112, 114, 115, 116 |

Participants in the user, interview and survey papers (20 papers, stated numbers only): 646 in total, of whom 547 are blind, low vision or screen-reader users and 99 are sighted, non-screen-reader or unstated (36 non-screen-reader in #101, 30 sighted in #106, 14 sighted in #111, 19 unstated in #112). Screen-reader users in #101, #102 and #104 are counted as BLV although the abstracts say "screen-reader users". Some people may be counted twice (for example interviewees who also evaluated a tool in #88 and #96). #91, #114, #115 and #116 give no counts. Counted as participants only; the 346 reviews (#93), 979 queries (#97, #95), 20,000 and 11,397 PDFs (#109, #110), and 87 visualisations (#104) are data, not people.

### What my reading established for the project

1. **The problem is measured, not just claimed.** Scientific PDFs: 2.4% fully accessible in 2010 to 2019 (#110, 11,397 PDFs) and under 3.2% in 2014 to 2023 with 74.9% meeting none and a drop since 2019 (#109, 20,000 PDFs). Web charts: screen-reader users extract 61.48% less accurately and take 210.96% longer (#101); blind users lose about 30.4% of their time to web frustrations (#105); inaccessible PDFs and missing alt text are named causes (#105).
2. **Checklist compliance is not enough.** Only 50.4% of problems blind users hit were covered by WCAG 2.0 (#107), and tagging a PDF properly stayed hard even with a better tool (#112: tag scores 42.0% to 80.1%). This supports checking output with users and with an accuracy loop, not tags alone.
3. **R2 has direct evidence of what to expect.** BLV users asked mostly for values and extremes, but also complex queries and visual references (#97, 24 users, 979 queries); voice drill-down on charts improved accuracy and time (#102); a chart question-answering pipeline answered 82.50% of queries Good or Very Good (#95).
4. **Finding AGAINST our current Ask design.** In #95, GPT-4 with vision alone reached only 27.96% "Very Good" and 10.10% "Good", far below the pipeline that used structured chart data; our Ask answers from the slide image and description only. Also #91 says clarifying conversation could not fix a wrong AI caption, and #96 chose templates over neural summaries because blind users preferred factually correct insights. Together: accuracy of the first description matters more than a conversation layered on top.
5. **Say "not in the slide" instead of guessing.** Many VizWiz questions could not be answered (#89, 28.63% in the results) and blind users lose time not knowing whether information is missing or inaccessible (#106). This supports Ask refusing when the slide lacks the answer.
6. **Offer more than one output form.** Users preferred tactile display plus speech to either alone (#98); complementary text, sound and visual views helped (#103); layered structure, navigation and description helped (#99). This fits one description feeding HTML, braille and narration. Accessible HTML as the main output is supported by #110 (87% of renders had no or only some issues; all six users said they would likely use it).
7. **Our validation is thin by the field's own standard.** The median group of participants with disabilities in CHI and ASSETS papers is 13 (#108); several of my papers used 5 or 6 BLV users (#103, #95, #110, #113), but our plan has 3 to 5 students, which is at the low end. No paper I read tested with lecture slides or lecture PDFs; the closest are charts, scientific papers and equations.
8. **Gaps in my theme.** None of the 29 papers tests braille output; #98 (tactile display) and #114 (tactile images are poorly provided) touch it, and #111 and #113 handle math without braille. R3 evidence has to come from the other themes. Canadian context evidence is thin and old (#115 from 2007, #116 undated), and for 19 papers I read only abstracts, so Khemraj must read the full text before quoting numbers from them.

### Notes and discrepancies found while reading
- The division list gives #104 as 2023 and #111 as 2023; the aggregator records show 2022 for both. Check on the publisher pages.
- #113: the year was "check on page"; the page shows 17 Oct 2023 (Journal on Interactive Systems vol. 14). #114: 2009 (vol. 34, issue 2). #116: no year on the page. #115: 2007.
- In `docs/paper-reading-division.md`, row #88 (TADA) is printed at the end of the table above Khemraj's heading, but the numbering gives Khemraj #88 to #116 (29 papers), so #88 is counted as his.
- The division file asks for the notes at `research/papers/khemraj.md`; this file is the AI-prepared draft at `docs/research/reading-notes/khemraj.md`.

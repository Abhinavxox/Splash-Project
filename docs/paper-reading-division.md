# Paper reading division, Dec 16 to Dec 19, 2026

Written Dec 16, 2026 by Abhinav Pandey (lead). **Deadline: Saturday Dec 19, 2026, 11:59 pm.**

## Why we are doing this

In the notes, the "find what the problem is" step listed surveys, research papers, interviews, law cases and statistics. Our reading list (`research/reading-list.md`) has 116 sources, but only about 23 of them are research papers. The rest are news, institution pages, laws, statistics, tools and first-hand posts. This round adds peer-reviewed papers so that each requirement (R1, R2, R3) has research behind it, and so that each member has their own reading work to show.

- **R1:** understand the information in any visual material.
- **R2:** ask follow-up questions back and forth.
- **R3:** correct braille output, including math. This is the least confirmed requirement.

## How the list was built (and what to check)

- **23 papers are reused** from `research/reading-list.md` (sections "Studies of blind students' experiences" and "Research papers on PDF and STEM accessibility") and the evidence register. They are marked "reused". Several of them have ERIC, thesis or journal links instead of a DOI. Two have no year on the page. Add the DOI and year if you find them.
- **93 papers are new.** Each DOI was looked up in Crossref and each arXiv ID in the arXiv API on Dec 16, 2026. The title, year and first authors in the tables come from those records, not from memory. Lookups that returned a different paper were dropped.
- **Total: 116 papers.** About 29 per person.
- **Check before you cite.** Open each link. If the paper is not what the title says, or you cannot get the full text through the Leddy Library, write "not read, no access" in the template. Do not fill in a summary from the abstract alone and call it read. Say "abstract only" if that is all you read.
- Each person owns themes, so each person becomes the team's expert on one area for the Q&A.

| Person | Themes | Requirements |
|---|---|---|
| Abhinav Pandey | AI image descriptions and their accuracy; chart and diagram description and question answering | R1, R2 |
| Shrijana Karki | Blind students' experiences; video, lectures and labs; blind people in computing | Problem, R1 |
| Aakriti Mainali | Accessible math; braille codes, translation and displays; tactile graphics | R3, R1 |
| Khemraj Adhikari | Conversational and question-answering systems; screen readers and data visualisation; scholarly PDF accessibility | R2, R1 |

## Reading template (one block per paper)

Copy this into `research/papers/<your-first-name>.md`, one block per paper, and commit it **from your own GitHub account**. Your commits are the proof of your contribution.

```markdown
### <#> <short title> (<year>)
- Link / DOI:
- Read: full text | abstract only | no access
- Claim: what the paper says, in one sentence.
- Evidence: what they did and with whom (method, number of participants, blind or sighted, dataset size).
- Relevance: R1 / R2 / R3 / problem. One sentence on how it helps or goes against our project.
- Strength: strong (peer-reviewed study with real blind or low vision users) | medium (peer-reviewed, no BLV users, or small n) | weak (preprint, position paper, opinion).
- Quote for slides (optional, under 15 words, with page number):
```

At the end of your file, write 3 to 5 lines: what your theme says overall, and one finding that goes **against** our hypothesis, if any.

## The lists

## Abhinav Pandey: 29 papers


### AI descriptions of images and their accuracy (R1)

| # | Paper | Year | ID | Status |
|---|---|---|---|---|
| 1 | [Going Beyond One-Size-Fits-All Image Descriptions to Satisfy the Information Wants of People Who are Blind or Have Low Vision](https://doi.org/10.1145/3441852.3471233). Stangl, Verma, Fleischmann et al.. Proceedings of the 23rd International ACM SIGACCESS Conference on Computers and Accessibility | 2021 | DOI 10.1145/3441852.3471233 | new |
| 2 | ["Person, Shoes, Tree. Is the Person Naked?" What People with Vision Impairments Want in Image Descriptions](https://doi.org/10.1145/3313831.3376404). Stangl, Morris, Gurari et al.. Proceedings of the 2020 CHI Conference on Human Factors in Computing Systems | 2020 | DOI 10.1145/3313831.3376404 | new |
| 3 | [Understanding Blind People's Experiences with Computer-Generated Captions of Social Media Images](https://doi.org/10.1145/3025453.3025814). MacLeod, Bennett, Morris et al.. Proceedings of the 2017 CHI Conference on Human Factors in Computing Systems | 2017 | DOI 10.1145/3025453.3025814 | new |
| 4 | [Automatic Alt-text](https://doi.org/10.1145/2998181.2998364). Wu, Wieland, Farivar et al.. Proceedings of the 2017 ACM Conference on Computer Supported Cooperative Work and Social Computing | 2017 | DOI 10.1145/2998181.2998364 | new |
| 5 | [Twitter A11y: A Browser Extension to Make Twitter Images Accessible](https://doi.org/10.1145/3313831.3376728). Gleason, Pavel, McCamey et al.. Proceedings of the 2020 CHI Conference on Human Factors in Computing Systems | 2020 | DOI 10.1145/3313831.3376728 | new |
| 6 | [Caption Crawler](https://doi.org/10.1145/3173574.3174092). Guinness, Cutrell, Morris et al.. Proceedings of the 2018 CHI Conference on Human Factors in Computing Systems | 2018 | DOI 10.1145/3173574.3174092 | new |
| 7 | [ImageExplorer: Multi-Layered Touch Exploration to Encourage Skepticism Towards Imperfect AI-Generated Image Captions](https://doi.org/10.1145/3491102.3501966). Lee, Herskovitz, Peng et al.. CHI Conference on Human Factors in Computing Systems | 2022 | DOI 10.1145/3491102.3501966 | new |
| 8 | [Investigating Use Cases of AI-Powered Scene Description Applications for Blind and Low Vision People](https://arxiv.org/abs/2403.15604). Ricardo Gonzalez, Jazmin Collins, Shiri Azenkot et al.. arXiv | 2024 | arXiv:2403.15604 | new |
| 9 | [“It’s Complicated”: Negotiating Accessibility and (Mis)Representation in Image Descriptions of Race, Gender, and Disability](https://doi.org/10.1145/3411764.3445498). Bennett, Gleason, Scheuerman et al.. Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems | 2021 | DOI 10.1145/3411764.3445498 | new |
| 10 | [Rich Representations of Visual Content for Screen Reader Users](https://doi.org/10.1145/3173574.3173633). Morris, Johnson, Bennett et al.. Proceedings of the 2018 CHI Conference on Human Factors in Computing Systems | 2018 | DOI 10.1145/3173574.3173633 | new |
| 11 | [The Effect of Computer-Generated Descriptions on Photo-Sharing Experiences of People with Visual Impairments](https://doi.org/10.1145/3134756). Zhao, Wu, Reynolds et al.. Proceedings of the ACM on Human-Computer Interaction | 2017 | DOI 10.1145/3134756 | new |
| 12 | [Context Matters for Image Descriptions for Accessibility: Challenges for Referenceless Evaluation Metrics](https://arxiv.org/abs/2205.10646). Elisa Kreiss, Cynthia Bennett, Shayan Hooshmand et al.. arXiv | 2022 | arXiv:2205.10646 | new |
| 13 | [Concadia: Towards Image-Based Text Generation with a Purpose](https://arxiv.org/abs/2104.08376). Elisa Kreiss, Fei Fang, Noah D. Goodman et al.. arXiv | 2021 | arXiv:2104.08376 | new |
| 14 | [A Survey on Hallucination in Large Vision-Language Models](https://arxiv.org/abs/2402.00253). Hanchao Liu, Wenyuan Xue, Yifei Chen et al.. arXiv | 2024 | arXiv:2402.00253 | new |
| 15 | [Evaluating Object Hallucination in Large Vision-Language Models](https://arxiv.org/abs/2305.10355). Yifan Li, Yifan Du, Kun Zhou et al.. arXiv | 2023 | arXiv:2305.10355 | new |
| 16 | [Context-Aware Image Descriptions for Web Accessibility](https://arxiv.org/abs/2409.03054). Ananya Gubbi Mohanbabu, Amy Pavel. arXiv | 2024 | arXiv:2409.03054 | new |
| 17 | [Captioning Images Taken by People Who Are Blind](https://arxiv.org/abs/2002.08565). Danna Gurari, Yinan Zhao, Meng Zhang et al.. arXiv | 2020 | arXiv:2002.08565 | new |

### Charts and diagrams: alt text, benchmarks and question answering (R1, R2)

| # | Paper | Year | ID | Status |
|---|---|---|---|---|
| 18 | [Accessible Visualization via Natural Language Descriptions: A Four-Level Model of Semantic Content](https://doi.org/10.1109/TVCG.2021.3114770). Lundgard, Satyanarayan. IEEE Transactions on Visualization and Computer Graphics | 2022 | DOI 10.1109/TVCG.2021.3114770 | new |
| 19 | [Communicating Visualizations without Visuals: Investigation of Visualization Alternative Text for People with Visual Impairments](https://doi.org/10.1109/TVCG.2021.3114846). Jung, Mehta, Kulkarni et al.. IEEE Transactions on Visualization and Computer Graphics | 2022 | DOI 10.1109/TVCG.2021.3114846 | new |
| 20 | [Chart-Text: A Fully Automated Chart Image Descriptor](https://arxiv.org/abs/1812.10636). Abhijit Balaji, Thuvaarakkesh Ramanathan, Venkateshwarlu Sonathi et al.. arXiv | 2018 | arXiv:1812.10636 | new |
| 21 | [ChartQA: A Benchmark for Question Answering about Charts with Visual and Logical Reasoning](https://arxiv.org/abs/2203.10244). Ahmed Masry, Do Xuan Long, Jia Qing Tan et al.. arXiv | 2022 | arXiv:2203.10244 | new |
| 22 | [A Diagram Is Worth A Dozen Images](https://arxiv.org/abs/1603.07396). Aniruddha Kembhavi, Mike Salvato, Eric Kolve et al.. arXiv | 2016 | arXiv:1603.07396 | new |
| 23 | [Chart-to-Text: A Large-Scale Benchmark for Chart Summarization](https://arxiv.org/abs/2203.06486). Shankar Kantharaj, Rixie Tiffany Ko Leong, Xiang Lin et al.. arXiv | 2022 | arXiv:2203.06486 | new |
| 24 | [VisText: A Benchmark for Semantically Rich Chart Captioning](https://arxiv.org/abs/2307.05356). Benny J. Tang, Angie Boggust, Arvind Satyanarayan et al.. arXiv | 2023 | arXiv:2307.05356 | new |
| 25 | [SciCap: Generating Captions for Scientific Figures](https://arxiv.org/abs/2110.11624). Ting-Yao Hsu, C. Lee Giles, Ting-Hao 'Kenneth' Huang et al.. arXiv | 2021 | arXiv:2110.11624 | new |
| 26 | [MathVista: Evaluating Mathematical Reasoning of Foundation Models in Visual Contexts](https://arxiv.org/abs/2310.02255). Pan Lu, Hritik Bansal, Tony Xia et al.. arXiv | 2023 | arXiv:2310.02255 | new |
| 27 | [FigurA11y: AI Assistance for Writing Scientific Alt Text](https://doi.org/10.1145/3640543.3645212). Singh, Wang, Bragg et al.. Proceedings of the 29th International Conference on Intelligent User Interfaces | 2024 | DOI 10.1145/3640543.3645212 | new |
| 28 | [Toward supporting quality alt text in computing publications](https://doi.org/10.1145/3493612.3520449). Williams, de Greef, Harris et al.. Proceedings of the 19th International Web for All Conference | 2022 | DOI 10.1145/3493612.3520449 | new |
| 29 | [A Dataset of Alt Texts from HCI Publications: Analyses and Uses Towards Producing More Descriptive Alt Texts of Data Visualizations in Scientific Papers](https://arxiv.org/abs/2209.13718). Sanjana Chintalapati, Jonathan Bragg, Lucy Lu Wang et al.. arXiv | 2022 | arXiv:2209.13718 | new |

## Shrijana Karki: 28 papers


### Video, lectures and labs (R1)

| # | Paper | Year | ID | Status |
|---|---|---|---|---|
| 30 | [What Makes Videos Accessible to Blind and Visually Impaired People?](https://doi.org/10.1145/3411764.3445233). Liu, Carrington, Chen et al.. Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems | 2021 | DOI 10.1145/3411764.3445233 | new |
| 31 | [Rescribe](https://doi.org/10.1145/3379337.3415864). Pavel, Reyes, Bigham et al.. Proceedings of the 33rd Annual ACM Symposium on User Interface Software and Technology | 2020 | DOI 10.1145/3379337.3415864 | new |
| 32 | [Toward Automatic Audio Description Generation for Accessible Videos](https://doi.org/10.1145/3411764.3445347). Wang, Liang, Huang et al.. Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems | 2021 | DOI 10.1145/3411764.3445347 | new |
| 33 | [Say It All: Feedback for Improving Non-Visual Presentation Accessibility](https://doi.org/10.1145/3411764.3445572). Peng, Jang, Bigham et al.. Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems | 2021 | DOI 10.1145/3411764.3445572 | new |
| 34 | [AVscript: Accessible Video Editing with Audio-Visual Scripts](https://doi.org/10.1145/3544548.3581494). Huh, Yang, Peng et al.. Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems | 2023 | DOI 10.1145/3544548.3581494 | new |
| 35 | [Human-in-the-Loop Machine Learning to Increase Video Accessibility for Visually Impaired and Blind Users](https://doi.org/10.1145/3357236.3395433). Yuksel, Fazli, Mathur et al.. Proceedings of the 2020 ACM Designing Interactive Systems Conference | 2020 | DOI 10.1145/3357236.3395433 | new |
| 36 | [The Efficacy of Collaborative Authoring of Video Scene Descriptions](https://doi.org/10.1145/3441852.3471201). Natalie, Loh, Tan et al.. Proceedings of the 23rd International ACM SIGACCESS Conference on Computers and Accessibility | 2021 | DOI 10.1145/3441852.3471201 | new |
| 37 | [Using Adaptive Tools and Techniques To Teach a Class of Students Who Are Blind or Low-Vision](https://doi.org/10.1021/ed086p587). Supalo, Mallouk, Amorosi et al.. Journal of Chemical Education | 2009 | DOI 10.1021/ed086p587 | new |
| 38 | [Techniques To Enhance Instructors' Teaching Effectiveness with Chemistry Students Who Are Blind or Visually Impaired](https://doi.org/10.1021/ed082p1513). Supalo. Journal of Chemical Education | 2005 | DOI 10.1021/ed082p1513 | new |

### Blind students and blind people in computing (problem)

| # | Paper | Year | ID | Status |
|---|---|---|---|---|
| 39 | [Experiences of visually impaired students in higher education: bodily perspectives on inclusive education](https://doi.org/10.1080/09687599.2016.1158092). Lourens, Swartz. Disability & Society | 2016 | DOI 10.1080/09687599.2016.1158092 | new |
| 40 | [In the shadow of misperception](https://doi.org/10.1145/1978942.1979044). Shinohara, Wobbrock. Proceedings of the SIGCHI Conference on Human Factors in Computing Systems | 2011 | DOI 10.1145/1978942.1979044 | new |
| 41 | [Accessible Web Development](https://doi.org/10.1145/3458024). Ferrari, Hurst. ACM Transactions on Accessible Computing | 2021 | DOI 10.1145/3458024 | new |
| 42 | [StructJumper](https://doi.org/10.1145/2702123.2702589). Baker, Milne, Ladner et al.. Proceedings of the 33rd Annual ACM Conference on Human Factors in Computing Systems | 2015 | DOI 10.1145/2702123.2702589 | new |
| 43 | [An exploratory study of blind software developers](https://doi.org/10.1109/VLHCC.2012.6344485). Mealin, Murphy-Hill. 2012 IEEE Symposium on Visual Languages and Human-Centric Computing (VL/HCC) | 2012 | DOI 10.1109/VLHCC.2012.6344485 | new |

### Studies of blind students' experiences, already in our reading list (reused, ERIC or thesis links, not DOIs)

| # | Paper | Year | ID | Status |
|---|---|---|---|---|
| 44 | [Access to Academic Materials for Post-Secondary Students with Print Disabilities, NEADS final report](https://neads.ca/en/about/projects/atam/executive_summary.php) | 2005 | link only | reused |
| 45 | [A narrative inquiry into the experiences of university students with visual impairments, Ostrowski, MA thesis, University of Calgary](https://ucalgary.ca/news/conversations-accessible-education) | 2016 | link only | reused |
| 46 | ["Everyone Is Normal, and Everyone Has a Disability": Narratives of University Students with Visual Impairment, Almog, Social Inclusion](https://cogitatiopress.com/socialinclusion/article/view/1697) | 2018 | link only | reused |
| 47 | [The experiences of young people with vision impairment making the transition into Higher Education, Hewett, PhD thesis, Birmingham](https://etheses.bham.ac.uk/id/eprint/10219) | 2020 | link only | reused |
| 48 | [Experiences of Students with Visual Impairments in Higher Education: Barriers and Facilitators, Firat, British Journal of Special Education](https://eric.ed.gov/?id=EJ1311659) | 2021 | link only | reused |
| 49 | [Experiences of Visually Impaired Students in Community College Math Courses, Swan, dissertation](https://eric.ed.gov/?id=ED577960) | 2017 | link only | reused |
| 50 | [Accessibility Challenges of Online Learning ... Visually Impaired Undergraduate/Graduate Students, Riley-Ancar, dissertation](https://eric.ed.gov/?id=ED648895) | 2022 | link only | reused |
| 51 | [Digital Classrooms: A Multiple Case Study of Four Visually Impaired College Students, Malone, dissertation](https://eric.ed.gov/?id=ED579435) | 2017 | link only | reused |
| 52 | [Barriers and Enablers for Visually Impaired Students at a UK Higher Education Institution, Bishop and Rhind, British Journal of Visual Impairment](https://eric.ed.gov/?id=EJ938451) | 2011 | link only | reused |
| 53 | [Academic and Social Integration of Students Who Are Blind and Visually Impaired Attending a Saudi Arabian University, Ajaj, dissertation](https://eric.ed.gov/?id=ED648664) | 2022 | link only | reused |
| 54 | [Barriers to Effective Learning for Students with Visual Impairments at an Inclusive-Education University in Nigeria, Nwosu et al., British Journal of Special Education](https://eric.ed.gov/?id=EJ1454285) | 2024 | link only | reused |
| 55 | [The Impact of Transition Services in Facilitating College Degree Completion for Students with Visual Impairments, Mask and DePountis, JPED](https://eric.ed.gov/?id=EJ1182379) | 2018 | link only | reused |
| 56 | [Minkara team paper on blind STEM educators (PubMed Central)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8169403) | year: check on page | link only | reused |
| 57 | [Understanding the Practice, Perception, and Challenge of Blind or Low Vision Students Learning through Accessible Technologies in Non-Inclusive 'Blind Colleges'](https://arxiv.org/abs/2501.07736). Xiuqi Tommy Zhu, Ziyue Qiu, Ye Wei et al.. arXiv | 2025 | arXiv:2501.07736 | reused |

## Aakriti Mainali: 30 papers


### Accessible math: MathML, speech, OCR to LaTeX (R1, R3)

| # | Paper | Year | ID | Status |
|---|---|---|---|---|
| 58 | [MathPlayer](https://doi.org/10.1145/1090785.1090831). Soiffer. Proceedings of the 7th international ACM SIGACCESS conference on Computers and accessibility | 2005 | DOI 10.1145/1090785.1090831 | new |
| 59 | [Towards making mathematics a first class citizen in general screen readers](https://doi.org/10.1145/2596695.2596700). Sorge, Chen, Raman et al.. Proceedings of the 11th Web for All Conference | 2014 | DOI 10.1145/2596695.2596700 | new |
| 60 | [Spoken Mathematics Using Prosody, Earcons and Spearcons](https://doi.org/10.1007/978-3-642-14100-3_61). Bates, Fitzpatrick. Lecture Notes in Computer Science | 2010 | DOI 10.1007/978-3-642-14100-3_61 | new |
| 61 | [Access to Mathematics for Visually Disabled Students Through Multimodal Interaction](https://doi.org/10.1207/s15327051hci1201&2_3). Stevens, Edwards, Harling et al.. Human-Computer Interaction | 1997 | DOI 10.1207/s15327051hci1201&2_3 | new |
| 62 | [Nougat: Neural Optical Understanding for Academic Documents](https://arxiv.org/abs/2308.13418). Lukas Blecher, Guillem Cucurull, Thomas Scialom et al.. arXiv | 2023 | arXiv:2308.13418 | new |
| 63 | [Image-to-Markup Generation with Coarse-to-Fine Attention](https://arxiv.org/abs/1609.04938). Yuntian Deng, Anssi Kanervisto, Jeffrey Ling et al.. arXiv | 2016 | arXiv:1609.04938 | new |
| 64 | [Evaluation of the Effectiveness of a Tablet Computer Application (App) in Helping Students with Visual Impairments Solve Mathematics Problems](https://doi.org/10.1177/0145482X1811200102). Beal, Rosenblum. Journal of Visual Impairment & Blindness | 2018 | DOI 10.1177/0145482X1811200102 | new |
| 65 | [An Examination of 40 Years of Mathematics Education among Norwegian Braille-Reading Students](https://doi.org/10.1177/0145482X1210600204). Klingenberg, Fosse, Augestad et al.. Journal of Visual Impairment & Blindness | 2012 | DOI 10.1177/0145482X1210600204 | new |

### Braille: math codes, translation, refreshable and multiline displays (R3)

| # | Paper | Year | ID | Status |
|---|---|---|---|---|
| 66 | [Canonical MathML to Simplify Conversion of MathML to Braille Mathematical Notations](https://doi.org/10.1007/11788713_172). Archambault, Moço. Lecture Notes in Computer Science | 2006 | DOI 10.1007/11788713_172 | new |
| 67 | [SBT: A Translator from Spanish Mathematical Braille to MathML](https://doi.org/10.1007/11788713_174). Alonso, Fuertes, González et al.. Lecture Notes in Computer Science | 2006 | DOI 10.1007/11788713_174 | new |
| 68 | [math2braille: Opening Access to Mathematics](https://doi.org/10.1007/978-3-540-27817-7_100). Crombie, Lenoir, McKenzie et al.. Lecture Notes in Computer Science | 2004 | DOI 10.1007/978-3-540-27817-7_100 | new |
| 69 | [Refreshing Refreshable Braille Displays](https://doi.org/10.1109/TOH.2015.2423492). Russomanno, O'Modhrain, Gillespie et al.. IEEE Transactions on Haptics | 2015 | DOI 10.1109/TOH.2015.2423492 | new |
| 70 | [Designing Media for Visually-Impaired Users of Refreshable Touch Displays: Possibilities and Pitfalls](https://doi.org/10.1109/TOH.2015.2466231). O'Modhrain, Giudice, Gardner et al.. IEEE Transactions on Haptics | 2015 | DOI 10.1109/TOH.2015.2466231 | new |
| 71 | [The Impact of Braille Reading Skills on Employment, Income, Education, and Reading Habits](https://doi.org/10.1177/0145482X9609000311). Ryles. Journal of Visual Impairment & Blindness | 1996 | DOI 10.1177/0145482X9609000311 | new |
| 72 | [Preferences and Opinions of Braille Users on the Development of a Multiline Braille Display](https://doi.org/10.5241/15-11). Martinez, Kamei-Hannan. Journal of Blindness Innovation and Research | 2025 | DOI 10.5241/15-11 | new |
| 73 | [Pixelated Interactions: Exploring Pixel Art for Graphical Primitives on a Tactile Display](https://arxiv.org/abs/2305.19444). Tigmanshu Bhatnagar, Vikas Upadhyay, Anchal Sharma et al.. arXiv | 2023 | arXiv:2305.19444 | new |
| 74 | [Refreshable Tactile Displays for Accessible Data Visualisation](https://arxiv.org/abs/2401.15836). Leona Holloway, Peter Cracknell, Kate Stephens et al.. arXiv | 2024 | arXiv:2401.15836 | new |
| 75 | [Braille and Tactile Graphics: Youths with Visual Impairments Share Their Experiences](https://doi.org/10.1177/0145482X1510900302). Rosenblum, Herzberg. Journal of Visual Impairment & Blindness | 2015 | DOI 10.1177/0145482X1510900302 | new |

### Tactile graphics (R1, R3)

| # | Paper | Year | ID | Status |
|---|---|---|---|---|
| 76 | [Automating tactile graphics translation](https://doi.org/10.1145/1090785.1090814). Ladner, Ivory, Rao et al.. Proceedings of the 7th international ACM SIGACCESS conference on Computers and accessibility | 2005 | DOI 10.1145/1090785.1090814 | new |
| 77 | [Automated tactile graphics translation](https://doi.org/10.1145/1296843.1296858). Jayant, Renzelmann, Wen et al.. Proceedings of the 9th international ACM SIGACCESS conference on Computers and accessibility | 2007 | DOI 10.1145/1296843.1296858 | new |
| 78 | [A Systematic Literature Review on the Automatic Creation of Tactile Graphics for the Blind and Visually Impaired](https://doi.org/10.3390/pr9101726). Mukhiddinov, Kim. Processes | 2021 | DOI 10.3390/pr9101726 | new |
| 79 | [Consistency of a Tactile Pattern Set](https://doi.org/10.1145/3053723). Prescher, Bornschein, Weber et al.. ACM Transactions on Accessible Computing | 2017 | DOI 10.1145/3053723 | new |
| 80 | [Collaborative Creation of Digital Tactile Graphics](https://doi.org/10.1145/2700648.2809869). Bornschein, Prescher, Weber et al.. Proceedings of the 17th International ACM SIGACCESS Conference on Computers & Accessibility - ASSETS '15 | 2015 | DOI 10.1145/2700648.2809869 | new |
| 81 | [Analysis of Tactile Chart Design](https://doi.org/10.1145/3056540.3064955). Engel, Weber. Proceedings of the 10th International Conference on PErvasive Technologies Related to Assistive Environments | 2017 | DOI 10.1145/3056540.3064955 | new |
| 82 | [VizTouch](https://doi.org/10.1145/2148131.2148160). Brown, Hurst. Proceedings of the Sixth International Conference on Tangible, Embedded and Embodied Interaction | 2012 | DOI 10.1145/2148131.2148160 | new |
| 83 | [GraVVITAS: Generic Multi-touch Presentation of Accessible Graphics](https://doi.org/10.1007/978-3-642-23774-4_5). Goncu, Marriott. Lecture Notes in Computer Science | 2011 | DOI 10.1007/978-3-642-23774-4_5 | new |
| 84 | [Accessible Maps for the Blind](https://doi.org/10.1145/3173574.3173772). Holloway, Marriott, Butler et al.. Proceedings of the 2018 CHI Conference on Human Factors in Computing Systems | 2018 | DOI 10.1145/3173574.3173772 | new |
| 85 | [Tickers and Talker](https://doi.org/10.1145/2858036.2858507). Shi, Zelzer, Feng et al.. Proceedings of the 2016 CHI Conference on Human Factors in Computing Systems | 2016 | DOI 10.1145/2858036.2858507 | new |
| 86 | [LucentMaps](https://doi.org/10.1145/2982142.2982163). Götzelmann. Proceedings of the 18th International ACM SIGACCESS Conference on Computers and Accessibility | 2016 | DOI 10.1145/2982142.2982163 | new |
| 87 | [Quality, Importance, and Instruction: The Perspectives of Teachers of Students with Visual Impairments on Graphics Use by Students](https://doi.org/10.1177/0145482X1410800102). Zebehazy, Wilton. Journal of Visual Impairment & Blindness | 2014 | DOI 10.1177/0145482X1410800102 | new |

## Khemraj Adhikari: 29 papers


### Diagrams for screen reader users (reused)

| # | Paper | Year | ID | Status |
|---|---|---|---|---|
| 88 | [TADA: Making Node-link Diagrams Accessible to Blind and Low-Vision People](https://arxiv.org/abs/2311.04502). Yichun Zhao, Miguel A. Nacenta, Mahadeo A. Sukhai et al.. arXiv | 2023 | arXiv:2311.04502 | reused |

### Conversational and question-answering systems for blind users (R2)

| # | Paper | Year | ID | Status |
|---|---|---|---|---|
| 89 | [VizWiz Grand Challenge: Answering Visual Questions from Blind People](https://arxiv.org/abs/1802.08218). Danna Gurari, Qing Li, Abigale J. Stangl et al.. arXiv | 2018 | arXiv:1802.08218 | new |
| 90 | [VizWiz](https://doi.org/10.1145/1866029.1866080). Bigham, Jayant, Ji et al.. Proceedings of the 23nd annual ACM symposium on User interface software and technology | 2010 | DOI 10.1145/1866029.1866080 | new |
| 91 | [Toward Scalable Social Alt Text: Conversational Crowdsourcing as a Tool for Refining Vision-to-Language Technology for the Blind](https://doi.org/10.1609/hcomp.v5i1.13301). Salisbury, Kamar, Morris et al.. Proceedings of the AAAI Conference on Human Computation and Crowdsourcing | 2017 | DOI 10.1609/hcomp.v5i1.13301 | new |
| 92 | ["Siri Talks at You"](https://doi.org/10.1145/3234695.3236344). Abdolrahmani, Kuber, Branham et al.. Proceedings of the 20th International ACM SIGACCESS Conference on Computers and Accessibility | 2018 | DOI 10.1145/3234695.3236344 | new |
| 93 | ["Accessibility Came by Accident"](https://doi.org/10.1145/3173574.3174033). Pradhan, Mehta, Findlater et al.. Proceedings of the 2018 CHI Conference on Human Factors in Computing Systems | 2018 | DOI 10.1145/3173574.3174033 | new |
| 94 | [Reading Between the Guidelines](https://doi.org/10.1145/3308561.3353797). Branham, Mukkath Roy. Proceedings of the 21st International ACM SIGACCESS Conference on Computers and Accessibility | 2019 | DOI 10.1145/3308561.3353797 | new |
| 95 | [VizAbility: Enhancing Chart Accessibility with LLM-based Conversational Interaction](https://arxiv.org/abs/2310.09611). Joshua Gorniak, Yoon Kim, Donglai Wei et al.. arXiv | 2023 | arXiv:2310.09611 | new |
| 96 | [SeeChart: Enabling Accessible Visualizations Through Interactive Natural Language Interface For People with Visual Impairments](https://arxiv.org/abs/2302.07742). Md Zubair Ibne Alam, Shehnaz Islam, Enamul Hoque et al.. arXiv | 2023 | arXiv:2302.07742 | new |
| 97 | [Exploring Chart Question Answering for Blind and Low Vision Users](https://doi.org/10.1145/3544548.3581532). Kim, Srinivasan, Kim et al.. Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems | 2023 | DOI 10.1145/3544548.3581532 | new |
| 98 | [When Refreshable Tactile Displays Meet Conversational Agents: Investigating Accessible Data Presentation and Analysis with Touch and Speech](https://arxiv.org/abs/2408.04806). Samuel Reinders, Matthew Butler, Ingrid Zukerman et al.. arXiv | 2024 | arXiv:2408.04806 | new |

### Screen readers, data visualisation and the web (R1, R2)

| # | Paper | Year | ID | Status |
|---|---|---|---|---|
| 99 | [Rich Screen Reader Experiences for Accessible Data Visualization](https://doi.org/10.1111/cgf.14519). Zong, Lee, Lundgard et al.. Computer Graphics Forum | 2022 | DOI 10.1111/cgf.14519 | new |
| 100 | [Accessible Visualization: Design Space, Opportunities, and Challenges](https://doi.org/10.1111/cgf.14298). Kim, Joyner, Riegelhuth et al.. Computer Graphics Forum | 2021 | DOI 10.1111/cgf.14298 | new |
| 101 | [Understanding Screen-Reader Users’ Experiences with Online Data Visualizations](https://doi.org/10.1145/3441852.3471202). Sharif, Chintalapati, Wobbrock et al.. Proceedings of the 23rd International ACM SIGACCESS Conference on Computers and Accessibility | 2021 | DOI 10.1145/3441852.3471202 | new |
| 102 | [VoxLens: Making Online Data Visualizations Accessible with an Interactive JavaScript Plug-In](https://doi.org/10.1145/3491102.3517431). Sharif, Wang, Muongchan et al.. CHI Conference on Human Factors in Computing Systems | 2022 | DOI 10.1145/3491102.3517431 | new |
| 103 | [Umwelt: Accessible Structured Editing of Multimodal Data Representations](https://arxiv.org/abs/2403.00106). Jonathan Zong, Isabella Pedraza Pineros, Mengzhu Katie Chen et al.. arXiv | 2024 | arXiv:2403.00106 | new |
| 104 | [The Accessibility of Data Visualizations on the Web for Screen Reader Users: Practices and Experiences During COVID-19](https://doi.org/10.1145/3557899). Fan, Fay Siu, Rao et al.. ACM Transactions on Accessible Computing | 2023 | DOI 10.1145/3557899 | new |
| 105 | [What Frustrates Screen Reader Users on the Web: A Study of 100 Blind Users](https://doi.org/10.1080/10447310709336964). Lazar, Allen, Kleinman et al.. International Journal of Human-Computer Interaction | 2007 | DOI 10.1080/10447310709336964 | new |
| 106 | [The Effects of "Not Knowing What You Don't Know" on Web Accessibility for Blind Web Users](https://doi.org/10.1145/3132525.3132533). Bigham, Lin, Savage et al.. Proceedings of the 19th International ACM SIGACCESS Conference on Computers and Accessibility | 2017 | DOI 10.1145/3132525.3132533 | new |
| 107 | [Guidelines are only half of the story](https://doi.org/10.1145/2207676.2207736). Power, Freire, Petrie et al.. Proceedings of the SIGCHI Conference on Human Factors in Computing Systems | 2012 | DOI 10.1145/2207676.2207736 | new |
| 108 | [What Do We Mean by “Accessibility Research”?](https://doi.org/10.1145/3411764.3445412). Mack, McDonnell, Jain et al.. Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems | 2021 | DOI 10.1145/3411764.3445412 | new |

### Scholarly PDF and math accessibility, already in our reading list (reused)

| # | Paper | Year | ID | Status |
|---|---|---|---|---|
| 109 | [Uncovering the New Accessibility Crisis in Scholarly PDFs](https://arxiv.org/abs/2410.03022). Anukriti Kumar, Lucy Lu Wang. arXiv | 2024 | arXiv:2410.03022 | reused |
| 110 | [Improving the Accessibility of Scientific Documents: Current State, User Needs, and a System Solution to Enhance Scientific PDF Accessibility for Blind and Low Vision Users](https://arxiv.org/abs/2105.00076). Lucy Lu Wang, Isabel Cachola, Jonathan Bragg et al.. arXiv | 2021 | arXiv:2105.00076 | reused |
| 111 | [Mathematical Content Browsing for Print-disabled Readers Based on Virtual-world Exploration and Audio-visual Sensory Substitution](https://doi.org/10.1145/3584365). Kruger, De Wet, Niesler et al.. ACM Transactions on Accessible Computing | 2023 | DOI 10.1145/3584365 | reused |
| 112 | [Towards More Accessible Scientific PDFs for People with Visual Impairments: Step-by-Step PDF Remediation to Improve Tag Accuracy](https://arxiv.org/abs/2503.22216). Felix M. Schmitt-Koopmann, Elaine M. Huang, Hans-Peter Hutter et al.. arXiv | 2025 | arXiv:2503.22216 | reused |
| 113 | [Screen-Reader Based Contextual Exploration of Mathematical Formulas in Brazilian Portuguese (Access8Math-NavMatBR), Guedes et al., Journal on Interactive Systems](https://journals-sol.sbc.org.br/index.php/jis/article/view/3325) | year: check on page | link only | reused |
| 114 | [Students with disabilities in higher education: challenges and tactile solutions, Petrie, Power, Swallow, Art Libraries Journal](https://www.cambridge.org/core/journals/art-libraries-journal/article/students-with-disabilities-in-higher-education-challenges-and-tactile-solutions/7712B42AE0F5ACF880295B2099161305) | 2009 (online 2016) | link only | reused |
| 115 | [Alternate Format Production Service in Nova Scotia, Stenstrom, Collections (E-LIS)](https://eprints.rclis.org/3849/) | 2007 | link only | reused |
| 116 | [Access to Academic Materials for Post-Secondary Students with Print Disabilities: Service Provider Survey, NEADS](https://neads.ca/en/about/projects/atam/provider_details_C.php) | year not stated on page | link only | reused |

## Messages to send (copy and paste)

### To Shrijana

> Hi Shrijana, for the Dec 21 demo we need research behind each requirement. I split about 116 papers between the four of us. Your part is 28 papers on blind students' experiences, video, lectures and labs, and blind people in computing. The list is in `docs/paper-reading-division.md` in the repo, under your name. For each paper, fill the short template in that file (claim, evidence, relevance to R1/R2/R3, strength) in `research/papers/shrijana.md`, and commit it from your own GitHub account. If you only read the abstract, or cannot get access, just say so in the template. Please finish by **Saturday Dec 19, 11:59 pm**. Your section also feeds slide 2 ("Finding the problem"), so you will present that part. Thanks!

### To Aakriti

> Hi Aakriti, for the Dec 21 demo we need research behind each requirement. I split about 116 papers between the four of us. Your part is 30 papers on accessible math, braille (math codes, translation, refreshable and multiline displays) and tactile graphics. This is the research for R3 (braille), which is our least confirmed requirement, so it matters a lot. The list is in `docs/paper-reading-division.md` under your name. For each paper, fill the short template in that file in `research/papers/aakriti.md` and commit it from your own GitHub account. Say "abstract only" or "no access" when that's the case. Please finish by **Saturday Dec 19, 11:59 pm**. You'll present the requirements slide using it. Thanks!

### To Khemraj

> Hi Khemraj, for the Dec 21 demo we need research behind each requirement. I split about 116 papers between the four of us. Your part is 29 papers on conversational and question-answering systems for blind users, screen readers and data visualisation, and scholarly PDF accessibility. This backs R2 (follow-up questions). The list is in `docs/paper-reading-division.md` under your name. For each paper, fill the short template in that file in `research/papers/khemraj.md` and commit it from your own GitHub account. Say "abstract only" or "no access" when that's the case. Please finish by **Saturday Dec 19, 11:59 pm**. Thanks!

### To myself (Abhinav)

> 29 papers on AI image descriptions, accuracy and chart/diagram question answering, in `research/papers/abhinav.md`, by Saturday Dec 19. These back R1 and the AI2D/ChartQA results.

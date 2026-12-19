Prepared with Claude (AI) from abstracts and introductions; Aakriti Mainali must check each entry against the paper.

# Reading notes: Aakriti Mainali, papers #58 to #87 (30 papers)

Theme: accessible math, braille codes, translation and displays, tactile graphics (R3 and R1). List and template: `docs/paper-reading-division.md`.

How these notes were made (Dec 19, 2026):
- **#62, #63, #73, #74** were read from the PDFs in the zip (abstract, introduction, conclusion, plus the results tables for #62 and #63 and the participants section for #73). The conclusion of #63 is cut off in the PDF text, so for #63 the conclusion was not read in full.
- **20 papers** were "abstract only": the abstract came from the Crossref or OpenAlex record of the publisher abstract. No introduction or conclusion was read. Authors' institutions come from the same records.
- **6 papers (#60, #66, #67, #68, #72, #83)** have no access: the publisher pages (Springer, NFB/JBIR) refused automated access and no abstract could be retrieved. Only the title, year, venue and author names from the division list and the Crossref/OpenAlex record are filled in. Their type and strength are not rated, because rating them from the title alone would be guessing.
- Strength rule used (from the division file, with one number added): **strong** = peer-reviewed study with blind or low vision (BLV) participants and at least 10 of them; **medium** = peer-reviewed but no BLV users, fewer than 10 participants, or participant number or vision status not stated in the abstract; **weak** = preprint, position paper or opinion; **not rated** = no access.
- Nothing below is from memory. Where the abstract does not say a number, the entry says "not stated".

## Accessible math: MathML, speech, OCR to LaTeX (R1, R3)

### #58 MathPlayer (2005)
- Authors and affiliation (who): Neil Soiffer, Design Science (United States)
- Where: Proceedings of the 7th ACM SIGACCESS Conference on Computers and Accessibility (ASSETS); a 2-page paper (pp. 204-205); US-based vendor
- Link / DOI: https://doi.org/10.1145/1090785.1090831
- Type: system paper (no users)
- Participants / data: none
- Read: abstract only from publisher page
- Key findings:
  - MathPlayer is a plug-in for Microsoft Internet Explorer that renders MathML visually.
  - It has features that make math expressions accessible to people with print disabilities, and works with screen readers including JAWS and Window-Eyes.
- Relevance to us: R3 and R1; supports the idea that math needs a structured form (MathML) before it can be spoken or brailled, but the tool is a 2005 browser plug-in.
- Strength: medium

### #59 Towards making mathematics a first class citizen in general screen readers (2014)
- Authors and affiliation (who): Volker Sorge (University of Birmingham), Charles Chen, T. V. Raman, David S. D. Tseng (Google)
- Where: Proceedings of the 11th Web for All Conference (W4A); UK and US authors
- Link / DOI: https://doi.org/10.1145/2596695.2596700
- Type: system paper (no users)
- Participants / data: none stated in the abstract
- Read: abstract only from publisher page
- Key findings:
  - Speech translation of math formulas is built into ChromeVox, a general screen reader for Chrome.
  - It uses flexible speech rules and a semantically enriched representation of expressions for a more natural reading.
  - Users can explore complex formulas at different levels of granularity.
- Relevance to us: R1 and R3; supports giving math as structured, explorable content rather than a flat string. The abstract reports no test with blind users.
- Strength: medium

### #60 Spoken Mathematics Using Prosody, Earcons and Spearcons (2010)
- Authors and affiliation (who): Enda Bates, Dónal Fitzpatrick, Dublin City University
- Where: Lecture Notes in Computer Science (pp. 407-414); Ireland
- Link / DOI: https://doi.org/10.1007/978-3-642-14100-3_61
- Type: not rated (no access)
- Participants / data: not known
- Read: no access
- Key findings: not read; no abstract could be retrieved.
- Relevance to us: R1 (spoken math), from the title only; cannot say whether it supports or goes against us.
- Strength: not rated

### #61 Access to Mathematics for Visually Disabled Students Through Multimodal Interaction (1997)
- Authors and affiliation (who): Robert Stevens, Alistair Edwards, Philip Harling, University of York
- Where: Human-Computer Interaction (journal), pp. 47-92; UK
- Link / DOI: https://doi.org/10.1207/s15327051hci1201&2_3
- Type: system paper (no users stated; the abstract reports experiments but not who took part)
- Participants / data: not stated in the abstract (experiments and evaluations reported)
- Read: abstract only from publisher page
- Key findings:
  - The Mathtalk project renders algebra through non-visual modalities.
  - Adding prosody to spoken algebra, compared with the traditional method, was experimentally shown to increase recovery of algebraic structure, improve retention and reduce mental workload.
  - Structure-based browsing gave fast and accurate control over information flow; an algebra earcon conveyed the presence, location and size of constructs.
- Relevance to us: R1; supports the point that spoken math must carry structure and let the listener control the flow, which fits our Ask feature (R2).
- Strength: medium

### #62 Nougat: Neural Optical Understanding for Academic Documents (2023)
- Authors and affiliation (who): Lukas Blecher, Guillem Cucurull, Thomas Scialom, Robert Stojnic, Meta AI
- Where: arXiv preprint (cs.LG), Aug 2023; industry research lab
- Link / DOI: https://arxiv.org/abs/2308.13418
- Type: preprint
- Participants / data: none; dataset built from arXiv (7,511,745 pages), PubMed Central (536,319) and Industry Documents Library (446,777), total 8,204,754 pages
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - PDF loses semantic information, especially for mathematical expressions; line-by-line OCR such as Tesseract treats superscripts and subscripts like ordinary text.
  - Nougat is a Visual Transformer that turns an image of a page into markup; the paper reports edit distance 0.073 overall for the small model against 0.312 for GROBID.
  - Math is the weakest part: BLEU 56.0 for math against 91.0 for plain text (small model).
  - Limits stated: the model sometimes falls into repetition loops (1.5% of test pages, more out of domain); nearly all data is English; bibliography numbers are sometimes skipped or hallucinated.
- Relevance to us: R1 and R3; supports why math is hard for screen readers, and goes against trusting a model's math output without a check (our accuracy test bed). No blind users involved.
- Strength: weak

### #63 Image-to-Markup Generation with Coarse-to-Fine Attention (2016)
- Authors and affiliation (who): Yuntian Deng, Jeffrey Ling, Alexander M. Rush (Harvard University), Anssi Kanervisto (University of Eastern Finland)
- Where: arXiv v2 of the paper in Proceedings of the 34th International Conference on Machine Learning (ICML 2017), Sydney
- Link / DOI: https://arxiv.org/abs/1609.04938
- Type: benchmark/dataset
- Participants / data: none; new dataset IM2LATEX-100K (about 100,000 rendered formulas, taken from over 800,000 extracted from published articles)
- Read: abstract + introduction (+ conclusion) from PDF (conclusion text is truncated in the PDF, so only its first lines were read)
- Key findings:
  - A neural encoder-decoder converts an image of a formula to LaTeX; the full system reproduces the same image on more than 75% of real-world test examples.
  - It outperforms classical math OCR systems by a large margin on in-domain rendered data (the older INFTY system scores 15.60 exact match against 77.46 for the best model in Table 2).
  - On out-of-domain handwritten data, even a small in-domain training set gives just over 30% exact match.
  - Output is judged by rendering the LaTeX and comparing images, not by comparing strings.
- Relevance to us: R1; our test bed uses im2latex-100k equations, and the render-and-compare idea is the fix for our string rule that matched 0 of 20 (`prototypes/testbed/RESULTS.md`). Supports.
- Strength: medium

### #64 Evaluation of the Effectiveness of a Tablet Computer Application (App) in Helping Students with Visual Impairments Solve Mathematics Problems (2018)
- Authors and affiliation (who): Carole R. Beal (University of Florida), L. Penny Rosenblum (University of Arizona)
- Where: Journal of Visual Impairment & Blindness 112(1), pp. 5-19; US authors (study country not stated in the abstract)
- Link / DOI: https://doi.org/10.1177/0145482X1811200102
- Type: peer-reviewed user study
- Participants / data: 43 students who are blind or have low vision (pre-algebra), plus their teachers of students with visual impairments
- Read: abstract only from publisher page
- Key findings:
  - Students did eight alternating math units, using their usual literacy medium or an iPad app; 20% of problems included graphics such as maps, line graphs and bar graphs.
  - Students answered more problems correctly with the app, and teachers reported more motivation.
  - Students often used the app's hints after a wrong first answer; almost all print users used the built-in scratch pad.
- Relevance to us: R1; supports that digital tools with graphics help BLV students in math, but it is a closed math app, not a tool for existing course material.
- Strength: strong

### #65 An Examination of 40 Years of Mathematics Education among Norwegian Braille-Reading Students (2012)
- Authors and affiliation (who): Oliv G. Klingenberg, Liv Berit Augestad (Norwegian University of Science and Technology), Per Fosse
- Where: Journal of Visual Impairment & Blindness 106(2), pp. 93-105; Norway
- Link / DOI: https://doi.org/10.1177/0145482X1210600204
- Type: case study (retrospective, population-based records study)
- Participants / data: records of 248 braille-reading students, 1967 to 2007; no direct participants
- Read: abstract only from publisher page
- Key findings:
  - 141 of the 248 students (57%) had been taught mathematics at grade level.
  - No statistically significant association between gender, or reading medium (braille sole, primary or secondary), and math progression.
  - Students with diagnoses related to the central nervous system had a higher risk of not reaching grade level in math.
- Relevance to us: problem; shows a gap in math attainment for braille readers (43% not at grade level in Norway), which supports the need but is a different country and period.
- Strength: medium (records only, no direct contact)

## Braille: math codes, translation, refreshable and multiline displays (R3)

### #66 Canonical MathML to Simplify Conversion of MathML to Braille Mathematical Notations (2006)
- Authors and affiliation (who): Dominique Archambault, Victor Moço, Inserm (France, per Crossref/OpenAlex record)
- Where: Lecture Notes in Computer Science (pp. 1191-1198)
- Link / DOI: https://doi.org/10.1007/11788713_172
- Type: not rated (no access)
- Participants / data: not known
- Read: no access
- Key findings: not read; no abstract could be retrieved.
- Relevance to us: R3 (MathML to braille math), from the title only.
- Strength: not rated

### #67 SBT: A Translator from Spanish Mathematical Braille to MathML (2006)
- Authors and affiliation (who): Fernando Alonso, José Luis Fuertes, Ángel Lucas González, Loïc Martínez, Universidad Politécnica de Madrid
- Where: Lecture Notes in Computer Science (pp. 1207-1214); Spain
- Link / DOI: https://doi.org/10.1007/11788713_174
- Type: not rated (no access)
- Participants / data: not known
- Read: no access
- Key findings: not read; no abstract could be retrieved.
- Relevance to us: R3 (math braille translation), from the title only.
- Strength: not rated

### #68 math2braille: Opening Access to Mathematics (2004)
- Authors and affiliation (who): David Crombie, Roger Lenoir, Neil McKenzie (Dedicon), Alison Barker (University of Glasgow)
- Where: Lecture Notes in Computer Science (pp. 670-677)
- Link / DOI: https://doi.org/10.1007/978-3-540-27817-7_100
- Type: not rated (no access)
- Participants / data: not known
- Read: no access
- Key findings: not read; no abstract could be retrieved.
- Relevance to us: R3 (math to braille), from the title only.
- Strength: not rated

### #69 Refreshing Refreshable Braille Displays (2015)
- Authors and affiliation (who): Alexander Russomanno, Sile O'Modhrain, R. Brent Gillespie (University of Michigan), Matthew W. M. Rodger (Queen's University Belfast)
- Where: IEEE Transactions on Haptics 8(3), pp. 287-297; US and UK
- Link / DOI: https://doi.org/10.1109/TOH.2015.2423492
- Type: peer-reviewed user study
- Participants / data: not stated in the abstract (letter recognition task); whether participants were blind or sighted is not stated
- Read: abstract only from publisher page
- Key findings:
  - Blind readers often prefer electronic braille displays for technical texts, music and graphics, but the displays are prohibitively expensive.
  - Restricting tactile cues during braille reading led to poorer performance in a letter recognition task.
  - Lack of sliding contact between the fingertip and the surface produced more errors, and errors rose with presentation speed; single-cell displays without sliding contact are likely less effective.
- Relevance to us: R3; supports delivering braille as a full BRF file for multi-cell displays such as the Monarch rather than any single-cell approach.
- Strength: medium

### #70 Designing Media for Visually-Impaired Users of Refreshable Touch Displays: Possibilities and Pitfalls (2015)
- Authors and affiliation (who): Sile O'Modhrain (University of Michigan), Nicholas A. Giudice (University of Maine), John Addyman Gardner (Oregon State University), Gordon E. Legge (University of Minnesota)
- Where: IEEE Transactions on Haptics 8(3), pp. 248-257; US
- Link / DOI: https://doi.org/10.1109/TOH.2015.2466231
- Type: literature review
- Participants / data: none (the authors, all visually impaired researchers, present their own and others' findings)
- Read: abstract only from publisher page
- Key findings:
  - Discusses human factors in presenting maps, graphs and models, and the strengths and weaknesses of tactile, vibrotactile, haptic and multimodal methods.
  - Covers both hard-copy and technology-mediated presentation of braille and tangible graphics.
- Relevance to us: R3 and R1; background for how tactile output should be designed, with no direct test of our approach.
- Strength: medium

### #71 The Impact of Braille Reading Skills on Employment, Income, Education, and Reading Habits (1996)
- Authors and affiliation (who): R. Ryles, University of Washington
- Where: Journal of Visual Impairment & Blindness 90(3), pp. 219-226; US
- Link / DOI: https://doi.org/10.1177/0145482X9609000311
- Type: survey study (the abstract does not name the method; it compares outcomes of two groups of adults)
- Participants / data: congenitally legally blind adults who learned braille or print first; number not stated in the abstract
- Read: abstract only from publisher page
- Key findings:
  - Those who learned braille as their original reading medium had higher employment rates and educational levels.
  - They were more financially self-sufficient and spent more time reading than those who learned print.
- Relevance to us: problem and R3; supports braille output as worth providing, but it is a 1996 comparison and says nothing about slides.
- Strength: medium

### #72 Preferences and Opinions of Braille Users on the Development of a Multiline Braille Display (2025)
- Authors and affiliation (who): Jeanine Martinez, Cheryl Kamei-Hannan (affiliations not retrieved)
- Where: Journal of Blindness Innovation and Research 15(1)
- Link / DOI: https://doi.org/10.5241/15-11
- Type: not rated (no access; the title suggests a study of braille users' opinions, but the method is not known)
- Participants / data: not known
- Read: no access
- Key findings: not read; the publisher page (NFB) refused access.
- Relevance to us: R3 (multiline displays such as the Monarch), from the title only. It is the newest paper in the list and worth reading in full first.
- Strength: not rated

### #73 Pixelated Interactions: Exploring Pixel Art for Graphical Primitives on a Tactile Display (2023)
- Authors and affiliation (who): Tigmanshu Bhatnagar, Catherine Holloway, Nicolai Marquardt (University College London and Microsoft Research), Vikas Upadhyay, Anchal Sharma, PV Madhusudhan Rao (IIT Delhi), Mark Miodownik (UCL)
- Where: DIS '23 (ACM Designing Interactive Systems), Pittsburgh; arXiv copy; UK and India
- Link / DOI: https://arxiv.org/abs/2305.19444 (ACM DOI 10.1145/3563657.3596044)
- Type: peer-reviewed user study
- Participants / data: 8 visually impaired adults in India (6 male, 2 female, mean age 28.6, all braille literate; 6 congenitally blind); none had used a pin-array display before
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Eight tactile readers qualitatively evaluated Pixel Art guidelines for drawing shapes and line segments on Tacilia, a 27x27 (729) pin-array display.
  - Pixel Art shapes were clear and comprehensible to the readers; the paper reports no difficulty for rectilinear shapes.
  - Reading time was higher on the pin-array display than on a raised-line book, and the ellipse and the star took longer than other shapes.
  - Reading a shape on a pin array followed four sequential steps.
- Relevance to us: R3 and R1; supports keeping tactile images to simple shapes, but with only 8 participants and a research prototype it does not show that our output helps a student.
- Strength: medium

### #74 Refreshable Tactile Displays for Accessible Data Visualisation (2024)
- Authors and affiliation (who): Leona Holloway, Samuel Reinders, Kim Marriott, Matthew Butler (Monash University), Peter Cracknell (Quantum RLV), Kate Stephens (Blind Consumer), Melissa Fanshawe (University of Southern Queensland)
- Where: arXiv preprint (cs.HC), Jan 2024, 2 pages; Australia
- Link / DOI: https://arxiv.org/abs/2401.15836
- Type: position paper
- Participants / data: none collected; the authors give the views of four stakeholder groups (blind touch readers, vision specialist teachers, accessible format producers, assistive technology providers) from their own experience
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Refreshable tactile displays (RTDs) are expected to become affordable within about two years; promising devices (DotPad, Monarch) use between 2,400 (60x40) and 3,840 (96x40) pins.
  - A teacher says delays in producing hard-copy tactile graphics stop students from accessing information at the same time as their peers.
  - Producers say translating and simplifying a diagram for touch is the hard part; RTDs could let them check and correct work immediately.
  - The authors say RTDs are heavy and expensive, so they suit high-use fixed locations rather than use on the go.
- Relevance to us: problem and R3; supports the late-material problem (H2 in the member briefs) and the Monarch as a target device. It is opinion, not a measured study.
- Strength: weak

### #75 Braille and Tactile Graphics: Youths with Visual Impairments Share Their Experiences (2015)
- Authors and affiliation (who): L. Penny Rosenblum (University of Arizona), Tina S. Herzberg (University of South Carolina Upstate)
- Where: Journal of Visual Impairment & Blindness 109(3), pp. 173-184; US
- Link / DOI: https://doi.org/10.1177/0145482X1510900302
- Type: peer-reviewed user study (interviews and tasks with the youths)
- Participants / data: 12 youths with visual impairments in grades 6 to 12 (blind or low vision split not stated in the abstract)
- Read: abstract only from publisher page
- Key findings:
  - Almost all reported receiving braille materials and using tactile graphics in math and science classes.
  - They varied in accuracy locating information in four tactile graphics; all said a "good" tactile graphic is one with clarity of information.
  - The majority said they occasionally do not get math and science materials at the same time as peers; some completed assignments later or not at all.
  - Youths overwhelmingly asked for tactually distinctive elements in graphics.
- Relevance to us: problem and R3; supports the late-material problem and the need for clear tactile graphics.
- Strength: strong

## Tactile graphics (R1, R3)

### #76 Automating tactile graphics translation (2005)
- Authors and affiliation (who): Richard E. Ladner, Melody Y. Ivory, Rajesh P. N. Rao, Sheryl E. Burgstahler and colleagues, University of Washington
- Where: Proceedings of the 7th ACM SIGACCESS Conference on Computers and Accessibility (ASSETS), pp. 150-157; US
- Link / DOI: https://doi.org/10.1145/1090785.1090814
- Type: system paper (no users stated; the team included blind student consultants)
- Participants / data: not stated; analysis of the work practices of tactile graphics specialists
- Read: abstract only from publisher page
- Key findings:
  - Access to tactile graphics is inadequate for blind students in math, science and engineering courses.
  - The authors propose automation (image classification, segmentation, simplification, layout) in a "tactile graphics assistant" that makes specialists more efficient, with the specialist still in the loop.
- Relevance to us: R1 and R3; supports an automatic pipeline with human review, and the problem of slow tactile production.
- Strength: medium

### #77 Automated tactile graphics translation: in the field (2007)
- Authors and affiliation (who): Chandrika Jayant, Matt Renzelmann, Dana Wen, Satria Krisnandi, Richard E. Ladner, Dan Comden, University of Washington
- Where: Proceedings of the 9th ACM SIGACCESS Conference on Computers and Accessibility (ASSETS), pp. 75-82; US
- Link / DOI: https://doi.org/10.1145/1296843.1296858
- Type: case study (field experience)
- Participants / data: more than 2,300 figures from 4 textbooks; tactile graphics specialists were trained to use the tool
- Read: abstract only from publisher page
- Key findings:
  - The Tactile Graphics Assistant identifies text and replaces it with braille using machine learning, computational geometry and optimisation.
  - Translating more than 2,300 figures from 4 textbooks showed a figure can be translated in ten minutes or less of human time on average.
- Relevance to us: R1 and R3; supports automation plus human checking as practical and fast.
- Strength: medium

### #78 A Systematic Literature Review on the Automatic Creation of Tactile Graphics for the Blind and Visually Impaired (2021)
- Authors and affiliation (who): Mukhriddin Mukhiddinov, Soon-Young Kim, Gachon University (South Korea, per Crossref/OpenAlex record)
- Where: Processes (MDPI) 9(10), article 1726
- Link / DOI: https://doi.org/10.3390/pr9101726
- Type: literature review
- Participants / data: more than 250 research papers screened; the most appropriate studies from the last six years classified
- Read: abstract only from publisher page
- Key findings:
  - Reviewed solutions include static and dynamic tactile graphics generation with computer vision and AI, such as refreshable tactile displays and machine learning classifiers.
  - The price of refreshable tactile displays is still prohibitive for low- and middle-income users.
  - The lack of training datasets for the machine learning models remains a problem.
- Relevance to us: R1 and R3; a caution that hardware cost and missing datasets limit tactile output, which makes file-based output (BRF and PNG) the realistic choice for us.
- Strength: medium

### #79 Consistency of a Tactile Pattern Set (2017)
- Authors and affiliation (who): Denise Prescher, Jens Bornschein, Gerhard Weber, Technische Universität Dresden
- Where: ACM Transactions on Accessible Computing 10(2), article 7; Germany
- Link / DOI: https://doi.org/10.1145/3053723
- Type: peer-reviewed user study
- Participants / data: visually impaired and blindfolded sighted participants; numbers not stated in the abstract
- Read: abstract only from publisher page
- Key findings:
  - A tactile fill-pattern set was developed through iterative user evaluations.
  - The result is a Scalable Vector Graphics set of nine recognisable, distinctive patterns that keep their meaning across microcapsule paper, tactile matrix embossers and dynamic pin-matrix devices.
- Relevance to us: R3 and R1; supports using the same image for several output media, but a pattern set is not a slide pipeline.
- Strength: medium

### #80 Collaborative Creation of Digital Tactile Graphics (2015)
- Authors and affiliation (who): Jens Bornschein, Denise Prescher, Gerhard Weber, Technische Universität Dresden
- Where: Proceedings of ASSETS '15 (17th ACM SIGACCESS Conference), pp. 117-126; Germany
- Link / DOI: https://doi.org/10.1145/2700648.2809869
- Type: peer-reviewed user study
- Participants / data: 8 teams, each with a sighted transcriber and a blind reviewer (8 blind participants)
- Read: abstract only from publisher page
- Key findings:
  - The Tangram Workstation lets a transcriber build a tactile graphic while a blind reviewer checks it on a pin-matrix device.
  - A collaborative approach can improve quality; in most cases the blind reviewers recommended changes even to graphics prepared by professional sighted editors.
  - The blind reviewer could do simple editing tasks independently.
- Relevance to us: R3; supports having a blind person review tactile output, and goes against assuming sighted-made or automatic tactile graphics are good enough without that check.
- Strength: medium

### #81 Analysis of Tactile Chart Design (2017)
- Authors and affiliation (who): Christin Engel, Gerhard Weber, Technische Universität Dresden
- Where: Proceedings of the 10th International Conference on PErvasive Technologies Related to Assistive Environments (PETRA), pp. 197-200; Germany
- Link / DOI: https://doi.org/10.1145/3056540.3064955
- Type: case study (analysis of existing charts)
- Participants / data: 69 tactile charts (bar, line, pie, area, scatter) from publications, guidelines and transcribers' institutes; no participants
- Read: abstract only from publisher page
- Key findings:
  - Design guidelines for tactile charts are not sufficient for effective design.
  - The study looked at axes, tick marks, labels, legends and chart-element style, and derived basic design guidelines for bar charts only.
- Relevance to us: R1 and R3; shows no settled rules for tactile charts, which limits what our tactile PNG output can claim.
- Strength: medium

### #82 VizTouch (2012)
- Authors and affiliation (who): Craig Brown (George Washington University), Amy K. Hurst (University of Maryland, Baltimore County)
- Where: Proceedings of the Sixth International Conference on Tangible, Embedded and Embodied Interaction (TEI), pp. 131-138; US
- Link / DOI: https://doi.org/10.1145/2148131.2148160
- Type: system paper (with 6 low-vision participants in a user-centred design process)
- Participants / data: 6 individuals with low or limited vision
- Read: abstract only from publisher page
- Key findings:
  - Software automatically generates 3D-printed tactile visualisations of functions and data plots.
  - It was developed through a user-centred design process with six individuals with low or limited vision to judge usefulness.
- Relevance to us: R1; shows automatic tactile output for math plots is feasible, with a small sample.
- Strength: medium

### #83 GraVVITAS: Generic Multi-touch Presentation of Accessible Graphics (2011)
- Authors and affiliation (who): Cagatay Goncu, Kim Marriott, Monash University
- Where: Lecture Notes in Computer Science (pp. 30-48); Australia
- Link / DOI: https://doi.org/10.1007/978-3-642-23774-4_5
- Type: not rated (no access)
- Participants / data: not known
- Read: no access
- Key findings: not read; no abstract could be retrieved.
- Relevance to us: R1 (accessible graphics on a touch device), from the title only.
- Strength: not rated

### #84 Accessible Maps for the Blind: Comparing 3D Printed Models with Tactile Graphics (2018)
- Authors and affiliation (who): Leona M. Holloway, Kim Marriott, Matthew Butler, Monash University
- Where: Proceedings of the 2018 CHI Conference on Human Factors in Computing Systems; Australia
- Link / DOI: https://doi.org/10.1145/3173574.3173772
- Type: peer-reviewed user study
- Participants / data: 16 touch readers (people who are blind or have severe vision impairment)
- Read: abstract only from publisher page
- Key findings:
  - In a controlled study, 3D printed models were preferred over tactile graphics, enabled easier-to-understand icons, better short-term recall and easier understanding of relative height.
  - Analysis of hand movements showed new strategies for scanning the 3D model.
  - 3D printed maps can be extended with interactive audio labels in place of braille labels.
- Relevance to us: R1; mild point against plain 2D tactile images as the best format for maps, though our output is slides, not maps.
- Strength: strong

### #85 Tickers and Talker: An Accessible Labeling Toolkit for 3D Printed Models (2016)
- Authors and affiliation (who): Lei Shi, Idan Zelzer (Cornell Tech), Catherine Feng (University of Washington), Shiri Azenkot (Cornell Tech)
- Where: Proceedings of the 2016 CHI Conference on Human Factors in Computing Systems, pp. 4896-4907; US
- Link / DOI: https://doi.org/10.1145/2858036.2858507
- Type: peer-reviewed user study (a toolkit evaluated with users)
- Participants / data: 9 blind participants, 3 models
- Read: abstract only from publisher page
- Key findings:
  - Tickers (small 3D printed percussion instruments) and Talker (a sound classifier) let users strum a part of a 3D model to hear an audio label.
  - The toolkit reached 93% accuracy across all participants and models.
- Relevance to us: R1; low relevance (3D models, not slides); it shows audio labels on tactile objects work.
- Strength: medium

### #86 LucentMaps: 3D Printed Audiovisual Tactile Maps for Blind and Visually Impaired People (2016)
- Authors and affiliation (who): Timo Götzelmann (affiliation not stated in the record)
- Where: Proceedings of the 18th International ACM SIGACCESS Conference on Computers and Accessibility (ASSETS), pp. 81-90
- Link / DOI: https://doi.org/10.1145/2982142.2982163
- Type: system paper (with a user study; participant details not stated in the abstract)
- Participants / data: not stated in the abstract
- Read: abstract only from publisher page
- Key findings:
  - 3D printed tactile maps with conductive elements are recognised by a single touch on a tablet or phone, giving audio and visual feedback that also serves people with low vision.
  - The author proposes an interaction concept, checks feasibility and tests it in a user study.
- Relevance to us: R1; low relevance (maps).
- Strength: medium

### #87 Quality, Importance, and Instruction: The Perspectives of Teachers of Students with Visual Impairments on Graphics Use by Students (2014)
- Authors and affiliation (who): Kim T. Zebehazy, Adam P. Wilton, University of British Columbia
- Where: Journal of Visual Impairment & Blindness 108(1), pp. 5-16; Canada and United States (teachers surveyed in both)
- Link / DOI: https://doi.org/10.1177/0145482X1410800102
- Type: survey study
- Participants / data: teachers of students with visual impairments in Canada and the US (an electronic survey; number not stated in the abstract); the participants are teachers, not students
- Read: abstract only from publisher page
- Key findings:
  - Teachers valued graphics (tactile and print) and the need to teach their use.
  - Fewer than 50% felt graphics were appropriately adapted on large-scale assessments, that mainstream classes gave enough instruction on graphics, or that there was enough instructional time.
  - Findings point to a need for effective teaching strategies for tactile and print graphics, including for students with low vision.
- Relevance to us: problem and R1; supports that graphics are poorly served in Canadian and US schools (teacher view, not student view).
- Strength: medium

## Summary

### Counts by type
| Type | Papers | Numbers |
|---|---|---|
| peer-reviewed user study | 8 | #64, #69, #73, #75, #79, #80, #84, #85 |
| system paper | 6 | #58, #59, #61, #76, #82, #86 |
| case study | 3 | #65, #77, #81 |
| survey study | 2 | #71, #87 |
| literature review | 2 | #70, #78 |
| preprint | 1 | #62 |
| benchmark/dataset | 1 | #63 |
| position paper | 1 | #74 |
| not rated (no access) | 6 | #60, #66, #67, #68, #72, #83 |
| interview study, thesis | 0 | none |
| **Total** | **30** | |

### Counts by read level
| Read | Papers |
|---|---|
| abstract + introduction (+ conclusion) from PDF | 4 (#62, #63, #73, #74) |
| abstract only from publisher page | 20 |
| no access | 6 (#60, #66, #67, #68, #72, #83) |

### Counts by strength
| Strength | Papers | Numbers |
|---|---|---|
| strong | 3 | #64, #75, #84 |
| medium | 19 | #58, #59, #61, #63, #65, #69, #70, #71, #73, #76, #77, #78, #79, #80, #81, #82, #85, #86, #87 |
| weak | 2 | #62, #74 |
| not rated | 6 | #60, #66, #67, #68, #72, #83 |

### Counts by relevance (one main requirement per paper; many touch two)
| Relevance | Papers | Numbers |
|---|---|---|
| R1 | 10 | #59, #61, #63, #64, #76, #77, #82, #84, #85, #86 |
| R3 | 9 | #58, #62, #69, #70, #73, #78, #79, #80, #81 |
| problem | 5 | #65, #71, #74, #75, #87 |
| R2 | 0 | none (no paper in this theme is about follow-up questions) |
| not rated (title only) | 6 | #60, #66, #67, #68, #72, #83 |

Participants across the user, survey and case studies (where the abstract gives a number): 43 students (#64), 12 youths (#75), 16 touch readers (#84), 9 blind participants (#85), 8 adults (#73), 8 blind reviewers (#80) and 6 low-vision participants (#82, system paper), so **102 blind or low vision participants over 7 papers**. In addition there are 8 sighted transcribers in #80 and the records of 248 braille-reading students in #65. Four studies (#69, #71, #79, #87) do not state a number in the abstract. Most do not split blind from low vision.

### What my reading established for the project
1. **Math is the weak spot for AI reading of documents.** Nougat's math BLEU is 56.0 against 91.0 for plain text (#62), and older math OCR systems are far behind newer ones (#63). This supports checking math output instead of trusting it, and goes against assuming equations come out right.
2. **Spoken and braille math both need structure, not flat text.** MathML-based tools (#58, #59) and prosody and structure browsing (#61) all rely on keeping the expression's structure. This supports our decision to treat equations as their own item in the test bed.
3. **Rendering and comparing is the better way to check formula output.** #63 judges LaTeX by rendering it and comparing images. Our string rule matched 0 of 20 equations, so this is the v2 fix in `prototypes/testbed/RESULTS.md`.
4. **Late or missing accessible material is a recurring problem.** Youths report not getting math and science materials at the same time as peers (#75), a teacher in #74 says the same, teachers say instruction and adaptation of graphics are lacking (#87), and 43% of Norwegian braille readers were not at grade level in math (#65). This supports the problem statement.
5. **Automation works best with a human in the loop.** The tactile graphics assistant cut human time to about ten minutes a figure over 2,300 figures (#76, #77), and blind reviewers still changed graphics made by professional sighted editors (#80). This supports adding review and goes against promising fully automatic tactile output.
6. **Braille display hardware is costly and limited.** Single-cell displays without sliding contact do worse (#69), displays are heavy and expensive (#74, #78), and braille-hardware use was low in the AFB survey in our week 4 notes. This supports delivering a standard BRF file for the Monarch and other multi-cell devices, and goes against assuming students will have the hardware.
7. **Evidence against us.** None of the 24 papers read tests an AI describing lecture slides, and the strongest tactile evidence (#73, #84) used 8 and 16 participants on shapes and maps, not on course material. 3D models were preferred over tactile graphics for maps (#84), a mild point against plain flat tactile PNGs as the best format. No paper read shows that our BRF and tactile output helps a student.
8. **Gaps.** The six unread papers include the newest one on multiline braille display preferences (#72) and three on math-to-braille translation (#66, #67, #68), which are the closest to R3. These need full text through the Leddy Library before the requirements slide claims anything about R3.

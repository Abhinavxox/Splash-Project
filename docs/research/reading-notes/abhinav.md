# Reading notes: Abhinav Pandey (papers #1 to #29)

Prepared with Claude (AI) from abstracts and introductions; Abhinav Pandey must check each entry against the paper.

Themes: AI image descriptions and their accuracy (#1 to #17); chart and diagram description and question answering (#18 to #29). Requirements: R1 (understand any visual material), R2 (follow-up questions). List and template: `docs/paper-reading-division.md`.

How these notes were made:
- **Read: abstract + introduction (+ conclusion) from PDF** means the text of the first three pages and the conclusion was read from the PDF in the zip (15 papers: #8, #12 to #17, #20 to #26, #29).
- **Read: abstract only** means the paper was paywalled. The abstract was taken from the Semantic Scholar and OpenAlex records of the publisher abstract (14 papers). Authors come from the same records. The affiliation is not in an abstract, so it is not given. Nothing else was filled in.
- No paper is "no access". The PDF folder note `00_NOT_DOWNLOADED_open_these_links.txt` lists the 14 paywalled ones.
- Numbers below are the ones the abstract, introduction or conclusion states. Where a participant count comes from a Methods section it is marked "(Methods)".
- "Venue" for arXiv versions says arXiv only when the PDF I read shows no journal or conference.

---

## Theme A: AI descriptions of images and their accuracy (R1)

### #1 Going Beyond One-Size-Fits-All Image Descriptions to Satisfy the Information Wants of People Who are Blind or Have Low Vision (2021)
- Authors and affiliation (who): Abigale Stangl, Nitin Verma, Kenneth R. Fleischmann, M. Morris, D. Gurari. Affiliation not stated in the abstract.
- Where: ACM SIGACCESS Conference on Computers and Accessibility (ASSETS 2021). Country of study not stated in the abstract.
- Link / DOI: https://doi.org/10.1145/3441852.3471233
- Type: interview study
- Participants / data: 28 BLV people (interviews). The #2 abstract also reports 28 BLV people; it may be the same group.
- Read: abstract only from publisher page
- Key findings:
  - No earlier work looked at how a description should change by scenario (information goal plus the source where the image is found).
  - They interviewed 28 BLV people to learn how the scenario changes what content a description should hold.
  - Result is a base for moving from one-size-fits-all descriptions to context-aware ones, and for "minimum viable descriptions" across many scenarios.
- Relevance to us: R1. Partly AGAINST our current design: our describe prompt is one fixed prompt (frozen for the benchmark), while this paper says descriptions should change with the user's goal; the lecture-slide scenario is not one of its studied scenarios in the abstract.
- Strength: strong

### #2 "Person, Shoes, Tree. Is the Person Naked?" What People with Vision Impairments Want in Image Descriptions (2020)
- Authors and affiliation (who): Abigale Stangl, M. Morris, D. Gurari (as listed in the record). Affiliation not stated in the abstract.
- Where: ACM CHI 2020.
- Link / DOI: https://doi.org/10.1145/3313831.3376404
- Type: interview study (the abstract calls it a qualitative study)
- Participants / data: 28 BLV people.
- Read: abstract only from publisher page
- Key findings:
  - Qualitative study of 28 BLV people's experiences with descriptions of images on news, social networking, e-commerce, employment, dating, productivity apps and e-publications.
  - Preferences vary with the source where the image is found and the surrounding context.
  - Gives recommendations for next-generation image description technology.
- Relevance to us: R1. Supports describing a slide with its context; the list of sources does not include lecture slides, so it shows the need but not our case.
- Strength: strong

### #3 Understanding Blind People's Experiences with Computer-Generated Captions of Social Media Images (2017)
- Authors and affiliation (who): Haley MacLeod, Cynthia L. Bennett, Meredith Ringel Morris, Edward B. Cutrell. Affiliation not stated in the abstract.
- Where: ACM CHI 2017.
- Link / DOI: https://doi.org/10.1145/3025453.3025814
- Type: peer-reviewed user study (contextual inquiry plus online experiment)
- Participants / data: 6 blind or visually impaired people (contextual inquiry) and 100 blind or visually impaired people (online experiment).
- Read: abstract only from publisher page
- Key findings:
  - Blind people placed a lot of trust in automatic captions and filled in details to resolve a caption that did not match the image's context.
  - Captions that stressed the probability of error, rather than correctness, led people to blame the caption instead of missing details (n=100).
  - The authors argue for encouraging appropriate skepticism, not trust.
- Relevance to us: problem. Supports our accuracy badge and separate checker; it also warns that users over-trust AI text, which is a risk for Lectern.
- Strength: strong

### #4 Automatic Alt-text: Computer-generated Image Descriptions for Blind Users on a Social Network Service (2017)
- Authors and affiliation (who): Shao-Mei Wu, Jeffrey Wieland, Omid Farivar, Julie Schiller. Affiliation not stated in the abstract (the system ran on Facebook).
- Where: ACM CSCW 2017.
- Link / DOI: https://doi.org/10.1145/2998181.2998364
- Type: peer-reviewed user study (system design, lab studies and a field study)
- Participants / data: lab participants (number not in the abstract); a two-week field study with 9K VoiceOver users on the Facebook iOS app, split into control and test groups.
- Read: abstract only from publisher page
- Key findings:
  - Automatic alt-text identifies faces, objects and themes in photos for screen reader users.
  - The test group said photos were easier to interpret and more engaging, and found Facebook more useful.
  - The authors also report challenges in designing automated assistive technology in a social network setting.
- Relevance to us: R1. Shows computer-generated descriptions help real screen reader users at large scale; it describes photos, not lecture slides.
- Strength: strong

### #5 Twitter A11y: A Browser Extension to Make Twitter Images Accessible (2020)
- Authors and affiliation (who): Cole Gleason, Amy Pavel, Emma McCamey, Christina Low, Patrick Carrington, Kris M. Kitani, J. Bigham. Affiliation not stated in the abstract.
- Where: ACM CHI 2020.
- Link / DOI: https://doi.org/10.1145/3313831.3376728
- Type: peer-reviewed user study (system with a field deployment)
- Participants / data: timelines of 50 self-identified blind Twitter users evaluated; 10 participants with visual impairments used the tool for one week.
- Read: abstract only from publisher page
- Key findings:
  - Only 0.1% of Twitter images carry user-written alt text.
  - Six strategies raised alt-text coverage from 7.6% to 78.5% before crowdsourcing the rest; an estimated 57.5% of returned descriptions were high quality.
  - 10 participants with visual impairments used it for a week.
- Relevance to us: R1. Shows that missing alt text is the normal case, which supports the need for generated descriptions; also shows a good share of automatic text is still not high quality.
- Strength: strong

### #6 Caption Crawler: Enabling Reusable Alternative Text Descriptions using Reverse Image Search (2018)
- Authors and affiliation (who): Darren Guinness, Edward B. Cutrell, Meredith Ringel Morris. Affiliation not stated in the abstract.
- Where: ACM CHI 2018.
- Link / DOI: https://doi.org/10.1145/3173574.3174092
- Type: peer-reviewed user study (system evaluation plus a user study)
- Participants / data: 481 websites for coverage and latency; blind and sighted raters of output quality (number not in the abstract); 14 screen reader users in a user study.
- Read: abstract only from publisher page
- Key findings:
  - Uses reverse image search to find existing captions on the web and give them to the screen reader.
  - Reports caption coverage and latency on 481 popular websites.
  - 14 screen reader users tried it for personal browsing.
- Relevance to us: R1. Related approach for missing alt text; it reuses existing text and cannot describe a new lecture figure, so it does not replace what we build.
- Strength: strong

### #7 ImageExplorer: Multi-Layered Touch Exploration to Encourage Skepticism Towards Imperfect AI-Generated Image Captions (2022)
- Authors and affiliation (who): Jaewook Lee, Jaylin Herskovitz, Yi-Hao Peng, An-Hong Guo (as listed in the record; may be incomplete). Affiliation not stated in the abstract.
- Where: ACM CHI 2022.
- Link / DOI: https://doi.org/10.1145/3491102.3501966
- Type: peer-reviewed user study
- Participants / data: 12 blind participants.
- Read: abstract only from publisher page
- Key findings:
  - AI captions often miss crucial details or are wrong, and users may still trust them.
  - ImageExplorer lets users explore spatial layout and information layers; it was compared with Facebook (text) and Seeing AI (touch).
  - Exploration generally encouraged skepticism; many preferred ImageExplorer, and Facebook for its summary and ease of use.
- Relevance to us: problem. Supports showing users how reliable a description is; our accuracy badge is a lighter version of the same idea.
- Strength: strong

### #8 Investigating Use Cases of AI-Powered Scene Description Applications for Blind and Low Vision People (2024)
- Authors and affiliation (who): Ricardo Gonzalez and Jazmin Collins (equal contribution), Cynthia Bennett, Shiri Azenkot. Cornell Tech, New York; Cynthia Bennett at Google.
- Where: ACM CHI 2024 (Honolulu); the PDF read is the arXiv version v2 of March 2025. Study context: USA (New York affiliations; country of participants not stated).
- Link / DOI: https://doi.org/10.1145/3613904.3642211 (arXiv:2403.15604)
- Type: peer-reviewed user study (diary study with follow-up interviews)
- Participants / data: 16 BLV participants, two weeks, an AI description app built for the study.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Common goals: identifying objects and their visual features, understanding surroundings, reading text; also surprising ones such as avoiding disgusting or dangerous objects.
  - Mean satisfaction 2.76 out of 5 (SD 1.49) and mean trust 2.43 out of 4 (SD 1.16): descriptions still need significant improvement.
  - Satisfaction and trust did not always match accuracy, because users could infer information from partly correct descriptions.
- Relevance to us: R1 and problem. Supports our worry that AI descriptions are not trusted enough; it studies everyday photos, not lecture slides.
- Strength: strong

### #9 "It's Complicated": Negotiating Accessibility and (Mis)Representation in Image Descriptions of Race, Gender, and Disability (2021)
- Authors and affiliation (who): Cynthia L. Bennett, Cole Gleason, M. Scheuerman, J. Bigham, An-Hong Guo, Alexandra To. Affiliation not stated in the abstract.
- Where: ACM CHI 2021.
- Link / DOI: https://doi.org/10.1145/3411764.3445498
- Type: interview study
- Participants / data: screen reader users who are also Black, Indigenous, People of Color, non-binary and/or transgender; number not in the abstract.
- Read: abstract only from publisher page
- Key findings:
  - Interviews on current image description practices and preferences, and on negotiating one's own and others' appearance without sight.
  - Discusses the ethics of humans and AI describing appearance that may signal race, gender or disability.
  - Warns that human and AI biases could be amplified through image descriptions.
- Relevance to us: problem. Small relevance to lecture slides (few people in them), but it is a caution if a slide shows photos of people; a point for the privacy and ethics section.
- Strength: strong

### #10 Rich Representations of Visual Content for Screen Reader Users (2018)
- Authors and affiliation (who): Meredith Ringel Morris, Jazette Johnson, Cynthia L. Bennett, Edward Cutrell. Affiliation not stated in the abstract.
- Where: ACM CHI 2018.
- Link / DOI: https://doi.org/10.1145/3173574.3173633
- Type: peer-reviewed user study (design space, prototypes and evaluation)
- Participants / data: people who are blind evaluated several prototypes; number not in the abstract.
- Read: abstract only from publisher page
- Key findings:
  - The HTML alt attribute, introduced with HTML 2.0 in 1995, has not changed in two decades.
  - The authors lay out a design space for richer representations of visual content for screen reader users.
  - They built prototypes and evaluated several new image representations with blind people.
- Relevance to us: R1 and R2. Supports going beyond one short alt text, which is what Ask and follow-up questions do.
- Strength: strong

### #11 The Effect of Computer-Generated Descriptions on Photo-Sharing Experiences of People with Visual Impairments (2017)
- Authors and affiliation (who): Yu-Hang Zhao, Shao-Mei Wu, Lindsay Reynolds, Shiri Azenkot. Affiliation not stated in the abstract.
- Where: Proceedings of the ACM on Human-Computer Interaction (CSCW 2017).
- Link / DOI: https://doi.org/10.1145/3134756
- Type: interview study (12 interviews, then a diary study)
- Participants / data: 12 visually impaired interviewees; 6 participants in a seven-day diary study.
- Read: abstract only from publisher page
- Key findings:
  - Participants used the descriptions to recall and organise their photos but hesitated to upload photos without a sighted person's input.
  - They wanted more detail about salient objects and people, and whether photos reflected their personal aesthetic.
  - The authors propose new computer vision research directions.
- Relevance to us: R1. Shows low trust in computer descriptions even when they help; small sample (6 in the diary part).
- Strength: strong

### #12 Context Matters for Image Descriptions for Accessibility: Challenges for Referenceless Evaluation Metrics (2022)
- Authors and affiliation (who): Elisa Kreiss, Cynthia Bennett, Shayan Hooshmand, Eric Zelikman, Meredith Ringel Morris, Christopher Potts. Stanford, Google Research, Columbia.
- Where: arXiv (cs.CL) v2, October 2022; the PDF I read does not show a conference name. Study done with online participants.
- Link / DOI: https://arxiv.org/abs/2205.10646
- Type: peer-reviewed user study (strength flag below: venue not shown in the PDF)
- Participants / data: 16 BLV participants (Methods; 7 totally blind, 3 nearly blind, 5 light perception only, 1 low vision) plus sighted Mechanical Turk participants (74 in one experiment, 79 in another, Methods).
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Current referenceless metrics (which need no human reference text) ignore context, but BLV users value context.
  - For both sighted and BLV participants, relevance to the context was a major driver of how they rated a description.
  - A context-aware version of CLIPScore brings the metric closer to the BLV ratings, as a proof of concept.
- Relevance to us: R1. Supports describing a slide with its place in the lecture; it also warns that automatic quality scores can mislead, so our test bed uses human answer keys.
- Strength: strong (BLV users, but I only saw the arXiv version; confirm the published venue)

### #13 Concadia: Towards Image-Based Text Generation with a Purpose (2021)
- Authors and affiliation (who): Elisa Kreiss, Fei Fang, Noah D. Goodman, Christopher Potts. Stanford University.
- Where: arXiv (cs.CL) v3, October 2022; venue not shown in the PDF.
- Link / DOI: https://arxiv.org/abs/2104.08376
- Type: benchmark/dataset
- Participants / data: Concadia, 96,918 Wikipedia images with descriptions, captions and context; also a preregistered human-subjects experiment (size not in the abstract).
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - A description replaces an image (often for accessibility); a caption adds information next to it.
  - Description generation is easier than caption generation, and adding the surrounding text helps both.
  - Captions that sit next to images with no alt text could help train description models.
- Relevance to us: R1. Supports building a description that stands in for the figure and uses the lecture text around it.
- Strength: weak

### #14 A Survey on Hallucination in Large Vision-Language Models (2024)
- Authors and affiliation (who): Hanchao Liu, Wenyuan Xue, Yifei Chen, Dapeng Chen, Xiutian Zhao, Ke Wang, Liping Hou, Rongjun Li, Wei Peng. Huawei Technologies IT Innovation and Research Center.
- Where: arXiv (cs.CV) v2, May 2024.
- Link / DOI: https://arxiv.org/abs/2402.00253
- Type: literature review
- Participants / data: none (survey of the literature).
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Hallucination means a mismatch between the real visual content and the generated text; it can be an error about objects, attributes or relations.
  - The survey covers symptoms, benchmarks, root causes (training data and model parts) and ways to reduce it.
  - It ends with open questions and future directions.
- Relevance to us: problem. Background for requirement N1 (no wrong information) and for the separate checker.
- Strength: weak

### #15 Evaluating Object Hallucination in Large Vision-Language Models (2023)
- Authors and affiliation (who): Yifan Li, Yifan Du, Kun Zhou, Jinpeng Wang, Wayne Xin Zhao, Ji-Rong Wen. Renmin University of China; Meituan Group.
- Where: arXiv (cs.CV) v3, October 2023; venue not shown in the PDF.
- Link / DOI: https://arxiv.org/abs/2305.10355
- Type: benchmark/dataset (evaluation study)
- Participants / data: none; models tested on MSCOCO-based data.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Most large vision-language models suffer from severe object hallucination.
  - Objects that are frequent in the visual instructions or that co-occur with real objects in the image are more likely to be hallucinated.
  - They propose POPE, a polling-based question method that evaluates object hallucination in a more stable and flexible way.
- Relevance to us: problem. Supports probing for invented content; our planted-error test (P-D) is the same idea.
- Strength: weak

### #16 Context-Aware Image Descriptions for Web Accessibility (2024)
- Authors and affiliation (who): Ananya Gubbi Mohanbabu, Amy Pavel. The University of Texas at Austin.
- Where: ACM ASSETS 2024 (St. John's, Canada); PDF read is the arXiv version.
- Link / DOI: https://doi.org/10.1145/3663548.3675658 (arXiv:2409.03054)
- Type: peer-reviewed user study (Chrome extension, user study and technical evaluation)
- Participants / data: 12 BLV participants.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - A Chrome extension pulls context from the webpage to guide GPT-4V descriptions.
  - BLV participants often preferred context-aware to context-free descriptions and rated them significantly higher on quality, imaginability, relevance and plausibility.
  - All participants wanted to use it in future, for shopping, social media, news and blogs.
- Relevance to us: R1. Direct support for describing a slide with the surrounding page or lecture text.
- Strength: strong

### #17 Captioning Images Taken by People Who Are Blind (2020)
- Authors and affiliation (who): Danna Gurari, Yinan Zhao, Meng Zhang, Nilavra Bhattacharya. University of Texas at Austin.
- Where: arXiv (cs.CV) v2, July 2020; venue not shown in the PDF.
- Link / DOI: https://arxiv.org/abs/2002.08565
- Type: benchmark/dataset
- Participants / data: VizWiz-Captions, 39,181 images from blind users, five crowdsourced captions each; compared with eight popular vision datasets.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - First captioning dataset made from images taken by people who are blind.
  - These images often contain text, vary a lot in quality and cover diverse content.
  - Algorithms tend to do poorly on such real-user images, and modern captioning algorithms struggle with the lower quality ones.
- Relevance to us: R1. Supports our point that benchmark numbers will not carry over to real files, so we test on real UWindsor-style PDFs.
- Strength: weak

---

## Theme B: Charts and diagrams: alt text, benchmarks and question answering (R1, R2)

### #18 Accessible Visualization via Natural Language Descriptions: A Four-Level Model of Semantic Content (2022)
- Authors and affiliation (who): Alan Lundgard, Arvind Satyanarayan. Affiliation not stated in the abstract.
- Where: IEEE Transactions on Visualization and Computer Graphics (the record gives 2021 online, 2022 issue).
- Link / DOI: https://doi.org/10.1109/TVCG.2021.3114770
- Type: peer-reviewed user study (model from grounded theory plus mixed-methods evaluation)
- Participants / data: 2,147 sentences analysed; 30 blind and 90 sighted readers in the evaluation.
- Read: abstract only from publisher page
- Key findings:
  - A four-level model of what descriptions say: construction (marks, encodings), statistics (extrema, correlations), perceptual and cognitive trends, and domain insights.
  - Blind and sighted readers differ significantly on which levels they rank most useful.
  - Automatic captioning should aim to communicate overall trends and statistics, tuned to the reader.
- Relevance to us: R1. Gives us a way to judge what a chart description should contain; also says blind and sighted readers want different things, so a sighted-checked description is not enough.
- Strength: strong

### #19 Communicating Visualizations without Visuals: Investigation of Visualization Alternative Text for People with Visual Impairments (2022)
- Authors and affiliation (who): Crescentia Jung, S. Mehta, Atharva Kulkarni, Yu-Hang Zhao, Yea-Seul Kim. Affiliation not stated in the abstract.
- Where: IEEE Transactions on Visualization and Computer Graphics (record gives 2021 online, 2022 issue).
- Link / DOI: https://doi.org/10.1109/TVCG.2021.3114846
- Type: interview study (plus a review of existing guidelines)
- Participants / data: 22 people with visual impairments (interviews).
- Read: abstract only from publisher page
- Key findings:
  - Participants build a mental image of the visualization while listening, and want to do visualization tasks such as retrieving specific values as sighted viewers would.
  - Alt text should refer to the underlying data rather than only visual elements, to reduce cognitive load.
  - The authors give recommendations for writing informative alt text.
- Relevance to us: R2. Supports the Ask box: people want to retrieve specific values, which a fixed description cannot cover.
- Strength: strong

### #20 Chart-Text: A Fully Automated Chart Image Descriptor (2018)
- Authors and affiliation (who): Abhijit Balaji, Thuvaarakkesh Ramanathan, Venkateshwarlu Sonathi. SPi Technologies India, Chennai.
- Where: arXiv (cs.CV), 2018; venue not shown in the PDF. Company system paper, India.
- Link / DOI: https://arxiv.org/abs/1812.10636
- Type: system paper (no users)
- Participants / data: none; a mostly procedurally generated chart dataset of five chart types (pie, horizontal and vertical bar, stacked horizontal and stacked vertical bar).
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Classifies chart type with 99.72% accuracy and extracts data and writes the description with 78.9% accuracy.
  - The conclusion admits that performance "plummets" on charts from the web, which are graphically enhanced.
  - The authors say generalisation needs more work.
- Relevance to us: R1. Shows older extraction pipelines lose data on real charts; supports using a vision model, and warns that clean test charts overstate accuracy.
- Strength: weak

### #21 ChartQA: A Benchmark for Question Answering about Charts with Visual and Logical Reasoning (2022)
- Authors and affiliation (who): Ahmed Masry, Do Xuan Long, Jia Qing Tan, Shafiq Joty, Enamul Hoque. York University (Canada); Nanyang Technological University (Singapore); Salesforce Research.
- Where: arXiv (cs.CL) v1, March 2022; venue not shown in the PDF.
- Link / DOI: https://arxiv.org/abs/2203.10244
- Type: benchmark/dataset
- Participants / data: 9,608 human-written questions plus 23,111 questions generated from human-written chart summaries (the abstract rounds these to 9.6K and 23.1K).
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Earlier chart question sets used templates and fixed answer vocabularies, which are not natural.
  - Two transformer models combine visual features and the chart's data table; they reach state of the art on earlier sets and on ChartQA.
  - The evaluation still shows challenges in answering complex reasoning questions.
- Relevance to us: R2. Gives us a measure for answering questions about charts; our reported ChartQA number comes from this benchmark.
- Strength: weak

### #22 A Diagram Is Worth A Dozen Images (2016)
- Authors and affiliation (who): Aniruddha Kembhavi, Mike Salvato, Eric Kolve, Minjoon Seo, Hannaneh Hajishirzi, Ali Farhadi. Allen Institute for Artificial Intelligence; University of Washington.
- Where: arXiv (cs.CV), 2016; venue not shown in the PDF.
- Link / DOI: https://arxiv.org/abs/1603.07396
- Type: benchmark/dataset
- Participants / data: AI2D, over 5,000 science diagrams with annotated parts and relations and over 15,000 questions and answers.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Diagram understanding gets little attention compared with natural images.
  - They introduce Diagram Parse Graphs (DPG) and show models that parse diagrams and answer questions with them.
  - Their question answering model beats standard VQA techniques on diagram questions.
- Relevance to us: R2. Gives a diagram question benchmark (AI2D); the models are from 2016 and are not the ones we use.
- Strength: weak

### #23 Chart-to-Text: A Large-Scale Benchmark for Chart Summarization (2022)
- Authors and affiliation (who): Shankar Kantharaj, Rixie Tiffany Ko Leong, Xiang Lin, Ahmed Masry, Megh Thakkar, Enamul Hoque, Shafiq Joty. York University; Nanyang Technological University; Salesforce Research Asia.
- Where: arXiv (cs.CL) v3, April 2022; venue not shown in the PDF.
- Link / DOI: https://arxiv.org/abs/2203.06486
- Type: benchmark/dataset
- Participants / data: two datasets, 44,096 charts in total.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Baselines write fluent summaries and get reasonable BLEU scores.
  - Automatic and human evaluation show hallucinations, factual errors and trouble explaining complex patterns and trends.
  - The authors note a benefit for people who are visually impaired using screen readers.
- Relevance to us: R1 and problem. Supports checking every generated chart summary.
- Strength: weak

### #24 VisText: A Benchmark for Semantically Rich Chart Captioning (2023)
- Authors and affiliation (who): Benny J. Tang, Angie Boggust, Arvind Satyanarayan. MIT CSAIL.
- Where: arXiv (cs.CV), June 2023; venue not shown in the PDF.
- Link / DOI: https://arxiv.org/abs/2307.05356
- Type: benchmark/dataset
- Participants / data: 12,441 chart and caption pairs; each chart as image, data table and scene graph.
- Read: abstract + introduction (+ conclusion) from PDF (no conclusion section found; read the abstract, introduction and limitations)
- Key findings:
  - Captions describe construction, key statistics and perceptual and cognitive phenomena (complex trends and patterns).
  - Fine-tuned models write coherent, semantically rich captions and match state-of-the-art chart captioning models on machine translation and text generation metrics.
  - Qualitative analysis finds six broad categories of model error.
- Relevance to us: R1. Shows what a useful chart description should contain (it builds on #18).
- Strength: weak

### #25 SciCap: Generating Captions for Scientific Figures (2021)
- Authors and affiliation (who): Ting-Yao Hsu, C. Lee Giles, Ting-Hao Kenneth Huang. Pennsylvania State University.
- Where: arXiv (cs.CL) v2, October 2021; venue not shown in the PDF.
- Link / DOI: https://arxiv.org/abs/2110.11624
- Type: benchmark/dataset
- Participants / data: over two million figures from over 290,000 computer science arXiv papers (2010 to 2020); baselines on graph plots, the biggest type (19.2%).
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Captions of scientific figures are often low quality, which hurts understanding.
  - The authors say a captioning model could make scientific figures more accessible to blind or visually impaired readers.
  - Results show both opportunities and steep challenges.
- Relevance to us: R1. Shows scientific figures are a harder case than photos; no BLV users involved.
- Strength: weak

### #26 MathVista: Evaluating Mathematical Reasoning of Foundation Models in Visual Contexts (2023)
- Authors and affiliation (who): Pan Lu, Hritik Bansal, Tony Xia, Jiacheng Liu, Chunyuan Li, Hannaneh Hajishirzi, Hao Cheng, Kai-Wei Chang, Michel Galley, Jianfeng Gao. UCLA; University of Washington; Microsoft Research.
- Where: ICLR 2024 (conference paper).
- Link / DOI: https://arxiv.org/abs/2310.02255
- Type: benchmark/dataset
- Participants / data: 6,141 examples from 28 existing datasets plus 3 new ones; 12 foundation models evaluated.
- Read: abstract + introduction (+ conclusion) from PDF (116-page paper; abstract, introduction and the closing paragraph read)
- Key findings:
  - The best model, GPT-4V, scores 49.9% overall, 15.1% above the second best (Bard).
  - GPT-4V is still 10.4% below human performance and struggles with complex figures and rigorous reasoning.
  - The paper also looks at self-verification and self-consistency, and notes self-consistency may not fix errors when GPT-4V misreads the figure.
- Relevance to us: R2. Supports our worry that math in figures is our weakest area (also R3 later); it is a benchmark, not a test with BLV users.
- Strength: medium

### #27 FigurA11y: AI Assistance for Writing Scientific Alt Text (2024)
- Authors and affiliation (who): Nikhil Singh, Lucy Lu Wang, Jonathan Bragg. Affiliation not stated in the abstract.
- Where: ACM IUI 2024.
- Link / DOI: https://doi.org/10.1145/3640543.3645212
- Type: peer-reviewed user study (authors, not BLV readers)
- Participants / data: 14 authors (N=14); no BLV participants.
- Read: abstract only from publisher page
- Key findings:
  - Fully automatic alt text for complex scientific figures is limited; high-quality alt text is rare in scientific papers.
  - The system drafts alt text and gives suggestions (snippets and hypothetical user questions) for authors to revise.
  - Authors produced descriptive alt text efficiently; the full version prompted more iteration without more cognitive load or effort.
- Relevance to us: R1 and R2. Supports "AI drafts, a human reviews" (our SAS staff as reviewer); the hypothetical user questions idea is close to our Ask box.
- Strength: medium

### #28 Toward supporting quality alt text in computing publications (2022)
- Authors and affiliation (who): Candace Williams, Lilian de Greef, Ed Harris, L. Findlater, Amy Pavel, Cynthia L. Bennett. Affiliation not stated in the abstract.
- Where: ACM Web for All (W4A) 2022.
- Link / DOI: https://doi.org/10.1145/3493612.3520449
- Type: interview study (plus an analysis of figures)
- Participants / data: 300 figures from ACM CHI analysed; 10 researchers interviewed; no BLV participants.
- Read: abstract only from publisher page
- Key findings:
  - They describe how common and how good figure alt text and captions are in recent HCI papers.
  - Authors face workflow barriers and are unsure how to write alt text for complex figures.
  - They outline a research agenda on process, education and tools.
- Relevance to us: R1. Supports that human-written alt text for figures is scarce and hard to write, so automatic drafts have a real gap to fill.
- Strength: medium

### #29 A Dataset of Alt Texts from HCI Publications: Analyses and Uses Towards Producing More Descriptive Alt Texts of Data Visualizations in Scientific Papers (2022)
- Authors and affiliation (who): Sanjana Chintalapati, Jonathan Bragg, Lucy Lu Wang. University of Washington; Allen Institute for AI.
- Where: ACM ASSETS 2022 (Athens); PDF read is the arXiv version.
- Link / DOI: https://doi.org/10.1145/3517428.3544796 (arXiv:2209.13718)
- Type: benchmark/dataset (analysis of author-written alt text)
- Participants / data: over 25K publications processed, nearly 3.4K valid alt texts from 899 papers; no participants.
- Read: abstract + introduction (+ conclusion) from PDF
- Key findings:
  - Only 50% of the alt texts in the sample mention extrema or outliers, and only 31% mention major trends or comparisons.
  - The sample is biased: only CHI and ASSETS papers from authors who chose to write alt text.
  - Availability of alt text is still the main problem; they release the dataset and give advice for authors and publishers.
- Relevance to us: R1. Goes partly AGAINST "AI is the weak link": human-written alt text is also often incomplete, so AI plus review is not worse than the current state.
- Strength: medium

---

## Summary

### Counts by type (29 papers)
| Type | Count | Papers |
|---|---|---|
| peer-reviewed user study | 11 | #3, #4, #5, #6, #7, #8, #10, #12, #16, #18, #27 |
| interview study | 6 | #1, #2, #9, #11, #19, #28 |
| survey study | 0 | none |
| case study | 0 | none |
| benchmark/dataset | 10 | #13, #15, #17, #21, #22, #23, #24, #25, #26, #29 |
| system paper (no users) | 1 | #20 |
| literature review | 1 | #14 |
| thesis, position paper | 0 | none |
| preprint | 0 | no paper is typed only as preprint; 15 of the 29 are arXiv versions (see Strength) |

### Counts by Read level
| Read | Count | Papers |
|---|---|---|
| abstract + introduction (+ conclusion) from PDF | 15 | #8, #12 to #17, #20 to #26, #29 |
| abstract only from publisher page | 14 | #1 to #7, #9, #10, #11, #18, #19, #27, #28 |
| no access | 0 | none |

### Counts by Strength
| Strength | Count | Papers |
|---|---|---|
| strong | 15 | #1 to #12, #16, #18, #19 |
| medium | 4 | #26, #27, #28, #29 |
| weak | 10 | #13, #14, #15, #17, #20 to #25 |

Strength rule used: strong = peer-reviewed with BLV users; medium = peer-reviewed venue seen, no BLV users or only authors; weak = only an arXiv version seen with no venue shown in what I read. Several of the weak ones (the benchmarks especially) may have been published at a conference; confirm the venue before citing them as weak.

### Counts by relevance (one primary tag per paper)
| Relevance | Count | Papers |
|---|---|---|
| R1 | 20 | #1, #2, #4, #5, #6, #8, #10, #11, #12, #13, #16, #17, #18, #20, #23, #24, #25, #27, #28, #29 |
| R2 | 4 | #19, #21, #22, #26 |
| R3 | 0 | none (not my theme; #26 touches math) |
| problem (accuracy, trust, hallucination, ethics) | 5 | #3, #7, #9, #14, #15 |

Several papers carry a second tag in their entry (for example #8 problem, #10 and #27 R2, #23 problem).

### Participants in the user, interview and survey studies (stated numbers only)
- Studies with people (17 papers: 11 user studies, 6 interview studies; 0 survey studies).
- BLV or visually impaired people with a stated number: #1 28, #2 28, #3 6 plus 100, #5 10, #6 14, #7 12, #8 16, #11 12 plus 6, #12 16, #16 12, #18 30, #19 22. Total 312. #1 and #2 may be the same 28 people; if so, 284 distinct people.
- Not counted in 312: #4 (about 9,000 VoiceOver users in the field study, plus lab participants not stated); #5 (timelines of 50 blind Twitter users evaluated, not participants).
- Number not in the abstract: #9, #10 (BLV participants); #4 lab study.
- Sighted participants: #18 90; #12 sighted raters (74 and 79 on Mechanical Turk, Methods).
- Not BLV: #27 14 authors; #28 10 researchers.
- Papers with no people at all: #13 (one human experiment aside), #14, #15, #17, #20 to #26, #29.

### What my reading established for the project
1. **Descriptions made by AI help but are not trusted enough.** Satisfaction 2.76 of 5 and trust 2.43 of 4 in a 16-person BLV diary study (#8); users over-trust captions unless errors are stressed (#3); and users may believe wrong captions (#7). This supports the accuracy badge and the separate checker.
2. **Hallucination is a known, measured failure.** Models invent objects (#15), the field has a survey of causes (#14), and chart summaries contain factual errors (#23). This is the basis for requirement N1.
3. **Context improves descriptions.** BLV users prefer and rate context-aware descriptions higher (#16), and what is wanted depends on the scenario (#1, #2, #12, #13). This supports describing a slide with its lecture text.
4. **People want to ask for specific values, not only hear a summary.** Interviews with 22 people say they want to retrieve values and refer to the data (#19); readers differ on what is useful (#18); this supports R2 (Ask).
5. **Benchmarks are a place to measure, but real files behave differently.** ChartQA and AI2D give measures (#21, #22), but real blind-user images are harder (#17) and extraction pipelines drop on web charts (#20).
6. **Math in figures is the weakest area.** The best model scored 49.9% on MathVista, 10.4 points below humans (#26).
7. **Human-written alt text is also scarce and incomplete** (only 50% mention extrema, 31% trends in #29; hard for authors, #28; 0.1% of tweets, #5). This goes partly AGAINST treating AI as the only weak link, and supports "AI drafts, a person reviews" (#27).
8. **Findings against our project or limits of the evidence.** (a) Descriptions should change with the user's goal (#1, #2), but our describe prompt is one frozen prompt. (b) No paper I read tested lecture slides with blind students; the BLV studies cover photos, social media and web pages, so our case is still untested. (c) Only #8 and #16 test an AI description tool with BLV users, with 16 and 12 people.

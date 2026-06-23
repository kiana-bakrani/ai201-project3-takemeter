import csv
from pathlib import Path

DATASET = Path("takemeter_dataset.csv")

rows = [
    {
        "text": "I wish ai never existed. I’ve made so many projects and learned so much before ai was so popular, and I genuinely felt like I was able to separate myself from people who didn’t put in the same effort I did. Now ai does everything, and it makes it so hard for entry level people to stand out.",
        "label": "emotional_reaction",
        "notes": "real r/csMajors post; emotional frustration about AI and entry-level competition"
    },
    {
        "text": "Beware of getcracked.io scam. Sites like getcracked.io are pure scam. It is a garbage expensive platform for quant interview preparation advertised as master c++/python/operating systems/concurrency which are best covered cheaply or free through textbooks. Most of what you need for quant interview preparation is available for free. Going through a textbook rigorously is a much better way to prepare for C++/OS/design patterns and other topics for quant dev interviews than doing MCQs. The only exception is algorithms; for that, you have Leetcode. TLDR: Please avoid such sites and save your money.",
        "label": "actionable_advice",
        "notes": "real r/csMajors post; gives specific warning and alternative preparation resources"
    },
    {
        "text": "I need help. I am working on my computer science degree right now in college, and I am going into my junior year. I have taken a few CS courses but not enough to really know what I want to do or what field I want to go in. Does anyone have any advice for me? I feel kind of lost, but I know this is a path I want to go down, I am just not sure what direction to take.",
        "label": "emotional_reaction",
        "notes": "real r/csMajors post; borderline between emotional_reaction and personal_experience"
    },
    {
        "text": "Should you use AI in projects that you will put on your resume. I am a first year student in CS and want to build up my resume. I realize how important projects are but I do not know if I should use AI to help me build those projects. I feel like if I build anything at this point it will be generic and with AI anyone can just build it much faster. Should I focus on building projects from scratch on my own or should I use AI to help me build them faster?",
        "label": "emotional_reaction",
        "notes": "real r/csMajors post; mainly uncertainty and anxiety, not advice"
    },
    {
        "text": "Do not risk a negotiation as a Junior in this market. After almost a year of searching, I found a web developer full time job, applied, got the interview, passed the behavioral and technical, and got the offer. It was around a $60,000 package in a MCOL area. My family told me to negotiate, so I emailed asking for $70,000. They said 60 was the max and later rescinded the offer because they did not want juniors who are only looking for money. I still feel devastated.",
        "label": "personal_experience",
        "notes": "real r/csMajors post; title gives advice but body is mainly personal experience"
    },
    {
        "text": "I AM SO ANNOYED. It is my third cycle applying, 10 months of my life in total. I have only gotten 2 interviews from the 300 plus jobs that I applied to. All the time I could be spending to make my resume better through skills is being taken by applying to these jobs. Cold emails and messages do not work either. Why am I even trying?",
        "label": "emotional_reaction",
        "notes": "real r/csMajors post; strong frustration and discouragement"
    },
    {
        "text": "The tech industry is following the same path manufacturing did. Manufacturing used to be a stable path to the middle class, then companies offshored production. I think the tech industry is heading in the same direction. Companies are increasingly comfortable hiring engineers in lower-cost countries, and over time most implementation work may be done overseas while U.S. roles become more specialized.",
        "label": "unsupported_take",
        "notes": "real r/csMajors post; broad prediction about the tech industry"
    },
    {
        "text": "I am seriously scared. I recently graduated with my bachelors in CS and have been on the job search pretty much all of my senior year. I have only managed to have one initial interview from a company at my university career fair, and then they ghosted me. The rest have been coding assessments, rejections, or ghosting. It is really demotivating and I need any job right now to afford living.",
        "label": "personal_experience",
        "notes": "real r/csMajors post; borderline emotional_reaction, but mostly describes personal job search"
    },
    {
        "text": "IBM English Language Assessment. I got the link for the English language assessment after applying for an IBM internship in Argentina, but it was too fast so I got nervous, started stuttering, and forgot some of what I heard. I do not know my score and maybe I blew the opportunity. If someone did this assessment and did not do well, can you tell me how it went?",
        "label": "personal_experience",
        "notes": "real r/csMajors post; describes a specific assessment experience"
    },
    {
        "text": "Apparently learning at work is not a thing anymore. I moved to Japan in January 2025 and worked as an AI Engineer building computer vision pipelines. I applied for an entry level backend role and passed the OA rounds. During a manager call, he asked about load balancers and got angry when I did not know details. He said a job is not a place to learn and they could just use ChatGPT instead of paying me.",
        "label": "personal_experience",
        "notes": "real r/csMajors post; detailed personal interview/job experience"
    },
    {
        "text": "How do I set myself up for a summer 2027 internship? I am a rising junior with a project but no relevant work experience and I need an internship next summer. It is June, so I know I am already getting late for recruiting. Any tips or anything to help get my first internship?",
        "label": "emotional_reaction",
        "notes": "real r/csMajors post; mainly uncertainty/request for help, not advice"
    },
    {
        "text": "Tech culture is terrible. Jane Street T-shirts, 3AM LeetCode sessions, Sundays spent learning database management systems, people praying to Google like the company is literally God. The tech industry has created an endless supply of people who give up their souls just to have a chance to be looked at. These companies are not worth living your life for.",
        "label": "unsupported_take",
        "notes": "real r/csMajors post; broad critique of tech culture with strong claims"
    },
    {
        "text": "JS Optiver Citadel HRT new grad SWE. I have been fortunate enough to secure an offer from a tier 2 market maker for new grad SWE, but I want to aim higher and get an offer from a better firm. I do not go to a well known school. I have been reaching out to people on LinkedIn and trying to network, but I want someone to tell me where recruiting is headed and what I need to improve.",
        "label": "personal_experience",
        "notes": "real r/csMajors post; mainly describes current recruiting situation"
    },
    {
        "text": "Why is quant so popular? Man, forget quant and financial markets. Can smart people help the world or something? I feel like the amount of effort and brains you need for quant is so crazy that quants are underpaid. You can get 400k after graduation, but if you work at FAANG for a few years you can get there with better work life balance.",
        "label": "emotional_reaction",
        "notes": "real r/csMajors post; rant/emotional reaction about quant"
    },
    {
        "text": "How do you guys find meaning in all of this? By all of this, I mean internships, companies, C++, Neovim, Kafka, DuckDB, dynamic programming, STAR stories, and the whole tech job pipeline. I cannot seem to decouple all of that from my identity. How can you maintain optimism that learning all of this will be worth it one day?",
        "label": "emotional_reaction",
        "notes": "real r/csMajors post; existential/frustrated reaction to CS career grind"
    },
    {
        "text": "Do people really take gap years in college for fall or winter internships? I do not have an internship yet, but I told my parents I would take a gap year if I got an internship offer and they disagreed. I think school is always there, but the job is not. You can learn real world experience from jobs more than theoretical stuff at school.",
        "label": "unsupported_take",
        "notes": "real r/csMajors post; broad claim about school vs job experience"
    },
    {
        "text": "Interview ended after ten minutes. I had an interview with a British quant firm at 7 am. Within ten minutes, the interviewer said they did not think there was a good fit because Ada and Python were not what they were looking for. I should have never done the interview.",
        "label": "personal_experience",
        "notes": "real r/csMajors post; specific interview experience"
    },
    {
        "text": "I larped on my resume. I am a junior and desperate for a summer internship, so I exaggerated hard on my resume. I have a few interviews coming up. How can I learn databases in approximately 5 days when I have not taken the class yet?",
        "label": "personal_experience",
        "notes": "real r/csMajors post; personal situation and interview preparation problem"
    },
    {
        "text": "Comparison is compulsory if you are ambitious or even if you just want to succeed. There is no way you can know whether you are doing well or standing out without comparison. Not everyone is doing great. If everyone was doing great, then great would just be average.",
        "label": "unsupported_take",
        "notes": "real r/csMajors post; broad opinion about comparison and ambition"
    }
]

file_exists = DATASET.exists()

with DATASET.open("a", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["text", "label", "notes"])

    if not file_exists or DATASET.stat().st_size == 0:
        writer.writeheader()

    writer.writerows(rows)

print(f"Appended {len(rows)} rows to {DATASET}")

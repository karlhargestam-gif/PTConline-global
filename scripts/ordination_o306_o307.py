"""O306 Teams That Thrive and O307 The Emotionally Healthy Leader."""

from license_steps import audio, lay, ordained
from load_exhorter_courses import article, chapter, reading, reflect, video


def mc(text, options, correct):
    return ("mc", text, options, correct)

def tf(title, prompt, yes, explain=""):
    return ("tf", title, prompt, yes, explain)

def order(title, items):
    return ("order", title, items)

def match(title, pairs):
    return ("match", title, pairs)

def multi(text, pairs):
    return ("multi", text, pairs)


def o306():
    cid = "teams-that-thrive"
    book = "Teams That Thrive by Ryan Hartwig and Warren Bird"
    chapters = [
        chapter("Chapter 1", [
            reading("Chapter 1", "Read chapter 1. The textbook for this course is " + book + ". It is listed with the church resources at https://www.pcg.org/resources"),
            article("7 Purposes", "Read the article by Damazio on seven purposes. The full article is not on this page."),
            audio("Chapter 1 podcast", "This chapter names a podcast. A playable file is not on this page. Listen when you have the recording, then continue."),
        ]),
        chapter("Chapter 2", [
            reading("Chapter 2", "Read chapter 2."),
            video("Chapter 2, first video", "WWlSjnYqYWA"),
            video("Chapter 2, second video", "Jpcr2GX4S-A"),
            reflect(cid, "c2", "Chapter 2 Reflection",
                    "Answer reflection and discussion questions 1, 2, 3, and 6 at the end of chapter 2.", 200),
        ]),
    ]
    lay(chapters[-1]["activities"], cid, "u1", "Unit 1 Quiz", [
        mc("Great teams are primarily advisers to the top person, who makes the decisions.", ["Myth", "Reality"], "Myth"),
        mc("Trust is built in the trenches as the team works together, especially on major initiatives and hard decisions.", ["Myth", "Reality"], "Reality"),
        mc("Senior teams are created by drawing a circle around the top positions on the organizational chart.", ["Myth", "Reality"], "Myth"),
        mc("Shorter meetings are better than longer meetings.", ["Myth", "Reality"], "Myth"),
        mc("The best teams continually work on improvement as a team.", ["Myth", "Reality"], "Reality"),
        match("Types of teams", [
            ("Organic or informal", "Many people have access to the pastor, and all of them feel they influence the big picture"),
            ("Fluid", "The leadership team changes from month to month, and sometimes day to day"),
            ("Inner circle", "The pastor has a small kitchen cabinet that makes decisions"),
            ("Family based", "Two or more family members are heavily involved in top-tier leadership"),
            ("Senior pastor and executive pastor", "The top leaders run the show"),
            ("Ceremonial", "The right people have the right titles, but they never decide the big questions"),
            ("Leader's support group", "The word team is used without truly functioning as one"),
            ("Thriving leadership team", "Together the team truly leads the church"),
        ]),
        mc("Which of the following is true of leadership teams?",
           ["They shape culture", "They direct the mission", "They establish the vision", "All of these"], "All of these"),
        tf("When teams fail", "When leadership teams fail to reach their potential, the churches ignore the team and begin to thrive.", False),
    ])
    chapters += [
        chapter("Chapter 3", [
            reading("Chapter 3", "Read chapter 3."),
            article("Five Teamwork Verses", "Read the article on five teamwork verses. The full article is not on this page."),
            article("Twelve Benefits", "Read the article by David Mathis. The full article is not on this page."),
            video("What Is the Difference Between Elders and Deacons?", "w8dO2DghzwY"),
            video("Church Governance: Guarding the Gate, Part 1", "hYQmma4Srw0"),
            video("Church Governance: Guarding the Gate, Part 2", "HpGpPeg-vfI"),
            video("Church Governance: Guarding the Gate, Part 3", "HEe5Rj7MsLc"),
            reflect(cid, "c3", "Chapter 3 Reflection",
                    "Read Ephesians 4:11-16. In 250 to 300 words, how does this passage instruct the church on why and how to lead as a team?",
                    1250),
        ]),
        chapter("Chapter 4", [
            reading("Chapter 4", "Read chapter 4, Passing Fad or Here to Stay? Ten practical reasons for leadership teams."),
            article("The Surprising Member Missing from Your Executive Team", "The article says executive teams often lack a role that watches the people they serve. The full article is not on this page."),
            video("A Culture of Shared Leadership", "7B9bwhc3K7I"),
            video("Patrick Lencioni on Teamwork", "iJTtlKV-bhQ"),
            reflect(cid, "c4", "Chapter 4 Reflection",
                    "In 250 to 300 words, where in the Bible do you see the power of shared leadership? Give specific examples.",
                    1250),
        ]),
    ]
    lay(chapters[-1]["activities"], cid, "u2", "Unit 2 Quiz", [
        tf("The Trinity", "The Trinity provides a great example of team leadership.", True),
        mc("Which passage best shows how the body of Christ can function as a team?",
           ["Romans 8", "Matthew 5", "1 Corinthians 12", "Ephesians 4"], "1 Corinthians 12"),
        mc("Which is true of the biblical idea of team-based leadership?",
           ["Teams are ends in themselves", "Teams are means to ends", "Teams are mandates", "Teams are inconsistent with the New Testament"],
           "Teams are means to ends"),
        match("New Testament terms", [
            ("Episkopos", "Overseer"),
            ("Presbyteros", "Elder or elders"),
            ("Diakonos", "Servant, minister, or deacon"),
            ("Poimen", "Shepherd"),
            ("Hegoumenos", "Leader"),
        ]),
        tf("Any form of governance", "Teams can function in any form of church governance.", True),
        match("Forms of church governance", [
            ("Episcopal", "Each local church is under a hierarchy of leaders"),
            ("Presbyterian", "Each local church is led by elders elected from the congregation"),
            ("Congregational", "Each local church is autonomous, with a democratic structure"),
        ]),
        order("Ten benefits of team leadership", [
            "Greater productivity",
            "Less stress and pressure on the lead pastor",
            "Greater leadership development",
            "More creativity and innovation",
            "Better decision making",
            "More safety and accountability",
            "Less loneliness",
            "Greater joy and satisfaction among team members",
            "Greater trust among the congregation",
            "Better organizational leadership",
        ]),
        multi("Which statements are true of single-leader approaches?", [
            ("It can become a benevolent dictatorship", True),
            ("When a single leader makes a mistake, the church can suffer dramatically", True),
            ("A working group is not really a single-leader approach", False),
            ("A pure work group is another name for a leader's support group", True),
            ("None of these are true", False),
        ]),
    ])
    chapters += [
        chapter("Chapter 5", [
            reading("Chapter 5", "Read chapter 5, eight common reasons teams fail."),
            article("5 Principles for Managing Ministry Conflict", "Read the article by Jeff Iorg. The full article is not on this page."),
            article("3 Keys to Effective Communication", "Read the article on communication within a church staff. The full article is not on this page."),
            video("7 Secrets of Effective Team Communication", "r3QOULEhypA"),
            reflect(cid, "c5", "Chapter 5 Reflection",
                    "In 250 to 300 words, which communication practices on your team are unhealthy, and what practical steps would address them?",
                    1250),
        ]),
        chapter("Chapter 6", [
            reading("Chapter 6", "Read chapter 6, the collaborative disciplines of teams that thrive."),
            article("4 Leadership Personalities", "Read the article on four personalities needed on a church team. The full article is not on this page."),
            reflect(cid, "c6", "Chapter 6 Reflection",
                    "In the What We've Learned section of chapter 6, what surprised you most? In 200 to 250 words, name the surprise and why it stood out.",
                    1000),
        ]),
    ]
    lay(chapters[-1]["activities"], cid, "u3", "Unit 3 Quiz", [
        tf("Teams that thrive", "Teams that thrive truly and effectively lead their churches.", True),
        order("Eight reasons teams fail", [
            "Everything is a priority, so nothing is",
            "Lack of team leadership skill and understanding",
            "No inspiration or model for becoming a great team",
            "Undisciplined efforts",
            "Absence of godly character among the team",
            "Confusion over the team's purpose",
            "Overreliance on the lead pastor",
            "Dysfunctional team communication",
        ]),
        mc("Which is true about communication on high-performing teams?",
           ["They see communication as human interaction", "Communication creates and shares meaning", "Communication constructs social realities", "All of these"],
           "All of these"),
        match("Disciplines of teams that thrive", [
            ("Discipline 1", "Focus on purpose, the invisible leader of the team"),
            ("Discipline 2", "Leverage differences in team membership"),
            ("Discipline 3", "Rely on inspiration more than control"),
            ("Discipline 4", "Intentionally structure the leadership process"),
            ("Discipline 5", "Build a culture of continuous collaboration"),
        ]),
    ])
    chapters += [
        chapter("Chapter 7", [
            reading("Chapter 7", "Read chapter 7, Focus on Purpose. There is no quiz for this chapter."),
            video("How to Inspire Your Team", "KpEEaGPj6bk"),
            reflect(cid, "c7", "Chapter 7 Reflection",
                    "At the end of chapter 7 there are seven questions. Choose the one most relevant to your leadership and answer it in 250 to 300 words.",
                    1250),
        ]),
        chapter("Chapter 8", [
            reading("Chapter 8", "Read chapter 8, Leverage Differences in Team Membership. Due to the extensive reading, take the articles one at a time."),
            article("Working with Strong Personalities, Part 1", "Read Paul Utnage's first article. It is aimed at people who are not the senior leader. The full article is not on this page."),
            article("Tsunami Leaders, Part 2", "Read the second article. The full article is not on this page."),
            article("Working in Healthy Ways with Strong Leaders, Part 3", "Read the third article. The full article is not on this page."),
            reflect(cid, "c8", "Chapter 8 Reflection",
                    "At the end of chapter 8 there are eight questions. Choose the one most relevant to you and answer it in 250 to 300 words.",
                    1250),
        ]),
        chapter("Chapter 9", [
            reading("Chapter 9", "Read chapter 9, Rely on Inspiration More Than Control."),
            video("How to Boost Staff Productivity", "F3cQa53pF-s"),
            article("The Secret to Creating a Highly Motivated Team", "Read the article by Carey Nieuwhof. The full article is not on this page."),
            reflect(cid, "c9", "Chapter 9 Reflection",
                    "At the end of chapter 9 there are eight questions. Choose the one most relevant to you and answer it in 250 to 300 words.",
                    1250),
        ]),
        chapter("Chapter 10", [
            reading("Chapter 10", "Read chapter 10, Intentionally Structure Your Decision-Making Process."),
            article("Who Makes Church Decisions?", "Read the article. The full article is not on this page."),
            video("Church Governance: Doing the Right Things", "XyypfMbN-70"),
            reflect(cid, "c10", "Chapter 10 Reflection",
                    "Answer question 5 at the end of chapter 10 in 250 to 300 words.", 1250),
        ]),
        chapter("Chapter 11", [
            reading("Chapter 11", "Read the second part of discipline 4."),
            video("The Process of Decision Making", "d7BrKnXUQco"),
            reflect(cid, "c11", "Chapter 11 Reflection",
                    "At the end of chapter 11 there are eight questions. Choose the one most relevant to you and answer it in 250 to 300 words.",
                    1250),
        ]),
        chapter("Chapter 12", [
            reading("Chapter 12", "Read chapter 12, Build a Culture of Collaboration."),
            article("4 Keys to Healthy Team Collaboration", "Read the article. The full article is not on this page."),
            article("Ideal Team Player Self-Assessment", "This chapter names the Ideal Team Player self-assessment. The file is not on this page. Use the questions in the reflection."),
            reflect(cid, "c12", "Chapter 12 Reflection",
                    "Take the Ideal Team Player self-assessment. How did you score in humble, hungry, and smart? In the lowest area, which question stood out, and how can you grow there?",
                    200),
        ]),
        chapter("Chapter 13", [
            reading("Chapter 13", "Read chapter 13, six ways to avoid sabotaging your team."),
            audio("The Narcissistic Leader", "This chapter names The Influence Podcast episode The Narcissistic Leader. A playable file is not on this page. Listen when you have the recording, then read the article."),
            article("Six Mistakes That Can Undermine Leadership", "Read the article. The full article is not on this page."),
        ]),
        chapter("Chapter 14", [
            reading("Chapter 14", "Read chapter 14, Catalyze Your Team's Growth."),
            video("How to Get Reliable Church Volunteers", "8oAdr3hppAg"),
            article("Communication Tools for Church Meetings", "Read the article. The full article is not on this page."),
        ]),
        chapter("Final Project", [
            reflect(cid, "final", "Team Assessment or Book Review",
                    "Choose one. If you lead a team, work through the team self-assessment with them and write 250 to 300 words on what you will focus on as a leader. The assessment file is named in the course; if you do not have it, use option 2. Or write a 500 to 750 word review of Teams That Thrive. Name what helped you most, and list three to five priorities for developing teams.",
                    1250),
        ]),
    ]
    return ordained(cid, "O306", "Teams That Thrive", "Teams That Thrive", chapters,
                    "The course studies why leadership teams fail and the disciplines of teams that thrive. The textbook for this course is " + book + ".")


def o307():
    cid = "emotionally-healthy-leaders"
    book = "The Emotionally Healthy Leader by Peter Scazzero"
    url = "https://www.pcg.org/product/the-emotionally-healthy-leader"
    from license_steps import web
    chapters = []

    def add(title, steps, items, key, quiz_title):
        chapters.append(chapter(title, steps))
        lay(chapters[-1]["activities"], cid, key, quiz_title, items)

    def journal(key, title, assessment, pages, observe, topic):
        return reflect(
            cid, key, title,
            "Take the " + assessment + " assessment on pages " + pages + " in The Emotionally Healthy Leader, and review the observations on pages " + observe + ". Then write 250 to 300 words. What did you learn about " + topic + " at this stage of your life? How will you use what you learned to become a healthier leader?",
            1250,
        )

    add("Chapter 1 - The Emotionally Unhealthy Leader", [
        reading("Chapter 1", "Read chapter 1. The textbook for this course is " + book + ". " + url),
        video("Chapter 1 supplemental", "pC58HyaRJPc"),
        web("Emotional Health and Spiritual Maturity",
            "https://www.emotionallyhealthy.org/mature/personal-assessment/?v=4096ee8eef7d",
            "Take the personal assessment. It has 47 questions and takes about 15 minutes."),
        journal("c1", "Chapter 1 Reflection", "How Healthy Is Your Leadership?", "34-35", "46", "the health of your own leadership"),
    ], [
        mc("An emotionally unhealthy leader is what?",
           ["Someone in a continuous emotional and spiritual deficit", "Someone whose being with God cannot sustain their doing for God", "Both of these", "None of these"],
           "Both of these"),
        mc("Which of the following are true of unhealthy leaders?",
           ["They lack awareness of their feelings", "They lack awareness of how the past shapes the present", "They carry immaturity into everything they do", "All of these"],
           "All of these"),
        tf("Too little activity", "Spiritual deficits typically reveal themselves in too little activity.", False),
        mc("What emotion-related messages do leaders with low self-awareness tend to ignore?",
           ["Fatigue", "Weight gain", "Ulcers", "All of these"], "All of these"),
        tf("Compartments", "Emotionally unhealthy leaders tend to compartmentalize marriage or the single life.", True),
        mc("Which best describes a biblical Sabbath?",
           ["A Torah law with no bearing on followers of Jesus", "A day off for unpaid work", "A weekly 24-hour period in which work ceases", "A day like any other"],
           "A weekly 24-hour period in which work ceases"),
        match("Four unhealthy commandments", [
            ("1", "It is not a success unless it is bigger and better"),
            ("2", "What you do is more important than who you are"),
            ("3", "Superficial spirituality is acceptable"),
            ("4", "Do not rock the boat as long as the work gets done"),
        ]),
        order("Bloom's five stages of learning and change", ["Aware", "Ponder", "Value", "Re-prioritize", "Own"]),
        mc("The gap between stages 3 and 4 in Bloom's theory is called what?",
           ["The stop gap", "The action and behavioral gap", "The situational gap", "The uncrossable gap"],
           "The action and behavioral gap"),
        tf("It takes time", "Learning to be an emotionally healthy leader takes time.", True),
    ], "c1", "Chapter 1 Quiz")

    add("Chapter 2 - Face Your Shadow", [
        reading("Chapter 2", "Read chapter 2, Face Your Shadow."),
        video("Chapter 2 supplemental", "Hf9sRacXR6g"),
        video("Facing Your Shadow", "1DcnYHTw9K0"),
        journal("c2", "Chapter 2 Reflection", "How Healthy Is Your Approach to Your Shadow?", "58-59", "79-80", "your own shadow"),
    ], [
        mc("Which of the following is true about your shadow?",
           ["It involves untamed emotions", "It involves less than pure motives", "It is the damaged, most hidden version of who you are", "All of these"],
           "All of these"),
        tf("A formidable task", "Facing the shadow is a formidable task.", True),
        order("Three consequences of ignoring your shadow", [
            "Your shadow will undermine the best of who you are",
            "Your shadow will limit your ability to serve others",
            "Your shadow will blind you to the shadow of others",
        ]),
        order("Four pathways for facing your shadow", [
            "Tame your feelings by naming your feelings",
            "Use a genogram to explore the impact of your past",
            "Identify the negative scripts handed down to you",
            "Seek feedback from trustworthy sources",
        ]),
        tf("The way of the cross", "Each time you choose to face your shadow rather than ignore it, you follow Jesus to the cross.", True),
    ], "c2", "Chapter 2 Quiz")

    add("Chapter 3 - Lead Out of Your Marriage or Singleness", [
        reading("Chapter 3", "Read chapter 3, Lead Out of Your Marriage or Singleness."),
        video("Chapter 3 supplemental", "SNWhifK11Qw"),
        video("Lead Out of Your Marriage or Singleness", "CZP4OZw0H4c"),
        journal("c3", "Chapter 3 Reflection", "How Healthy Is Your Ability to Lead out of Your Marriage or Singleness?", "88-89", "114", "your leadership in relation to marriage or singleness"),
    ], [
        multi("We work out our marriage to Jesus through two secondary callings. What are they?", [
            ("A fivefold ministry calling", False),
            ("Marriage", True),
            ("An anointing for the task", False),
            ("Singleness", True),
            ("None of these", False),
        ]),
        tf("What marriage is", "Marriage refers to a man and a woman who form a one-flesh union through a covenantal vow.", True),
        match("Two kinds of celibacy", [
            ("Vowed celibates", "People who make lifelong vows to remain single and sexually abstinent"),
            ("Dedicated celibates", "Singles who choose sexual abstinence for as long as they are single"),
        ]),
        match("Witnesses to Christ's love", [
            ("Singles", "Bear witness to the breadth of Christ's love"),
            ("Married couples", "Bear witness to the depth of Christ's love"),
        ]),
        multi("Which statements are true about ambition, according to Scazzero? (Check all that apply.)", [
            ("It is a strong desire to achieve something", True),
            ("Ambition can never be a good thing", False),
            ("The first ambition for married Christian leaders should be loving a spouse passionately", True),
            ("If married, one may live as if single", False),
            ("We lead out of the overflow of love for a spouse", True),
        ]),
        order("Three ways to make marriage, not ministry, the first passion", [
            "Pray for greater passion",
            "Make cultivating passion an intentional spiritual practice",
            "Intentionally affirm one another",
        ]),
        tf("The loudest message", "For married leaders, marriage is the loudest gospel message.", True),
        order("Three ways singles can make singleness the first ambition", [
            "Devote yourself to excellent soul care",
            "Invest in community, with at least one or two companions",
            "Practice hospitality regularly",
        ]),
        multi("Singleness is a sign and a wonder in at least two ways. What are they?", [
            ("Single leaders bear witness to the sufficiency of Jesus through celibacy", True),
            ("Single leaders are honored for the sacrifice of celibacy", False),
            ("Single leaders bear witness to the resurrection in a unique way", True),
            ("Single leaders can spend more time with Jesus", False),
        ]),
        tf("A radical choice", "The choice to lead out of marriage or singleness is a radical one.", True),
    ], "c3", "Chapter 3 Quiz")

    add("Chapter 4 - Slow Down for Loving Union", [
        reading("Chapter 4", "Read chapter 4, Slow Down for Loving Union."),
        video("Chapter 4 supplemental", "NuUSZpVKVn0"),
        video("Slowing Down for a Loving Union", "Zq1InGT1Fiw"),
        journal("c4", "Chapter 4 Reflection", "How Healthy Is Your Experience of Loving Union with God?", "121-122", "141-142", "your loving union with Jesus"),
    ], [
        tf("Gifts alone", "It is impossible to build a church, an organization, or a team by relying only on gifts, talents, and experience.", False),
        mc("Which of the following describes loving union?",
           ["An act of surrender", "Giving God complete access", "Something that cannot be done in a hurry", "All of these"], "All of these"),
        multi("The Greek verb translated remain can also be translated how? There are four.", [
            ("Abide", True), ("Abandon", False), ("Continue with", True), ("Holy", False),
            ("Stick with", True), ("Make one's home with", True),
        ]),
        order("Three consequences of not slowing down", [
            "You cannot do God's work your way",
            "You cannot live at warp speed without warping your soul",
            "You cannot skim without paying a long-term cost",
        ]),
        mc("Who found a desert with God?",
           ["Moses", "Elijah", "John the Baptist", "All of these"], "All of these"),
        mc("A trellis is what?",
           ["A support that lets plants get off the ground", "A high terrace", "A cave", "A fence"],
           "A support that lets plants get off the ground"),
        mc("Which of these is not a major category for a rule of life?",
           ["Prayer", "Rest", "Church attendance", "Relationships"], "Church attendance"),
        order("Five practices for slowing down", [
            "Silence", "Scripture meditation", "The daily office", "The prayer of examen", "Sabbath-keeping",
        ]),
        match("Consolation and desolation", [
            ("Consolations", "Experiences that fill us with joy, life, energy, and peace"),
            ("Desolations", "Experiences that drain us and feel like death"),
        ]),
        tf("What Sabbath is", "Sabbath is a 24-hour period in which we cease work in order to rest and delight in God's gifts.", True),
    ], "c4", "Chapter 4 Quiz")

    add("Chapter 5 - Practice Sabbath Delight", [
        reading("Chapter 5", "Read chapter 5, Practice Sabbath Delight."),
        video("Chapter 5 supplemental", "ThGxrhnWoTg"),
        video("Practice Sabbath Delight", "6rul-WZapuk"),
        journal("c5", "Chapter 5 Reflection", "How Healthy Is Your Practice of Sabbath Delight?", "149-150", "172", "your Sabbath rhythm"),
    ], [
        mc("Which of these are foundational characteristics of Sabbath?",
           ["Stop", "Rest", "Delight", "All of these"], "All of these"),
        order("Three challenges to Sabbath", [
            "We are afraid of what we might find inside",
            "We associate Sabbath with legalism or a dead past",
            "We have a distorted view of our core identity",
        ]),
        mc("Which of these is not a facet of Sabbath in the diamond illustration?",
           ["A core spiritual formation discipline", "A rigid structure to be observed without joy", "Resistance to principalities and powers", "Play"],
           "A rigid structure to be observed without joy"),
        tf("God is not in a rush", "God is not in a rush.", True),
        order("Five guidelines for a Sabbath container", [
            "Read up on the Sabbath",
            "Identify a 24-hour block of time",
            "Make a list of what brings you delight",
            "Prepare in advance",
            "Define your protective container and then experiment",
        ]),
    ], "c5", "Chapter 5 Quiz")

    add("Chapter 6 - Planning and Decision Making", [
        reading("Chapter 6", "Read chapter 6."),
        video("Chapter 6 supplemental", "moiVNSwqpu0"),
        video("Planning and Decision Making", "1uEN17tT_1E"),
        journal("c6", "Chapter 6 Reflection", "How Healthy Is Your Practice of Planning and Decision Making?", "179-180", "210", "your planning and decision making"),
    ], [
        order("Three temptations in planning", [
            "We define success too narrowly",
            "We make plans and take action without God",
            "We go beyond God's limits",
        ]),
        mc("Which of these is not a definition of success in planning, according to the textbook?",
           ["People are transformed beneath the surface", "All congregants are in submission to local church leadership", "Racial, cultural, economic, and gender barriers are bridged", "We serve our community and the world"],
           "All congregants are in submission to local church leadership"),
        tf("Obedience is learned", "All true obedience is learned, struggled for, and prayed for.", True),
        multi("Which texts lean into prudence?", [
            ("Proverbs 14:8", True), ("Proverbs 14:15", True), ("Romans 5:1", False),
            ("Matthew 6:33", False), ("Proverbs 19:2", True), ("Proverbs 21:5", True),
        ]),
        tf("Limits", "Limits are often God's gifts in disguise.", True),
    ], "c6", "Chapter 6 Quiz")

    add("Chapter 7 - Culture and Team Building", [
        reading("Chapter 7", "Read chapter 7."),
        video("Chapter 7 supplemental", "ItIEL1yjTfg"),
        video("Culture and Team Building", "TW6IHEJJYBE"),
        journal("c7", "Chapter 7 Reflection", "How Healthy Is Your Practice of Culture and Team Building?", "214-215", "237", "your practice of culture and team building"),
    ], [
        match("Team and culture", [
            ("Team building", "Mobilizing people with diverse skills who share a vision and common goals"),
            ("Culture", "Mostly unspoken rules about the way we do things around here"),
        ]),
        tf("Work and formation", "It is easy to separate work performance and personal spiritual formation.", False),
        order("The ladder of integrity", [
            "Right now the issue on my mind is",
            "My part in this is",
            "My need in this issue is",
            "My feelings about this are",
            "The issue is important because I value",
            "I am willing, or not willing, to",
            "One thing I could do to improve the situation is",
            "The most important thing I want you to know is",
            "I think honest sharing will benefit our relationship by",
            "I hope and look forward to",
        ]),
        tf("The elephant in the room", "The elephant in the room is an inappropriate or immature behavior that remains unacknowledged.", True),
        order("Eight emotionally healthy skills", [
            "The community temperature reading",
            "Stop mind reading",
            "Clarify expectations",
            "Genogram your family",
            "Explore the iceberg",
            "Incarnational listening",
            "Climb the ladder of integrity",
            "Clean fighting",
        ]),
    ], "c7", "Chapter 7 Quiz")

    add("Chapter 8 - Power and Wise Boundaries", [
        reading("Chapter 8", "Read chapter 8."),
        video("Chapter 8 supplemental", "gcmhVc_2hGg"),
        video("Power and Wise Boundaries", "cPx32ne5xq8"),
        journal("c8", "Chapter 8 Reflection", "How Healthy Is Your Use of Power and Wise Boundaries?", "247-248", "268", "your use of power and wise boundaries"),
    ], [
        mc("Navigating this issue tests both character and leadership.",
           ["Relationship management", "Conflict resolution", "Power", "Staff development"], "Power"),
        mc("Power is the capacity to do what?",
           ["Exert authority", "Influence", "Demonstrate charisma", "Exercise spiritual gifts"], "Influence"),
        match("Kinds of power", [
            ("Positional power", "Power that comes with a position or title"),
            ("Personal power", "Anchored in what we do with the person God made us to be"),
            ("God-factor power", "The weight we carry when our role places us in a position to represent God"),
            ("Projected power", "The power other people unconsciously project onto us"),
            ("Relational power", "Knowing things about people that few others know"),
            ("Cultural power", "May include age, race, gender, and ethnicity"),
        ]),
        order("Three ways to use power well", [
            "Identify and inventory our power",
            "Steward our power so it comes under others",
            "Acknowledge and monitor dual relationships",
        ]),
        mc("The opposite of an entitled leader is a what?",
           ["Humble leader", "Grateful leader", "Wise leader", "Smart leader"], "Grateful leader"),
    ], "c8", "Chapter 8 Quiz")

    add("Chapter 9 - Endings and New Beginnings", [
        reading("Chapter 9", "Read chapter 9, Endings and New Beginnings."),
        video("Chapter 9 supplemental", "fHw8pny82pM"),
        video("Endings and New Beginnings", "n_vZVoTB3rY"),
        journal("c9", "Chapter 9 Reflection", "How Healthy Is Your Practice of Endings and New Beginnings?", "273-274", "299-300", "your practice of endings and new beginnings"),
    ], [
        tf("Endings and beginnings", "Embracing endings in order to receive new beginnings is a fundamental task of the spiritual life.", True),
        order("Three unhealthy habits around endings", [
            "We view endings as failures to be avoided",
            "We view endings as disconnected from spiritual formation in Jesus",
            "We disconnect endings from our family-of-origin issues",
        ]),
        order("Four marks of healthy endings", [
            "We accept that an ending is a death",
            "We recognize that endings and the in-between often take longer than we think",
            "We view endings and waiting as linked to maturing in Christ",
            "We affirm that endings and waiting are the gateway to new beginnings",
        ]),
        tf("Inner work", "Endings do not require inner work.", False),
        mc("Which of these is not one of the four themes of the inner life that must be applied to exterior leadership?",
           ["Face your shadow", "Expand your knowledge", "Lead out of your marriage or singleness", "Slow down for loving union"],
           "Expand your knowledge"),
    ], "c9", "Chapter 9 Quiz")

    chapters.append(chapter("Final Project", [
        video("Why a Genogram Matters", "A3-WiX_jUC4"),
        reflect(cid, "final", "Genogram Reflection",
                "Construct a genogram of your family. Watch Peter Scazzero's video on why a genogram matters, then build the genogram from the workbook if you have it. Because the genogram is personal, do not upload the drawing. Talk with a trusted friend or mentor about what you discovered and what the Holy Spirit showed you. Write when you finished, and whom you consulted.",
                200),
    ]))
    return ordained(cid, "O307", "The Emotionally Healthy Leader", "The Emotionally Healthy Leader", chapters,
                    "The course shows leaders how an inner life shapes planning, teams, culture, and influence. The textbook for this course is " + book + ". " + url)

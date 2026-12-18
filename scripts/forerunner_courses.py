"""Forerunner Experience: Weeks 1-5, 6-9, 10-12, and Book Reviews."""

from license_steps import forerunner, ordering, true_false
from load_exhorter_courses import article, chapter, mc, quiz, reading, reflect, video

BOOK = (
    "The textbook for this course is Radical: Taking Back Your Faith from the American Dream "
    "by David Platt. https://www.amazon.com/Radical-Taking-Faith-American-Dream/dp/1601422210"
)
YT = []


def vid(title, youtube):
    YT.append(youtube)
    return video(title, youtube)


def doc(title):
    return article(title, title + " is named in the course. The file is not on this page.")


def clip(title):
    return article(title, "This recording is named in the course. A playable file is not on this page.")


def link(title, url, line):
    body = article(title, line)
    body["body"]["source"] = url
    return body


def talk(cid, key, title, prompt, minimum=1000):
    return reflect(cid, key, title, prompt, minimum)


def place(acts, cid, slug, title, items):
    buf = []
    part = 0

    def flush():
        nonlocal part
        if not buf:
            return
        part += 1
        name = title if part == 1 else title + " (" + str(part) + ")"
        acts.append(quiz(cid, slug + "-q" + str(part), name, list(buf)))
        buf.clear()

    for item in items:
        kind = item[0]
        if kind == "mc":
            buf.append(mc(item[1], item[2], item[3]))
        elif kind == "tf":
            flush()
            acts.append(true_false(item[1], item[2], item[3]))
        elif kind == "order":
            flush()
            acts.append(ordering(item[1], item[2]))
        elif kind == "reflect":
            flush()
            acts.append(reflect(cid, item[1], item[2], item[3], item[4]))
        else:
            raise SystemExit(kind)
    flush()


def post(key, title, words="200 to 250"):
    return (
        "reflect", key, title,
        "Write " + words + " words for this week's conversation, then reply to two classmates in 100 to 150 words altogether. The class forum is not on this page, so write the post here.",
        1000,
    )


def research(key, title):
    return (
        "reflect", key, title,
        "There is no group post this week. Research the prompt named with the lesson and respond in 300 to 350 words.",
        1500,
    )


def radical(n):
    return reading("Radical, chapter " + str(n), "Read chapter " + str(n) + " of Radical by David Platt. The review is in Forerunner: Book Reviews.")


def course(cid, code, title, chapters, description):
    return forerunner(cid, code, title, "Radical: Taking Back Your Faith from the American Dream", chapters, description)


def int1():
    cid = "forerunner-weeks-1-5"
    chapters = []

    def add(title, steps):
        chapters.append(chapter(title, steps))

    add("Welcome", [
        vid("Welcome to the Forerunner Experience", "NV8Etkmg2bw"),
        article("What You Will Be Learning", "These weeks cover biblical studies, spiritual formation, and practical leadership. Later weeks add theology and doctrine, then Pentecostal uniqueness. A final project and a final exam come at the end. An optional journal may be prepared for Messenger College. Exhorter credentials are a separate application."),
        talk(cid, "welcome-talk", "Group Conversation", "Each week, write 200 to 250 words and reply to two classmates in 100 to 150 words altogether. The class forum is not on this page, so use the journal for that writing.", 200),
        article("Ready to Run", "A new week opens as you finish the one before it. You can also find the community with @wearePCG and #ForerunnerPCG."),
    ])
    w1 = [
        article("Week 1 Objectives", "To get you acquainted with the platform, to begin a relationship with your mentor and your group, and to take the first steps of a spiritual growth plan."),
    ]
    place(w1, cid, "w1talk", "Week 1 Conversation", [post("w1-post", "Week 1 Conversation")])
    w1 += [
        link("Planning for Growth", "http://blog.lifeway.com/growingdisciples/files/2013/08/Spiritual_Growth_Assessment.pdf", "Be prepared to discuss your growth plan with your mentor. Take the spiritual growth assessment on pages 3-6, then use the growth-plan guide."),
        link("Spiritual Growth Plan", "https://docs.wixstatic.com/ugd/18e4e6_101f8ecec0ff499b9c4324a9cae0ed7f.pdf", "Use this guide after the assessment."),
        article("Identity in Christ", "Spiritual formation begins with two questions: Who am I, and whose am I?"),
        clip("Intro to Spiritual Formation"),
        vid("My Spiritual Journey", "iZICXoVfzBI"),
        doc("Five Stages of Growth"),
        vid("I Am All He Says I Am", "ra8xwPVNLEw"),
        doc("I Am All He Says I Am, notes"),
        link("Personality Assessment", "https://www.yourenneagramcoach.com/p/yecassessment", "Take the Enneagram assessment. The lesson also names the Enneagram Institute and CliftonStrengths. You are not confined to a box by the result."),
        doc("How to Hear God's Voice"),
        article("Bible Study: Torah, Beginnings", "Pay careful attention to Genesis. The first book of the Torah is the reading for this week."),
        vid("Genesis 1-11", "KOUV7mWDI34"),
        vid("Genesis 12-50", "VpbWbyx1008"),
    ]
    place(w1, cid, "w1", "Week 1 Quiz", [
        ("reflect", "w1-ennea", "Enneagram Reflection", "In 3 or 4 sentences, what did you learn about yourself in the Enneagram assessment? What number were you assigned? Did it seem accurate? How might this help you understand who God created you to be?", 400),
        ("mc", "God speaks in four primary ways. Which was not one of them?", ["Through his Word", "Through circumstance", "Through emotion", "Through people"], "Through emotion"),
        ("tf", "The image of God", "All creation bears the image of God.", False),
        ("mc", "Which best describes Genesis 1-11?", ["Symbolic mythology", "Utter perfection", "A redemption story", "A downward spiral"], "A downward spiral"),
        ("tf", "Before the fall", "Before the fall, Adam and Eve enjoyed complete perfection.", True),
        ("tf", "Genesis 12-50", "Genesis 12-50 is God's rescue plan for humanity.", True),
        ("mc", "Which is the order of the three patriarchs?", ["Isaac, Jacob, Joseph", "Abraham, Isaac, Jacob", "Abraham, Jacob, Esau", "Abraham, Jacob, Joseph"], "Abraham, Isaac, Jacob"),
        ("mc", "Finish the line: What man planned for evil,", ["God planned for good", "God's grace allowed", "God was helpless to repair", "God demolished in the flood"], "God planned for good"),
    ])
    w1.append(article("Book Review", BOOK + " Reviews begin in Forerunner: Book Reviews."))
    add("Week 1 - Beginnings", w1)

    w2 = [
        article("Week 2 Objectives", "Introduce God's calling, and define covenant in its original context."),
        talk(cid, "w2-meet", "Meet Your Mentor", "Schedule the first meeting with your mentor and come ready to talk about your growth plan.", 200),
        doc("Video Chat: Model the Way"),
        article("Understanding Calling", "This week's formation theme is understanding calling."),
        doc("The Ultimate Why"),
        doc("Everyone, Everywhere"),
        doc("Understanding Call"),
        article("Spiritual Disciplines Journal", "Optional: eight one-page entries, submitted later as one document. The practices are written prayer, solitude, meditation, prayer, confession, Sabbath, worship, and celebration."),
        article("Bible Study: God's Covenant", "Read Exodus and Numbers. Optional files are named in the course and are not on this page."),
        vid("Exodus 1-18", "0uf-PgW7rqE"),
        vid("Exodus 19-40", "b0GhR-2kPKI"),
        vid("Numbers", "zebxH-5o-SQ"),
    ]
    place(w2, cid, "w2", "Week 2 Quiz", [
        ("mc", "The primary call is which of these?", ["By him, to him, and for him", "Everywhere and everything", "To a specific task", "To go to heaven"], "By him, to him, and for him"),
        ("tf", "A select few", "Only a select few have been called.", False),
        ("tf", "Secondary calling", "Secondary calling is limited to what we do for a living.", False),
        ("tf", "Why you do it", "The big issue is not what you do. It is why, how, and for whom.", True),
        ("mc", "In its historical context, a covenant is what?", ["A legal contract", "A verbal commitment", "A marriage ceremony", "A spiritual promise"], "A legal contract"),
        ("mc", "What is the significance of Mount Sinai?", ["It is their place of escape", "It is where they actually meet God", "It is an oasis", "It seals their fate"], "It is where they actually meet God"),
        ("mc", "The Passover represents what?", ["God's justice and mercy", "Death and destruction", "God's wrath", "Release from sickness"], "God's justice and mercy"),
        ("mc", "Which event in Numbers led to 40 years of wandering?", ["Balaam's donkey", "The bronze serpent", "Complaints about food and water", "Refusal to enter the promised land"], "Refusal to enter the promised land"),
    ])
    place(w2, cid, "w2talk", "Week 2 Conversation", [post("w2-post", "Week 2 Conversation")])
    w2.append(radical(1))
    add("Week 2 - Calling and Covenant", w2)

    w3 = [
        article("Week 3 Objectives", "Identify your gifts and abilities and connect them to the Kingdom, and learn from Israel's successes and failures."),
        article("Discovering Calling", "This week's formation theme is discovering calling."),
        doc("Do What You Are"),
        doc("Do What You Are, notes"),
        link("Spiritual Gifts", "http://www.umc.org/what-we-believe/spiritual-gifts-online-assessment", "The lesson names a spiritual gifts assessment. Take it on the linked page. The notes file is not on this page."),
        doc("A Costly Privilege"),
        vid("Know Yourself", "SW5SBKc65w4"),
        article("Bible Study: The Conquest", "The reading is the books of history, Israel's conquest."),
        vid("Joshua", "JqOqJlFF_eU"),
        vid("Judges", "kOYy8iCfIJ4"),
    ]
    place(w3, cid, "w3", "Week 3 Quiz", [
        ("tf", "Giftedness", "God usually calls along the line of giftedness.", True),
        ("mc", "What is the best way to connect competency to the Kingdom?", ["Submission", "Serving", "Education", "Relationship"], "Serving"),
        ("mc", "Spiritual gifts build the church through what?", ["Self-control", "Love", "Order", "Prophecy"], "Love"),
        ("tf", "The Jordan", "Moses parts the Jordan.", False),
        ("tf", "Canaanites and covenant", "Some Canaanites were welcomed on the basis of faith and covenant.", True),
        ("mc", "Jericho and Ai show what?", ["God's faithfulness and Israel's failure", "God's victory and humility", "God's wrath and victory", "None of these"], "God's faithfulness and Israel's failure"),
        ("mc", "Which is not part of the Judges cycle?", ["Repentance", "Deliverance", "Oppression", "Prosperity"], "Prosperity"),
        ("mc", "Which judge was considered pretty good?", ["Samson", "Gideon", "Ehud", "Jephthah"], "Ehud"),
    ])
    place(w3, cid, "w3talk", "Week 3 Conversation", [post("w3-post", "Week 3 Conversation")])
    w3.append(radical(2))
    add("Week 3 - Seizing the Promise", w3)

    w4 = [
        article("Week 4 Objectives", "Learn the why and the how of prayer, and consider the measure of devotion."),
        article("Disciplined Prayer", "This week's formation theme is disciplined prayer."),
        doc("Intro to Solitude"),
        vid("Silence and Solitude, part 1", "BSipS-znHFA"),
        vid("Silence and Solitude, part 2", "vvF_dFXppi0"),
        vid("Why Pray?", "Hm3JodBR-vs"),
        doc("Why Pray?, notes"),
        doc("How to Pray"),
        article("Thank you, sorry, please", "The lesson frames prayer as thank you, sorry, and please."),
        clip("Intro to Prayer"),
        article("Bible Study: Israel's Kings", "The reading is the story of Israel's kings."),
        vid("1 Samuel", "QJOju5Dw0V0"),
        vid("2 Samuel", "YvoWDXNDJgs"),
        vid("1 and 2 Kings", "bVFW3wbi9pk"),
    ]
    place(w4, cid, "w4", "Week 4 Quiz", [
        ("mc", "Why practice the disciplines?", ["To look good", "So that God does whatever we want", "For the depth of relationship with God", "Because discipline is salvation"], "For the depth of relationship with God"),
        ("mc", "Which is not an important aspect of prayer?", ["Volume", "Thanksgiving", "Repentance", "Listening"], "Volume"),
        ("tf", "Jesus at prayer", "Jesus prayed more than anyone else.", True),
        ("tf", "Samuel's prayer", "Samuel's prayer says God will exalt the proud.", False),
        ("tf", "David's consequences", "David is forgiven and escapes the consequences.", False),
        ("mc", "Which is not a contrast in Samuel and Kings?", ["Righteous and wicked", "Proud and humble", "Faithful and faithless", "Protestant and Catholic"], "Protestant and Catholic"),
        ("mc", "The promise to David is called what?", ["The Templar promise", "The messianic promise", "The Israelite creed", "The Davidic exhortation"], "The messianic promise"),
        ("mc", "Solomon resembles Pharaoh in which way?", ["Slave labor", "Wealth", "Idolatry", "All of these"], "All of these"),
    ])
    place(w4, cid, "w4talk", "Week 4 Response", [research("w4-research", "Week 4 Response")])
    w4.append(radical(3))
    add("Week 4 - Prayer", w4)

    w5 = [
        article("Week 5 Objectives", "Learn the why and the how of worship, and consider proximity to God. Then take a short break before the next course."),
        article("Disciplined Worship", "This week's formation theme is disciplined worship."),
        doc("Why and How of Worship"),
        clip("Worship and the Affections"),
        doc("Lifestyle of Worship"),
        vid("Clear the Stage", "6smGew7dGto"),
        article("Bible Study: Poetry and Wisdom", "The reading is the books of poetry and wisdom."),
        vid("The Art of Biblical Poetry", "q9yp1ZXbsEg"),
        vid("Psalms", "dpny22k_7uk"),
        vid("Proverbs", "Gab04dPs_uA"),
    ]
    place(w5, cid, "w5", "Week 5 Quiz", [
        ("mc", "Who is the ultimate worship leader?", ["David", "Jesus", "Kari Jobe", "Solomon"], "Jesus"),
        ("tf", "Confession", "Confession disarms the enemy.", True),
        ("tf", "The whole life", "Worship encompasses the whole life.", True),
        ("mc", "Which is not a way to battle idolatry?", ["Gratefulness", "Serving and encouraging", "Heart and mind", "Go to church more often"], "Go to church more often"),
        ("tf", "Insiders", "Psalms is a prayer book for insiders.", False),
        ("tf", "Slow reading", "Psalms is designed for a lifetime of slow reading.", True),
        ("mc", "Which couplet pattern was not mentioned?", ["Complete", "Deepen", "Contrast", "Irony"], "Irony"),
        ("mc", "Wisdom literature addresses which question?", ["How do we live a good life?", "Is God real?", "Why are we here?", "Why is there evil?"], "How do we live a good life?"),
    ])
    place(w5, cid, "w5talk", "Week 5 Response", [research("w5-research", "Week 5 Response")])
    w5.append(radical(4))
    w5.append(article("Next course", "Weeks 1-5 are complete. Weeks 6-9 open as the next course. Quizzes may be taken again. The questions stay the same and prepare you for the final exam."))
    add("Week 5 - Worship", w5)
    return course(cid, "FXP-26b-INT1", "Forerunner: Weeks 1-5", chapters, "Weeks 1-5 address spiritual formation. You will make a spiritual growth plan, take strengths and gifts assessments, and study calling and who God has created you to be. " + BOOK)


def int2():
    cid = "forerunner-weeks-6-9"
    chapters = []

    def add(title, steps):
        chapters.append(chapter(title, steps))

    add("Welcome", [
        article("Weeks 6-9", "These weeks move into basic theology and doctrine: who God is, and what your relationship to him is. The questions include: Is God real? Who is Jesus? Why did he die? Complete Weeks 1-5 first. " + BOOK),
    ])
    w6 = [
        article("Week 6 Objectives", "Study the nature and character of God, the basics of theism, and Old Testament prophecy. We do not have time here to dive deeply into every argument."),
        doc("Video Chat: Inspire a Shared Vision"),
        article("Is God Real?", "Basic doctrines this week: Is God real? The lesson sets atheism, agnosticism, and theism side by side."),
        article("Dealing with Doubt", "The lesson takes up the problem of evil and Hebrews 11:6."),
        vid("Four New Arguments", "gIorXcloIac"),
        doc("Arguments for God's Existence"),
        vid("Science and God", "UjGPHF5A6Po"),
        doc("Understanding God's Nature"),
        article("The Trinity, part 1", "The lesson holds three words together: unity, equality, and distinction. God is just and loving and God and powerful."),
        vid("The Trinity, part 2", "eAvYmE2YYIU"),
        article("Bible Study: Prophecy and Exile", "If we ever hope to hear the prophets, we read them as covenant messengers, not as a puzzle."),
        vid("Reading the Prophets", "edcqUu_BtN0"),
        vid("How to Read the Prophets, extra 1", "d0A6Uchb1F8"),
        vid("How to Read the Prophets, extra 2", "kE6SZ1ogOVU"),
        vid("Jeremiah", "RSK36cHbrk0"),
    ]
    place(w6, cid, "w6", "Week 6 Quiz", [
        ("tf", "Jeremiah and the nations", "Jeremiah has no concern for other people groups.", False),
        ("mc", "God's love is real, no matter what you do which of these?", ["Feel", "Think", "See", "Hear"], "Feel"),
        ("mc", "Which is not a major concern in the prophets?", ["Covenant", "Repentance", "The day of the Lord", "Legalism"], "Legalism"),
        ("mc", "Which is not one of the three Trinity words from the lesson?", ["Unity", "Personhood", "Equality", "Distinction"], "Personhood"),
        ("mc", "Which is not one of Frank Pastore's four big bangs?", ["Biological", "Anthropological", "Psychological", "Theological"], "Theological"),
        ("tf", "The exile", "The exile shows a cruel God and no hope.", False),
        ("tf", "The prophets' method", "The prophets were called to deliver the message through physical combat.", False),
        ("tf", "One God, three persons", "There is one God in three persons.", True),
        ("tf", "A finely tuned universe", "The videos argue that a finely tuned universe points to an intelligent designer.", True),
        ("tf", "Theism", "Theism means that God does not exist.", False),
    ])
    place(w6, cid, "w6talk", "Week 6 Conversation", [post("w6-post", "Week 6 Conversation")])
    w6.append(article("Radical this week", "There is no chapter review this week. Rest, catch up, or read ahead in chapter 5."))
    add("Week 6 - Is God Real?", w6)

    w7 = [
        article("Week 7 Objectives", "Study faith and salvation, and faith in the middle of struggle."),
        talk(cid, "w7-meet", "Halfway Meeting", "Meet your mentor this week or next. Talk about progress on the growth plan, what you are doing well, what needs work, and one key lesson.", 400),
        article("What Is Faith?", "Basic doctrines this week deal exclusively with faith."),
        doc("Activate Your Faith"),
        doc("Saved by Faith"),
        doc("Finding God When He Feels Far"),
        doc("Practicing Confession"),
        article("Bible Study: Israel's Rebirth", "The reading is prophecy around the return from exile."),
        vid("The Way of Exile", "XzWpa0gcPyo"),
        vid("The Way of Exile, extra 1", "9cSC9uobtPM"),
        vid("The Way of Exile, extra 2", "JydNSlufRIs"),
        vid("Ezra and Nehemiah", "MkETkRv9tG8"),
        doc("Resist and Remain"),
    ]
    place(w7, cid, "w7", "Week 7 Quiz", [
        ("mc", "Who led the spiritual reform after the exile?", ["Zerubbabel", "Ezra", "Nehemiah", "Cyrus"], "Ezra"),
        ("tf", "A phone call", "Calling is likened to a telephone conversation.", False),
        ("mc", "The struggle of the return included what?", ["Leadership", "Displaced people", "A ruined land", "All of these"], "All of these"),
        ("mc", "The people were exiled in which place?", ["Egypt", "Persia", "Macedonia", "Babylon"], "Babylon"),
        ("tf", "Works", "We are saved by works, not by faith.", False),
        ("tf", "Loyalty and subversion", "Daniel holds a tension between loyalty and subversion.", True),
        ("tf", "Two kinds of faith", "There is no difference between natural faith and spiritual faith.", False),
        ("order", "Faith is a first word and a second word. Put the two words from the lesson in order.", ["decision", "declaration"]),
        ("mc", "Being declared righteous is called what?", ["Adoption", "Election", "Justification", "Sanctification"], "Justification"),
        ("tf", "Exile and the human condition", "Exile is a symbol of the human condition.", True),
    ])
    place(w7, cid, "w7talk", "Week 7 Response", [research("w7-research", "Week 7 Response")])
    w7.append(radical(5))
    add("Week 7 - What Is Faith?", w7)

    w8 = [
        article("Week 8 Objectives", "Answer the myths about Jesus, solidify the truths, and name the implications."),
        talk(cid, "w8-meet", "Second Meeting", "Schedule the second meeting with your mentor.", 80),
        article("Who Is Jesus?", "Basic doctrines this week ask who Jesus is. The lesson points to the challenge associated with C. S. Lewis."),
        doc("The Case for Christ"),
        doc("What We Can Know about Jesus"),
        doc("Christology"),
        vid("Son of Man", "z6cWEcqxhlI"),
        vid("Atonement", "G_OlRWGLdnw"),
        article("Bible Study: The Gospels", "The reading turns to the Gospels."),
        clip("Israel's Messianic Expectation"),
        clip("Jesus Is Messiah"),
        vid("Luke 1-2", "_OLezoUvOEQ"),
        vid("Seasons", "cFEwV77n1Ng"),
        vid("Luke 19-23", "_unHmAf7INk"),
        vid("Luke 24", "Vb24Lk1Oh5M"),
        article("Luke's two volumes", "Luke concludes his first volume and points to the second, the book of Acts."),
    ]
    place(w8, cid, "w8", "Week 8 Quiz", [
        ("mc", "How do we participate in Jesus' death and resurrection?", ["Water baptism", "Communion", "Animal sacrifice", "Water baptism and communion"], "Water baptism and communion"),
        ("mc", "Why is it called gospel, good news?", ["He has authority over death", "He took the punishment", "He proved he is the Son of God", "He opened the way of forgiveness", "All of these"], "All of these"),
        ("mc", "How many days passed before the ascension?", ["3", "7", "21", "40"], "40"),
        ("mc", "Reconciliation through sacrifice is called what?", ["Sanctification", "Atonement", "Justification", "Adoption"], "Atonement"),
        ("tf", "The birth stories", "The birth stories symbolize a wrathful judge.", False),
        ("tf", "Good news", "Gospel means good news.", True),
        ("tf", "Victory", "He took our sins and was victorious over evil.", True),
        ("mc", "Jesus came as the what?", ["Friend", "Judge", "Messiah", "Teacher"], "Messiah"),
        ("tf", "Half and half", "Jesus was 50 percent God and 50 percent man.", False),
        ("mc", "Which theory in the lesson attacks the bodily resurrection? The recorded key is Hallucination Theory.", ["Conspiracy", "Hallucination Theory", "Swoon", "Myth"], "Hallucination Theory"),
    ])
    place(w8, cid, "w8talk", "Week 8 Response", [research("w8-research", "Week 8 Response")])
    w8.append(article("Radical this week", "There is no chapter review this week."))
    add("Week 8 - Who Is Jesus?", w8)

    w9 = [
        article("Week 9 Objectives", "Ask who the Spirit is, and trace the presence of God from the Old Testament to the New. In the Old Testament the Spirit came upon people at certain times."),
        article("Upcoming Work", "Weeks 10-12 include the final project, the final exam, and the optional spiritual formation journal. Study guides open in that course."),
        article("The Holy Spirit", "Basic doctrines this week are about the Holy Spirit."),
        vid("Holy Spirit", "oNNZO9i1Gjc"),
        doc("Pneumatology"),
        doc("Fruit of the Spirit"),
        article("Take a moment", "Take just a moment with the fruit of the Spirit."),
        article("The Spirit and the Word", "The lesson is the Spirit's work of illumination."),
        clip("Studying the Bible"),
        article("Bible Study: Acts", "The reading is the book of Acts and the presence of God. The prophets, inspired by the Spirit, pointed ahead. Ezekiel's temple vision is in Ezekiel 40-48."),
        article("The Day of Pentecost", "You will be my witnesses to the ends of the earth (Acts 1:8). The people of God become a temple of the Holy Spirit."),
        vid("Acts 1-7", "JQhkWmFJKnA"),
        vid("Acts 8-12", "oiVAbkINtRU"),
    ]
    place(w9, cid, "w9", "Week 9 Quiz", [
        ("mc", "Who watched Stephen being stoned?", ["Jesus", "Saul", "Peter", "Satan"], "Saul"),
        ("mc", "What is the purpose of Spirit baptism?", ["Empowerment to witness", "Tongues for their own sake", "To make someone perfect", "To make someone immune"], "Empowerment to witness"),
        ("tf", "Why Pentecost matters", "The lesson lists Jesus' ascension as a reason Pentecost is significant.", False),
        ("tf", "Bookends", "The fruit of the Spirit is bookended by love and self-control.", True),
        ("tf", "Pneumatology", "Pneumatology has to keep a balance.", True),
        ("tf", "Greater than the temple", "Jesus is greater than the temple.", True),
        ("tf", "Seeking tongues", "Spirit baptism comes from seeking tongues.", False),
        ("tf", "Earth, wind, and fire", "The symbols of Pentecost are earth, wind, and fire.", False),
        ("tf", "Joel's words", "Peter quoted Joel.", True),
        ("tf", "Inward and outward", "The fruit is produced inwardly and outwardly.", True),
    ])
    place(w9, cid, "w9talk", "Week 9 Conversation", [post("w9-post", "Week 9 Conversation")])
    w9.append(radical(6))
    w9.append(article("Next course", "Weeks 10-12 take up Pentecostal uniqueness."))
    add("Week 9 - The Holy Spirit", w9)
    return course(cid, "FXP-26b-INT2", "Forerunner: Weeks 6-9", chapters, "Weeks 6-9 move into basic theology and doctrine, helping you understand who God is and what your relationship is to him. " + BOOK)


ESSAY = (
    "This essay is required. Choose the option that fits where the Lord is leading you. "
    "Option 1: Write about 600 words on what you learned across these 12 weeks. What has God been speaking through the course? How has Forerunner helped you discover and walk worthy of your calling? How has your understanding of following Christ and serving in ministry changed? "
    "Option 2, for a possible Messenger College submission: Write a 6-page paper on your strengths and weaknesses and a strategic growth plan, a Rule of Life. Use at least 6 unique resources besides the Bible and the Forerunner lessons. Suggested shape: 1-2 pages on the week 1 assessments and whether they seemed accurate; 1-2 pages on your areas of weakness and what has blocked the next step; 1-2 pages of strategies and the Rule of Life; 1-2 pages on how you will practice those rhythms. Cite the 6 sources in a bibliography, and proofread."
)


def int3():
    cid = "forerunner-weeks-10-12"
    chapters = []

    def add(title, steps):
        chapters.append(chapter(title, steps))

    add("Welcome", [
        article("Weeks 10-12", "These weeks are Pentecostal uniqueness: your role as a Pentecostal believer, looking back at the heritage of Pentecostal Church of God and then forward. Complete Weeks 1-5 and Weeks 6-9 first. " + BOOK),
    ])
    w10 = [
        article("Week 10 Objectives", "Name Pentecostal distinctives, clarify the Pentecostal message, and remember the essay and the exam."),
        doc("Lead Like a Forerunner, part 1"),
        doc("Video Chat: Encourage the Heart"),
        article("What Is a Pentecostal?", "Empowerment to witness belongs with the Great Commission."),
        doc("Engage the World"),
        clip("Engage the World, lecture"),
        doc("Engage the World, notes"),
        doc("Romans Road"),
        article("There is no Plan B", "We are the plan of God. There is no Plan B."),
        vid("The Gift of a Bible", "6md638smQd8"),
        vid("A renowned atheist, extra", "JlZKIPO136c"),
        article("Bible Study: The Growing Church", "We will study some of Paul's letters after Acts."),
        vid("Acts 13-20", "fglsbcGSr3A"),
        vid("Acts 21-28", "FJsiwOB0Pvg"),
        article("Modern readers", "Luke writes so that any modern-day reader can see how the story continues."),
        vid("Romans 1-4", "ej_6dVdJSIU"),
    ]
    place(w10, cid, "w10", "Week 10 Quiz", [
        ("mc", "Paul's story resembles the Passion week in which way?", ["He is beaten", "He stands trial", "He shares the Lord's Supper", "All of these"], "All of these"),
        ("mc", "How many missionary journeys does the lesson count?", ["2", "3", "4", "5"], "3"),
        ("tf", "Apostle to the Jews", "Paul is the apostle to the Jews.", False),
        ("tf", "Undermining religion", "Paul was persecuted for undermining the religion of his day.", True),
        ("tf", "Loose ends", "Luke ties up every loose end.", False),
        ("mc", "Pentecostal implies which of these?", ["We are empowered to witness", "We are the chosen ones", "The point is tongues", "We are emotionally detached"], "We are empowered to witness"),
        ("order", "Jesus became what we are, so that we might become what he is. Put the two words in order.", ["human", "righteous"]),
        ("tf", "Plan B", "We are God's Plan B.", False),
        ("mc", "Why does Romans matter in the lesson?", ["It is only about the Spirit", "It describes the process of salvation", "It is only about guilt", "It is only a literary masterpiece"], "It describes the process of salvation"),
        ("tf", "John 3:16-17", "John 3:16-17 says God so loved, and God so saved.", True),
    ])
    place(w10, cid, "w10talk", "Week 10 Conversation", [post("w10-post", "Week 10 Conversation")])
    w10 += [
        radical(7),
        doc("Final Exam Study Guide"),
        talk(cid, "essay-prompt", "Essay Prompt", ESSAY, 2500),
        talk(cid, "journal-note", "Optional Journal", "The optional project is the eight journal entries named in Weeks 1-5, submitted as one document. You may instead write that you did not take part.", 40),
    ]
    add("Week 10 - Engage the World", w10)

    w11 = [
        article("Week 11 Objectives", "Look at the first-century church and at Pentecostal Church of God in the twentieth century."),
        doc("Lead Like a Forerunner, part 2"),
        talk(cid, "w11-meet", "Final Meeting", "Hold the final meeting with your mentor within two weeks.", 80),
        article("Pentecostal Church of God", "Pentecostal Church of God was founded in 1919. The lesson names W. C. Thompson and Ida Tribett."),
        doc("Azusa Street"),
        vid("The Five Eras", "Yl8Tc2uz7M0"),
        vid("The Five Eras, extra 1", "xSsQAJm1rHc"),
        vid("The Five Eras, extra 2", "T03TbsSmnR8"),
        article("Bible Study: The Letters", "The reading turns to the letters."),
        vid("1 Corinthians", "yiHf8klCCc4"),
        article("A dare", "1 Corinthians is a dare to live on mission."),
        vid("Philippians", "oE9qqW1-BkU"),
    ]
    place(w11, cid, "w11", "Week 11 Quiz", [
        ("mc", "Philippians 2 is about what?", ["The identity and nature of Jesus", "Paul's private struggles only", "A call to ignore persecution", "The Law as the center"], "The identity and nature of Jesus"),
        ("mc", "Which was not a Corinth problem in the lesson?", ["Division", "Immorality", "Disorder in worship", "Lack of leadership"], "Lack of leadership"),
        ("mc", "Which is not a Pentecostal Church of God era in the lesson?", ["Joplin", "Ottumwa", "Kansas City", "Springfield"], "Springfield"),
        ("mc", "Where and when was Pentecostal Church of God founded?", ["Chicago, 1914", "Chicago, 1919", "Los Angeles, 1906", "Los Angeles, 1919"], "Chicago, 1919"),
        ("tf", "Written on a ship", "Philippians was written on a ship.", False),
        ("tf", "Corinth", "Corinth stands for modern urban centers.", True),
        ("tf", "A nineteenth-century start", "Parham was the founder, and there was no Pentecostal life before the nineteenth century.", False),
        ("tf", "1942", "In 1942 this fellowship was among the fastest growing Pentecostal groups in the United States.", True),
        ("tf", "Missional", "Pentecostal Church of God is a missional movement marked by unity and diversity.", True),
    ])
    place(w11, cid, "w11talk", "Week 11 Conversation", [post("w11-post", "Week 11 Conversation")])
    w11.append(radical(8))
    add("Week 11 - The Growing Church", w11)

    w12 = [
        article("Week 12 Objectives", "Tie up loose ends, look forward, and name the next steps."),
        doc("Lead Like a Forerunner, part 3"),
        talk(cid, "w12-meet", "Processing Growth", "Use the meeting with your mentor to process what has grown.", 200),
        clip("Celebration"),
        doc("Celebration"),
        article("A second century", "The lesson looks at Pentecostal Church of God across many nations. We now stand at a critical moment."),
        doc("One Mission, One Movement"),
        article("A word from Wayman Ming Jr.", "The lesson quotes Dr. Wayman Ming Jr. on one mission and one movement. The full page is not on this page."),
        vid("Second-Century Pentecostal Church of God", "3Zx3PeGevxA"),
        vid("Second-Century Pentecostal Church of God, extra 1", "1b53W0m7I24"),
        vid("Second-Century Pentecostal Church of God, extra 2", "h1iHdze5Ea4"),
        article("Bible Study: The End", "The reading turns to the end of the story. An illustration is named in the lesson and is not on this page."),
        vid("The Day of the Lord", "tEBc2SSW04"),
        vid("The Day of the Lord, extra 1", "5nvVVcYD-0w"),
        vid("The Day of the Lord, extra 2", "QpnIrbq2bKo"),
        doc("Tying It All Together"),
        talk(cid, "w12-note", "Week 12 Note", "There is no required group post this week. Use the time for the essay. The old forum login is not part of this course.", 40),
        radical(9),
    ]
    add("Week 12 - The Coming Kingdom", w12)

    final = [article("Final Projects", "The exam draws on the weekly quizzes. The essay uses the prompt from week 10.")]
    place(final, cid, "final", "Final Exam", [
        ("mc", "Revelation circles back to Genesis. Jesus' work represents what?", ["An underdog victory", "The cosmic solution", "A blessed life only", "The fall of man"], "The cosmic solution"),
        ("tf", "John's readers", "John wrote to specific people in a specific context.", True),
        ("order", "Pentecostal Church of God is a first phrase with a second phrase. Put the two phrases in order.", ["global church", "global mission"]),
        ("mc", "Where and when was Pentecostal Church of God founded?", ["Chicago, 1914", "Chicago, 1919", "Los Angeles, 1906", "Los Angeles, 1919"], "Chicago, 1919"),
        ("tf", "Before the nineteenth century", "There was no Pentecostal life before Parham and the nineteenth century.", False),
        ("tf", "A missional movement", "Pentecostal Church of God is a missional movement.", True),
        ("tf", "Apostle to the Jews", "Paul is the apostle to the Jews.", False),
        ("tf", "Undermining religion", "Paul was persecuted for undermining the religion of his day.", True),
        ("mc", "Pentecostal implies which of these?", ["We are empowered to witness", "We are the chosen ones", "The point is tongues", "We are emotionally detached"], "We are empowered to witness"),
        ("mc", "Why does Romans matter?", ["It is only about the Spirit", "It describes the process of salvation", "It is only about guilt", "It is only a literary masterpiece"], "It describes the process of salvation"),
        ("mc", "What is the purpose of Spirit baptism?", ["Empowerment to witness", "Tongues for their own sake", "To make someone perfect", "To make someone immune"], "Empowerment to witness"),
        ("tf", "Why Pentecost matters", "The lesson lists Jesus' ascension as a reason Pentecost is significant.", False),
        ("tf", "Pneumatology", "Pneumatology has to keep a balance.", True),
        ("tf", "Seeking tongues", "Spirit baptism comes from seeking tongues.", False),
        ("mc", "Which is not a role of the Holy Spirit in the lesson?", ["Commissioning", "Convicting", "Illumination", "Regeneration"], "Commissioning"),
        ("mc", "How do we participate in Jesus' death and resurrection?", ["Water baptism", "Communion", "Animal sacrifice", "Water baptism and communion"], "Water baptism and communion"),
        ("mc", "Why is it called good news?", ["He has authority over death", "He took the punishment", "He proved he is the Son of God", "He opened the way of forgiveness", "All of these"], "All of these"),
        ("mc", "Reconciliation through sacrifice is called what?", ["Sanctification", "Atonement", "Justification", "Adoption"], "Atonement"),
        ("tf", "Victory", "He took our sins and was victorious over evil.", True),
        ("tf", "Half and half", "Jesus was 50 percent God and 50 percent man.", False),
        ("mc", "Who led the spiritual reform after the exile?", ["Zerubbabel", "Ezra", "Nehemiah", "Cyrus"], "Ezra"),
        ("mc", "The people were exiled in which place?", ["Egypt", "Persia", "Macedonia", "Babylon"], "Babylon"),
        ("tf", "Works", "We are saved by works, not by faith.", False),
        ("order", "Faith is a first word and a second word. Put them in order.", ["decision", "declaration"]),
        ("mc", "Being declared righteous is called what?", ["Adoption", "Election", "Justification", "Sanctification"], "Justification"),
        ("mc", "God's love is real, no matter what you do which of these?", ["Feel", "Think", "See", "Hear"], "Feel"),
        ("mc", "Which is not a major concern in the prophets?", ["Covenant", "Repentance", "The day of the Lord", "Legalism"], "Legalism"),
        ("mc", "Which is not one of the three Trinity words from the lesson?", ["Unity", "Personhood", "Equality", "Distinction"], "Personhood"),
        ("tf", "One God, three persons", "There is one God in three persons.", True),
        ("tf", "Theism", "Theism means that God does not exist.", False),
        ("tf", "Why you do it", "The big issue is not what you do. It is why, how, and for whom.", True),
        ("tf", "A select few", "Only a select few have been called.", False),
        ("mc", "The primary call is which of these?", ["By him, to him, and for him", "Everywhere and everything", "To a specific task", "To go to heaven"], "By him, to him, and for him"),
        ("mc", "Which event in Numbers led to 40 years of wandering?", ["Balaam's donkey", "The bronze serpent", "Complaints about food and water", "Refusal to enter the promised land"], "Refusal to enter the promised land"),
        ("mc", "What is the significance of Mount Sinai?", ["It is their place of escape", "It is where they actually meet God", "It is an oasis", "It seals their fate"], "It is where they actually meet God"),
        ("mc", "Finish the line: What man planned for evil,", ["God planned for good", "God's grace allowed", "God was helpless to repair", "God demolished in the flood"], "God planned for good"),
        ("mc", "Which is the order of the three patriarchs?", ["Isaac, Jacob, Joseph", "Abraham, Isaac, Jacob", "Abraham, Jacob, Esau", "Abraham, Jacob, Joseph"], "Abraham, Isaac, Jacob"),
        ("mc", "God speaks in four primary ways. Which was not one of them?", ["Through his Word", "Through circumstance", "Through emotion", "Through people"], "Through emotion"),
        ("tf", "The whole life", "Worship encompasses the whole life.", True),
        ("mc", "Who is the ultimate worship leader?", ["David", "Jesus", "Kari Jobe", "Solomon"], "Jesus"),
        ("mc", "Which is not an important aspect of prayer?", ["Volume", "Thanksgiving", "Repentance", "Listening"], "Volume"),
        ("mc", "Why practice the disciplines?", ["To look good", "So that God does whatever we want", "For the depth of relationship with God", "Because discipline is salvation"], "For the depth of relationship with God"),
        ("mc", "Spiritual gifts build the church through what?", ["Self-control", "Love", "Order", "Prophecy"], "Love"),
        ("tf", "Giftedness", "God usually calls along the line of giftedness.", True),
        ("mc", "The promise to David is called what?", ["The Templar promise", "The messianic promise", "The Israelite creed", "The Davidic exhortation"], "The messianic promise"),
        ("tf", "David's consequences", "David is forgiven and escapes the consequences.", False),
        ("mc", "Wisdom literature addresses which question?", ["How do we live a good life?", "Is God real?", "Why are we here?", "Why is there evil?"], "How do we live a good life?"),
        ("tf", "Slow reading", "Psalms is designed for a lifetime of slow reading.", True),
        ("mc", "Which is not part of the Judges cycle?", ["Repentance", "Deliverance", "Oppression", "Prosperity"], "Prosperity"),
        ("mc", "Jericho and Ai show what?", ["God's faithfulness and Israel's failure", "God's victory and humility", "God's wrath and victory", "None of these"], "God's faithfulness and Israel's failure"),
    ])
    final += [
        talk(cid, "essay", "Essay", ESSAY, 2500),
        talk(cid, "project", "Optional Project", "Submit the eight journal entries as one document, or write that you did not take part.", 40),
        article("Almost Done", "The exam and the essay finish the required work."),
    ]
    add("Final Projects", final)
    add("Where to Go From Here", [
        doc("Next Steps"),
        link("About credentials", "https://www.pcg.org/about/credentials", "Questions about credentials are answered on the Pentecostal Church of God credentials page. A photo and a pastoral reference letter are part of an application. Minister studies are listed at https://www.pcg.org/multiply/minister-studies. The forms file is named in the lesson and is not on this page."),
        talk(cid, "survey", "Closing Survey", "How has the Forerunner Experience shaped you over these 12 weeks? What stories would you share? What are the biggest issues for your generation, and how could Pentecostal Church of God equip people under 30? Who was your mentor, and what would you thank them for or ask them to change? What weekly content helped, and what would you change? Then say where you stand: whether you intend to pursue ministry credentials; whether you understand your calling and gifts more clearly; whether you know what it means to be a Forerunner; whether the content was simple and informative; whether a week took about three hours or less; whether the group conversations stirred collaboration; whether your mentor was knowledgeable, available, encouraging, and helpful in the meetings; whether learning beside peers mattered; whether you gained mentorship and new relationships; and whether the online lessons were clear and easy to follow.", 750),
        vid("Final Words", "6Vh_kKNV-Hc"),
        article("Ephesians 4:1-6", "Walk worthy of the calling you have received."),
    ])
    return course(cid, "FXP-26b-INT3", "Forerunner: Weeks 10-12", chapters, "Weeks 10-12 are Pentecostal uniqueness: your role as a Pentecostal believer, and the heritage of Pentecostal Church of God. " + BOOK)


def reviews():
    cid = "forerunner-book-reviews"
    chapters = [chapter("Start Here", [
        article("Book Reviews", BOOK + " Read each chapter before you answer. Chapters 1-4 come first. The later chapters follow."),
    ])]

    def add(title, steps):
        chapters.append(chapter(title, steps))

    ch1 = []
    place(ch1, cid, "ch1", "Chapter 1", [
        ("order", "If the first blank is who he says he is, put these five words in blank order: person, his promises, satisfaction, culture, abandonment to him.", ["Jesus", "promises", "satisfaction", "culture", "abandonment"]),
        ("order", "Jesus called them to the first word. Put these five words in blank order.", ["abandon", "uncertainty", "danger", "denunciation", "crucify"]),
        ("order", "The cost of non-discipleship. Put these five words in blank order.", ["trinkets", "invitation", "infinite", "knowing", "experiencing"]),
        ("tf", "Chapter 1", "I read chapter 1 of Radical in full, with the goal of understanding and growing.", True),
    ])
    ch1 += [
        talk(cid, "c1-q", "Chapter 1 Questions", "Platt was confronted by two big questions. What are they? In Luke 9, write the three responses Jesus gives the three inquirers. Was he using a gimmick, or what was he really doing? In 4 or 5 sentences, how can we twist Jesus into a version we are comfortable with and end up worshiping ourselves? Who does non-discipleship affect, and how? What two commitments must we make if we are serious about radical faith?", 1250),
    ]
    add("Chapter 1 - Someone Worth Losing Everything For", ch1)

    prompts = [
        ("Chapter 2 - Too Hungry for Words", [
            "Do you fear that interest in the Bible has faded? In 3 or 4 sentences, is God's Word enough for you?",
            "Finish the statement from the chapter: Fundamentally, the gospel is what?",
            "God is both a loving Father and a wrathful judge. List five other attributes of God.",
            "Complete the sentence from the chapter about eternal truths, looking at God in his Word, greater awe, and deeper devotion. The option words in the lesson are promises, truths, realities, awe, worship, love, God, ourselves, and others. Write the sentence as you understand it from the chapter.",
            "In 3 to 5 sentences, compare the modern-day gospel and the biblical gospel.",
            "Platt tells of two people martyred for Christ. In 3 or 4 sentences, what makes the stories remarkable?",
            "Why did God turn his face away from Jesus on the cross?",
            "In 2 or 3 sentences, why is Jesus no longer one to be accepted or invited in, but one infinitely worth immediate and total surrender?",
            "What is the only proper response to the revelation of God in the gospel?",
            "Confirm that you read chapter 2 of Radical in full.",
        ]),
        ("Chapter 3 - Beginning at the End of Ourselves", [
            "Finish Platt's three sentences: The question for us is what? The problem for us is what? The challenge for us is what?",
            "What dangerous assumption sits under the American dream, and what subtly fatal goal goes with it?",
            "In two or more sentences, how does the gospel contradict that assumption?",
            "In two or more sentences, how does the gospel contradict that goal?",
            "In three or more sentences, why does God put people where they are desperate for his power? Use Joshua and Jericho if you wish.",
            "The chapter asks you to connect events in Acts 1 through 13 with what God did. Using the chapter, match the scenes in your own words. Do not guess from memory if the book is beside you.",
            "In 3 to 5 sentences, do you seek the power of the Holy Spirit? What do you need from him now?",
            "Complete the sentence about God giving his people everything they need according to his life in them. Write it as you understand it from the chapter.",
            "The lesson asks whether the Spirit's presence means we need not plan or organize. Answer in 2 or 3 sentences.",
            "Confirm that you read chapter 3 of Radical in full.",
        ]),
        ("Chapter 4 - The Great Why of God", [
            "Complete the sentence: Jesus commands us to go to the ends of the earth, and anything less than radical devotion is unbiblical. Write the line as you understand it from the chapter.",
            "What is the two-fold purpose behind the creation of the human race in Genesis 1?",
            "What is the great why, the final global purpose of God in Scripture?",
            "Is 'God loves me' the total essence of biblical Christianity? In 1 or 2 sentences, why or why not, and if not, what is the total message?",
            "If God's purpose is to exalt himself, does that make him selfish? In 2 or 3 sentences, what is Platt's response?",
            "Jesus has not merely called us to go to all nations. What did he do instead?",
            "By thinking that only a few are called to go, what line have we drawn between obligations and privileges? Write the sentence from the chapter in your own words.",
            "In 3 or 4 sentences, what is Platt saying when he asks whether anything less than passionate involvement in global mission sells God short? How does that move you?",
            "Confirm that you read chapter 4 of Radical in full.",
        ]),
        ("Chapter 5 - The Multiplying Community", [
            "Write out the Great Commission, Matthew 28:19-20.",
            "What was the megastrategy of Jesus?",
            "Complete the sentence about the right people, a community, equipped to carry out God's purpose. Write it as you understand it from the chapter.",
            "Is making disciples easy? Explain in 2 or 3 sentences.",
            "List the three major components of disciple making in this chapter.",
            "Complete the sentence: disciple making is not a call for others to come to us, but a command for us to go. Write it from the chapter.",
            "Complete the sentence: disciple making is a relationship, and sharing the life of Christ. Write it from the chapter.",
            "Teaching is not confined to a classroom. What was the perpetual classroom for Jesus, and what did it provide?",
            "In 2 or 3 sentences, why must the body of Christ reproduce the message, not only receive it?",
            "In 3 or 4 sentences, contrast a church that merely disinfects Christians with a body that disciples them.",
            "In 3 to 5 sentences, how has this chapter challenged you, and how is Forerunner training you to go?",
            "Confirm that you read chapter 5 of Radical in full.",
        ]),
        ("Chapter 6 - How Much Is Enough?", [
            "Does caring for the poor earn salvation? If not, what is the means of salvation, and what is its basis?",
            "Complete the sentence about concern for the poor and whether Christ is in our hearts. Write it from the chapter.",
            "In 3 or 4 sentences, might materialism be a blind spot in your Christianity?",
            "Is wealth inherently evil? If not, explain the truth of the matter in two or more sentences.",
            "In Luke 16, the rich man and Lazarus: which character do you identify with, and why, in 3 or more sentences?",
            "In Mark 10, what was Jesus exposing in the rich young ruler, and what did that man need most?",
            "What two common errors do people make when they read the story of the rich young ruler?",
            "Complete the sentence: Jesus is not a respectable teacher giving options. He is Lord and he gives commands. Write it from the chapter.",
            "If wealth is not inherently evil, why do we give it away?",
            "What word does Platt use for the struggle against materialism, and why does the word matter? Explain in 2 or 3 sentences.",
            "Complete the sentence about money as a sign of our spiritual condition and our destination. Write it from the chapter.",
            "Confirm that you read chapter 6 of Radical in full.",
        ]),
        ("Chapter 7 - There Is No Other Plan", [
            "Platt lists seven truths in Romans about people who have never heard of Jesus, each tied to a verse. Using the chapter, connect each truth to the verse he uses.",
            "The divine plan has six movements: God sends his servants, his servants preach, people hear, hearers believe, believers call, and everyone who is called is saved. Put them in the order the chapter gives, in your own notes.",
            "What is the one potential breakdown in that plan? What is God's Plan B? Explain in 2 or 3 more sentences.",
            "Platt says we do not have time to waste our lives on an American dream. Why?",
            "We often ask what God wants us to do, when the will of God is already clear. What answer does Platt give?",
            "The question is not whether we can find God's will. It is whether we will obey it. Write 4 or more sentences.",
            "Confirm that you read chapter 7 of Radical in full.",
        ]),
        ("Chapter 8 - Living When Dying Is Gain", [
            "When Jesus sends his disciples, he says they will be surrounded by people of great need. What four words, each starting with D, does Platt use?",
            "Do you assume God's will is always safe? Has that changed? Explain in 3 or 4 sentences.",
            "How do we know that we will be betrayed, hated, and persecuted?",
            "What does ICHTHUS mean, and why does it matter?",
            "In 3 or more sentences, what is the difference between the church as a troop carrier and the church as a luxury liner? Which should the church be?",
            "What is the reward of the American dream, where is it found, and how does the reward of Christ surpass it?",
            "Complete the sentence about Satan's attack serving God's purpose and providing salvation. Write it from the chapter.",
            "In 'His sovereignty, our safety' and 'His love, our security,' what two reasons does Platt give that we have nothing to fear?",
            "Jesus says the worst that can happen is that we are killed. How can that comfort us?",
            "What one truth do the stories of John Paton, Jim Elliot, and C. T. Studd illustrate?",
            "Complete the sentence: this world is not your home. Write it from the chapter.",
            "Confirm that you read chapter 8 of Radical in full.",
        ]),
        ("Chapter 9 - The Radical Experiment", [
            "List the three claims this book makes.",
            "What five practices does Platt ask readers to hold for a year?",
            "In Matthew 9, why does Jesus look at the crowds and then tell the disciples to pray?",
            "Complete the sentence about the Bible's power to restore, renew, and redeem. Write it from the chapter.",
            "What four factors should shape where and how you give?",
            "How could giving 2 percent of your time in another cultural context affect the other 98 percent?",
            "In 3 or 4 sentences, why does a multiplying community, a church, matter?",
            "Elisabeth Elliot's story says a martyr's death is normal obedience when you follow a Savior who died on a cross. In 3 or 4 sentences, how can radical obedience become the norm?",
            "After you pray about the experiment, what is the most important lesson you learned from Radical? Write 4 or 5 sentences.",
            "Confirm that you read chapter 9 of Radical in full.",
        ]),
    ]
    for index, (title, questions) in enumerate(prompts, start=2):
        body = " ".join(str(n) + ". " + text for n, text in enumerate(questions, start=1))
        add(title, [talk(cid, "ch" + str(index), title, body, 1250)])
    return course(
        cid, "FXP-26b-INT4", "Forerunner: Book Reviews", chapters,
        "Chapter reviews of Radical by David Platt. Graded questions appear only where the course key was recorded. The other prompts are journal entries. " + BOOK,
    )

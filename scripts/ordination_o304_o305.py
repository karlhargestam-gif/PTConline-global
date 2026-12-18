"""O304 Ministerial Ethics and O305 Pentateuch."""

from license_steps import lay, matching, ordained, ordering, web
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


def o304():
    cid = "ministerial-ethics"
    book = "Ministerial Ethics: A Guide for Spirit-Filled Leaders by T. Burton Pierce"
    url = "https://www.pcg.org/product/ministerial-ethics"
    chapters = []

    def add(title, steps, items, key, quiz_title):
        chapters.append(chapter(title, steps))
        lay(chapters[-1]["activities"], cid, key, quiz_title, items)

    add("Unit 1 - What Is Ethics?", [
        reading("What Is Ethics?",
                "Read chapter 1. Ethics is related to custom. The Greek word ethos points to a foundation. God's holiness is separation and faithfulness. The Ten Commandments and the Sermon on the Mount, with 1 Corinthians 9, Titus 1, and 1 Timothy 3, shape a minister's life. The textbook for this course is " + book + ". " + url),
        video("What Is Christian Ethics?", "b5F06mWY-88"),
        reflect(cid, "cross", "The Power of the Cross in Christian Ethics",
                "In about 300 words, how does the power of the cross relate to Christian ethics? Use Scripture without stacking verses. You may describe someone whose life was changed by Christ.",
                1500),
    ], [
        mc("What most enables a believer to live ethically?",
           ["Encouragement", "Attending church", "The power of the Holy Spirit", "Treating others right"],
           "The power of the Holy Spirit"),
        mc("What is the positive change the cross makes?",
           ["Spiritually alive and perceptive", "It causes the person to live a good life", "It causes a person to treat a neighbor right", "It causes a person to criticize others who do not follow Christ"],
           "Spiritually alive and perceptive"),
        mc("Which of the following is not a basis for judging which pleasures are acceptable?",
           ["When self-love dominates the pleasure-seeker's heart", "When pleasure is harmful to oneself or to others", "When the church determines right from wrong", "When pleasures become obsessive"],
           "When the church determines right from wrong"),
        mc("What is the major statement of ethics in the Old Testament?",
           ["The Ten Commandments", "Psalm 23", "Genesis", "The Psalms"], "The Ten Commandments"),
        mc("What is the primary characteristic of God in this study?",
           ["Joy", "Love", "Peace", "Holiness"], "Holiness"),
        mc("What does the Greek word ethos mean?",
           ["Biblical", "Foundation", "Relational", "Enthusiasm"], "Foundation"),
    ], "u1", "Unit 1 Test")

    add("Unit 2 - Old and New Testament Roots", [
        reading("Old and New Testament Roots for Ethics",
                "Read chapters 2 and 3. The lecture treats the Ten Commandments, including the larger body of Mosaic commands noted by Higginson, and the Sermon on the Mount with the Golden Rule."),
        web("Are the Ten Commandments Still Relevant Today?",
            "https://www.whatchristianswanttoknow.com/an-introduction-to-the-ten-commandments/",
            "Read Jack Wellman's article. A related study is at https://www.whatchristianswanttoknow.com/what-does-the-bible-say-about-lying-a-christian-study/ . If love is quoted, the verse is John 14:15."),
        reflect(cid, "sermon", "Sermon on the Mount",
                "In about 300 words, describe how the Sermon on the Mount relates to a minister's ethics and personal life.",
                1500),
    ], [
        mc("What is God most concerned with when we pray?",
           ["The length of our praying", "The sincerity of our praying", "The amount of our praying", "The focus of our praying"],
           "The sincerity of our praying"),
        mc("When did the Law become superseded by the grace of God, in this test?",
           ["At the giving of the Ten Commandments", "In Matthew 5:20, when sins of the Law became sins of the heart", "At the Day of Pentecost", "In John 3:16"],
           "In Matthew 5:20, when sins of the Law became sins of the heart"),
        mc("What was Jesus' attitude toward the Old Testament Law?",
           ["He did not come to abolish the Law but to fulfill it", "It was no longer needed since he was present", "Believers must follow the letter of the Law", "He had no opinion of the Law"],
           "He did not come to abolish the Law but to fulfill it"),
        mc("What makes the Sermon on the Mount so special?",
           ["It is found in the Gospel of Matthew", "It is a systematic statement of the main elements of the Christian ethic", "It is the longest sermon of Jesus in the Gospels", "It only repeats the laws of the Old Testament"],
           "It is a systematic statement of the main elements of the Christian ethic"),
        mc("Why is adultery listed in the Ten Commandments, according to the textbook?",
           ["It causes grief in the hearts of children", "It is illegal", "It involves the violation of up to six other commandments", "It brings financial disaster"],
           "It involves the violation of up to six other commandments"),
        mc("Which of the Ten Commandments carries a promise of long life?",
           ["Honoring father and mother", "Keeping the Sabbath holy", "Not stealing", "Not bearing false witness"],
           "Honoring father and mother"),
        mc("How many commands were given by Moses, according to Richard Higginson?",
           ["1000", "29", "450", "613"], "613"),
        mc("What stands out to Israel as the foundation for ethical behavior in the Old Testament?",
           ["The teachings of David", "The Passover", "The Ten Commandments", "The crossing of the Red Sea"],
           "The Ten Commandments"),
    ], "u2", "Unit 2 Test")

    add("Unit 3 - Historical Roots", [
        reading("Ethical Concepts from Church History",
                "Read chapters 4 and 5. The lecture moves from the apostolic fathers through Nicaea and Arius of Alexandria, Constantine, and later witnesses including Wycliffe, Huss, Luther, Tyndale, and Wesley, then Edwards, Whitefield, and Moody. Error was propagated when teachers wandered from the apostolic faith. Leaders' reputations were at stake."),
        video("Apostolic Fathers", "az4sztb0Tlc"),
        reflect(cid, "leaders", "Church Leaders in History",
                "For each leader, name the passion and what that leader did about it: Polycarp, Ignatius, Augustine, John Wycliffe, John Huss, Martin Luther, William Tyndale, John Wesley, Jonathan Edwards, and D. L. Moody.",
                400),
    ], [
        mc("What was the result of the holiness movement that arose in the late 1800s in opposition to liberal Christianity in America?",
           ["Mainline churches only grew in opposition", "At least 25 holiness and Pentecostal groups were born", "The church became legalistic, stiff, and unspiritual"],
           "At least 25 holiness and Pentecostal groups were born"),
        mc("Why are the five fundamentals emphasized by D. L. Moody so important?",
           ["These tenets refuted the early teachings of John Wesley", "These tenets established the deity of Christ for the first time", "These tenets answered liberal teaching in America that denied the virgin birth and other tenets of the Christian faith", "These tenets established a new sect"],
           "These tenets answered liberal teaching in America that denied the virgin birth and other tenets of the Christian faith"),
        mc("What is the Didache?",
           ["A brief anonymous early Christian treatise in Koine Greek, dated by modern scholars to the first century", "A Roman reading of the Ten Commandments", "Teaching of Paul repeated by Clement of Rome", "Erroneous teaching on the Trinity"],
           "A brief anonymous early Christian treatise in Koine Greek, dated by modern scholars to the first century"),
        mc("Why was it important for early church leaders to establish ethics in the lives of believers?",
           ["Because the Old Testament promoted an ethical lifestyle", "Because tradition demanded it", "Because Christians wanted to look more godly than their Jewish neighbors", "Because the early Christians would be absorbed into a godless culture without ethics"],
           "Because the early Christians would be absorbed into a godless culture without ethics"),
        mc("What did the teaching of Arius of Alexandria claim?",
           ["That Jesus was a created being and not equal to the Father", "That Paul wrote none of the New Testament", "That the church should worship on the Sabbath", "That the virgin birth did not happen"],
           "That Jesus was a created being and not equal to the Father"),
        mc("Who was a mentor to Polycarp?",
           ["Paul", "John", "Stephen", "Matthew"], "John"),
    ], "u3", "Unit 3 Test")

    add("Unit 4 - Contemporary Moral Issues", [
        reading("Contemporary Moral Issues",
                "Read chapter 7. The lesson treats marriage and divorce, the protection of unborn life, sexual purity, and racism. Scripture, not an unverified statistic, is the ground. Marriage begins in Genesis 2. Jeremiah 1:5 says God knew and set Jeremiah apart before birth. On sexual ethics, Romans 1:24-32 and 1 Corinthians 6:9 name practices that do not belong in the life of God's people. Acts 17:26 says God made the nations from one blood to dwell on the earth."),
        reflect(cid, "marriage", "Position Paper on Marriage and Divorce",
                "Write a personal position paper of fewer than 300 words on marriage and divorce, grounded in Scripture.",
                400),
        reflect(cid, "issue", "Essay on a Contemporary Moral Issue",
                "Choose one issue covered by Pierce. Write 300 to 500 words, grounded in Scripture.",
                1500),
    ], [
        mc("What does Acts 17:26 tell us about racism?",
           ["It will always be present", "There is no such thing", "God created the races and gave each unique attributes", "God created the nations from one blood to dwell together on the earth"],
           "God created the nations from one blood to dwell together on the earth"),
        mc("What does God declare when a culture embraces the practices named in Romans 1?",
           ["He refuses to forgive", "He gives them over to a reprobate mind", "He sorrows because there is nothing he can do", "He destroys the earth"],
           "He gives them over to a reprobate mind"),
        mc("What are the most striking verses in the New Testament on this sexual ethic?",
           ["Romans 1:24-32", "Acts 2:1-4", "Matthew 23:16-20", "1 Corinthians 13:1-13"],
           "Romans 1:24-32"),
        mc("Four factors can lead a minister into sexual sin. Which is not listed?",
           ["Overwork", "Ego", "Opportunities", "Poor self-image"], "Opportunities"),
        mc("What does Jeremiah 1:5 say God did before Jeremiah was born?",
           ["God told his parents he would be a prophet", "God kept him from an early death", "God was uninvolved in birth", "God set Jeremiah apart and ordained him while he was in the womb"],
           "God set Jeremiah apart and ordained him while he was in the womb"),
        mc("Which Scriptures give the beginning of the concept of marriage?",
           ["Genesis 10:15-30", "Genesis 2:18-24", "Exodus 12:14-20", "Matthew 20:5-10"],
           "Genesis 2:18-24"),
    ], "u4", "Unit 4 Test")

    add("Unit 5 - Ethics in Practical Ministry", [
        reading("Ethics in Practical Ministry",
                "Read chapters 8 through 14. The lesson gives reasons for high standards and points to Titus 1:5-9 and 1 Timothy 3."),
        reflect(cid, "thesis", "Thesis on Moral Ethics",
                "In fewer than 300 words, why does God demand high moral ethics of church leaders? Ground the answer in Scripture.",
                400),
        reflect(cid, "titus", "Requirements for Christian Leaders",
                "List the requirements in Titus 1:5-8, with a short definition of each. A lexicon will help.",
                400),
    ], [
        mc("Why should a minister who has fallen be restored through a disciplinary process?",
           ["The minister's relationship with God and with the family must be repaired", "The minister should be forgiven at once and placed back in ministry", "The minister should be restored so pride can be reclaimed", "The minister should never minister again"],
           "The minister's relationship with God and with the family must be repaired"),
        mc("Which of these is not a sexual pitfall listed by the author?",
           ["Be especially cautious when comforting a disillusioned woman", "Counsel the opposite sex only inside the church building", "Watch for the adulation of the opposite sex", "Do not hug a person of the opposite sex"],
           "Counsel the opposite sex only inside the church building"),
        mc("Why does God demand high moral standards in spiritual leadership? Which answer is incorrect?",
           ["The leader must be an example", "Biblical qualifications protect the church from immoral leadership", "The leader manages God's household and represents him", "The leader is not bound to be moral because of human failure"],
           "The leader is not bound to be moral because of human failure"),
        mc("How should a minister speak about a predecessor?",
           ["Ignore the predecessor", "Tell the people the predecessor is gone", "Watch for people who remain loyal to the predecessor", "Say nothing negative, and honor the predecessor when possible"],
           "Say nothing negative, and honor the predecessor when possible"),
        mc("Which of these is a major passage on qualifications for spiritual leaders?",
           ["Acts 2", "1 Timothy 3", "Revelation 3", "Romans 8"], "1 Timothy 3"),
    ], "u5", "Unit 5 Test")
    return ordained(cid, "O304", "Ministerial Ethics", "Ministerial Ethics", chapters,
                    "A minister lives and tells the truth of the Bible, following Jesus. Holiness, not a softer trait, is the cornerstone of God's character. Integrity means the minister lives what is preached. The textbook for this course is " + book + ". " + url)


def o305():
    cid = "pentateuch"
    book = "An Introduction to the Old Testament Pentateuch by Herbert Wolf"
    url = "https://www.pcg.org/category/ordained-minister-study-series"
    chapters = []

    def add(title, steps, items=None, key="", quiz_title=""):
        chapters.append(chapter(title, steps))
        if items:
            lay(chapters[-1]["activities"], cid, key, quiz_title, items)

    add("Unit 1 - Introduction", [
        reading("Introduction to the Pentateuch", "Read the introduction in " + book + ". The book is listed with the ordained studies at " + url),
        video("What Is the Pentateuch?", "g4mnSY-Ln8I"),
        video("The Torah, a Quick Overview", "7e-z1R62FtI"),
        video("Biblical Covenants of God", "xvvey71pfy0"),
    ], [
        mc("What did Moses establish at Mount Sinai?",
           ["National worship", "Guidelines for civil relationships", "The laws of God", "All of these"], "National worship"),
        mc("From a Jewish perspective, the dominant figure in the Pentateuch is whom?",
           ["Abraham", "Joseph", "Jacob", "Moses"], "Moses"),
        mc("The main section of law in the Pentateuch is found in which passage?",
           ["Genesis 15", "Numbers 23-24", "Exodus 20-23", "Deuteronomy 33"], "Exodus 20-23"),
        tf("Genesis as narrative", "Much of Genesis can be called historical narrative.", True),
        multi("Which literary genres are included in the Pentateuch?", [
            ("Laws", True), ("Hymns", True), ("Personal archives", True), ("Epics", True),
            ("Treaties", True), ("Proverbs", True), ("Fictional narrative", False),
        ]),
        tf("The Samaritan Pentateuch", "The Samaritan Pentateuch does not give strong testimony to the unity of the Pentateuch.", False),
        match("Covenants", [
            ("Abrahamic covenant", "The theological high point of Genesis"),
            ("Noahic covenant", "God promised never again to destroy the earth with a flood"),
            ("Mosaic covenant at Sinai", "At its heart were two tablets of stone with the Ten Commandments"),
            ("Covenant of peace", "A guaranteed priesthood for Phinehas"),
        ]),
        tf("What a covenant is", "A covenant is a sworn agreement between two parties where no blood relation exists.", True),
        mc("Which of the following is not related to the concept of atonement?",
           ["Ransom", "Cover", "Redeem", "None of these"], "Redeem"),
        multi("Which Messianic terms are used in the Pentateuch?", [
            ("Offspring", True), ("Scepter", True), ("Prophet", True), ("Seed", True), ("King", False),
        ]),
    ], "u1", "Unit 1 Quiz")

    add("Unit 2 - Authorship", [
        video("From the Days of Moses", "eNi6r44dJ0I"),
        video("Did Moses Produce the Torah?", "DwyRGoZBN6w"),
        article("Did Moses Write the Torah? Part 1", "Read Travis Campbell's first article on Mosaic authorship and the consistency of the Hebrew. The full article is not on this page."),
        article("Did Moses Write the Torah? Part 2", "Read the second article on historical attestation, including the Nuzi tablets. The full article is not on this page."),
    ], [
        mc("Which of the following is not a 20th-century development related to authorship of the Pentateuch?",
           ["Form criticism", "Tradition criticism", "Rhetorical criticism", "Higher criticism and the verdict of monuments"],
           "Higher criticism and the verdict of monuments"),
        mc("The documentary hypothesis reached its classical form in the 19th century. What is that form called?",
           ["J, E, D, and P as a bare list", "The Graf-Wellhausen hypothesis", "The De Wette hypothesis", "The Hupfeld hypothesis"],
           "The Graf-Wellhausen hypothesis"),
        tf("Did Moses write most of it?", "Most scholars do not believe that Moses wrote much of the Pentateuch.", True),
        mc("The claim that Moses used ancient and contemporary records along with revelation is the same thing as the documentary hypothesis. Which label fits that claim?",
           ["The tablet theory", "The documentary hypothesis", "The Wars of the Lord", "The works of Balaam", "None of these"],
           "None of these"),
        mc("Where does Scripture speak explicitly about Mosaic authorship of the Pentateuch?",
           ["In the rest of the Old Testament", "In the New Testament", "In the Pentateuch itself", "All of these"],
           "All of these"),
        mc("Which of these was not listed by Wolf as one of Moses' qualifications for writing the Pentateuch?",
           ["Moses' upbringing and training", "Moses' experiences in the desert", "Moses' experience with God at Sinai", "Moses' role as political and religious leader"],
           "Moses' experience with God at Sinai"),
        tf("Jewish belief about authorship", "Until fairly recent times, most Jews believed Moses was the author of the Pentateuch.", True),
    ], "u2", "Unit 2 Quiz")

    add("Unit 3 - Genesis", [
        video("Genesis 1-11", "GQI72THyO5I"),
        video("Genesis 12-50", "F4isSyennFo"),
        article("Do Creationists Reject Science?", "Read the Answers in Genesis article. The full article is not on this page."),
        video("Understanding the Creation Account in Genesis", "x7aPnteoW9k"),
        video("Was There a Worldwide Flood?", "MEWh_ztI4z8"),
        video("Surprising Cultural Insights from the Tower of Babel", "3qwTymwN-74"),
        article("The Abrahamic Covenant", "The covenant in Genesis 12:1-3 is unilateral. The full article is not on this page."),
        video("Who Were the Biblical Patriarchs?", "ExdQVev4CCs"),
    ], [
        order("Key narratives of Genesis 12-50", [
            "The call of Abraham",
            "The birth of Ishmael",
            "The near-sacrifice of Isaac",
            "The birth of the twelve tribes of Israel",
            "The Joseph narrative",
        ]),
        mc("Which of the following was not a wife or concubine of Jacob?",
           ["Rachel", "Leah", "Sarah", "Bilhah"], "Sarah"),
        tf("The Abrahamic covenant", "The Abrahamic covenant was confirmed with a sign and contained responsibilities for Abraham and his descendants.", True),
        mc("The tower of Babel resembled Mesopotamian temple towers known as what?",
           ["Idolatrous temples", "Ziggurats", "Tabernacles", "Boneyards"], "Ziggurats"),
        tf("The flood", "Cases can be made for both a universal flood and a local flood.", True),
        tf("The sons of God", "The identity of the sons of God in Genesis 6:2 is easily settled.", False),
        mc("The theory that a pre-Adamic race was destroyed between Genesis 1:1 and 1:2 is called what?",
           ["Embryology", "The gap theory", "Spontaneous generation", "Punctuated equilibrium"], "The gap theory"),
        mc("The theory that tries to join the Bible and evolution without denying either is called what?",
           ["Macroevolution", "Microevolution", "Theistic evolution", "Spontaneous generation"], "Theistic evolution"),
        mc("The theory that changes within a species can lead to new species is called what?",
           ["Macroevolution", "Microevolution"], "Microevolution"),
        mc("The teaching that living material came from nonliving matter by spontaneous generation is called what?",
           ["Abiogenesis", "Macroevolution", "Microevolution"], "Abiogenesis"),
    ], "u3", "Unit 3 Quiz")

    add("Unit 4 - Exodus", [
        video("Exodus 1-18", "jH_aojNJM3E"),
        video("Exodus 19-40", "oNpTha80yyE"),
        video("Moses Bible Study, First Session", "rkf6XoR5hc8"),
        article("The Date and Pharaoh of the Exodus", "Read the BibleMesh article. The full article is not on this page."),
        article("Evidence of the Exodus?", "Read the article on evidence for the exodus. The full article is not on this page."),
        video("Ten Commandments Bible Study", "vgpsLpzQhEQ"),
        article("What Was the Purpose of the Tabernacle?", "Read the article on the tabernacle. The full article is not on this page."),
    ], [
        mc("Which terms are associated with the tabernacle?",
           ["Dwelling place", "Sanctuary", "Place of holiness", "All of these"], "All of these"),
        mc("What date does Wolf give as the strongest possibility for the exodus?",
           ["1446 BC", "1290 BC", "2000 BC", "None of these"], "1446 BC"),
        tf("The crossing", "It is easy to pinpoint the exact location of the Red Sea crossing.", False),
        mc("Which feast is closely associated with Passover?",
           ["The Feast of Tabernacles", "The Feast of Pentecost", "The Feast of Purim", "The Feast of Unleavened Bread"],
           "The Feast of Unleavened Bread"),
        order("The ten plagues", [
            "Blood", "Frogs", "Gnats", "Flies", "Livestock", "Boils", "Hail", "Locusts", "Darkness", "Death of the firstborn",
        ]),
        tf("The plagues and the gods of Egypt", "Many commentators believe some plagues were directed against Egyptian deities to show their impotence.", True),
        mc("A theology developed in recent years from Exodus is called what?",
           ["Systematic theology", "Liberation theology", "Pastoral theology", "Practical theology"], "Liberation theology"),
        mc("Which of the following is not a literary genre used in Exodus?",
           ["Narrative", "Poetry", "Apocalyptic", "Legal"], "Apocalyptic"),
        multi("What are the two primary reasons Exodus was written?", [
            ("To expound the promises given to Abraham", False),
            ("To describe the difficulties of the Israelites in Egypt", True),
            ("To show the Israelites how to live in relationship with God", False),
            ("To describe the faithfulness of God", True),
        ]),
        tf("The name Exodus", "Exodus means exit or departure.", True),
    ], "u4", "Unit 4 Quiz")

    add("Unit 5 - Leviticus", [
        video("Leviticus", "IJ-FekWUZzE"),
        video("The Bible Explained: Leviticus", "9UKwweQFOec"),
        article("Learning to Love Leviticus", "Read the sermon Learning to Love Leviticus. The full sermon is not on this page."),
        video("Sacrifice and Atonement", "G_OlRWGLdnw"),
        article("The Five Offerings of Leviticus 1-7", "Read Raymond K. Campbell's chart and outline. The full article is not on this page."),
    ], [
        mc("What was the most important day of the year for Israel?",
           ["Rosh Hashanah", "Passover", "Yom Kippur", "Pentecost"], "Yom Kippur"),
        mc("Which of the following is not a meaning of cleanness?",
           ["Purity", "Healthy", "Sanitized", "Whole"], "Sanitized"),
        tf("The priesthood", "The sacrificial system depended on the ministry of a consecrated priesthood.", True),
        match("Offerings", [
            ("Burnt offering", "To make atonement for sin in general"),
            ("Sin offering", "To make atonement for specific sins"),
            ("Guilt offering", "To make atonement where restitution was possible"),
            ("Thanksgiving offering", "To express thanks for a particular blessing"),
            ("Votive offering", "To express thanks for answered prayer"),
            ("Freewill offering", "To express one's love for God"),
        ]),
        order("The pattern of sacrifice", [
            "A healthy specimen",
            "The offerer places a hand on the head",
            "It is slaughtered near the altar of burnt offering",
            "The priest sprinkles blood on the altar",
            "The priest burns all or part on the altar",
            "Part is eaten by the priest",
        ]),
        mc("One basic word for offering comes from a Hebrew verb that means what?",
           ["To give", "To bring near", "To sacrifice", "To offer"], "To bring near"),
        mc("Without Leviticus, which New Testament book remains closed?",
           ["Romans", "Revelation", "Hebrews", "James"], "Hebrews"),
        match("Sections of Leviticus", [
            ("Chapters 1-7", "A series of sacrifices and offerings"),
            ("Chapters 11-15", "Uncleanness and defilement in food, skin, and bodily discharges"),
            ("Chapters 17-22 and 24-26", "Practical dimensions of holy living"),
            ("Chapter 23", "A summary of the religious calendar"),
            ("Chapter 27", "An appendix on special vows"),
        ]),
        tf("Perfect lives", "Leviticus tells how a holy people can approach a holy God and how they can live perfect lives.", False),
        mc("Leviticus means what?",
           ["Blood sacrifice", "Offerings of the tabernacle", "Relating to the Levites", "Atonement"], "Relating to the Levites"),
    ], "u5", "Unit 5 Quiz")

    add("Unit 6 - Numbers", [
        video("Numbers", "tp5MIrMZFqo"),
        video("What Is Manna?", "ZHmXjkxnv-g"),
        article("Book of Numbers Overview", "Read Chuck Swindoll's overview. The full article is not on this page."),
        reflect(cid, "numbers", "Unit 6 Reflection",
                "Choose one passage: Numbers 13, the spies, or Numbers 20, Moses striking the rock. In 250 to 300 words, how does the story fit the theme of rebellion, trust, and obedience? What are the key applications for believers today?",
                1250),
    ])

    add("Unit 7 - Deuteronomy", [
        video("Deuteronomy", "q5QEH9bH8AU"),
        video("What Is Deuteronomy About?", "4cDoMPO6oG4"),
        video("Covenant in Deuteronomy", "geRfnQai1mI"),
        article("Deuteronomy: A Theological Manifesto", "Read Jeremy Bouma's article. The full article is not on this page."),
    ], [
        mc("The credal statement in Deuteronomy is called what?",
           ["The Torah", "The Shema", "The Logos", "The Tanakh"], "The Shema"),
        match("Sections of Deuteronomy", [
            ("1:1-5", "Title and preamble"),
            ("1:6-4:43", "Historical prologue"),
            ("4:44-26:19", "Stipulations"),
            ("27-30", "Blessings and curses"),
            ("31-34", "Witnesses"),
        ]),
        mc("Deuteronomy is similar to which Gospel?",
           ["Matthew", "Mark", "Luke", "John"], "John"),
        tf("The aim of Deuteronomy", "Deuteronomy reminds Israel of God's faithfulness and calls them to love the Lord with all their heart.", True),
        mc("Deuteronomy means what?",
           ["Canon", "A second giving of the law", "The testimony of Moses", "Priestly law"], "A second giving of the law"),
    ], "u7", "Unit 7 Quiz")

    chapters.append(chapter("Final Project", [
        video("Jesus and the Torah", "4GHcEsIfu2Y"),
        reflect(cid, "final", "Tim Mackie Essay",
                "Evaluate Tim Mackie's sermon Jesus and the Torah, on the Sermon on the Mount. In at least 500 words, how does he connect the Sermon on the Mount to the Torah? Be specific, with Scripture. How does the iceberg illustration connect to the message? What are your key takeaways?",
                2500),
    ]))
    return ordained(cid, "O305", "Pentateuch", "An Introduction to the Old Testament Pentateuch", chapters,
                    "The first five books introduce the character of God and what he expects of his people. The textbook for this course is " + book + ". " + url)

"""L206 Celebration of Discipline and L207 Our Story.

Broken items are omitted: L206 Q3272 (blank ordering lines) and Q3295 (a truncated choice).
L207 does not mention a Unit 5 quiz, because that quiz does not exist.
"""

from license_steps import audio, lay, licensed, web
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


def l206():
    cid = "celebration-of-discipline"
    book = "Celebration of Discipline by Richard Foster"
    url = "https://www.pcg.org/product/celebration-of-discipline"
    chapters = []

    def unit(title, steps, items, key, quiz_title):
        chapters.append(chapter(title, steps))
        if items:
            lay(chapters[-1]["activities"], cid, key, quiz_title, items)

    chapters.append(chapter("Introduction", [
        article("First Things First",
                "Foster warns against a doctrine of instant satisfaction and calls for deep people. Psalm 42:1-2 and verse 7 frame the longing. The textbook for this course is " + book + ". " + url),
        audio("How to Ruthlessly Eliminate Hurry",
              "This is a podcast page, not a file on this page.",
              "https://influencemagazine.com/Practice/How-to-Ruthlessly-Eliminate-Hurry-from-Your-Life-and-Ministry",
              "Open the episode"),
    ]))

    unit("Chapter 1 - The Spiritual Disciplines", [
        reading("Chapter 1", "Read chapter 1. Avoid legalism, and keep the focus on Christ."),
        video("Pursuing Spiritual Growth", "FlmUUGwtmDY"),
        reflect(cid, "c1", "Chapter 1 Scripture Reflection",
                "Write 100 to 150 words across these passages: Psalm 42; Psalm 51; Romans 7:13-25; Philippians 3:1-16; Proverbs 6:16-19; Romans 6:5-14; Ephesians 6:10-20.",
                500),
    ], [
        tf("The disciplines and grace", "The disciplines let us place ourselves before God so that He can transform us and we can receive His grace.", True),
        tf("Willpower and ingrained sin", "Willpower will always succeed in dealing with deeply ingrained habits of sin.", False),
        multi("What two difficulties face a person who wants to explore the spiritual disciplines?", [
            ("Philosophical", True), ("Practical", True), ("Psychological", False), ("Physical", False),
        ]),
        mc("What is the primary purpose of the disciplines?",
           ["Spiritual growth", "Knowledge of Scripture", "Wisdom", "Leadership development"], "Spiritual growth"),
        mc("What is the keynote of the disciplines?",
           ["A serious walk with Jesus", "Righteousness", "Hard work", "Joy"], "Joy"),
        mc("The spiritual disciplines are for whom?",
           ["Only the most mature believers", "Everyone", "New believers only", "Pastors and church leaders only"], "Everyone"),
    ], "c1", "Chapter 1 Quiz")

    unit("Chapter 2 - Meditation", [
        reading("Chapter 2 - The Discipline of Meditation", "Read chapter 2."),
        article("Is It Biblical to Meditate?", "This chapter names an article on biblical meditation. The file is not on this page."),
        reflect(cid, "c2", "Chapter 2 Scripture Reflection",
                "Write 100 to 150 words across Exodus 24:15-18; Exodus 33:11; Exodus 20:18-19; Psalm 1:1-3; 1 Kings 19:9-18; Acts 10:9-20; 2 Corinthians 12:1-4.",
                500),
    ], [
        tf("Passive or active", "When meditating, we should always be passive observers rather than active participants.", False),
        multi("Foster lists three things that are critical in preparing for meditation. What are they?", [
            ("Time", True), ("Place", True), ("Posture", True), ("Appearance", False), ("Inner strength", False),
        ]),
        tf("Enter for ourselves", "Meditation calls us to enter the living presence of God for ourselves.", True),
        mc("Which of these is not one of the misconceptions about meditation in chapter 2?",
           ["It is the same as Eastern mysticism", "It has never been practiced by Christians", "It is too complicated", "It is a religious form of psychological manipulation"],
           "It has never been practiced by Christians"),
        mc("Which writer likened meditation to a familiar friendship with Jesus?",
           ["John Wesley", "Augustine", "Thomas a Kempis", "Martin Luther"], "Thomas a Kempis"),
        tf("Hearing God's voice", "Christian meditation is the ability to hear God's voice.", True),
        mc("Which of these reflect the Hebrew idea of meditation?",
           ["Listening to God's word", "Reflecting on God's works", "Rehearsing God's deeds", "All of these"],
           "All of these"),
    ], "c2", "Chapter 2 Quiz")

    unit("Chapter 3 - Prayer", [
        reading("Chapter 3 - The Discipline of Prayer", "Read chapter 3, including five misconceptions about prayer."),
        video("Why Bother Praying?", "V7UrAQ2vN2w"),
        reflect(cid, "c3", "Chapter 3 Scripture Reflection",
                "Write 100 to 150 words across Matthew 6:5-15; Psalm 103; Psalm 51; Psalm 150; Matthew 26:36-46; James 5:13-18; Mark 9:14-29.",
                500),
    ], [
        tf("Waiting to feel like it", "We should always wait until we feel like praying before we pray for others.", False),
        mc("According to the textbook, which of these should be prayed for regularly?",
           ["Marriages", "The pastor and the services of worship", "Children", "All of these"], "All of these"),
        mc("Ideas, pictures, and words avail nothing in prayer unless they proceed from what?",
           ["A pure mind", "The Holy Spirit", "A childlike faith", "Unwavering boldness"], "The Holy Spirit"),
        tf("Imagination as manipulation", "Using the imagination in prayer means conjuring what is not so, or telling God what to do.", False),
        mc("What activity of the mind opens the door for faith?",
           ["Remembering", "Repentance", "Determination", "Imagination"], "Imagination"),
        mc("What is the necessary prelude to intercession?",
           ["An uncluttered mind", "A pure heart", "Listening to God", "A right attitude"], "Listening to God"),
        tf("Prayer at the center", "Of all the spiritual disciplines, prayer is the most central because it ushers us into communion with the Father.", True),
    ], "c3", "Chapter 3 Quiz")

    unit("Chapter 4 - Fasting", [
        reading("Chapter 4 - The Discipline of Fasting", "Read chapter 4, including fasting from people, media, and a consumer culture."),
        video("What Happens in the Unseen World When We Fast and Pray", "wckWsKr7-78"),
        reflect(cid, "c4", "Chapter 4 Scripture Reflection",
                "Write 100 to 150 words across Luke 4:1-13; Isaiah 58:1-7; Daniel 10:1-14; Nehemiah 1:4-11; Esther 4:12-17; Acts 13:1-3; Acts 14:19-23.",
                500),
    ], [
        tf("The realm of fasting", "The major work of scriptural fasting is in the realm of the Spirit.", True),
        order("Practical steps into fasting", [
            "A partial fast of 24 hours, from lunch to lunch",
            "A normal fast of 24 hours",
            "A 36-hour fast, three meals",
            "A fast of three to seven days",
        ]),
        mc("Which statement is not true about the purpose of fasting?",
           ["Fasting must center on God", "Fasting reveals the things that control us", "Fasting reminds us that we are sustained by our daily food", "Fasting helps us keep our balance in life"],
           "Fasting reminds us that we are sustained by our daily food"),
        mc("What was Jesus' intention in his teaching on fasting?",
           ["To reject fasting", "To restore proper fasting", "To create a rigid system", "To show how difficult a relationship with God is"],
           "To restore proper fasting"),
        multi("Which types of fasting are found in Scripture?", [
            ("A partial fast", True), ("A normal fast", True), ("An absolute fast", True), ("A corporate or public fast", True),
        ]),
        tf("Abstaining from food", "Throughout Scripture, fasting refers to abstaining from food for spiritual purposes.", True),
    ], "c4", "Chapter 4 Quiz")

    unit("Chapter 5 - Study", [
        reading("Chapter 5 - The Discipline of Study", "Read chapter 5."),
        video("How to Study the Bible: Observation", "hxMhGxtwdmY"),
        video("How to Study the Bible: Interpretation", "iSGl3itj3k8"),
        video("How to Study the Bible: Application", "Eas4FiBT_ZM"),
        reflect(cid, "c5", "Chapter 5 Scripture Reflection",
                "Write 100 to 150 words across Proverbs 1:1-9 and 23:12, 23; James 1:5; Hebrews 4:11-13; 2 Timothy 3:16-17; Philippians 4:8-9; Colossians 3:1-17; Luke 10:38-42; Ezra 7:10; James 1:19-25; Acts 17 and 19:8-10; Proverbs 24:30-34.",
                500),
    ], [
        tf("Study and joy", "Study has no capacity to produce joy.", False),
        multi("Foster's study of non-verbal books is the observation of reality in what?", [
            ("Things", True), ("Events", True), ("Actions", True), ("Technology", False),
        ]),
        tf("Rushing to application", "When studying Scripture, it is best to rush to what it means for me and bypass what it means.", False),
        match("Three intrinsic rules for studying books", [
            ("Understanding the book", "What is the author saying?"),
            ("Interpreting the book", "What does the author mean?"),
            ("Evaluating the book", "Is the author right or wrong?"),
        ]),
        order("Steps of study", ["Repetition", "Concentration", "Comprehension", "Reflection"]),
        mc("Study is what?", ["Devotional", "Analytical"], "Analytical"),
        mc("Through careful attention to reality, study moves which part of the person?",
           ["The heart", "The mind", "The soul", "The body"], "The mind"),
    ], "c5", "Chapter 5 Quiz")

    unit("Chapter 6 - Simplicity", [
        reading("Chapter 6 - The Discipline of Simplicity", "Read chapter 6."),
        article("One Ministry, Two Kingdoms",
                "Read the article by Paul Tripp on Matthew 6:19-34 and four principles about treasure. The full article is not on this page."),
        reflect(cid, "c6", "Chapter 6 Scripture Reflection",
                "Write 100 to 150 words across Matthew 6:19-34; Genesis 15; Leviticus 25:8-12; Matthew 5:33-37; James 5:12; Amos 5:11-15, 24; Luke 4:16-21; Luke 12:13-34.",
                500),
    ], [
        mc("How many controlling principles does Foster suggest for the outward expression of simplicity?",
           ["3", "6", "10", "1"], "10"),
        multi("What three inner attitudes can release us from anxiety?", [
            ("I am entitled to all that I can obtain", False),
            ("Receive what we have as a gift from God", True),
            ("Know that it is God's business to care for what we have", True),
            ("As God's children we have a right to material wealth", False),
            ("Our goods should be available to others", True),
        ]),
        tf("Outward simplicity and anxiety", "A person can be developing an outward lifestyle of simplicity and still be filled with anxiety.", True),
        mc("The central point of simplicity is what?",
           ["Selling every possession", "Inward prosperity against outward prosperity", "To seek the Kingdom of God and the righteousness of His Kingdom first", "Acquiring possessions to give to the church"],
           "To seek the Kingdom of God and the righteousness of His Kingdom first"),
        tf("Asceticism", "Asceticism and simplicity are mutually compatible.", False),
        mc("The Aramaic term for wealth is what?", ["Adonai", "Rabboni", "Mammon", "Theos"], "Mammon"),
        mc("What does Thomas Kelly call inward focus and unity?",
           ["Self-realization", "The Divine Center", "The earnest of the Spirit", "The voice of God"], "The Divine Center"),
        tf("Inward and outward", "The Christian discipline of simplicity is an inward reality that results in an outward lifestyle.", True),
    ], "c6", "Chapter 6 Quiz")

    unit("Chapter 7 - Solitude", [
        reading("Chapter 7 - The Discipline of Solitude", "Read chapter 7. Isolation is not the same thing as solitude."),
        video("Solitude and Silence", "vQ_oiJiQQ2U"),
        audio("Finding Your Desert Rhythm",
              "This chapter names the podcast Finding Your Desert Rhythm by Pete Scazzero. A playable file is not on this page."),
        reflect(cid, "c7", "Chapter 7 Scripture Reflection",
                "Write 100 to 150 words across James 3:1-12; Luke 23:6-9; Matthew 6:5-6; Luke 5:16; Psalm 8; Jeremiah 20:7-18; Matthew 26:36-46; Matthew 27:32-50; Matthew 9:35-38; Matthew 23:37.",
                500),
    ], [
        # Q3272 is omitted. Its first two lines were blank in the extract.
        mc("Which 16th-century writer spoke of the dark night of the soul?",
           ["Martin Luther", "John Calvin", "St. John of the Cross", "Erasmus"], "St. John of the Cross"),
        tf("The purpose of the dark night", "The purpose of the dark night of the soul is to punish and afflict us rather than bring release.", False),
        multi("Which statements are true concerning the tongue?", [
            ("It is our most powerful weapon of manipulation", True),
            ("It plays no role in ongoing spiritual formation", False),
            ("It is a thermometer, giving our spiritual temperature", True),
            ("It is a thermostat, regulating our spiritual temperature", True),
        ]),
        tf("Silence and solitude", "Without silence there is no solitude.", True),
        match("Loneliness and solitude", [
            ("Loneliness", "Inner emptiness"),
            ("Solitude", "Inner fulfillment"),
        ]),
    ], "c7", "Chapter 7 Quiz")

    unit("Chapter 8 - Submission", [
        reading("Chapter 8 - The Discipline of Submission", "Read chapter 8."),
        video("Humble Yourself, Then Submit", "nvIZqEn1DWQ"),
        video("How Far Does Submission to Spiritual Leaders Go?", "tWaaAtHEvKM"),
        reflect(cid, "c8", "Chapter 8 Scripture Reflection",
                "Write 100 to 150 words across Mark 8:34; John 12:24-26; Philippians 2:1-11; Genesis 22:1-19; Galatians 2:19-21; Matthew 5:38-48; Ephesians 5:21-6:9; 1 Peter 3:1-9; Romans 13:1-10; Acts 4:13-20; Acts 5:27-29; Acts 16:35-39.",
                500),
    ], [
        multi("Spiritual authority is marked by what two things?", [
            ("Compassion", True), ("Determination", False), ("Power", True), ("Charisma", False),
        ]),
        order("Seven acts of submission", [
            "To the Triune God",
            "To the Scripture",
            "To our family",
            "To our neighbors and those we meet in daily life",
            "To the believing community, the body of Christ",
            "To the broken and despised",
            "To the world",
        ]),
        mc("Submission reaches the end of its tether when it becomes what?",
           ["Destructive", "Lazy and lethargic", "A means to an end", "None of these"], "Destructive"),
        mc("Luther's term Haustafel, house-table, is rooted in which Scripture?",
           ["Mark 8:34", "Ephesians 5:21", "Acts 5:29", "1 Peter 2:13-14"], "Ephesians 5:21"),
        match("Jesus' life and death", [
            ("Jesus' life", "The cross-life of submission and service"),
            ("Jesus' death", "The cross-death of conquest by suffering"),
        ]),
        tf("Self-denial", "Self-denial is the same thing as self-contempt.", False),
        mc("The touchstone of a biblical understanding of submission is which verse?",
           ["Mark 8:34", "Philippians 2", "1 Peter 2:21-23", "Ephesians 5:21"], "Mark 8:34"),
        mc("The biblical teaching on submission focuses primarily on what?",
           ["The viability of the leader", "Placing our lives under the control of the leader", "The spirit with which we view other people", "Hierarchical relationships"],
           "The spirit with which we view other people"),
        tf("Freedom", "Freedom in submission is the ability to lay down the burden of always needing to get our own way.", True),
    ], "c8", "Chapter 8 Quiz")

    unit("Chapter 9 - Service", [
        reading("Chapter 9 - The Discipline of Service", "Read chapter 9, including Mark 10:45 and 2 Corinthians 8:5."),
        article("A Seasoned Server", "Read the article by Russell Hylton. The full article is not on this page."),
        reflect(cid, "c9", "Chapter 9 Scripture Reflection",
                "Write 100 to 150 words across Matthew 20:20-28; John 13:1-17; Exodus 21:2, 5-6; 1 Corinthians 9:19; Colossians 3:23-25; Romans 12:9-13; Matthew 25:31-39; Luke 10:29-37.",
                500),
    ], [
        mc("The risen Christ beckons us to the ministry of what?",
           ["Spiritual gifts", "The towel", "The prophetic", "Bible exposition"], "The towel"),
        order("Nine characteristics of serving", [
            "The service of hiddenness",
            "The service of small things",
            "The service of charity",
            "The service of being served",
            "The service of common courtesy",
            "The service of hospitality",
            "The service of listening",
            "The service of bearing one another's burdens",
            "The service of sharing the word of life",
        ]),
        tf("Still in charge", "When we choose to be a servant, we hold on to the right to still be in charge.", False),
        match("Three lusts", [
            ("Lust of the flesh", "The failure to discipline natural human passions"),
            ("Lust of the eyes", "The tendency to be captivated by outward show"),
            ("Pride of life", "Pretentious egoism"),
        ]),
        tf("External rewards", "Self-righteous service requires external rewards.", True),
        multi("Which statements are true regarding service?", [
            ("It enables us to say no to the world's games of promotion and authority", True),
            ("It lets us do away with every sense of leadership and authority", False),
            ("It lets us demonstrate our gifts to the world", False),
            ("It abolishes our need for a pecking order", True),
        ]),
    ], "c9", "Chapter 9 Quiz")

    unit("Chapter 10 - Confession", [
        reading("Chapter 10 - The Discipline of Confession", "Read chapter 10."),
        video("Confessing Sin to Someone Besides God", "zc7rQ7f8pt0"),
        reflect(cid, "c10", "Chapter 10 Scripture Reflection",
                "Write 100 to 150 words across Isaiah 59:1-9; Romans 3:10-18; Jeremiah 31:34; Matthew 26:28; Ephesians 1:7; 1 John 1:5-10; 2 Timothy 1:8-10; 1 Timothy 2:5; 1 John 2:1; Luke 15:11-24; Matthew 16:19; Matthew 18:18; John 20:23; James 5:13-16.",
                500),
    ], [
        multi("Foster gives three counsels for receiving a confession. What are they?", [
            ("Learning to live under the cross", True),
            ("Having no sin in our own life before receiving the confession", False),
            ("Discipline ourselves to be quiet", True),
            ("Be prepared with an answer for every question", False),
            ("Pray for the person, and do not only counsel", True),
        ]),
        order("Three counsels for giving a confession", [
            "An examination of conscience",
            "Sorrow",
            "A determination to avoid sin",
        ]),
        tf("The confessional", "According to Foster, there are certain advantages to the confessional, or the sacrament of penance.", True),
        mc("Who said that our brother hears the confession of our sins in Christ's stead?",
           ["Bernard of Clairvaux", "John Calvin", "Dietrich Bonhoeffer", "Augustine"], "Dietrich Bonhoeffer"),
        multi("Which statements are true?", [
            ("The Bible views salvation as both an event and a process", True),
            ("Confession is a grace but not a discipline", False),
            ("Jesus Christ is the one mediator between God and man", True),
            ("We are commanded to confess our sins to one another", True),
            ("We are totally alone in our sin", False),
        ]),
        tf("Golgotha", "Golgotha was a result of God's great desire to forgive, not His reluctance.", True),
    ], "c10", "Chapter 10 Quiz")

    unit("Chapter 11 - Worship", [
        reading("Chapter 11 - The Discipline of Worship", "Read chapter 11."),
        video("Holy Spirit Worship", "3RDx5CyayBs"),
        video("About Worship", "FV60Alhv-mw"),
        reflect(cid, "c11", "Chapter 11 Scripture Reflection",
                "Write 100 to 150 words across John 4:19-24; John 6:52-58 and 6:63; Ephesians 5:18-20; Colossians 3:16-17; Isaiah 6:1-8; Psalm 96; Psalm 148; Revelation 5:6-14.",
                500),
    ], [
        mc("Worship begins in holy expectancy and ends in holy what?",
           ["Power", "Anointing", "Obedience", "Glory"], "Obedience"),
        order("Seven steps into worship", [
            "Learn to practice the presence of God daily",
            "Have many different experiences of worship",
            "Find ways to prepare for the gathered experience of worship",
            "Be willing to be gathered in the power of the Lord",
            "Cultivate holy dependency",
            "Absorb distractions with gratitude",
            "Learn to offer a sacrifice of worship",
        ]),
        multi("Which of these should be laid on the altar of worship?", [
            ("Body", True), ("Mind", True), ("Spirit", True), ("Emotions", True),
        ]),
        tf("Human leadership", "Human leadership in worship is not important.", False),
        mc("Who is the only leader of genuine worship?",
           ["The pastor", "The designated worship leader", "Jesus", "The choir director"], "Jesus"),
        # Q3295 is omitted. One correct option was cut off in the extract.
        tf("Divine initiative", "Worship is the human response to the divine initiative.", True),
    ], "c11", "Chapter 11 Quiz")

    unit("Chapter 12 - Guidance", [
        reading("Chapter 12 - The Discipline of Guidance", "Read chapter 12."),
        video("What Are You Hearing?", "MWcuCKoi7RM"),
        reflect(cid, "c12", "Chapter 12 Scripture Reflection",
                "Write 100 to 150 words across Hebrews 11; Genesis 24:1-21; Isaiah 1:17-20; Proverbs 3:5-6; John 14:6; John 16:13; Acts 10:1-35; Acts 16:6-10; 2 Corinthians 2:12; Acts 21:8-14; Romans 8:14, 28-30.",
                500),
    ], [
        tf("Hindering leaders", "Hard-hearted and stiff-necked people can hinder Spirit-inspired leaders.", True),
        mc("The most menacing danger for corporate guidance is what?",
           ["Lack of accountability", "Manipulation and control by leaders", "Rejection of the Holy Spirit", "Having a plurality of counselors"],
           "Manipulation and control by leaders"),
        multi("Which statements are true about spiritual direction?", [
            ("It is concerned with the whole person and the interrelationship of all of life", True),
            ("It is first born out of natural, spontaneous human relationships", True),
            ("It should come only from the Holy Spirit, and human guidance is unnecessary", False),
            ("If you cannot listen to your brother, you cannot listen to the Holy Spirit", True),
        ]),
        tf("No history", "Spiritual directors have no rooting in the history of Christianity.", False),
        mc("Which group has shown that business decisions can be made under a corporate leading of the Holy Spirit?",
           ["The Methodists", "The Pentecostals", "The Quakers", "The Mennonites"], "The Quakers"),
        multi("What two things did St. Francis of Assisi demonstrate that drove the early Franciscan movement?", [
            ("Evangelistic fervor", True),
            ("Humble piety", False),
            ("A vow of poverty", False),
            ("Mystical contemplation", True),
            ("Radical holiness", False),
        ]),
        multi("Which passages show hearing God's voice corporately for guidance?", [
            ("Exodus 20:19", True),
            ("Romans 12:1-8", False),
            ("Acts 13:1-3", True),
            ("Acts 15", True),
            ("Isaiah 53", False),
        ]),
        tf("Individual and corporate", "According to Foster, individual guidance must yield to corporate guidance.", True),
    ], "c12", "Chapter 12 Quiz")

    unit("Chapter 13 - Celebration", [
        reading("Chapter 13 - The Discipline of Celebration", "Read chapter 13."),
        video("Taking Happy Back", "4ssIGhDFePw"),
        article("Celebration Is a Spiritual Discipline",
                "Read the 2014 article by Dorothy Greco. The full article is not on this page."),
        reflect(cid, "c13", "Chapter 13 Scripture Reflection",
                "Write 100 to 150 words across Exodus 15:1-2, 20-21; 2 Samuel 6:12-19; Psalm 103; Psalm 150; Luke 19:35-40; John 12:12-19; Acts 3:1-10; Revelation 19:1-8.",
                500),
    ], [
        multi("Which of these are corporate disciplines? There are four.", [
            ("Submission", False), ("Confession", True), ("Worship", True), ("Prayer", False),
            ("Guidance", True), ("Celebration", True), ("Service", False),
        ]),
        multi("Which of these are outward disciplines? There are four.", [
            ("Simplicity", True), ("Fasting", False), ("Solitude", True), ("Worship", False),
            ("Submission", True), ("Meditation", False), ("Service", True),
        ]),
        multi("Which of these are inward disciplines? There are four.", [
            ("Meditation", True), ("Prayer", True), ("Guidance", False), ("Solitude", False),
            ("Fasting", True), ("Celebration", False), ("Study", True),
        ]),
        mc("Which of the following is not a practice of celebration?",
           ["Singing, dancing, and shouting", "Laughing", "Using the imagination", "All of these are practices of celebration"],
           "All of these are practices of celebration"),
        order("Four benefits of celebration", [
            "It saves us from taking ourselves too seriously",
            "It can be an antidote for a periodic sadness that constricts the heart",
            "It can give us perspective",
            "It tends toward more celebration",
        ]),
        multi("Which statements are true concerning joy?", [
            ("Without obedience, joy is hollow and artificial", True),
            ("God's desire is to bypass our misery and get us straight to joy", False),
            ("Joy is the end result of the spiritual disciplines functioning in our lives", True),
            ("Scripture commands us to celebrate the presence of evil", False),
            ("Scripture commands a spirit of thanksgiving in every situation", True),
        ]),
        mc("In the Christian life, what alone produces genuine joy?",
           ["Victory over the enemy", "Confessing Scripture", "Obedience", "External circumstances"], "Obedience"),
        tf("The heart of the way", "Celebration is at the heart of the way of Christ.", True),
    ], "c13", "Chapter 13 Quiz")

    chapters.append(chapter("Final Project", [
        reflect(cid, "final", "Book Review",
                "Write 750 to 1000 words on Celebration of Discipline. Summarize the main points, what you gleaned, and how you will apply it.",
                3750),
    ]))
    return licensed(cid, "L206", "Celebration of Discipline", "Celebration of Discipline", chapters,
                    "The course explores the inward, outward, and corporate disciplines and how personal and corporate growth serve the life and mission of the church. The textbook for this course is " + book + ". " + url)


def l207():
    cid = "our-story"
    book = "Our Story by Aaron Wilson and John Mallinak"
    url = "https://www.pcg.org/product/our-story"
    chapters = []

    def unit(title, steps, items, key, quiz_title):
        chapters.append(chapter(title, steps))
        if items:
            lay(chapters[-1]["activities"], cid, key, quiz_title, items)

    chapters.append(chapter("Introduction - Where We Are Now", [
        article("100 Years and Counting",
                "From the beginnings in Chicago in 1919 to the centennial in 2019, Our Story traces the people, events, and ministries that have shaped the Pentecostal Church of God. The textbook for this course is " + book + ". " + url),
        video("Centennial Recap, Irving, Texas, 2019", "h1iHdze5Ea4"),
    ]))
    unit("Unit 1 - Early Pentecostal History", [
        reading("The Birth of Pentecostalism", "Read chapters 1 through 4. The unit quotes Allan Anderson and Bishop Wayman Ming Jr."),
        video("The Azusa Street Revival", "lp-rjyDVrGU"),
    ], [
        tf("Harvey Cox", "Harvey Cox observed that the Pentecostal movement seems to thrive not only on opposition, but also on division.", True),
        mc("Which controversy led the Assemblies of God to adopt a doctrinal statement and paved the way for the 1919 Chicago meeting?",
           ["The Keswick controversy", "Dispensationalism", "The Oneness controversy", "Divisions over sanctification"],
           "The Oneness controversy"),
        tf("Doctrinal statements", "Early Pentecostal leaders were generally opposed to doctrinal statements.", True),
        match("Early Pentecostal leaders", [
            ("A. J. Tomlinson", "Church of God"),
            ("C. H. Mason", "Church of God in Christ"),
            ("E. N. Bell", "Assemblies of God"),
        ]),
        tf("Tongues and foreign fields", "Many early Pentecostals felt that tongues were for preaching in foreign languages on foreign fields.", True),
        mc("Who was the primary proponent of the finished-work teaching?",
           ["Charles Parham", "William Seymour", "William H. Durham", "John C. Sinclair"], "William H. Durham"),
        tf("Azusa without criticism", "The Azusa Street revival continued without excesses or criticism.", False),
        mc("Who was the student of Charles Parham who became the catalyst for Azusa Street?",
           ["William J. Seymour", "Evan Roberts", "Agnes Ozman", "R. G. Spurling Jr."], "William J. Seymour"),
        mc("Who founded Bethel Bible College in Topeka, where Agnes Ozman spoke in tongues on December 31, 1900?",
           ["William J. Seymour", "R. G. Spurling Jr.", "Charles Parham", "Frank Bartleman"], "Charles Parham"),
        mc("Who taught that the Bible fits distinct periods, or dispensations, of time?",
           ["A. B. Simpson", "John Darby", "Alexander Dowie", "Asa Mahan"], "John Darby"),
    ], "u1", "Unit 1 Test")

    unit("Unit 2 - The Early Years", [
        reading("The Birth and Early Growth of the Pentecostal Church of God", "Read chapters 5 through 8, covering 1919 to 1946."),
        video("PCG Documentary: Five Eras", "UIFn1jsQzzg"),
    ], [
        mc("Under which leader did the national youth ministry begin to flourish?",
           ["Ida Tribbett", "Fern Bruce", "Violet McClure", "Idabeth McDole"], "Fern Bruce"),
        mc("Under which general superintendent did the number of districts double, with a sharp rise in missionaries, in the 1940s?",
           ["M. F. Coughran", "Alfred L. Worth", "J. W. May", "R. Dennis Heard"], "J. W. May"),
        mc("Which year saw the first formation of districts?",
           ["1928", "1930", "1937", "1942"], "1930"),
        mc("To which city did the national headquarters move in the mid-1930s?",
           ["Ottumwa, Iowa", "Joplin, Missouri", "Kansas City, Missouri", "Chicago, Illinois"], "Kansas City, Missouri"),
        tf("The Ottumwa years", "The Ottumwa years were marked by often severe financial difficulties.", True),
        mc("The 1928 convention saw the birth of which ministry?",
           ["The Pentecostal Ladies Auxiliary", "The Pentecostal Young People's Association", "World Missions", "Indian Missions"],
           "The Pentecostal Young People's Association"),
        mc("Who was the first general chairman to serve for a significant span of time?",
           ["Rik Fields", "A. D. McClure", "John C. Sinclair", "Eli DePriest"], "Rik Fields"),
        mc("Which leader, elected general secretary in 1927, began the Pentecostal Messenger?",
           ["Eli DePriest", "John B. Huffman", "Alpha D. McClure", "C. F. Clere"], "Alpha D. McClure"),
        match("Offices from the 1922 meeting", [
            ("John B. Huffman", "General chairman"),
            ("James Gillespie", "Treasurer"),
            ("George C. Brinkman", "Secretary"),
        ]),
        mc("Which long-held position was adopted by the Pentecostal Assemblies of the USA at the 1921 general convention?",
           ["Keeping the Sabbath", "Sanctification as a second work", "Divorce and remarriage for clergy", "Premillennial dispensationalism"],
           "Divorce and remarriage for clergy"),
    ], "u2", "Unit 2 Quiz")

    unit("Unit 3 - Growth and Development", [
        reading("Unit 3 - Growth and Development", "Read chapters 9 through 11, covering 1946 to 2017."),
        video("Our Story, Centennial Opener", "1b53W0m7I24"),
    ], [
        mc("Which initiative seeks forward movement for a second-century Pentecostal Church of God?",
           ["Strategy 2000", "One Mission - One Movement", "Forerunner", "Ministry Intensives"],
           "One Mission - One Movement"),
        mc("In what year did the General Convention vote to move the international headquarters to Bedford, Texas?",
           ["2001", "2005", "2007", "2011"], "2011"),
        order("General superintendents from 1975", [
            "Roy Chappell", "James Gee", "Phil Redding", "Charles Mosier",
            "Charles Scott", "Lloyd Naten", "Wayman C. Ming Jr.",
        ]),
        mc("When was the first uniform credentialing process adopted?",
           ["1975", "1977", "1979", "1981"], "1979"),
        tf("The 5 percent program", "The 5 percent program, established in 1975, was the first significant support for national offices from the churches.", True),
        mc("Who was elected general superintendent in 1953 and served 22 years?",
           ["R. Dennis Heard", "M. F. Coughran", "C. Don Burke", "William McGinthia"], "R. Dennis Heard"),
        mc("The Pentecostal Ladies Auxiliary was established in what year?",
           ["1949", "1951", "1955", "1957"], "1957"),
        mc("Which movement was rejected by the General Board in 1950?",
           ["The Voice of Healing movement", "The charismatic renewal", "The Latter Rain movement", "Wings of Healing"],
           "The Latter Rain movement"),
        mc("Who was elected general superintendent in 1949 and oversaw the move to Joplin?",
           ["J. W. May", "M. F. Coughran", "H. T. Owens", "K. R. Camp"], "M. F. Coughran"),
        mc("Which ministry was established at the 1949 General Convention?",
           ["World Missions", "Home Missions", "Indian Missions", "The Pentecostal Ladies Auxiliary"], "Indian Missions"),
    ], "u3", "Unit 3 Quiz")

    unit("Unit 4 - Missions and Ministries", [
        reading("Unit 4 - Missions and Ministries", "Read chapters 12 through 17."),
        video("Influential Women", "T03TbsSmnR8"),
    ], [
        mc("In 1983 the General Board began merging Southern Bible College and Evangelical Christian College under what name?",
           ["Pentecostal Bible College", "Oklahoma Bible Institute", "Messenger College", "None of these"], "Messenger College"),
        mc("Who founded Southern Bible College in Houston?",
           ["Idabeth McDole", "Worden McDonald", "Elmer Moon", "Clyde Belin"], "Worden McDonald"),
        mc("What was the first sustained program of higher education in the Pentecostal Church of God?",
           ["Southern Bible College", "Evangelical Christian College", "Messenger College", "Pentecostal Bible Institute"],
           "Pentecostal Bible Institute"),
        tf("Schools in the first minutes", "To organize and conduct schools of religious instruction was the second purpose in the minutes of the first organizational meeting.", True),
        tf("Hispanic missions", "Hispanic missions in the Pentecostal Church of God have been full of change since the beginning.", True),
        mc("Which director of Indian Missions served 46 years?",
           ["C. Don Burke", "Albert Neal", "James James", "Terry Rowland"], "C. Don Burke"),
        mc("Which of these is not a function of the National Missions department?",
           ["Community emergency response teams", "A civilian chaplain's ministry", "Inner-city ministries", "Pastoral care"],
           "Pastoral care"),
        mc("Who was the first full-time national director of Home Missions and Evangelism?",
           ["James Gee", "E. L. Redding", "H. O. Pat Wilson", "John Norvell"], "H. O. Pat Wilson"),
        multi("Two ministers who contributed greatly to early church planting were whom?", [
            ("A. D. McClure", False),
            ("John O. Thomas", True),
            ("John B. Huffman", False),
            ("Floyd Webb", True),
        ]),
        multi("Two vital parts of Virgil Kincaid's vision for World Missions are what?", [
            ("Disaster relief", False),
            ("Continental conferences", True),
            ("The LFM program", False),
            ("Strategy 2000", False),
            ("Veritas International School of Theology", True),
        ]),
    ], "u4", "Unit 4 Quiz")

    chapters.append(chapter("Unit 5 - In Conclusion", [
        reading("Where We Are Going", "Read chapters 18 and 19 and the epilogue. This unit has no quiz."),
        video("A Second-Century Pentecostal Church of God", "3Zx3PeGevxA"),
        reflect(cid, "final", "Book Review",
                "Write 750 to 1000 words on Our Story. Summarize the main points. Say how the story of the Pentecostal Church of God affected you, and how your view of the church changed.",
                3750),
    ]))
    return licensed(cid, "L207", "Our Story", "Our Story", chapters,
                    "From Chicago in 1919 to the centennial in 2019, the course traces the people, events, and ministries that have shaped the Pentecostal Church of God. The textbook for this course is " + book + ". " + url)

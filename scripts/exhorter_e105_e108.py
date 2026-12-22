"""E105–E108 from the Dec 17, 2026 TalentLMS extract."""

from load_exhorter_courses import (
    article, both, chapter, key, match_set, order_q, quiz, reading, reflect, shell, tf, video,
)


def e105():
    cid = "bible-holy-spirit"
    book = "What the Bible Says about the Holy Spirit by Stanley Horton"
    chs = []

    def add(title, steps, prompt, key_name, questions=None, min_chars=40):
        acts = list(steps)
        acts.append(reflect(cid, key_name, title + " Reflection", prompt, min_chars))
        if questions:
            acts.append(quiz(cid, key_name, title + " Quiz", questions))
        chs.append(chapter(title, acts))

    add("Introduction", [
        reading("Introduction", "Read the introduction of " + book + "."),
        video("Is the Holy Spirit God?", "Sqm0InW2Jss"),
        article("Is the Holy Spirit God?", "Read the article named for this section: Is the Holy Spirit God? (Alyssa Roat)."),
        video("The Holy Spirit is a Person", "BXVzd6ehW2k"),
        article("How do we Know the Holy Spirit is a Person?", "Read the article named for this section: How do we Know the Holy Spirit is a Person?"),
    ], "Write 250-300 words on how Scripture shows the Spirit is God and a person.", "intro", [
        key("The line of demarcation", "the supernatural"),
        *match_set([
            ("Searches all things", "1 Corinthians 2:10"),
            ("Intelligence and wisdom", "Ephesians 1:17 and Isaiah 11:2"),
            ("Grieved and vexed", "Ephesians 4:30 and Isaiah 63:10"),
            ("Distributes gifts", "1 Corinthians 12:11"),
            ("Directed missionary movements", "Acts 13:2 and 16:6"),
        ]),
        tf("The Spirit is a distinct person.", True),
        key("Books with no reference to the Spirit", "2 John, 3 John, and Philemon"),
        tf("Awareness of the Spirit runs through the Bible.", True),
    ], 1250)
    add("The Spirit in the Pentateuch", [
        reading("The Spirit in the Pentateuch", "Read this section of " + book + "."),
        video("Reasons to Walk in the Spirit", "06muAvAbejw"),
        article("Role of the Holy Spirit in the Old Testament", "Read the article named for this section: Role of the Holy Spirit in the Old Testament."),
        article("How Was the Holy Spirit Involved in Creation?", "Read the article named for this section: How Was the Holy Spirit Involved in Creation?"),
        article("The Spirit of the Old Testament", "This section names the Bible Project audio: The Spirit of the Old Testament and the Spirit of Christianity. A playable file is not on this page."),
        article("What is the Breath of Life?", "Read the article named for this section: What is the Breath of Life?"),
    ], "Write on the Spirit's role in the creation of the world and of humanity.", "pentateuch", [
        tf("Joshua was one of the seventy.", False),
        key("The Spirit connected to Moses", "Numbers 11"),
        key("Abraham as a man of the Spirit", "his function as a prophet"),
        tf("Man's spirit comes from God and returns to God.", True),
        key("The Hebrew word", "Ruach"),
    ])
    add("The Spirit in the History of Israel", [
        reading("The Spirit in the History of Israel", "Read this section of " + book + "."),
        article("The Ministry of the Spirit in the Days of the Judges", "Read the article named for this section (John Koessler)."),
        video("1 and 2 Samuel", "eGel6re0Z0g"),
        article("David's Anointing", "Read the article named for this section: David's Anointing (1 Samuel 16)."),
        video("The Power of Yielding to God's Spirit", "TjY8g2_loPc"),
        video("Rebuilding the Real You", "USQ2w3R4kww"),
    ], "Write on the Spirit in Israel's history, and on Nehemiah as a type of the Spirit.", "history", [
        tf("In Kings and Chronicles the Spirit is tied to the prophets.", True),
        key('The king "from that day forward"', "David"),
        key("Bursts of power", "Samson"),
        key("Recognized as judge before military victories", "Deborah"),
        key("The first mention in the historical books", "Judges"),
    ])
    add("The Spirit in the Writing Prophets", [
        reading("The Spirit in the Writing Prophets", "Read this section of " + book + "."),
        article("The Holy Spirit in the Book of Isaiah", "This section names the document The Holy Spirit in the Book of Isaiah (A. B. Simpson). The file is not on this page."),
        article("The Promise of the Spirit", "This section names the document The Promise of the Spirit (Anthony D. Palma). The file is not on this page."),
        article("Not by might nor by power", "Read the article named for Zechariah 4:6."),
    ], "Write a synopsis of the Zechariah article: the context of Zechariah 4:6, and how you will apply it.", "prophets", [
        *match_set([
            ("Zechariah's first vision", "horsemen among the myrtles"),
            ("Zechariah's second vision", "four horns"),
            ("Zechariah's third vision", "a surveyor with a measuring line"),
            ("Zechariah's fourth vision", "the high priest in filthy garments"),
            ("Zechariah's fifth vision", "the Spirit of God, the giver of power"),
        ]),
        key("Who mentions the Spirit most after Isaiah and Micah", "Ezekiel"),
        tf("Isaiah's Messiah climax is the Spirit resting on him.", True),
        key('The "golden age" prophets', "Micah and Isaiah"),
        key("Joel", "dreams and visions remove limitations, and social restrictions are removed"),
    ])
    add("The Spirit in the Life and Ministry of Jesus", [
        reading("The Spirit in the Life and Ministry of Jesus", "Read this section of " + book + "."),
        video("Jesus and the Spirit", "Fgu4VCSn4mM"),
        article("Why Jesus Needed the Holy Spirit", "Read the article named for this section: Why Jesus Needed the Holy Spirit."),
        article("Jesus Depended on the Holy Spirit", "Read the article named for this section: Jesus Depended on the Holy Spirit (Scot McKnight)."),
    ], "Write on the Spirit's role in Jesus' life and ministry, and how you will apply it.", "jesus-life", [
        tf("Blasphemy of the Spirit is willful.", True),
        *match_set([
            ("Led by the Spirit", "Matthew 4:1 and Luke 4:1"),
            ("Ministering", "Luke 4:18-21"),
            ("Rejoicing", "Luke 10:21"),
        ]),
        *match_set([
            ("Matthew's record of John's prophecy", "Matthew 3:11"),
            ("Mark's record of John's prophecy", "Mark 1:8"),
            ("Luke's record of John's prophecy", "Luke 3:16"),
            ("John's record of John's prophecy", "John 1:33"),
        ]),
        tf("John the Baptist was not filled until his ministry.", False),
        key('Who waited for the "consolation of Israel"', "Zechariah, Elizabeth, Simeon, and Anna"),
    ])
    add("The Spirit in the Teaching of Jesus", [
        reading("The Spirit in the Teaching of Jesus", "Read this section of " + book + "."),
        video("Worshipping in Spirit and in Truth", "X2-egA1JfZ0"),
        article("Born of Water and the Spirit", "Read the article named for John 3:5."),
        article("Receive the Holy Spirit", "Read the article named for this section: Receive the Holy Spirit."),
        video("The Promise of the Spirit", "wwah2-eQoWE"),
    ], "Write about 100 words on each of these: worship in Spirit and truth, born of water and the Spirit, and John 20.", "jesus-teach", [
        key("John 20 is explained by", "Regeneration"),
        tf("John 20:22 is a measure of the Spirit.", True),
        key("What the Spirit does", "Reprove, convict, and convince"),
        key("Paraclete", "Comforter"),
        key("Spirit and truth", "John 4"),
        tf("Born from above is the first step.", True),
        key("The Gospel with the most teaching on the Spirit", "John"),
        key("The primary purpose of the Spirit's power", "teach and make disciples"),
        tf("Not everyone will welcome the gospel.", True),
        order_q("Order Jesus' teaching on the Spirit", ["Spirit as God's gift", "Spirit with the disciples to help in ministry", "Baptize in the name of the Father, the Son, and the Spirit", "Wait in Jerusalem"]),
    ], 1500)
    add("The Spirit in the Book of Acts", [
        reading("The Spirit in the Book of Acts", "Read this section of " + book + "."),
        article("The Holy Spirit in Luke-Acts", "Read the article named for this section: The Holy Spirit in Luke-Acts (Twelftree)."),
        article("Baptism in the Holy Spirit", "This section names the PCG Resources document Baptism in the Holy Spirit. The file is not on this page."),
        article("Baptism in the Holy Spirit audio", "This section names the Influence audio Baptism in the Holy Spirit. A playable file is not on this page."),
        video("Immersed in the Holy Spirit", "jmxxRqzwQDo"),
    ], "Write what Spirit baptism is, with Scripture, and why it matters.", "acts", [
        key("Other examples of tongues as initial evidence", "Acts 10 and Acts 19"),
        key("Tongues at Pentecost", "All of the Above"),
        key("The signs", "a sound like a violent wind, and tongues of fire"),
        key("The descriptor", "immersion into a relationship with a Divine Person"),
        tf("Baptism is a mere memory.", False),
    ])
    add("The Spirit in Everyday Living", [
        reading("The Spirit in Everyday Living", "Read this section of " + book + "."),
        video("Fruit of the Holy Spirit", "ZHSy1lStFBk"),
        article("Led by the Spirit", "Read the article named for this section: Led by the Spirit (Craig Keener)."),
        video("Walk in a New Spiritual Dimension", "gqx1cVTFvu4"),
    ], "Write on walking in the Spirit and a fruitful life.", "daily", [
        tf("The problem was man's weakness, not the law.", True),
        *match_set([
            ("Love", "Calvary"),
            ("Joy", "unknown to the world"),
            ("Peace", "right relationship"),
            ("Patience", "with people who try to upset you"),
            ("Kindness", "generosity"),
            ("Goodness", "character"),
            ("Gentleness", "humility"),
        ]),
        key("Live by the Spirit", "All of the Above"),
        *match_set([
            ("Romans and Galatians", "new life versus the law"),
            ("Corinthians and Ephesians", "the Spirit in believers and the church"),
        ]),
        tf("Paul and his companions were continually filled with joy and the Spirit.", True),
    ])
    add("The Spirit in the Ministry of Believers", [
        reading("The Spirit in the Ministry of Believers", "Read this section of " + book + "."),
        video("Spiritual Gifts, Part 1", "XEOpGng_b5M"),
        article("The Gifts of the Holy Spirit", "This section names the PCG Resources document The Gifts of the Holy Spirit. The file is not on this page."),
        article("6 Ways Spiritual Gifts Help Outside of Services", "Read the article named for this section."),
    ], "Write what the gifts are and how they function in a believer's ministry.", "gifts", [
        key("Paul's main concern in 1 Corinthians", "fellowship and unity"),
        tf("The cross is understood by the natural mind.", False),
        key("The Greek word", "Charismata"),
        tf("The lists of gifts are samples.", True),
        key("The word for the Spirit's work in giving gifts", "Agent"),
        key("The line on love", "Love is the heart's controlling motive"),
        key("The line on the body", "formed and unified, bodies in harmony and interdependence"),
        key("The line on variety", "central unity with a variety of spiritual gifts"),
        key("The line from the stomach and food", "stomach and food, the body and the Lord"),
        key("What the Spirit teaches", "The Spirit teaches. He does not satisfy the natural world."),
    ])
    add("The Spirit in the Ministry of the Church", [
        reading("The Spirit in the Ministry of the Church", "Read this section of " + book + "."),
        article("In Step With the Spirit", "Read the article named for this section: In Step With the Spirit."),
        video("Gifts of the Holy Spirit", "ZWYWjlKWkDI"),
        article("Holy Spirit and Church Growth", "Read the article named for this section: Holy Spirit and Church Growth (Dan Reiland)."),
    ], "Write how the church partners with the Spirit, and why that matters for growth.", "church", [
        key("The key to using gifts in the church", "Edification"),
        tf("Tongues with interpretation edify like prophecy.", True),
        key("Tongues are this to unbelievers", "a sign"),
        order_q("Order the public use of tongues", ["Two or three at most", "One at a time", "One interprets", "No interpreter, no public tongues"]),
        key("The governing principle", "Love"),
        key("The key to ministry in the Spirit", "fruit of the Spirit"),
        *match_set([
            ("Renewal", "new relationships"),
            ("Regeneration", "new life"),
        ]),
        key("The line on the deposit", "a deposit, the first installment of the future inheritance"),
        key("The line on the seal", "a seal of ownership, a trademark of workmanship"),
        key("Who prophesies", "men and women, and the word is from God"),
    ])
    add("The Spirit in Supernatural Demonstrations", [
        reading("The Spirit in Supernatural Demonstrations", "Read this section of " + book + "."),
        article("A Demonstration of the Power of God", "Read the article named for this section and answer its three questions for you to consider (Rick Renner)."),
        video("Demonstration of the Holy Spirit Power", "VgHR0zaVFFA"),
    ], "Answer the three questions for you to consider in Renner's article.", "power", [
        tf("Spirit baptism is climactic.", False),
        *match_set([
            ("Establishment of the church", "Ephesians 4:11-16"),
            ("Edification of the local body", "1 Corinthians 12 and 14"),
            ("Service and outreach", "administration, ruling, ministry, giving, helps, mercy, exhortation"),
        ]),
        order_q("Order the demonstrations", ["wisdom", "knowledge", "faith", "healings", "miracles", "prophecy", "distinguishing spirits", "tongues", "interpretation", "administration"]),
        key("The line on the apostolic work", "Apostolic, church-building, accompanying miracles, the work of the Spirit"),
        key("The line on the saint", "saint and evil, God and anointed"),
    ])
    chs.append(chapter("Final Project", [
        reflect(cid, "final", "Final Project", "Write a 350-500 word essay on new learnings, a moment that stood out, your favorite section, and what you will study or preach from it.", 1750),
    ]))
    return shell(cid, "E105", "The Bible Says & the Holy Spirit", "What the Bible Says about the Holy Spirit", chs, "This course walks the Bible book by book and looks at what the Scriptures teach about the Holy Spirit. The textbook is " + book + " (pcg.org/resources).")


def e106():
    cid = "radical-christianity"
    book = "Radical by David Platt"
    chs = []

    def add(title, steps, prompt, key_name, questions, min_chars=1250):
        chs.append(chapter(title, steps + [
            reflect(cid, key_name, title + " Reflection", prompt, min_chars),
            quiz(cid, key_name, title + " Quiz", questions),
        ]))

    add("Chapter 1 - Someone Worth Losing Everything For", [
        reading("Chapter 1", "Read chapter 1 of " + book + " in full. The book is listed at pcg.org/product/radical."),
        video("Radical, book introduction", "Mlrrq2ft_3c"),
        video("What is a Disciple?", "m1y5HC8EJzM"),
        article("What Does it Mean to Count the Cost", "Read the article named for this chapter: What Does it Mean to Count the Cost (Luke 14:28)."),
        video("The Tragic Cost of Non-Discipleship", "sOEEsS5-y9g"),
    ], "Write 250-300 words on how you define discipleship, what it means to count the cost, and why non-discipleship is a problem.", "c1", [
        tf("I read chapter 1 of Radical in full.", True),
        key("Words from the first written line", "trinkets / invitation / infinite / knowing / experiencing"),
        key("Words from the second written line", "abandon / uncertainty / danger / insecurity / crucify"),
        key("Words from the third written line", "Jesus / promises / satisfaction / culture / abandonment"),
    ])
    add("Chapter 2 - Too Hungry for Words", [
        reading("Chapter 2", "Read chapter 2 of " + book + " in full."),
        video("What is the Gospel?", "qSUAGm_J5dM"),
        article("The Gospel in a Nutshell", "Read the article named for this chapter: The Gospel in a Nutshell (Dane Burgess, from Bob Thune)."),
        article("The Power of a Gospel-Centered Church", "Read the article named for this chapter: The Power of a Gospel-Centered Church."),
    ], "Write about 50-75 words on each of the article's five areas.", "c2", [
        tf("I read chapter 2 of Radical in full.", True),
        key("Words from the written line", "realities / God / awe / worship"),
    ])
    add("Chapter 3 - Beginning at the End of Ourselves", [
        reading("Chapter 3", "Read chapter 3 of " + book + " in full."),
        video("Dying to Self", "bHcLbjScdGI"),
        article("Pentecost as a Paradigm", "Read the article named for this chapter: Pentecost as a Paradigm (Robert Menzies)."),
        article("5 Reasons Charismatic Churches are Growing", "Read the article named for this chapter: 5 Reasons Charismatic Churches are Growing (Carey Nieuwhof)."),
        video("How Love Drives Disciple Making", "LaWfPDJCfqU"),
    ], "Write 300-350 words on the three ways love drives discipleship, which one marked you most, and how it relates to this chapter.", "c3", [
        tf("I read chapter 3 of Radical in full.", True),
        *match_set([
            ("Acts 1", "launches with 120"),
            ("Acts 2", "3,000 and more"),
            ("Acts 3", "a crippled man stands"),
            ("Acts 4", "Peter and John pray, and the building shakes"),
            ("Acts 5", "healings and exorcisms"),
            ("Acts 6-7", "disciples in danger"),
            ("Acts 8", "Judea and Samaria"),
            ("Acts 9", "Saul is converted"),
            ("Acts 10", "barriers collapse"),
            ("Acts 11", "Antioch is founded"),
            ("Acts 12", "chains fall off"),
            ("Acts 13", "Paul travels"),
        ]),
        key("Words from the written line", "power / purposes / everything / presence"),
    ], 1500)
    add("Chapter 4 - The Great Why of God", [
        reading("Chapter 4", "Read chapter 4 of " + book + " in full."),
        article("Missional and Missions", "Read the article named for this chapter: Missional and Missions (Ed Stetzer)."),
        article("Living on Mission", "Read the article named for this chapter: Living on Mission (Ed Stetzer)."),
        video("Mission is Not Your God", "RIAOKCthT9E"),
    ], "Write 250-300 words. Define the mission of God, and write about living on mission without making mission a god.", "c4", [
        tf("I read chapter 4 of Radical in full.", True),
        key("Words from the first written line", "unbiblically / obligations / privileges"),
        key("Words from the second written line", "go / ends / earth / devotion / Christianity"),
    ])
    add("Chapter 5 - The Multiplying Community", [
        reading("Chapter 5", "Read chapter 5 of " + book + " in full."),
        video("Redefining Discipleship and Discipling", "srba6NHV5Eo"),
        article("The Conversion Community", "Read the article named for this chapter: The Conversion Community."),
        video("Your Church is Only as Good as its Disciples", "MU3i5aYB-IE"),
        article("10 Key Values of a Multiplying Church", "Read the article named for this chapter: 10 Key Values of a Multiplying Church (Lindy Lowry)."),
    ], "Write 300-350 words on the two points: discipling into the church or into Jesus, and how the world disciples people.", "c5", [
        tf("I read chapter 5 of Radical in full.", True),
        key("Words from the first written line", "relationship / life / life"),
        key("Words from the second written line", "come / hear / go / share"),
        key("Words from the third written line", "programs / building / community / enabled / equipped"),
    ], 1500)
    add("Chapter 6 - How Much Is Enough?", [
        reading("Chapter 6", "Read chapter 6 of " + book + " in full."),
        article("Rescuing the Person Outside the Walls", "Read the article named for this chapter: Rescuing the Person Outside the Walls (Ron Hutchcraft)."),
        article("Promoting Health in a Hurting World", "Read the article named for this chapter: Promoting Health in a Hurting World (JoAnn Butrin)."),
        video("Digital Ministry", "TfodX7nJunM"),
    ], "Write 300-350 words on changing the method without compromising the message.", "c6", [
        tf("I read chapter 6 of Radical in full.", True),
        key("Words from the first written line", "barometer / neglect / hearts / indicator / eternal / treasures"),
        key("Words from the second written line", "respectable teacher / sovereign / options / commands"),
    ], 1500)
    add("Chapter 7 - There Is No Plan B", [
        reading("Chapter 7", "Read chapter 7 of " + book + " in full."),
        article("There is No Plan B", "This chapter names the document There is No Plan B. The file is not on this page."),
        video("At the Foot of the Cross", "W8GHBFw1jDM"),
        video("Justified at the Cross", "aTbTegioEx8"),
    ], "Write a 300-350 word summary of the two talks.", "c7", [
        tf("I read chapter 7 of Radical in full.", True),
        order_q("Order the sending", ["God sends his servants", "servants preach", "people hear", "hearers believe", "believers call", "everyone who calls is saved"]),
        *match_set([
            ("Knowledge of God", "Romans 1:18"),
            ("Reject God", "Romans 1:21"),
            ("Guilty", "Romans 3:10"),
            ("Condemned", "Romans 3:20"),
            ("Way of salvation", "Romans 3:21-22"),
            ("Faith in Christ", "Romans 5:1"),
            ("Make the gospel known", "Romans 10:13-15"),
        ]),
    ], 1500)
    add("Chapter 8 - Living When Dying Is Gain", [
        reading("Chapter 8", "Read chapter 8 of " + book + " in full."),
        article("What Does it Mean that To Die is Gain?", "Read the article named for this chapter on Philippians 1:21."),
        video("Losing Your Life to Find It", "miUsIAx7aRo"),
        article("How and Why God Equips Those Called to be Martyrs", "Read the article named for this chapter (Bethany Jenkins)."),
    ], 'Write 300-350 words on what "to live is Christ, to die is gain" means to you.', "c8", [
        tf("I read chapter 8 of Radical in full.", True),
        key("Words from the first written line", "home / desires / thinking / dreams / ambitions / world"),
        key("Words from the second written line", "permission / purposes / cross / strategy / salvation"),
    ], 1500)
    add("Chapter 9 - The Radical Experiment", [
        reading("Chapter 9", "Read chapter 9 of " + book + " in full."),
        video("Impacting Eternity, Part 1", "uSJn1E3UYUY"),
        video("Impacting Eternity, Part 2", "D4pPD2Ma6Hg"),
    ], "Write what this chapter asks you to remember from the Radical Experiment.", "c9", [
        tf("I read chapter 9 of Radical in full.", True),
        key("Words from the written line", "supernatural / redeem / renew / refresh / restore"),
    ], 40)
    chs.append(chapter("Final Project", [
        reflect(cid, "final", "Book Review", "Write a 500-700 word review: the main points, what you will take with you, and how you will apply it.", 2500),
    ]))
    return shell(cid, "E106", "Radical Christianity", "Radical", chs, "This course asks what Jesus said about being his disciple, and invites you to believe and obey what you have heard. The textbook is " + book + " (pcg.org/resources).")


def e107():
    cid = "nearer-to-god"
    book = "Nearer to God by Dr. Wayman Ming Jr."
    chs = []

    def add(title, steps, prompt, key_name, questions=None):
        acts = list(steps)
        acts.append(reflect(cid, key_name, title + " Reflection", prompt))
        if questions:
            acts.append(quiz(cid, key_name, title + " Quiz", questions))
        chs.append(chapter(title, acts))

    add("Chapter 1 - Interrupting Life As Usual", [
        reading("Chapter 1", "Read chapter 1 of " + book + ". The book is listed at pcg.org/product/nearer-to-god."),
        video("Nearer to God: An Interview with Wayman Ming", "CsZAbczVp1g"),
        article("When God Interrupts Your Plans", "Read the article named for this chapter: When God Interrupts Your Plans (Christina Fox)."),
        video("A Divine Interruption", "gfB28kAWPNM"),
    ], "Answer personal reflection questions 1-3.", "c1", [
        tf('"Nearer to God" focuses on responding to disaster rather than the "why."', True),
        key("The ultimate example of God interrupting life as usual", 'The coming of Immanuel, God with us'),
        key("Closing the distance involves", "Traversing a two-way street between God and us"),
        tf("Jeremiah 29:13 means only those who already know God can seek and find him.", False),
        key("The line from this chapter", "God is eager and willing to close the distance with us if we are willing to close the distance with Him."),
    ])
    add("Chapter 2 - Find the Godfather", [
        reading("Chapter 2", "Read chapter 2 of " + book + "."),
        article("Can God Heal a Broken Heart?", "Read the article named for this chapter, and keep this order: Romans 12:2, 2 Corinthians 4:8-10, Psalm 71:20, Isaiah 41:10, Proverbs 19:21."),
        video("Why Does God Allow Suffering and Evil?", "5gcL157SlPA"),
        video("God's Plan, Jeremiah 29:11", "WOOiS_3tfgE"),
    ], "Answer personal reflection questions 1-5.", "c2", [
        key("When we find the GodFather", "We exchange our pain for His presence."),
        tf("In suffering, people tend to lose hope.", True),
        key("When we can see a future", "we can conceive a hope."),
        key("Who God is", "God is a loving Father who has good plans for our future and hope."),
        key("Why do bad things happen?", "Because sin exists"),
        key("The church's role", "The church stops playing the crushed head and begins to play the bruised heel."),
        tf("The church operates on the offensive rather than the defensive.", True),
        *match_set([
            ("Preoccupation Theology", "God passively watches from the sidelines, unconcerned about the details of human life"),
            ("Puppeteer Theology", "Nothing in life occurs without God's direct involvement"),
        ]),
        key('Who said God whispers and uses a megaphone to rouse a deaf world', "C. S. Lewis"),
        key("Psalm 34:18", "God will use the brokenhearted and crushed moments in life to help us know who He really is."),
    ])
    add("Chapter 3 - Follow the Real Rock Star", [
        reading("Chapter 3", "Read chapter 3 of " + book + "."),
        article("The Crisis of Christian Celebrity", "Read the article named for this chapter: The Crisis of Christian Celebrity."),
        video("Pride: The Number One Killer of Ministries", "h6oM5p9pypU"),
    ], "Answer personal reflection questions 3-5.", "c3", [
        key("The Christ-life", "The Christ-life is not about religion. It is about relationship."),
        key("What we seek", "Seek a personal relationship with the Lord Jesus Christ instead of one religious activity after another."),
        tf("The reformative work of Christ is from within.", True),
        key("Giving up the lead", "Give up your preference to live as the rock star of your own life so that He might assume the lead role."),
        tf("In Matthew 16, Jesus identifies Peter as one stone within the collective of many stones.", True),
        *match_set([("Petros", "Stone"), ("Petra", "Rock")]),
        key("What Jesus will build", "He will build a body of people, not a structure."),
        key("Jesus' favorite title", "Son of Man"),
        key("What widens the distance", "It stands opposed to the heart of God and widens the spiritual distance between Him and His people."),
        tf("Spotlight ministry is a new problem.", False),
    ])
    add("Chapter 4 - Download the God App", [
        reading("Chapter 4", "Read chapter 4 of " + book + "."),
        article("Moving in the Gifts and Power of the Holy Spirit", "Read the article named for this chapter. It ends with prayer points."),
        video("Get God and Don't Let Go", "9kxRVNiVv-8"),
    ], "Answer questions 3-5.", "c4", [
        key("When we download the God App", "We access God's power for the supernatural, God's power to witness, and God's power to communicate with Him and others."),
        key("Why the power was given", "It was given to win the lost, expand the Kingdom, and turn the world upside down."),
        key("How the church was birthed", "The proclamation of the Gospel was confirmed through signs and wonders, and the church was birthed as a supernatural people."),
        order_q("Order the key points about the Presence", ["Develop an appetite for the Spirit", "Develop dependence upon the Spirit", "Pray to be used by the Spirit"]),
        key("Our lives and the Spirit", "Our lives, whatever the cultural constructs and societal norms, should always be subordinate to the Spirit of God."),
        key("The lust of the flesh", "Lock it out not only temporarily, but permanently."),
        key("Divine Sperma", "All of the Above: the nature of God, a spiritual deposit, and a change of desires"),
        key("Sin and the new life", "We are capable of sinning, but we do not have to continue to live in sin."),
        tf("Divine access is available at all times through the Holy Spirit.", True),
        key("What the Holy Spirit is in this chapter", "The Holy Spirit is our God App."),
    ])
    add("Chapter 5 - Mind the Gaptivity", [
        reading("Chapter 5", "Read chapter 5 of " + book + "."),
        video("Taking Off In Prayer", "KaD4u5B05io"),
        article("Pride and Humility", "Read the article named for this chapter. To put on the mind of Christ, ponder, understand, and adopt Jesus' way of thinking. His values and attitudes must become ours."),
    ], "Answer the group challenge questions 1-3, and add your personal reflection.", "c5", [
        *match_set([
            ("The condition in 2 Chronicles 7", "If my people who are called by my name"),
            ("The challenge in 2 Chronicles 7", "Will humble themselves and pray and seek my face and turn from their wicked ways"),
            ("The consequence in 2 Chronicles 7", "Then I will hear from heaven and forgive their sin and will heal their land"),
        ]),
        key("Acts 2:17-18", "When God heals the land, He also sends fresh waves of His breath to revive the spiritually dead and renew the spiritually weak."),
        key("Repentance and renunciation", "We move beyond the mere expression of sorrow for our sin and develop a deep sensitivity for a holy life before the Lord."),
        tf("True holiness comes when we invite God to evaluate our heart.", True),
        order_q("Three ways to make prayer a daily discipline", ["Write God into your daily calendar", "Study the Bible", "Journal"]),
        key("God-dependent", "We acknowledge each day that God empowers us to do things greater than we can do on our own."),
        key("Sacred cooperation", "To close the distance, we enter a sacred cooperation with Him."),
        key("Gaptivity", "The spiritual distance that remains after tangible expressions of His presence, a gap filled with an overload of daily activities."),
    ])
    add("Chapter 6 - Hear from Heaven", [
        reading("Chapter 6", "Read chapter 6 of " + book + "."),
        article("10 Ways to Hear God's Voice Regularly", "Read the article named for this chapter, adapted from Dallas Willard, Hearing God."),
        video("Hearing the Voice of God, Part 1", "4UbQbn_n814"),
        video("Hearing the Voice of God, Part 2", "lN5C7MRGLkE"),
    ], "Answer questions 1-5.", "c6", [
        key("When Jesus made His home among us", "He began to express His glory, His nature, to us."),
        key("Hearing the wrong things is called", "Carnal-mindedness"),
        key("From sacred cooperation to action", "Sacred cooperation moves into active cooperation. What we hear from heaven drives us to action."),
        tf("Revelation comes before manifestation.", True),
        key("The best term for intimacy", "Sacred Cooperation"),
    ])
    add("Chapter 7 - Enlist as a First Responder", [
        reading("Chapter 7", "Read chapter 7 of " + book + "."),
        video("Three Steps to Finding Your Calling", "TdJshEY0pTc"),
        article("Finding your S.H.A.P.E.", "S.H.A.P.E. is Spiritual Gifts, Heart, Abilities, Personality, and Experience."),
    ], "Answer personal evaluation questions 1-5.", "c7", [
        order_q("Four ways to walk worthy of our calling", ["Overcome Personal Pain", "Overcome Displaced Priorities", "Overcome Relational Offense", "Overcome Low Self-Esteem"]),
        key("Where the work of the church happens", "Not only when we lift up the cross in the church house, but when we lift it up in the marketplace."),
        key("Born and born again", "When you were born, you received God-given abilities. When you were born again, you received a God-given calling."),
        *match_set([
            ("Old Testament calling", "An invitation to live in relationship with God"),
            ("New Testament calling", "A summons to serve God in a unique way and time"),
            ("Called as God's children", "A call for relationship which elicits a call for service"),
        ]),
        both("Two distractions", "Personal agendas", "Preferences"),
        key("Availability and ability", "God is more concerned with our availability than with our ability. He does not look only for the most talented person, although He appreciates them."),
    ])
    add("Chapter 8 - Reproduction Over the Production", [
        reading("Chapter 8", "Read chapter 8 of " + book + "."),
        video("Sharing Your Faith", "BtWaxp_oMpg"),
        video("7 Powerful Tips on How to Share Your Faith", "-EXkkBJ_HYk"),
        article("4 Ways to Make Disciples", "Read the article named for this chapter: 4 Ways to Make Disciples (Mark Dever), from Discipling."),
    ], "Answer personal evaluation questions 1-5.", "c8", [
        tf("The mandate will not change until Christ returns.", True),
        key("Reproductive Christians", "We are not commissioned only to create mission statements, but to go out and live them."),
        key("Why God married His bride", "Not for stimulation, but for reproduction."),
        key("The greatest challenge", "Silent Christians"),
        *match_set([
            ("Engle scale -8", "Awareness of a Supreme Being, no knowledge of the Gospel"),
            ("Engle scale -7", "Initial awareness of the Gospel"),
            ("Engle scale -6", "Awareness of the fundamentals of the Gospel"),
            ("Engle scale -5", "Grasp of the implications of the Gospel"),
            ("Engle scale -4", "Positive attitude toward the Gospel"),
            ("Engle scale -3", "Personal problem recognition"),
            ("Engle scale -2", "Decision to act"),
            ("Engle scale -1", "Repentance and faith in Christ"),
        ]),
        key("When the effort is no longer our own", "We cast aside our regrets and sense of failure."),
        key("Ethnos and kosmos", "Ethnos, nation, refers to every people. Kosmos, world, refers to every place."),
        key("What Satan seeks", "Not a physical location, but a sphere of influence."),
        tf("The word go involves continuous movement.", True),
        key("What receives too much attention", "How to execute a production, rather than spiritual reproduction."),
    ])
    add("Chapter 9 - Reflect Your Inner Jesus", [
        reading("Chapter 9", "Read chapter 9 of " + book + "."),
        video("Ignoring Your Inner Judas", "We2pyK-GO84"),
        article("3 Things You Can Do Today to Reflect Christ in Your Workplace", "Read the article named for this chapter (Johny Garner, 2017)."),
    ], "Answer personal evaluation questions 2, 3, and 5.", "c9", [
        key("What God offers", "Both His omnipresence and His manifest presence."),
        key("Character", "Your character reflects how people think about you, remember you, and feel about you."),
        key("Promises and God", "The closer we get to our promises, the closer we get to God."),
        key("Precious (timios)", "All of the Above: valuable, costly, and expensive"),
        key("God will not lie or deceive", "His moral excellence will not allow a lie, and His goodness restrains Him from evil."),
        key("Glory (doxa)", "Greatness"),
        key("The inner Judas", "He loves to betray your generosity and your intimacy."),
        key("Judas' betrayal in John 12", "Intimacy"),
        key("What the inner Judas does with circumstances", "He takes circumstances from the middle of your life and makes them seem like the end."),
        key("Passion", "In the pursuit of His presence, a personal passion emerges: to glorify the Lord in all circumstances."),
    ])
    chs.append(chapter("Chapter 10 - Cheering You On to the End", [
        reading("Chapter 10", "Read chapter 10 of " + book + ". This chapter has no quiz."),
        article("What Did Paul Mean When He Said He Had Finished the Race?", "Read the article named for this chapter."),
        video("Cheering You On", "c57NSfZfTP8"),
        reflect(cid, "c10", "Chapter 10 Reflection", "Answer personal evaluation questions 1, 3, and 5."),
    ]))
    return shell(cid, "E107", "Nearer to God", "Nearer to God", chs, "This course asks the learner to remove what produces spiritual distance and to pursue God in the power of the Holy Spirit. The textbook is " + book + " (pcg.org/product/nearer-to-god).")


def e108():
    cid = "pcg-101"
    chs = []

    def add(title, steps, questions):
        chs.append(chapter(title, steps + [quiz(cid, title.split()[0].lower(), title + " Quiz", questions)]))

    chs.append(chapter("Introduction", [
        reading("Introduction", "This overview is for new and transferring ministers. The path is Historical Perspective, then Essential, Moral, Missional, Strategic, and Legal Values, then the final project. Each section quiz must be passed. The General Bylaws are named at pcg.org/product/pcg-general-bylaws."),
        article("Our Mission", 'Our mission: "To impact eternity by the power of the Spirit." Why we exist: "To proclaim Bible truth in real-time Pentecostal power." The method is Pursuing His Presence and exalting the Lord, contending for mission and evangelizing the world, growing the movement and edifying the church. How: "We live as One Mission—One Movement."'),
        article("2020 General Bylaws", "This section names the 2020 General Bylaws. The file is not on this page."),
    ]))
    add("Historical Perspective", [
        reading("Historical Perspective", "Read the Bylaws, pages 85-93, watch the video, and take the quiz."),
        video("PCG Documentary - 5 Eras (Condensed)", "Yl8Tc2uz7M0"),
        article("Our Story", "Chicago: multicultural inclusivity and women in ministry. Ottumwa: evangelistic strategy and multigenerational influence. Kansas City: missional increase and ministry training. Joplin: organizational consolidation and ministry resourcing. DFW: global connectedness and unity in mission. The book is listed at pcg.org/product/our-story."),
    ], [
        key("Year founded", "1919"),
        key("First organizational meeting", "Chicago"),
        both("Origin of Pentecostalism", "Parham", "Seymour"),
        key("Azusa Street city", "Los Angeles"),
        tf("Formal organization was widely embraced.", False),
        *match_set([
            ("Chicago", "1919-1927"),
            ("Ottumwa", "1928-1933"),
            ("Kansas City", "1933-1950"),
            ("Joplin", "1951-2011"),
            ("Dallas-Fort Worth", "2011-Present"),
        ]),
        key("Chicago era key ideas", "All of the Above: missional movement, multicultural inclusivity, and women in ministry"),
        key("Youth ministries developed in", "the Ottumwa era"),
        key("Districts, ministers, and churches doubled in", "the Kansas City era"),
        order_q("Order the General Bishops", ["Heard", "Chappell", "Gee", "Redding", "Mosier", "Scott", "Wayman Ming Jr."]),
    ])
    add("Essential Values", [
        reading("Essential Values", "Read the Bylaws, pages 35-39, watch the video, and take the quiz."),
        video("Why is Sound Doctrine so Important?", "Sa2J2S9QyaI"),
    ], [
        key("Scripture named for the moral-agent teaching", "2 Peter 2:20-22"),
        order_q("Order the doctrine of the church", ["Built upon the foundation of Jesus Christ", "is the body of our Lord", "Christ is the head", "Its earthly constituents are all true believers, born again of the Spirit"]),
        tf("Water baptism is optional.", False),
        key("What is not true of Spirit baptism", "It comes prior to the new birth"),
        tf("Sanctification is progressive.", True),
        key("Divine healing", "All of the Above"),
        order_q("Order the resurrection of the just", ["the dead in Christ rise first", "we who are alive are caught up with them", "following the tribulation Jesus returns as King", "Jesus reigns 1,000 years with the saints"]),
        key("What is not true of the Lord's coming", "It is post-tribulational"),
        tf("Hell is real and eternal.", True),
        key("Tithing scriptures named together", "Hebrews 7:8, Malachi 3:7-11, Hebrews 7:2, and 1 Corinthians 9:7-11"),
    ])
    add("Moral Values", [
        reading("Moral Values", "Read the Bylaws, pages 39-44, read the article, and take the quiz."),
        article("7 Qualifications of Biblical Leadership", "Read the article named for this section: 7 Qualifications of Biblical Leadership (Tony Morgan)."),
    ], [
        key("Christian Affirmations are for", "All the members of the Pentecostal Church of God"),
        order_q("Order the principles of moral behavior", ["love of God in Christ is central", "worth of persons", "the church protects the vulnerable", "personal responsibility", "freedom for the oppressed and the captive", "marriage of a natural-born man and woman is foundational", "faithfulness to covenants"]),
        key("Human sexuality statements", "All of the Above are true"),
        tf("Homosexuality is incompatible with ministry.", True),
        key("When divorced and remarried credentials may be considered", "divorce prior to salvation; divorce for fornication by the former spouse; an unbeliever departs"),
        key("Ministers are accountable to", "their respective district board"),
        order_q("Order the accountability procedure", ["The District Executive Committee meets with the accuser, the accused, then both", "decide whether accusations become formal charges", "an Investigation Team is formed"]),
        key("The body developing accusation and discipline policies", "General Board"),
        key("The body adopting the policies and procedures", "General Convention"),
        key("Ministers leaving a debt", "District Board"),
    ])
    add("Missional Values", [
        reading("Missional Values", "Read the Bylaws, pages 45-56, read the article, and take the quiz."),
        article("Defining One Mission—One Movement", "Read the article named for this section: Defining One Mission—One Movement (Bishop Ming), ten prophetic declarations."),
    ], [
        key("Full-time ministry years for ordination", "1"),
        key("Time to transfer credentials", "30 days"),
        tf("A district may refuse a transfer when there are no charges.", False),
        order_q("Order the credentials", ["Exhorter", "License", "Ordination"]),
        key("Minimum time as an Exhorter", "1 year"),
        key("Wait from Licensed to Ordination", "2 years"),
        tf("Applicants may be denied even if the criteria are met.", True),
        key("Who elects ministry leaders", "General Board"),
        order_q("Order the ministries", ["Global Missions", "National Missions", "American Indian Ministries", "Ministerial Development", "Military Chaplaincy", "Youth Ministries", "Women's Ministries", "Senior Adult Ministries"]),
    ])
    add("Strategic Values", [
        reading("Strategic Values", "Read the Bylaws, pages 56-65, and take the quiz."),
    ], [
        key("President of the corporation", "General Bishop"),
        key("What is not a General Bishop requirement", "elected by a simple majority"),
        key("Corporate secretary", "General Secretary"),
        key("Assistant General Bishops", "6"),
        key("Managing directors", "General Board"),
        *match_set([
            ("1-15 churches", "District Bishop"),
            ("16-25 churches", "Bishop and either the Secretary or a Presbyter"),
            ("25 or more churches", "Bishop, Secretary, and Presbyter"),
        ]),
        key("Who is not on the General Council", "Ministry Directors"),
        tf("The General Council serves as the Credential Review and Finance Committee.", True),
        tf("District Bishop qualifications differ from the General Bishop's.", False),
        key("What is true of local churches", "They elect their own pastors and adopt their own government, hold emergency powers, and include a dissolution clause"),
    ])
    add("Legal Values", [
        reading("Legal Values", "Read the Bylaws, pages 66-70, and take the quiz."),
    ], [
        key("Who sets the Convention location and date", "General Board"),
        key("Who has voice and vote", "Credentialed ministers, spouses of deceased ministers, church delegates, and two national leaders per nation"),
        tf("Absentee or proxy ballots are used.", False),
        key("The highest ruling body", "General Convention"),
        key("The vote to amend the bylaws", "a two-thirds majority"),
    ])
    chs.append(chapter("Final Project", [
        article("2020 Mission for a Decade of Harvest", "Bishop Ming names four imperatives: Global Expansion, the Minister's Credential System, the Financial Solutions Plan, and Church Multiplication Ministry."),
        reflect(cid, "final", "Final Project", 'Write a 350-500 word summary on your role in "One Mission, One Movement": modeling winning the lost and equipping the found.', 1750),
    ]))
    return shell(
        cid, "E108", "PCG 101", "PCG General Bylaws", chs,
        "This course is a broad overview of the history, core doctrines, and values of the Pentecostal Church of God.",
    )

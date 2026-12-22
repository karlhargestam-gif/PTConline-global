"""MDP101 Missionary Development Path, from the TalentLMS extract."""

from license_steps import audio, matching, missions, ordering, true_false, web
from load_exhorter_courses import article, chapter, mc, quiz, reading, reflect, video

YT = []


def vid(title, youtube):
    YT.append(youtube)
    return video(title, youtube)


def doc(title):
    return article(title, "This lesson file is named in the course. The file is not on this page.")


def clip(title):
    return article(title, "This recording is named in the course. A playable file is not on this page.")


def song(title):
    return audio(title, "This song is named in the course. A playable file is not on this page.")


def scripture(title, ref):
    return reading(title, "Read " + ref + " in the ESV. The passage text is not on this page.")


def note(title, line):
    return article(title, line)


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
        elif kind == "key":
            buf.append(mc(item[1], [item[2]], item[2]))
        elif kind == "tf":
            flush()
            acts.append(true_false(item[1], item[2], item[3]))
        elif kind == "order":
            flush()
            acts.append(ordering(item[1], item[2]))
        elif kind == "match":
            flush()
            acts.append(matching(item[1], item[2]))
        elif kind == "reflect":
            flush()
            acts.append(reflect(cid, item[1], item[2], item[3], item[4]))
        else:
            raise SystemExit("unknown step " + kind)
    flush()


def devotional(cid, key, title):
    return reflect(
        cid, key, title,
        "Write a devotional with these parts: Title, Verse, Theme, Outline, The Desired Effect, and Prayer Points.",
        750,
    )


def ask(key, title, prompt, minimum=400):
    return ("reflect", key, title, prompt, minimum)


SENDS = (
    "order",
    "God sends three. Put them in the order of the sentence: Missions is the dynamic relationship between God and the world.",
    ["Himself", "his Son", "his church"],
)
PLACES = (
    "order",
    "Acts 1:8 names the places of witness. Put them in order.",
    ["Jerusalem", "Judea", "Samaria", "the ends of the earth"],
)
PHASES = (
    "order",
    "Put the phases of this curriculum in order.",
    ["Shaping a Heart of Missions", "Building a Global Mindset", "Cultivating Hands of Compassion"],
)
REGIONS = (
    "match",
    "Match each region with the gospel presentation named in the lesson.",
    [
        ("Guilt and justice", "Americans and Europe"),
        ("Honor and shame", "The Middle East and Asia"),
        ("Fear and power", "Africa"),
    ],
)
STARTS = (
    "mc",
    "Where does missions start?",
    ["Here", "There", "Everywhere", "Across the street", "Around the world"],
    "Here",
)
NEXT_STEP = (
    "tf",
    "The next appointment",
    "The next step after a mission-extended trip is a resident missionary position.",
    False,
)
PAUL = (
    "tf",
    "Paul's work",
    "Paul worked night and day so that he might not be a burden to those to whom he proclaimed the gospel of God.",
    True,
)
PRIVATE = (
    "order",
    "Put the areas of private communication in order, from most accessible to least accessible.",
    ["With yourself", "With leaders", "With others", "With strangers"],
)
REMEMBER = (
    "tf",
    "What people remember",
    "People may forget what you said, but they will remember how you made them feel.",
    True,
)
HONOR = (
    "match",
    "Honor and shame. Match each term.",
    [
        ("Metaphor", "Community"),
        ("God", "Father and patron"),
        ("Sin", "Disloyalty"),
        ("Christ", "Mediator"),
        ("Salvation", "Honor and face"),
        ("Mission", "Community"),
    ],
)
FEAR = (
    "match",
    "Fear and power. Match each term.",
    [
        ("Metaphor", "Combat"),
        ("God", "Ruler and creator"),
        ("Sin", "Idolatry"),
        ("Christ", "Conqueror"),
        ("Salvation", "Peace and freedom"),
        ("Mission", "Power"),
    ],
)
GUILT = (
    "match",
    "Guilt and justice. Match each term.",
    [
        ("Metaphor", "Courtroom"),
        ("God", "Lawgiver and judge"),
        ("Sin", "Lawbreaking"),
        ("Christ", "Sacrifice"),
        ("Salvation", "Forgiveness"),
        ("Mission", "Truth"),
    ],
)
RATS = ("key", "In one word, what was the documentary about?", "rats")
JONAH = (
    "mc",
    "In week one, which book of the Bible did we use?",
    ["Luke", "Jonah", "Isaiah", "Hosea", "2 Kings", "Acts", "Matthew"],
    "Jonah",
)
FLEX = ("key", "What is the most important trait to adhere to?", "Flexibility")
FEET = (
    "mc",
    "Which verse teaches that feet can be beautiful?",
    ["Ephesians 1:22", "Psalm 18:33", "Ezekiel 1:7", "Isaiah 52:7", "John 13:14"],
    "Isaiah 52:7",
)
NOUWEN = (
    "order",
    "Finish the sentence from Nouwen. Fundraising offers other people an ___ to participate in our ___ and ___.",
    ["opportunity", "vision", "mission"],
)
RAISE = (
    "order",
    "Put the three fundraising questions in order.",
    ["What do I have?", "What can I give?", "Who do I know?"],
)
NIGHT = (
    "tf",
    "Guatemala at night",
    "It is not okay to go out alone at night while in Guatemala.",
    True,
)
HAVE = (
    "mc",
    "Which of these is not a step for the question, What do I have?",
    ["Look at the books", "Live below your means", "Examine the essentials", "Build a budget"],
    "Examine the essentials",
)
MINDSET = (
    "match",
    "Match each part of a global mindset.",
    [
        ("Open-mindedness", "Be aware of your own cultural preferences"),
        ("Understanding", "Recognize that other cultures will have different values"),
        ("Curiosity", "Develop a strategy to learn and adapt to different cultural styles"),
    ],
)
CLIMATE = (
    "order",
    "Put the hot-climate and cold-climate pairs in the order from the lesson.",
    [
        "Relational",
        "Task-oriented",
        "Indirect communication",
        "Direct communication",
        "Group identity",
        "Individualism",
        "Inclusion",
        "Privacy",
        "Low context",
        "High context",
    ],
)
RULES = (
    "order",
    "Put the five rules for the practicum in order.",
    [
        "Flexibility",
        "Champion speak",
        "Curiosity with humility",
        "Be aware of your surroundings",
        "Communicate, communicate, communicate",
    ],
)
COMMISSION = ("key", "Where is the Great Commission found in the Bible?", "Matthew 28:18-20")
ETERNAL = (
    "mc",
    "When does eternal life begin, according to the lecture?",
    ["After we die", "When we are born", "It already has", "When we are born again"],
    "It already has",
)


def difference(key):
    return ask(key, "The Mission and missions", 'What is the difference between "The Mission" and missions?', 400)


def pledges(key):
    return ask(
        key,
        "Responding to support",
        "How should you respond to pledges, donations, offerings, gifts, sponsorship, and support?",
        400,
    )


def week_talk(key, number):
    names = ["One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight"]
    return ask(key, "Week " + names[number - 1], "What did we discuss in week " + names[number - 1] + "?", 400)


def mdp101():
    cid = "missionary-development-path"
    chapters = []

    def add(title, steps):
        chapters.append(chapter(title, steps))

    add("Week 1 - Shaping a Heart of Missions", [
        note("Week One Overview", "Week one is orientation and an introduction to missions. The welcome letter is not on this page. Ryan Warren is the course advisor."),
        vid("Lesson One: Orientation and Introduction to Missions, part 1", "hf6ihVyd-6s"),
        vid("Director Virgil Kincaid: The Changing Scene and the Heart of God", "jT_q9-el6uk"),
        reflect(cid, "w1-heart", "The heart of God", "In your own words, what is the heart of God?", 400),
        vid("Lesson Two: Introduction to Missions, part 2", "hOKtHYL4khM"),
        scripture("Matthew 28:1-20", "Matthew 28:1-20"),
        doc("Week 1 lesson"),
        vid("Missionary Insight: Alain Tanoh, Ivory Coast", "Fnv6TDIFH4s"),
        vid("Unceasing Prayer", "YMS5QNI4ABU"),
        vid("I Want a Rock Right Now", "8gYVJwrfl3U"),
        web("Rick Warren on Missions", "https://www.barna.com/research/cpw-warren/", "Read the Barna conversation with Rick Warren on missions. The article is on the linked page."),
        vid("The Book of Jonah", "dLIabZc0O4c"),
        song("For the Sake of the Call - Steven Curtis Chapman"),
    ])
    add("Week 2 - Biblical Fundraising", [
        note("Week Two Overview", "Week two is biblical fundraising."),
        vid("The Spirituality of Fundraising and Biblical Methods, part 1", "qyx5V0X5ndY"),
        vid("Director Virgil Kincaid: Engaging Culture and the Heart of the Mission", "NSK90H8snM0"),
        reflect(cid, "w2-mission", "The heart of the Mission", "In your own words, what is the heart of the Mission?", 400),
        vid("Approaches to Fundraising and Responses to Donors, part 2", "HcbGQY0qmOc"),
        note(
            "Action Steps for Fundraising",
            "A plan makes the difference in raising support. Consider these questions. Have you budgeted for this trip yet? How much do you need to raise? What church do you currently attend? Do you have a good relationship with members of this congregation and with the pastor? What can you start doing now? What is the goal at the end of every week or month? When are you looking to start?",
        ),
        scripture("2 Corinthians 8 and 9", "2 Corinthians 8 and 9"),
        doc("Week 2 lesson"),
        vid("Stewardship and Fundraising, session 1", "gAmK4d7s0bs"),
        vid("Stewardship and Fundraising, session 2", "4gbYFLL5BRg"),
        vid("Stewardship and Fundraising, session 3", "uM1RD-9XNm8"),
        vid("Missional Formation: Radical Minimum Standard", "F0ScXH319co"),
        doc("Missional Formation guide"),
        song("Follow You - Leeland and Brandon Heath"),
    ])
    add("Week 3 - Method of Biblical Fundraising", [
        note("Week Three Overview", "Week three continues the method of biblical fundraising."),
        vid("Director Virgil Kincaid: The Great Commission", "TSg2UCr-gaM"),
        reflect(cid, "w3-me", "ME 1, ME 2, and ME 3", "Describe the evangelism terms ME 1, ME 2, and ME 3.", 400),
        vid("Assignment Guide: Presentations on Missions", "EUQif48etjs"),
        devotional(cid, "w3-dev", "Devotional One"),
        doc("Kent and Jody Brown: Evangelism, part 1"),
        vid("Missionary Insight: Les Melton, Guatemala", "Kqf_cUaTSBM"),
        reflect(cid, "w3-talk", "Missions Presentation", "Post your presentation on an accessible platform and share the link here, or describe the file you would submit for review.", 80),
        scripture("Matthew 7:21-27", "Matthew 7:21-27"),
        doc("Week 3 lesson"),
        vid("God Is the Change Agent", "G6dj7YleD50"),
    ])
    add("Week 4 - Through Spiritual Disciplines", [
        note("Week Four Overview", "Week four is spiritual disciplines for missions."),
        vid("Utilizing Spiritual Disciplines for the Benefit of Missions", "c7BWTQInkVo"),
        web("Spiritual Health Reflection", "https://www.practicingtheway.org/reflection", "Take the spiritual health reflection on the linked page."),
        reflect(cid, "w4-disc", "Disciplines Response", "Share what you discovered. Name three areas you currently do well, and three areas you need to work on.", 400),
        vid("How Beautiful Are the Feet of Those Who Bring Good News", "TUJyp5tiTFs"),
        vid("Missionary Insight: Lynnea Martines", "uFRIIA9oAHA"),
        scripture("Psalm 19 and Psalm 91", "Psalm 19 and Psalm 91"),
        doc("Week 4 lesson"),
        vid("Dying to Self", "l-jpc1pU-_w"),
        doc("Spiritual Transformation Resources"),
        song("The Change - Steven Curtis Chapman"),
    ])
    w5 = [
        note("Week Five Overview", "Week five is the global church."),
        vid("Influence and the Global Mindset", "zy84Y3tvpns"),
    ]
    place(w5, cid, "pq1", "Pop Quiz 1", [
        ETERNAL, COMMISSION, pledges("pq1-pledges"), RAISE, NOUWEN, FEET, STARTS,
        difference("pq1-diff"), PLACES, SENDS,
    ])
    w5 += [
        devotional(cid, "w5-dev", "Devotional Two"),
        reflect(cid, "w5-church", "Looking at the Global Church", "Name the continent, the country, and the church or organization. Why this country or area? Explain what they are doing.", 750),
        clip("Missionary Insight: Ryan Warren on Expectations"),
        scripture("Revelation 7:9-10 and 1 Corinthians 12", "Revelation 7:9-10 and 1 Corinthians 12"),
        doc("Week 5 lesson"),
        web("Missions in Review", "https://www.barna.com/research/missions-evangelism/", "Read the Barna review of missions. The article is on the linked page."),
        vid("Evangelism and Missions", "tdqz2DCkisQ"),
        song("World Needs Jesus - River Valley Worship"),
    ]
    add("Week 5 - The Global Church", w5)

    add("Week 6 - Jesus and Culture", [
        note("Week Six Overview", "Week six is Jesus and culture."),
        vid("Reading Scripture through Eastern Eyes", "qwFZGk6PD0g"),
        vid("Assignment Guide: Experiencing Culture through the Word", "7bGSOOfzktM"),
        reflect(cid, "w6-culture", "Understanding the Culture through Scripture", "For a first, second, and third verse, write the verse and the cultural insights you see.", 750),
        reflect(cid, "w6-sermon", "Preliminary Sermon Thoughts", "Have you ever had the opportunity to speak, teach, or preach? If so, share about that experience. What was the sermon you attended this week about? Share about a sermon that affected you most. How have these lessons shown up in your life? What do you want to share if you are given the opportunity?", 750),
        vid("Missionary Insight: Walter Nutt, Bolivia", "YW0H2fm8AqY"),
        scripture("John 15 and 1 Corinthians 9", "John 15 and 1 Corinthians 9"),
        doc("Week 6 lesson"),
        vid("The Jesus Stuff: Secret Place", "4PzNBwD4Eec"),
        doc("The Jesus Stuff guide"),
        vid("Scripture as a Cross-Cultural Experience", "zt9v_ontY2U"),
        song("Hosanna - Live from the Temple Mount"),
    ])
    add("Week 7 - Gospel Perspectives", [
        note("Week Seven Overview", "Week seven is gospel perspectives."),
        vid("The 3D Gospel", "JoIhtgdB7KU"),
        devotional(cid, "w7-dev", "Devotional Three"),
        reflect(cid, "w7-topic", "Sermon Topic", "What would you like to speak about? How would this be personally applied? What made you choose this topic?", 400),
        vid("Assignment Guide: Beginning the Sermon Outline", "R5F6udgO8Lk"),
        scripture("Acts 16", "Acts 16"),
        doc("Week 7 lesson"),
        vid("Rethinking Our Relationship with the Bible", "wK0WGniMPCU"),
        web("Pastors See Missions as a Mandate", "https://www.barna.com/research/missions-mandate/", "Read the Barna article. It is on the linked page."),
        clip("Driven by Love - The Circuit Riders"),
    ])
    w8 = [
        note("Week Eight Overview", "Week eight is hot and cold cultures, part 1."),
        vid("Timing, Planning, and Flexibility, part 1", "rfPIcVoA2AI"),
        vid("Timing, Planning, and Flexibility, part 2", "qofmPJTJrYI"),
    ]
    place(w8, cid, "mid", "Midcourse Review", [week_talk("mid-" + str(n), n) for n in range(1, 9)])
    w8 += [
        vid("Assignment Guide: Documentary Analysis", "mMTQbAHgJTc"),
        vid("Missionary Insight: Charlene Melton, Guatemala", "mMYWnOYmBf0"),
        reflect(cid, "w8-assim", "Cultural Assimilation", "How would you define cultural assimilation in your own words?", 400),
        scripture("Luke 14:25-35", "Luke 14:25-35"),
        doc("Week 8 lesson"),
        doc("Foreign to Familiar"),
        song("Mismo Dios (Same God) - Elevation Worship"),
    ]
    add("Week 8 - Hot and Cold Cultures, Part 1", w8)

    add("Week 9 - Hot and Cold Cultures, Part 2", [
        note("Week Nine Overview", "Week nine is hot-climate and cold-climate cultures."),
        vid("Hot-Climate and Cold-Climate Cultures", "ZH6xPVNgQoE"),
        devotional(cid, "w9-dev", "Devotional Four"),
        vid("Assignment Guide: Intercultural Interview", "niAiPjLIuQM"),
        reflect(cid, "w9-climate", "Climate-Culture Assessment", "Who did you speak with? For each pair, say which side you heard and how you came to that conclusion: relational or task-oriented; direct or indirect communication; group identity or individualism; inclusion or privacy; low context or high context.", 750),
        scripture("Luke 9:16-27", "Luke 9:16-27"),
        doc("Week 9 lesson"),
        vid("Training Faith", "EIghOzIZFkE"),
        song("La Bondad de Dios - Gateway Worship Español"),
    ])
    w10 = [
        note("Week Ten Overview", "Week ten is accepting and giving hospitality."),
        vid("Assignment Guide: Accepting Hospitality", "4sdC5E5n-VE"),
    ]
    place(w10, cid, "pq2", "Pop Quiz 2", [
        ETERNAL, COMMISSION, pledges("pq2-pledges"), MINDSET, RAISE, NOUWEN, FEET, JONAH,
        GUILT, FEAR, HONOR, REGIONS, difference("pq2-diff"), PLACES, SENDS,
    ])
    w10 += [
        vid("Assignment Guide: Offering Hospitality", "9gD1SJQSIu4"),
        reflect(cid, "w10-host", "Hospitality Assignment", "Where are you located? Who is your intended audience? What type of event would you plan? Write the plan for hospitality.", 750),
        reflect(cid, "w10-outline", "Sermon Outline", "Submit the sermon outline as you have prepared it. A template is not required.", 400),
        vid("Missionary Insight: Doug Copp", "r0lW5Yb19No"),
        scripture("Acts 1-2", "Acts 1 and 2"),
        doc("Week 10 lesson"),
        clip("Who Is the Minister Here"),
        clip("Become Excellent. Be Unreasonable."),
        clip("Obedience - The Circuit Riders"),
    ]
    add("Week 10 - Accepting and Giving Hospitality", w10)

    add("Week 11 - Private Communication", [
        note("Week Eleven Overview", "Week eleven is private communication."),
        vid("Private Communication", "RGA_fCVPZOM"),
        devotional(cid, "w11-dev", "Devotional Five"),
        vid("Assignment Guide: Conversational Evangelism", "NAMAPhR80Wk"),
        reflect(cid, "w11-ten", "Conversation Starters", "Compile a list of ten questions that would help start conversations with strangers.", 400),
        vid("Missionary Insight: Kent and Jody Brown, Spain", "eG6Gs7DCwE8"),
        doc("Kent and Jody Brown: Evangelism, part 2"),
        scripture("1 Corinthians 2", "1 Corinthians 2"),
        doc("Week 11 lesson"),
        doc("The Face-to-Face Gospel and The Death of Distance"),
        vid("Philemon: What Is Paul Doing?", "EAejvnV5PxU"),
        vid("The Fear of Man", "odqKjhCwWu8"),
        song("I Speak Jesus - Bethel Music"),
    ])
    add("Week 12 - Public Communication", [
        note("Week Twelve Overview", "Week twelve is public communication."),
        vid("Crafting the Sermon", "7Odo3TmaY4A"),
        reflect(cid, "w12-sermon", "Sermon", "Submit your sermon. You may share a video link, or tell the instructor how you will deliver the recording.", 80),
        scripture("Exodus 4 and Acts 4", "Exodus 4 and Acts 4"),
        doc("Week 12 lesson"),
        vid("Do the Work of an Evangelist", "_Q_YFr94p0Y"),
        vid("Know Your Crowd", "UfJcj46K8L8"),
        vid("Know Your Message", "pVa_VyCcMnk"),
        vid("Preaching the Gospel: What Is the Gospel", "EMRd84DoTqQ"),
        song("Tell the World - Hillsong Worship"),
    ])
    add("Week 13 - Spiritual Gifting", [
        note("Week Thirteen Overview", "Week thirteen is spiritual gifting."),
        devotional(cid, "w13-dev", "Devotional Six"),
        vid("Spiritual Gifting", "0uLhaq5hcsU"),
        web("Spiritual Gifts Assessment", "https://spiritualgiftsassessment.org/quiz", "Take the spiritual gifts assessment on the linked page."),
        web("Discover Your Calling", "https://spiritualgiftstest.com/", "Take the spiritual gift assessment on the linked page."),
        vid("Assignment Guide: Spiritual Gifting Application", "JhJrL-nDZZ4"),
        reflect(cid, "w13-gifts", "Spiritual Gifting: Application", "Do you think the assessments were correct? If not, what did you expect? How would you apply your gifting?", 400),
        vid("Missionary Insight: David Parkman, Philippines", "j9V4HYiHk9w"),
        scripture("1 Corinthians 13-14", "1 Corinthians 13 and 14"),
        doc("Week 13 lesson"),
        vid("Colossians: The Maturity You Long For", "y8bx27rRZB0"),
        vid("Who You Talking To?", "XZ5rkA8GcDs"),
        song("All the Poor and Powerless - All Sons and Daughters"),
    ])
    w14 = [
        note("Week Fourteen Overview", "Week fourteen is teamwork and conflict resolution."),
        vid("Excellence and Team Work", "_0cbWH6cMnk"),
    ]
    place(w14, cid, "pq3", "Pop Quiz 3", [
        ETERNAL, COMMISSION, CLIMATE, pledges("pq3-pledges"), MINDSET, HAVE, RAISE, NOUWEN,
        GUILT, FEAR, REMEMBER, PRIVATE, NIGHT, NEXT_STEP, STARTS, REGIONS, PHASES,
        difference("pq3-diff"), PLACES, SENDS,
    ])
    w14 += [
        vid("Conflict Resolution", "oCrSl8_RcTo"),
        reflect(cid, "w14-conflict", "Conflict Responses", "The lesson gives six conflict scenarios. For each one, write how you would handle the problem. The scenario text is in the lesson, not on this page.", 750),
        scripture("1 John 4 and Ephesians 4:17-5:2", "1 John 4 and Ephesians 4:17 through 5:2"),
        doc("Week 14 lesson"),
        vid("Conflict Resolution, part 1", "_NWoev-HBiw"),
        vid("Conflict Resolution, part 2", "_65TFsfu5ZY"),
        vid("How to Resolve Conflict and Restore Relationship", "I1udN6OShf4"),
        vid("Get Over It", "l_jqWujFuJo"),
        clip("How Miscommunication Happens"),
        song("I Get Overwhelmed - Abbie Gamboa"),
    ]
    add("Week 14 - Teamwork and Conflict Resolution", w14)

    add("Week 15 - Practical Guideline", [
        note("Week Fifteen Overview", "Week fifteen is a practical guideline."),
        vid("Practical Guideline", "aJ9CljsH5HY"),
        devotional(cid, "w15-dev", "Devotional Seven"),
        vid("Missionary Insight: Kim Mullins", "ktwgJL7xg5Y"),
        scripture("Jonah 1-3", "Jonah 1-3"),
        vid("Leadership Lesson", "99F9WAYTSNY"),
        clip("Demonstrating the Gospel"),
        vid("Expository Apologetics 101", "L9PCOZ8CNAI"),
        clip("Packing tips, 1"),
        clip("Packing tips, 2"),
        clip("Packing tips, 3"),
        clip("Packing tips, 4"),
        song("Everything's in Your Hands - Mission House"),
    ])
    w16 = [
        note("Week Sixteen Overview", "Week sixteen is contextualization of the practicum and the course conclusion."),
        vid("Course Conclusion: Contextualization and Review", "sFJIxGm_Oc4"),
    ]
    place(w16, cid, "final", "Final Exam", [
        COMMISSION, RULES, CLIMATE, pledges("final-pledges"), MINDSET, HAVE, NIGHT, RAISE,
        NOUWEN, FEET, FLEX, JONAH, RATS, GUILT, FEAR, HONOR, REMEMBER, PRIVATE, PAUL,
        NEXT_STEP, STARTS, REGIONS, PHASES, difference("final-diff"), PLACES, SENDS,
    ])
    w16.append(song("Great Are You Lord - All Sons and Daughters"))
    add("Week 16 - Contextualization of the Practicum", w16)

    add("Travel and Evangelism Resources", [
        doc("General group information for Guatemala"),
        vid("Walking Out Evangelism", "GbOM2-a9TFI"),
        vid("How to Start Conversations", "4EgWXFZWRHc"),
        vid("Conversational Evangelism", "HP0ueLwVB94"),
    ])
    return missions(
        cid, "MDP101", "Missionary Development Path", "", chapters,
        "This course introduces missionary life. Principal topics include cultural assimilation and missionary spiritual formation, departure, cultural adjustment, and ministry among the people you serve. Field appointments and the relationship to district and national missionary boards are addressed. Vaccination, travel guidelines, and a background check are required. Coursework is followed by a required 7 to 10 day on-site missions field experience. Enrollment requires an interview and approval by Global Missions.",
    )

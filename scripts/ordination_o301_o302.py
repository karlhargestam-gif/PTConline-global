"""O301 21 Irrefutable Laws and O302 Christian Worldview."""

from license_steps import audio, ordained, web
from load_exhorter_courses import article, chapter, reading, reflect, video


def o301():
    cid = "21-laws-of-leadership"
    book = "The 21 Irrefutable Laws of Leadership by John Maxwell"
    url = "https://www.pcg.org/product/the-21-irrefutable-laws-of-leadership"
    chapters = []

    def unit(title, steps, prompt):
        steps = list(steps)
        steps.append(reflect(cid, "u%d" % (len(chapters) + 1), title + " Reflection", prompt, 750))
        chapters.append(chapter(title, steps))

    intro = "The textbook for this course is " + book + ". " + url
    unit("Unit 1 - The Law of the Lid", [
        reading("The Law of the Lid", "Read the chapter. Leadership ability determines a person's level of effectiveness. " + intro),
        video("How Your Ministry Is a Reflection of You", "vb2JoK11Qs4"),
        article("Is It Time to Lift the Lid?", "Read the article named Is It Time to Lift the Lid? The full article is not on this page."),
    ], "What would you change in your daily schedule so you can focus on leadership skills? How much time each week do you spend growing as a leader, through reading, classes, or podcasts?")
    unit("Unit 2 - The Law of Influence", [
        reading("The Law of Influence", "Read the chapter. The true measure of leadership is influence."),
        audio("Truth + Love = Influence", "This is a podcast page, not a file on this page.",
              "https://influenceresources.libsyn.com/172-truth-love-influence", "Open the episode"),
        video("The Law of Influence", "eEl9iBbXm7c"),
        video("4 Realms of Influence", "twiqJB2GI_c"),
    ], "How are others influencing you? How are you influencing others? How can you be more effective by listening, and by learning what interests and motivates each person?")
    unit("Unit 3 - The Law of Process", [
        reading("The Law of Process", "Read the chapter. Leadership develops daily, not in a day."),
        article("A Personal Growth Plan for Christian Leaders", "Read the article by Carey Waldie. The full article is not on this page."),
        video("The Law of Process", "T9WIWz5PEQk"),
    ], "What can you do to find out what you do not yet know? How will you begin and keep a daily discipline of growth in leadership?")
    unit("Unit 4 - The Law of Navigation", [
        reading("The Law of Navigation", "Read the chapter. Anyone can steer the ship, but it takes a leader to chart the course."),
        article("The Law of Navigation: Keep the Vision", "Read the article by Sylvia Pencak. The full article is not on this page."),
        video("Start With a Dream, End With a Goal", "P6BJdfIWITo"),
        video("7 Goal-Setting Categories", "8BtrZcNjBqk"),
        video("What Is Your Why?", "3TUkbkDoV-g"),
    ], "Which of the four navigation steps have you used? What gets in the way of all four? Of the parts of planning ahead, which do you do well, which do you skip, and what would help?")
    unit("Unit 5 - The Law of E. F. Hutton", [
        reading("The Law of E. F. Hutton", "Read the chapter. When the real leader speaks, people listen."),
        article("Your Gut Helps Your Goals", "Read the January 2008 note by Dr. John Townsend. The full note is not on this page."),
        video("The Law of E. F. Hutton", "b5RlVhT-DA"),
    ], "Of the seven areas of development, where are you strong and where do you need work? What steps will you take to grow?")
    unit("Unit 6 - The Law of Solid Ground", [
        reading("The Law of Solid Ground", "Read the chapter. Trust is the foundation of leadership."),
        article("When Trust Fails", "Read the article by Brian Dodd on trust among pastors and church leaders. The full article is not on this page."),
        video("Leadership", "HDHcLQUfYlM"),
    ], "Rate yourself from 1 to 5 on whether people follow you, whether you keep your word, and whether you build others up. Then write what those scores show you.")
    unit("Unit 7 - The Law of Respect", [
        reading("The Law of Respect", "Read the chapter. People naturally follow leaders stronger than themselves."),
        article("6 Ways to Earn the Right to Lead", "Read the article by Rick Warren. The full article is not on this page."),
        video("The Law of Respect", "FlBOUqpHeH0"),
    ], "Which leaders are you fully following? In what ways are they stronger than you?")
    unit("Unit 8 - The Law of Intuition", [
        reading("The Law of Intuition", "Read the chapter. Leaders evaluate everything with a leadership bias."),
        article("A Perspective on Intuition", "Read the article by Simone Monroe. The full article is not on this page."),
        article("4 Ways Leaders Use Intuition", "Read the article by Shelley Row. The full article is not on this page."),
        video("The Law of Intuition", "YW-fHAsaT_g"),
    ], "What could you do to become more aware of the intangibles listed in this chapter?")
    unit("Unit 9 - The Law of Magnetism", [
        reading("The Law of Magnetism", "Read the chapter. Who you are is who you attract."),
        video("3 Tips to Attract Millennials", "Bj3XaNDWdQU"),
        article("The Law of Magnetism", "Read Sylvia Pencak's article on leading well. The full article is not on this page."),
    ], "What one thing could you improve about yourself so that you attract stronger leaders?")
    unit("Unit 10 - The Law of Connection", [
        reading("The Law of Connection", "Read the chapter. Leaders touch a heart before they ask for a hand."),
        article("Emotional Connection and Leadership", "Read the article on emotional connection and leadership. The full article is not on this page."),
        video("Question and Connect", "9QlRwuh4DCU"),
        video("Why Online Ministry Is About More Than Streaming", "6lDeXqkAU_A"),
    ], "How do you take the initiative to build relationships? What do you do when you do not share the other person's interests?")
    unit("Unit 11 - The Law of the Inner Circle", [
        reading("The Law of the Inner Circle", "Read the chapter. A leader's potential is determined by those closest to that leader."),
        article("3 Essential Ingredients", "Read the article by Carey Nieuwhof. The full article is not on this page."),
        article("Overcoming Dissidence in the Inner Circle", "Read the article by Trish McFarlane. The full article is not on this page."),
    ], "Write about the five kinds of people in an inner circle: potential, positive, personal, productive, and proven value. Who fills those places around you?")
    unit("Unit 12 - The Law of Empowerment", [
        reading("The Law of Empowerment", "Read the chapter. Only secure leaders give power to others."),
        video("Great Leaders Empower", "Z1aXTi9LmO0"),
        video("Creating an Empowering Culture, Part 1", "x-pHJrGNdgE"),
        video("Creating an Empowering Culture, Part 2", "JLJKg_QgH_8"),
    ], "What makes it easier, and what makes it harder, to give someone else authority over a matter that matters to you?")
    unit("Unit 13 - The Law of Reproduction", [
        reading("The Law of Reproduction", "Read the chapter. It takes a leader to raise up a leader."),
        video("3 Essentials in Developing Leaders", "JDWLH6bV_T4"),
        video("Leadership Lean-in with Chris Hodges", "ykVDJv-v8-U"),
    ], "Write about developing leaders: the big picture, developing yourself, and an environment where emerging leaders can rise.")
    unit("Unit 14 - The Law of Buy-In", [
        reading("The Law of Buy-In", "Read the chapter. People buy into the leader, then the vision."),
        article("Attracting Others to Your Vision", "Read the article by John Maxwell. The full article is not on this page."),
        video("The Law of Buy-In", "qW6BTagr2sg"),
        video("Architects of Tomorrow", "zAOg_rGVlr4"),
    ], "Have you given people a reason to trust you before you ask them to trust the vision? How can you tell?")
    unit("Unit 15 - The Law of Victory", [
        reading("The Law of Victory", "Read the chapter. Leaders find a way for the team to win."),
        video("How Virtual Teams and Events Can Serve the Work", "SUhawiS5IcY"),
    ], "Write about unity of vision, the talents and differences on the team, and how you give encouragement, authority, and direction.")
    unit("Unit 16 - The Law of the Big Mo", [
        reading("The Law of the Big Mo", "Read the chapter. Momentum is a leader's best friend."),
        article("How to Create Momentum in Your Ministry", "Read the Outreach Magazine article. The full article is not on this page."),
        video("Momentum", "Br1i2jKzOOM"),
    ], "What do you do to keep the vision in front of your team?")
    unit("Unit 17 - The Law of Priorities", [
        reading("The Law of Priorities", "Read the chapter. Activity is not necessarily accomplishment."),
        article("Setting Priorities in the Church", "Read the article on setting priorities. The full article is not on this page."),
        article("Five Thoughts on How We Can Lead Better", "Read the article by Ed Stetzer. The full article is not on this page."),
    ], "Name the projects that belong in the top fifth of your work. How much time do you give them? What criteria do you use when you decide if you will take an opportunity?")
    unit("Unit 18 - The Law of Sacrifice", [
        reading("The Law of Sacrifice", "Read the chapter. A leader must give up to go up."),
        article("True Leadership Is Sacrifice, Not Privilege", "Read the ChurchLeaders.com article. The full article is not on this page."),
        video("The Law of Sacrifice", "nuKnYpjBoWM"),
    ], "As responsibility grows, some personal rights shrink. How comfortable are you with sacrifice, and what have you already given up?")
    unit("Unit 19 - The Law of Timing", [
        reading("The Law of Timing", "Read the chapter. When to lead is as important as what to do and where to go."),
        audio("When It Is Time to Say No to Leading, Part 1", "This is a podcast page, not a file on this page.",
              "https://www.emotionallyhealthy.org/podcast/detail/When-its-Time-to-Say-No-To-Leading-Part-1", "Open part 1"),
        audio("When It Is Time to Say No to Leading, Part 2", "This is a podcast page, not a file on this page.",
              "https://www.emotionallyhealthy.org/podcast/detail/When-Its-Time-to-Say-No-to-Leading-Part-2/", "Open part 2"),
        video("The Law of Timing", "jaWfZYOJqDE"),
    ], "The four outcomes are disaster, resistance, mistake, and success. How can you tell the time is right, and what makes you hesitate?")
    unit("Unit 20 - The Law of Explosive Growth", [
        reading("The Law of Explosive Growth", "Read the chapter. To add growth, lead followers. To multiply, lead leaders."),
        article("The Multiplying Leader", "Read the article by Tony Morgan. The full article is not on this page."),
        video("Explosive Growth", "8LHJiXGjvrg"),
        video("Methods for Staff Development", "5U787wAvLbA"),
    ], "What do you look for in a prospective leader? How do you invite people? How do you invest in developing leaders?")
    unit("Unit 21 - The Law of Legacy", [
        reading("The Law of Legacy", "Read the chapter. A leader's lasting value is measured by succession."),
        video("Legacy", "ZplHoeQtkwE"),
        video("Succession", "hYJr1IwaPro"),
    ], "Take the long view. What are you giving up today so that tomorrow is stronger? How are you preparing for the day you leave? Use Maxwell's reflection points from the chapter.")
    return ordained(
        cid, "O301", "21 Laws of Leadership", "The 21 Irrefutable Laws of Leadership", chapters,
        "Maxwell's laws carry consequences. Apply them and people can follow. Ignore them and leadership stalls. Each law can be learned. The textbook for this course is " + book + ". " + url,
    )


def o302():
    cid = "christian-worldview"
    book = "Hidden Worldviews: Eight Cultural Stories That Shape Our Lives by Steve Wilkens and Mark L. Sanford"
    url = "https://www.pcg.org/product/hidden-worldviews"
    chapters = [
        chapter("Unit 1 - Worldviews Over Coffee", [
            reading("Worldviews Over Coffee", "Read chapter 1. The textbook for this course is " + book + ". " + url),
            video("How Our Worldview Impacts Our Reading of Scripture", "HhOPcFcHW3M"),
            reflect(cid, "u1", "Unit 1 Reflection",
                    "Answer both parts in 150 to 200 words each. First, James Sire's definition of worldview is quoted in Wilkens and Sanford (the Real-Life, Whole-Life Worldviews section). Compare that quotation with N. T. Wright's description in the video. What is your definition of a worldview, and how do you support it? Second, review Worldviews as Story, beginning near page 17. Why does it matter to treat the biblical worldview as an ongoing story rather than only a set of intellectual presuppositions?",
                    750),
        ]),
        chapter("Unit 2 - Individualism", [
            reading("Individualism", "Read chapter 2, Individualism: I Am the Center of the Universe."),
            video("The Truth about Expressive Individualism", "i0EgtiAT1Sc"),
            reflect(cid, "u2", "Unit 2 Reflection",
                    "Answer each part in 50 to 100 words. How is individualism at odds with the four cardinal virtues? Review Freedom and Fulfillment Are My Right. Name two or three differences between utilitarian and expressive individualism. What is your reaction to the video's picture of Christian expressive individualism, including the example of Augustine looking back in the Confessions?",
                    250),
        ]),
        chapter("Unit 3 - Consumerism", [
            reading("Consumerism", "Read chapter 3, Consumerism: I Am What I Own."),
            video("I Don't Like That Style of Worship", "cTE4xtKwx20"),
            reflect(cid, "u3", "Unit 3 Reflection",
                    "Answer each part in 150 to 200 words. Define consumerism in your own words from the chapter, beginning with Accumulating and Using Things Brings Fulfillment, and drawing on Money Is Power and I Discard What Ceases to Fulfill Me. Then compare or contrast this pastor's confession with the video: there is a stronghold of music in my church. I like the newer music, but if I ask the team to learn newer songs instead of the old hymns, the people stop giving.",
                    750),
        ]),
        chapter("Unit 4 - Nationalism", [
            reading("Nationalism", "Read chapter 4, Nationalism: My Nation, Under God."),
            video("Christian Nationalism in Public Debate", "ubUH8_5l_ps"),
            reflect(cid, "u4", "Unit 4 Reflection",
                    "Answer each part in 150 to 200 words. What are your reactions to the opening of the section on national identity and understanding ourselves? What hot topic do you hear in that paragraph? Then start with the section on nationalism turning what should be measured into the standard of measurement, and contrast it with the video.",
                    750),
        ]),
        chapter("Unit 5 - Moral Relativism", [
            reading("Moral Relativism", "Read chapter 5."),
            video("No One Is Really a Relativist", "8UGR6mFVShE"),
            reflect(cid, "u5", "Unit 5 Reflection",
                    "Answer each part in 150 to 200 words. The book says that claiming it is universally true that no universal truth exists is suspect, and that saying there is no absolute truth is itself an attempt to state an absolute truth. Share one or two ways you support the idea of truth. Then, from Sean McDowell's video, state in your own words some problems with moral relativism.",
                    750),
        ]),
        chapter("Unit 6 - Scientific Naturalism", [
            reading("Scientific Naturalism", "Read chapter 6, Only Matter Matters."),
            video("Is Determinism the True Nature of Reality?", "__IhlhAbK7E"),
            reflect(cid, "u6", "Unit 6 Reflection",
                    "Answer each part in 150 to 200 words. Review Naturalism as Religion. The Humanist Manifesto offers one picture of the good life. How would you respond if a college student in your congregation asked, for a class project, how you define the good life? Then choose only one set: Is the good life predetermined, and if so, by whom? What is your reaction to determinism in the video? Or respond to the claim, America is back, but for how long? What is the good life, or telos, for a nation? Or how might the good life relate to an individual, a church, or a society? Give an example. Telos is the ancient word for an ultimate purpose and the path toward it.",
                    750),
        ]),
        chapter("Unit 7 - The New Age", [
            reading("The New Age", "Read chapter 7, Are We Gods or Are We God's?"),
            video("New Age Obsession Takes a Dark Turn", "jZQoojK-kPM"),
            reflect(cid, "u7", "Unit 7 Reflection",
                    "Answer in 150 to 200 words. Choose one of the four problems with the New Age, beginning at Potential Problems with the New Age. Restate that problem, then say why you chose it or how you would use it in conversation. Then choose one set: Have you seen someone come to faith in Christ after Wicca or the New Age? Can you describe the testimony and how that person matured? Or how has your understanding of the New Age changed, and what are your key takeaways?",
                    750),
        ]),
        chapter("Unit 8 - Postmodern Tribalism", [
            reading("Postmodern Tribalism", "Read chapter 8, My Tribe, My Worldview."),
            video("What Is Postmodernism and How Does It Affect Our Culture?", "F684-pRIv1Y"),
            reflect(cid, "u8", "Unit 8 Reflection",
                    "Answer each part in 150 to 200 words. A paradigm shift is not fully felt for a long time. Review the brief history of postmodernism in the book and the video, including Rene Descartes and Jean-Francois Lyotard. What postmodern changes are you witnessing? What changes would you expect if everyone were postmodern, but are not happening? Where has postmodernism not yet left an imprint? Then choose one section of the chapter and join it to knowledge or experience you already have. The book uses mosaic in place of an older picture of many cultures side by side.",
                    750),
        ]),
        chapter("Unit 9 - Salvation by Therapy", [
            reading("Salvation by Therapy", "Read chapter 9, Not as Good as It Gets. There is no separate reflection. Use this chapter as you prepare the final essay."),
            video("The Impact of Dallas Willard on Counseling and Psychotherapy", "E_XT5cHjnQw"),
        ]),
        chapter("Unit 10 - Developing Your Worldview", [
            reading("Developing Your Worldview", "Read chapter 10, The Contours of a Christian Worldview, and chapter 11, Developing a Christian Worldview."),
            reflect(cid, "final", "Worldview Essay",
                    "Write 500 to 750 words on your worldview. Start with the definition you wrote in unit 1, and say how you would change it now. Draw on your reading and reflections. You may outline the essay in one of three ways from the last chapters: a retelling of the salvation narrative in chapter 10, John Wesley's quadrilateral in chapter 11, or the closing section Prospective: What Should We Expect From a Christian Worldview.",
                    2500),
        ]),
    ]
    return ordained(
        cid, "O302", "Christian Worldview", "Hidden Worldviews", chapters,
        "The course helps learners recognize rival cultural stories, including individualism, consumerism, nationalism, moral relativism, scientific naturalism, New Age thinking, postmodern tribalism, and salvation as therapy, and to meet people in honest conversation. The textbook for this course is " + book + ". " + url,
    )

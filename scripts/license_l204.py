"""L204 Spiritual Leadership. Copy-paste blog leftovers in units 5, 12, and 13 are omitted."""

from license_steps import lay, licensed, web
from load_exhorter_courses import article, chapter, reading, reflect, video

CID = "spiritual-leadership"
BOOK = "Spiritual Leadership by Henry and Richard Blackaby"
URL = "https://www.pcg.org/product/spiritual-leadership"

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


def l204():
    chapters = []

    def unit(title, steps, items, key, quiz_title):
        chapters.append(chapter(title, steps))
        if items:
            lay(chapters[-1]["activities"], CID, key, quiz_title, items)

    unit("Unit 1 - The Leader's Challenge", [
        reading("Unit 1 - The Leader's Challenge", "Read chapter 1 of " + BOOK + ". " + URL),
        video("What Is Spiritual Leadership?", "N13vEzqobsU"),
        video("How Christians Should Lead in the Workplace", "1s9pV5cuXc4"),
        reflect(CID, "u1", "Unit 1 Reflection",
                "In Responding to This Material at the end of chapter 1, answer questions 2, 4, and 7."),
    ], [
        mc("Which troubling dimension of leadership seems to contradict biblical teachings on humility and servanthood?",
           ["Team-building", "Day-to-day management", "Ambition", "Confidence"], "Ambition"),
        mc("Which biblical example demonstrates the need for true spiritual leadership?",
           ["David's moral failures", "Peter's unwillingness to accept Gentile converts", "Samuel's warning to Israel about the dangers of having a king", "Joseph's economic plan for Egypt during the famine"],
           "Samuel's warning to Israel about the dangers of having a king"),
        tf("Modern leadership and Scripture", "Many modern leadership theories are, in fact, biblical principles God has commanded throughout history.", True),
        multi("What are the three major issues the church must address in relation to leadership?", [
            ("Lack of effective leadership", True),
            ("Developing more leaders", False),
            ("Religious consumerism", True),
            ("Opposition", True),
            ("Relationship to state and federal governments", False),
        ]),
        tf("The need for leaders", "The complex and critical issues facing today's marketplace only increase the need for effective leaders.", True),
        mc("Which of the following is not true concerning statesmen?",
           ["Society longs for politicians rather than statesmen", "Statesmen speak out to achieve the greater good for their people", "Statesmen promote the general good rather than regional or personal self-interest", "Statesmen can make unpopular decisions when they are called for"],
           "Society longs for politicians rather than statesmen"),
        mc("According to Blackaby, the greatest future challenge for leaders relating to diversity will be what?",
           ["Relationships to state and local governments", "Building a unified team when the worldviews of team members come from every vantage point", "Dealing with political correctness", "Decision making"],
           "Building a unified team when the worldviews of team members come from every vantage point"),
        multi("Which statements are true about globalization?", [
            ("Those seeking to exert a global impact have unprecedented opportunities", True),
            ("Small businesses are now eyeing the world for new markets", True),
            ("Churches are now using technology to reach some of the remotest places on earth", True),
            ("Globalization is something church leaders should avoid at all costs", False),
        ]),
        tf("Technology and daily life", "It is becoming much more difficult for people to incorporate the latest technological advances into their lifestyle and business.", True),
        mc("In The Extreme Future, which factor is not in James Canton's top five?",
           ["Speed", "Complexity", "Simplicity", "Risk"], "Simplicity"),
    ], "u1", "Unit 1 Quiz")

    unit("Unit 2 - The Leader's Role", [
        reading("Unit 2 - The Leader's Role", "Read chapter 2 of " + BOOK + "."),
        video("Spiritual Hearing", "Y9n1_Hs6xkg"),
        video("How Does a Leader Know God's Will?", "z38zShSSdtA"),
        reflect(CID, "u2", "Unit 2 Reflection",
                "In Responding to This Material at the end of chapter 2, answer questions 1, 6, 10, and 11."),
    ], [
        tf("Jesus' model", "Jesus' model for leadership was based solely on his methodology rather than his obedience to the Father.", False),
        mc("What was Jesus' primary task concerning his disciples?",
           ["To teach them profound spiritual truths", "To empower them to cast out demons and heal the sick", "To bring his disciples face to face with the Father so they could have an intimate relationship with Him", "To spread his own fame across the world"],
           "To bring his disciples face to face with the Father so they could have an intimate relationship with Him"),
        mc("Why did Jesus choose twelve disciples?",
           ["It was a matter of strategy", "That is how many his Father gave him", "It was the optimal number for teaching", "It was a spiritual reference to the twelve tribes of Israel"],
           "That is how many his Father gave him"),
        mc("The key to Jesus' leadership was what?",
           ["The development of his twelve disciples", "His teaching of God's truth", "The healing of the sick and raising of the dead", "His relationship with his Father"],
           "His relationship with his Father"),
        order("Seven tasks of a leader", [
            "The spiritual leader's task is to move people",
            "Spiritual leaders use spiritual means",
            "Spiritual leaders are accountable to God",
            "Spiritual leaders focus on people",
            "Spiritual leaders influence all people, not just God's people",
            "Spiritual leaders work from God's agenda",
            "Spiritual leaders hear from God",
        ]),
        tf("The word influence", "According to Blackaby, influence is too broad a term to precisely describe the process of leadership.", True),
        mc("Who said, Leadership is influence, the ability of one person to influence others?",
           ["Warren Bennis", "John W. Gardner", "Oswald Sanders", "George Barna"], "Oswald Sanders"),
    ], "u2", "Unit 2 Quiz")

    unit("Unit 3 - The Leader's Preparation", [
        reading("Unit 3 - The Leader's Preparation", "Read chapter 3 of " + BOOK + "."),
        web("How God Develops Leaders", "http://pauldehaan.blogspot.com/2017/01/spiritual-leadership-how-god-develops.html",
            "Read the blog How God Develops Leaders by Paul DeHaan."),
        video("Leading Yourself Well", "7XqxdsCQh7Q"),
        reflect(CID, "u3", "Unit 3 Reflection",
                "In Responding to This Material at the end of chapter 3, answer questions 1, 2, 3, and 6."),
    ], [
        multi("Which statements are not true about Abraham's leadership journey?", [
            ("He was an ordinary person", False),
            ("He grew through failure", False),
            ("He built spiritual landmarks", False),
            ("He experienced God's redemption", False),
            ("He took shortcuts", True),
            ("He obeyed God", False),
            ("He refused to be God's friend", True),
        ]),
        mc("A biblical example of God choosing an ordinary person is the life of whom?",
           ["Moses", "David", "Joshua", "Abraham"], "Abraham"),
        match("Phases of leadership development", [
            ("Inner life growth", "Character and spiritual life develop"),
            ("Ministry maturing", "People make their earliest attempts at spiritual leadership"),
            ("Life maturing", "Leaders find opportunities in which they can be most effective"),
            ("Afterglow or celebration", "Leaders have faithfully allowed God to accomplish his will for their lives and for their organizations"),
        ]),
        order("Robert Clinton's six stages", [
            "Sovereign foundations",
            "Inner life growth",
            "Ministry maturing",
            "Life maturing",
            "Convergence",
            "Afterglow or celebration",
        ]),
        tf("Education and God's agenda", "A thoroughly educated person can be a great spiritual leader without God's agenda for that person's life and leadership.", False),
        mc("A great biblical example of how spiritual leaders should view strengths and weaknesses is whom?",
           ["David", "Moses", "Joshua", "Abraham"], "Moses"),
        mc("Leaders who refuse to develop new skills because they cling to the talents that got them here have fallen prey to what?",
           ["Strengths-based leadership", "Weakness-based leadership", "Lopsided leadership", "Bad leadership"],
           "Lopsided leadership"),
        tf("The Holy Spirit's presence", "Without the Holy Spirit's presence, people may be leaders, but they are not spiritual leaders.", True),
        order("Six factors that form a leader", [
            "Innate qualities",
            "Life experiences",
            "Failures",
            "Crises",
            "Personal struggles",
            "Success through hardship",
        ]),
        tf("Born and made", "Contemporary leadership writing shows that most scholars believe leaders are both born and made.", True),
    ], "u3", "Unit 3 Quiz")

    unit("Unit 4 - The Leader's Vision", [
        reading("Unit 4 - The Leader's Vision", "Read chapter 4 of " + BOOK + "."),
        video("A Compelling Vision", "Zz4ccuURGLA"),
        video("A Grander Vision", "tGCCBmOTMhw"),
        article("8 Signs Your Vision Is Not Going to Catch On",
                "Read the article by Carey Nieuwhof named 8 Signs Your Vision Isn't Going to Catch On. The full article is not on this page."),
        reflect(CID, "u4", "Unit 4 Reflection",
                "In Responding to This Material at the end of chapter 4, answer questions 3 and 5."),
    ], [
        multi("Blackaby lists two powerful ways to communicate vision. What are they?", [
            ("Symbols", True), ("Design media", False), ("Stories", True),
            ("Long, detailed statements", False), ("Well-produced videos", False),
        ]),
        mc("A more accurate translation of vision in Proverbs 29:18 is what?",
           ["End goal", "Elevation of purpose", "Revelation", "Barrier"], "Revelation"),
        multi("What are two shortcomings of using organizational values to plan the future?", [
            ("Values have no biblical basis", False),
            ("Values tend to be more restrictive than prescriptive", True),
            ("Values vary too much between organizations to be reliable", False),
            ("Values and purposes can become a substitute for God", True),
        ]),
        mc("Why will a leader's best thinking not build the Kingdom of God?",
           ["Because leaders are short-sighted", "Because leaders are impatient", "Because people do not naturally think the way God does", "Because leaders are inherently flawed"],
           "Because people do not naturally think the way God does"),
        tf("Resources and direction", "Wise leaders allow the availability of resources to determine the direction of their organization.", False),
        multi("Which statements are true about needs-based visions?", [
            ("God's assignment for a church may not include meeting every need expressed in its neighborhood", True),
            ("God equips each church for particular assignments", True),
            ("A needs-based vision invites a deeper relationship with Jesus", False),
            ("A relationship with Jesus is always a higher priority than meeting people's temporal needs", True),
        ]),
        tf("Copying other churches", "When churches emulate other churches, it virtually eliminates the need for Christian leaders to cultivate an intimate relationship with God.", True),
        mc("Which statement is not true about churches trying to duplicate their success?",
           ["In Scripture, God rarely worked the same way twice", "God's activity cannot be reduced to a formula", "God is more concerned about a specific task or program than relating to His people", "Organizations are locked into routines because they were effective yesterday"],
           "God is more concerned about a specific task or program than relating to His people"),
        tf("Many wells", "Visionaries may draw from many wells.", True),
        multi("What three fundamental issues do visionary leaders understand?", [
            ("The source of vision", True),
            ("How vision inspires people", True),
            ("What to do when vision fails", False),
            ("How leaders communicate vision", True),
            ("Different kinds of vision", False),
        ]),
    ], "u4", "Unit 4 Quiz")

    unit("Unit 5 - The Leader's Goal", [
        reading("Unit 5 - The Leader's Goal", "Read chapter 5 of " + BOOK + ". Moving people on to God's agenda."),
        video("3 Essentials in Developing Leaders", "JDWLH6bV_T4"),
        reflect(CID, "u5", "Unit 5 Reflection",
                "In Responding to This Material at the end of chapter 5, answer questions 3, 5, and 6."),
    ], [
        tf("God's agenda", "God has a specific agenda for every person and organization.", True),
        mc("What should a spiritual leader's ultimate aspiration be for the organization?",
           ["To be the best leader they can be", "To glorify God", "To make the organization as successful as possible", "To become an internationally renowned organization"],
           "To glorify God"),
        order("Four habits that produce emerging leaders", [
            "Leaders delegate",
            "Leaders give people freedom to fail",
            "Leaders recognize others' success",
            "Leaders provide encouragement and support",
        ]),
        mc("What drives people to hoard leadership so no one else appears as capable?",
           ["Pride", "Laziness", "Insecurity", "Lack of motivation"], "Insecurity"),
        mc("A spiritual organization reaches its maximum potential only when what is true?",
           ["Every member knows how to clearly hear from God and is willing to respond in obedience", "The building is full and there are ample resources", "The leader reaches a personal maximum", "Leaders hear from God and only relay the message"],
           "Every member knows how to clearly hear from God and is willing to respond in obedience"),
        mc("The ultimate goal of spiritual leadership is what?",
           ["To achieve numerical results", "To put vocation before calling", "To accomplish tasks with perfection", "To take people from where they are to where God wants them to be"],
           "To take people from where they are to where God wants them to be"),
        tf("Your best and the best", "There is no difference between giving God your best and giving God the best.", False),
        mc("How does Max De Pree define a covenantal relationship?",
           ["What you do for me, I will do for you", "Blind loyalty to the leader", "A shared commitment to ideas, values, goals, and management processes", "None of these"],
           "A shared commitment to ideas, values, goals, and management processes"),
        mc("According to Peter Senge, organizations that will excel in the future will do what?",
           ["Have an unlimited supply of resources", "Discover how to tap people's commitment and capacity to learn at all levels", "Require strict adherence to the top leader's mission", "Have a plurality of leaders only"],
           "Discover how to tap people's commitment and capacity to learn at all levels"),
        tf("Results and a new leader", "People want to see results when choosing a new leader.", True),
    ], "u5", "Unit 5 Quiz")

    unit("Unit 6 - The Leader's Character", [
        reading("Unit 6 - The Leader's Character", "Read chapter 6 of " + BOOK + "."),
        article("Does Anyone Keep Their Word?",
                "Read the article by Russell Hylton on keeping one's word. The full article is not on this page."),
        video("Character", "dwBrDw_GO5Y"),
        video("How Important Is Character in Leadership?", "i_KHGu8Lm8o"),
        reflect(CID, "u6", "Unit 6 Reflection",
                "In Responding to This Material at the end of chapter 6, answer questions 1, 3, 6, and 7."),
    ], [
        mc("Courage is what?",
           ["An absence of fear", "Being frightened and doing the right thing anyway", "Willingness to boldly take risks", "Strength under control"],
           "Being frightened and doing the right thing anyway"),
        mc("Level 5 leaders are chiefly characterized by what?",
           ["Charisma", "Intelligence", "Humility", "Decision-making ability"], "Humility"),
        tf("Success in God's Kingdom", "Spiritual leaders must understand what success means in God's Kingdom.", True),
        mc("Integrity is best demonstrated during what?",
           ["Adversity", "Victory", "Dry seasons", "Times of refreshing"], "Adversity"),
        mc("The common factor for leaders like Finney, Moody, and Graham was what?",
           ["Their resolve", "Their faith", "Their submission to God", "Their charisma"], "Their submission to God"),
        tf("Encountering God", "You can be a spiritual leader if you are not encountering God in profound, life-changing ways.", False),
        multi("What three signs show that God is affirming a leader?", [
            ("God will fulfill His promises to the leader", True),
            ("The leader will have a large following", False),
            ("God will vindicate the leader's reputation over time", True),
            ("Changed lives", True),
            ("Evident prosperity and material blessing", False),
        ]),
        multi("Leaders influence people in two major ways. What are they?", [
            ("What skills they possess", False),
            ("Who they are", True),
            ("What they do", True),
            ("How well they communicate vision", False),
        ]),
        mc("Which of these is not an illegitimate source of influence in Blackaby's list?",
           ["Position", "Power", "Prestige", "Personality"], "Prestige"),
        tf("Followers", "People without followers are not leaders.", True),
    ], "u6", "Unit 6 Quiz")

    unit("Unit 7 - The Leader's Influence", [
        reading("Unit 7 - The Leader's Influence", "Read chapter 7 of " + BOOK + "."),
        web("How to Multiply Leaders in Your Church",
            "https://influenceresources.libsyn.com/130-how-to-multiply-leaders-in-your-church",
            "Listen to Influence Podcast episode 130, George P. Wood interviewing Dave Ferguson."),
        video("Becoming an Influencer", "1O83K9u5PNw"),
        reflect(CID, "u7", "Unit 7 Reflection",
                "In Responding to This Material at the end of chapter 7, answer questions 4, 6, and 9."),
    ], [
        tf("Where a leader looks", "Followers will look where a leader is looking.", True),
        multi("What are three primary ways to encourage followers?", [
            ("Through a leader's presence", True),
            ("Through a leader's passion", False),
            ("Through a leader's words", True),
            ("Through personal concern for others' welfare", True),
            ("Through a leader's integrity", False),
        ]),
        mc("Why is a good sense of humor essential to effective leadership?",
           ["It shows that the leader is human", "Because leaders set the tone for their organization", "It shows that the leader is in touch with modern culture", "None of these"],
           "Because leaders set the tone for their organization"),
        mc("Which of the following is not a key to servant leadership?",
           ["It flows from the love leaders have for God and their people", "Self-knowledge", "Understanding those whom we serve", "Raw determination"],
           "Raw determination"),
        tf("Work habits and volunteers", "Leaders' work habits are not particularly important to organizations that depend on volunteers.", False),
        order("Six reasons a spiritual leader's prayer life is critical", [
            "Nothing of eternal significance happens apart from God",
            "To be a spiritual leader, one must be filled with the Holy Spirit",
            "Prayer brings God's wisdom",
            "Because God is all-powerful",
            "Prayer is the leader's remedy for stress",
            "God reveals His agenda through prayer",
        ]),
        tf("Faith in the cause", "Leaders must have faith in their cause, and in the likelihood of success, or else no one else will believe.", True),
    ], "u7", "Unit 7 Quiz")

    unit("Unit 8 - The Leader's Decision Making", [
        reading("Unit 8 - The Leader's Decision Making", "Read chapter 8 of " + BOOK + "."),
        video("5 Secrets of Superior Decision Makers", "PMEMwK9QcYE"),
        reflect(CID, "u8", "Unit 8 Reflection",
                "In Responding to This Material at the end of chapter 8, answer questions 2, 3, and 4."),
    ], [
        order("Four steps that strengthen decision making", [
            "Leaders evaluate their decisions",
            "Leaders walk closely with God",
            "Leaders seek God's vision",
            "Leaders seek God's wisdom",
        ]),
        multi("What three things must leaders do after making decisions?", [
            ("Blame the team if the decision proves wrong", False),
            ("Accept the consequences", True),
            ("Admit mistakes", True),
            ("Shrink back from future decisions until perfection is achieved", False),
            ("Stand by the decisions", True),
        ]),
        tf("History of the organization", "Knowing the history of the organization is not critical for a leader.", False),
        mc("What is a major aspect of a leader's decision making?",
           ["Gaining consensus from followers", "Maintaining a teachable spirit", "Striving never to make mistakes", "Assuming a defensive posture"],
           "Maintaining a teachable spirit"),
        multi("When seeking guidance through other believers, what should the leader do?", [
            ("Recruit others who think like us", False),
            ("Recruit a variety of godly counselors", True),
            ("Recruit people who can easily be manipulated", False),
            ("Give advisors the freedom to speak directly and candidly", True),
            ("Change advisors regularly", False),
        ]),
        mc("Which of these is not an avenue through which the Holy Spirit reveals God's will, in Blackaby's four?",
           ["Prayer", "Scripture", "Intuition", "Other believers"], "Intuition"),
        tf("Unable to decide", "People who are unwilling or unable to make decisions are incapable of leadership.", True),
    ], "u8", "Unit 8 Quiz")

    unit("Unit 9 - The Leader's Schedule", [
        reading("Unit 9 - The Leader's Schedule", "Read chapter 9 of " + BOOK + "."),
        video("5 Keys to Faithful Time Management", "YToZFi5YyQs"),
        video("Monitoring Our Personal Gauges", "tL-LGwALjRw"),
        reflect(CID, "u9", "Unit 9 Reflection",
                "In Responding to This Material at the end of chapter 9, answer questions 1 through 4."),
    ], [
        order("Five time wasters", [
            "Technology", "Lack of personnel", "Idle conversation", "Excessive hobbies", "Disorganization",
        ]),
        order("Four things leaders schedule time for", [
            "Unhurried time with God",
            "Regular, quality time with their families",
            "Their health",
            "Time for people",
        ]),
        tf("Daily balance", "Balance is easy to achieve daily.", False),
        match("Leaders and managers", [
            ("Leaders", "Must occasionally step back from day-to-day operations to gain perspective"),
            ("Managers", "Become embroiled in the daily grind of keeping the organization running"),
        ]),
        mc("One of the best-known biblical lessons on delegation occurred in the ministry of whom?",
           ["Joshua", "David", "Moses", "Paul"], "Moses"),
        mc("Which statement is not true concerning routines?",
           ["They put the most important responsibilities on the calendar", "They are as unique as the people who use them", "They guarantee that the leader will be an early riser", "They protect leaders from becoming lopsided"],
           "They guarantee that the leader will be an early riser"),
        multi("Executives' daily schedules primarily reveal what two things?", [
            ("Vacations", False),
            ("Activities they have chosen to do", True),
            ("Things they decide not to do", True),
            ("Priorities as a separate third item", False),
        ]),
        tf("The same number of hours", "The most inefficient leaders have as much time as history-making leaders.", True),
    ], "u9", "Unit 9 Quiz")

    unit("Unit 10 - Leadership and Change", [
        reading("Unit 10 - Leadership and Change", "Read chapter 10 of " + BOOK + "."),
        video("An 8-Step Process for Leading Change", "NAsGMXSaTU0"),
        video("The Reason You Don't Make Changes", "AkQ4qIuYK-M"),
        video("Change Requires a Leader", "J5X6v7Bi4aQ"),
        reflect(CID, "u10", "Unit 10 Reflection",
                "In Responding to This Material at the end of chapter 10, answer questions 3, 4, and 5."),
    ], [
        order("Five ways leaders resource a change", [
            "Leaders provide ongoing encouragement for the change effort",
            "Leaders tell stories that undergird the change",
            "Leaders equip the change efforts",
            "Leaders must also address naysayers",
            "Leaders reward those who produce change",
        ]),
        mc("What is a great Old Testament example of a leader attempting to change a culture?",
           ["Hezekiah", "Solomon", "Josiah", "Ezra"], "Josiah"),
        tf("God's direction first", "Truly spiritual leaders seek God's direction before launching changes.", True),
        order("Six reasons people resist change", [
            "People are reluctant to make personal changes",
            "People find it difficult to keep pace with change",
            "People prefer the status quo",
            "People naively hope things will get better",
            "People do not see the need for change",
            "People believe it is too difficult to mobilize their organization to change",
        ]),
        mc("Who said, Change is the function of leadership?",
           ["John Maxwell", "John Kotter", "Craig Groeschel", "Andy Stanley"], "John Kotter"),
    ], "u10", "Unit 10 Quiz")

    unit("Unit 11 - Building Effective Teams", [
        reading("Unit 11 - Building Effective Teams", "Read chapter 11 of " + BOOK + "."),
        video("Becoming an Ideal Team Player", "BlWLJunHf_s"),
        article("5 Core Components of Great Church Teams",
                "Read the article by Dan Reiland. It says vision determines direction, structure and strategy determine the path, and the staff determine whether you get there. The full article is not on this page."),
        reflect(CID, "u11", "Unit 11 Reflection",
                "In Responding to This Material at the end of chapter 11, answer questions 1, 3, and 4."),
    ], [
        tf("If people do not grow", "If your people do not grow under your leadership, it is their own fault.", False),
        multi("What three tools can give team members information in real time?", [
            ("Technology", True), ("Architecture", True), ("Facilities", False),
            ("Financial resources", False), ("Meetings", True),
        ]),
        tf("A clear mission", "Teams produce their best work when their mission is clear and their efforts are focused.", True),
        match("Hireling, thief, and shepherd", [
            ("Hireling", "Abandons the sheep at the first sign of difficulty"),
            ("Thief", "Remains with the flock only to profit at the sheep's expense"),
            ("Shepherd", "Lays down his life for the sheep"),
        ]),
        mc("Which of these is not one of the three areas of diversity Blackaby names for team members?",
           ["Perspective", "Skills", "Socioeconomic status", "Knowledge"], "Socioeconomic status"),
        mc("Why do some organizations fail to attract exceptional talent?",
           ["They do not have adequate resources", "Poor recruitment strategies", "Their leadership is unexceptional", "The organization has plateaued"],
           "Their leadership is unexceptional"),
        mc("Developing a dynamic, problem-solving, creative, and hardworking team begins by what?",
           ["Hiring highly educated people", "Hiring the right people", "Frequent team training", "High operating capital"],
           "Hiring the right people"),
        tf("Apart from others", "The most outstanding leaders can accomplish significant tasks apart from the capable efforts of others.", False),
    ], "u11", "Unit 11 Quiz")

    unit("Unit 12 - The Leader's Pitfalls", [
        reading("Unit 12 - The Leader's Pitfalls", "Read chapter 12 of " + BOOK + ". What disqualifies a leader?"),
        video("Christian Leaders and Pride", "rLEh6sDg-oA"),
        video("Balancing Home Life, Job, and Ministry", "U5Atxp_0iHY"),
        video("Questions and Answers with Beth Moore", "VUijm-YwU9I"),
        reflect(CID, "u12", "Unit 12 Reflection",
                "In Responding to This Material at the end of chapter 12, answer questions 1, 2, 4, and 8."),
    ], [
        mc("Which Old Testament king overstayed his mandate?",
           ["David", "Hezekiah", "Joash", "Uzziah"], "Hezekiah"),
        mc("Which of these is not an area of administration to which leaders should give attention?",
           ["Execution", "Conflict resolution", "Mundane office tasks", "Communication"], "Mundane office tasks"),
        multi("Which questions should leaders consider when setting aside time with God?", [
            ("Is it enough?", True),
            ("Is it rushed?", True),
            ("Does that time slot face too many intrusions?", True),
            ("Will it be obvious to others?", False),
        ]),
        tf("Constructive criticism", "Constructive criticism is detrimental for a leader.", False),
        mc("Jesus helped his disciples grow as leaders by teaching them what?",
           ["Time management", "Financial responsibility", "To process their circumstances", "How to cast out demons"],
           "To process their circumstances"),
        tf("Unfair criticism", "Leaders never face unfair criticism.", False),
        order("Five safeguards against sexual sin", [
            "Leaders make themselves accountable",
            "Leaders heed their own counsel",
            "Leaders consider the consequences",
            "Leaders develop healthy habits",
            "Leaders maintain a growing, healthy walk with God",
        ]),
        mc("Which of the following are true concerning pride?",
           ["Pride disorients leaders", "Pride makes leaders unteachable", "Pride causes self-sufficiency", "All of these"],
           "All of these"),
        tf("A casual obedience", "Pride causes leaders to believe they can be casual in their obedience to God's word.", True),
        mc("According to Blackaby, the leader's worst enemy may be what?",
           ["Lust", "Greed", "Pride", "Lack of love"], "Pride"),
    ], "u12", "Unit 12 Quiz")

    unit("Unit 13 - The Leader's Rewards", [
        reading("Unit 13 - The Leader's Rewards", "Read chapter 13 of " + BOOK + "."),
        video("Elijah Was a Man", "t4LLIY8AWF0"),
        video("Get God and Don't Let Go", "9kxRVNiVv-8"),
        reflect(CID, "u13", "Unit 13 Reflection",
                "In Responding to This Material at the end of chapter 13, answer questions 1, 2, and 3."),
    ], [
        mc("Jesus said the leader's priority should be what?",
           ["Multiply other leaders", "Gain followers", "Seek first the Kingdom of God", "Seek public recognition"],
           "Seek first the Kingdom of God"),
        multi("Legacy is realized in which two areas?", [
            ("Family", True), ("Friends", False), ("Public recognition", False), ("Life work", True),
        ]),
        order("Three rewards of relationships", ["Families", "Colleagues", "Friends"]),
        tf("God's pleasure", "No other compensation could equal the joy of knowing God is pleased with you and with what you have done.", True),
        multi("What three rewards of leadership are tangible, but not worthy of pursuit?", [
            ("Wealth", True), ("Knowledge", False), ("Power", True), ("Fame", True), ("Heaven", False),
        ]),
    ], "u13", "Unit 13 Quiz")

    chapters.append(chapter("Final Project", [
        reflect(CID, "final", "Book Review",
                "Write 750 to 1000 words on Spiritual Leadership. Summarize the main points. Say what you gleaned, and how you will apply the principles in life and ministry.",
                3750),
    ]))
    return licensed(CID, "L204", "Spiritual Leadership", "Spiritual Leadership", chapters,
                    "The course reflects on the leader's challenges, character, influence, and decisions, and on how leaders discover God's vision and move people onto His agenda. The textbook for this course is " + BOOK + ". " + URL)

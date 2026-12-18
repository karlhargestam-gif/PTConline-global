"""L205 Preaching 101. The course has no quizzes. Task lines that mention missing quizzes are omitted."""

from license_steps import licensed
from load_exhorter_courses import article, chapter, reading, reflect, video

CID = "preaching-101"
BOOK = "How to Prepare Bible Messages by James Braga"
URL = "https://www.pcg.org/product/how-to-prepare-bible-messages"


def l205():
    chapters = [
        chapter("Unit 1 - The Topical Sermon", [
            reading("Unit 1 - The Topical Sermon", "Read chapter 1 of " + BOOK + ". " + URL),
            video("Preaching With a Prepared Heart", "pyV8mnqSO0U"),
            video("Topical Sermons: How Do I Develop Them?", "PXvBf7cNfro"),
            article("Five Benefits of Faithful Preaching",
                    "Read the article named Five Benefits of Faithful Preaching, on the power of the preached word. The full article is not on this page."),
            video("Isaiah: The Way of the Holy", "zesQ1jt17WY"),
            reflect(CID, "u1", "Unit 1 Reflection",
                    "Watch the topical sermon Isaiah, The Way of the Holy, by Pastor Jon Jennings. In 250 to 300 words, name the topic, show how the message is grounded in the Bible, and name the key application.",
                    1250),
        ]),
        chapter("Unit 2 - The Textual Sermon", [
            reading("Unit 2 - The Textual Sermon", "Read chapter 2 of " + BOOK + "."),
            video("How to Preach Textual Sermons", "4dCrWyb1z1w"),
            article("The Textual Sermon",
                    "Read the article on the textual sermon. It explains a textual sermon with a sentence, a theme, and amplification, using the line God is love. The full article is not on this page."),
            video("The God of What's Left", "PngNGTB345c"),
            reflect(CID, "u2", "Unit 2 Reflection",
                    "Watch The God of What's Left by Jentezen Franklin. In 250 to 300 words, show the textual grounding, how the text was expanded, and the key application.",
                    1250),
        ]),
        chapter("Unit 3 - The Expository Sermon", [
            reading("Unit 3 - The Expository Sermon", "Read chapter 3 of " + BOOK + "."),
            video("What Is Expositional Preaching?", "xpQkxOaDBKM"),
            video("Why Expository Preaching?", "i4Js5rkbpJI"),
            video("The Anchor", "im7DbG6kh7s"),
            video("Why God Became Man", "TgQu8HOnAfI"),
            reflect(CID, "u3", "Unit 3 Reflection",
                    "Watch The Anchor by T. D. Jakes, or Why God Became Man by Mark Dever, or both. In 250 to 300 words, show the textual grounding, the expansion, and the key application.",
                    1250),
        ]),
        chapter("Unit 4 - Homiletic Structure", [
            reading("Unit 4 - Homiletic Structure", "Read chapter 4 of " + BOOK + "."),
            video("Structure, Structure, Structure", "zJ6bBP-DL0o"),
            video("An Effective Sermon Template", "DgMlpDYtzxE"),
            video("How to Write a Sermon and Preach", "RdIOJZYf_8A"),
            video("The Power of Prayer", "n3cQGQvVeIk"),
            reflect(CID, "u4", "Unit 4 Reflection",
                    "Watch The Power of Prayer by Robert Morris and write down his outline.", 200),
        ]),
        chapter("Unit 5 - The Title", [
            reading("Unit 5 - The Title", "Read chapter 5 of " + BOOK + "."),
            reflect(CID, "u5", "Unit 5 Reflection",
                    "Complete exercises 1 and 2 at the end of chapter 5.", 200),
        ]),
        chapter("Unit 6 - The Introduction", [
            reading("Unit 6 - The Introduction", "Read chapter 6 of " + BOOK + "."),
            video("6 Effective Ways to Start Your Sermon", "jpMZMk619Pw"),
            video("A Good Sermon Start", "TU0XsRqxdE8"),
            reflect(CID, "u6", "Unit 6 Reflection",
                    "Find a sermon online from a preacher you trust. In 150 to 200 words, name the title and the preacher, the Scripture text, and how the introduction was crafted.",
                    750),
        ]),
        chapter("Unit 7 - The Proposition", [
            reading("Unit 7 - The Proposition", "Read chapter 7 of " + BOOK + "."),
            video("Communicating for a Change: The One Thing", "Ko7XyOs0-5Y"),
            video("How to Write and Present a World Class Message", "0mmVmlDLgJA"),
            article("The Big Idea",
                    "Read the article The Big Idea: The Most Important Lesson I Learned from Haddon Robinson. The full article is not on this page."),
            video("When Life Throws You Rocks, Build an Altar and Thrive", "3K12DpDKWdI"),
            reflect(CID, "u7", "Unit 7 Reflection",
                    "Watch When Life Throws You Rocks, Build an Altar and Thrive, by Samuel Rodriguez. In 150 to 200 words, name the big idea, how it is linked to Scripture, and whether it was conveyed.",
                    750),
        ]),
        chapter("Unit 8 - The Divisions", [
            reading("Unit 8 - The Divisions", "Read chapter 8 of " + BOOK + "."),
            article("Sermons That Stick",
                    "Read the article by Ed Stetzer. It names four moves: enter their world, open the book, pull back the curtain, and call for a response. The full article is not on this page."),
            video("Don't Forget to Remember", "3UbHJI3OJi8"),
            reflect(CID, "u8", "Unit 8 Reflection",
                    "Watch Don't Forget to Remember by Robert Madu. In 150 to 200 words, show how those four suggestions were used.",
                    750),
        ]),
        chapter("Unit 9 - The Discussion", [
            reading("Unit 9 - The Discussion", "Read chapter 9 of " + BOOK + "."),
            article("Seven Online Sermon Preparation Resources",
                    "Read the article that names tools such as Evernote and Precept Austin. The full article is not on this page."),
            video("How to Gather Sermon Preparation into Evernote", "hkEPlQYt9Bc"),
            article("Recommended Preaching Resources",
                    "Read the article on recommended preaching resources, including Logos and Strong's. The full article is not on this page."),
            reflect(CID, "u9", "Unit 9 Reflection",
                    "List other sermon-preparation resources that help you. If you are new to ministry, say which of the seven online resources helped most.",
                    200),
        ]),
        chapter("Unit 10 - The Illustrations", [
            reading("Unit 10 - The Illustrations", "Read chapter 10 of " + BOOK + "."),
            video("4 Places to Find Engaging Sermon Illustrations", "nx50SgEqrbI"),
            article("Showing, Not Only Telling",
                    "Read the article How to Enhance Your Preaching by Showing, Not Just Telling. The full article is not on this page."),
            video("The Rope Illustration", "86dsfBbZfWs"),
            reflect(CID, "u10", "Unit 10 Reflection",
                    "Watch the rope illustration by Francis Chan. In 150 to 200 words, say what made it engaging, and how you would illustrate the brevity of life.",
                    750),
        ]),
        chapter("Unit 11 - The Application", [
            reading("Unit 11 - The Application", "Read chapter 11 of " + BOOK + "."),
            article("The Characteristics of Pentecostal Preaching, Part 1",
                    "Read part 1 by Steve D. Eutsler. The full article is not on this page."),
            article("Sermon Application",
                    "Read the article on how sermon application works. The full article is not on this page."),
            video("The Kind of Life That Stirs Revival", "N_m153uk4cM"),
            reflect(CID, "u11", "Unit 11 Reflection",
                    "Watch The Kind of Life That Stirs Revival by Priscilla Shirer, and evaluate it against the eight principles in chapter 11 for making the truth relevant.",
                    400),
        ]),
        chapter("Unit 12 - The Conclusion", [
            reading("Unit 12 - The Conclusion", "Read chapter 12 of " + BOOK + "."),
            article("How to End a Sermon Well",
                    "Read the article on seven ways to finish a sermon. The full article is not on this page."),
            article("The Characteristics of Pentecostal Preaching, Part 2",
                    "Read part 2 by Steve D. Eutsler. The full article is not on this page."),
            video("Unlimited", "meJ1K7z7wSY"),
            reflect(CID, "u12", "Unit 12 Reflection",
                    "Watch Unlimited by Joe Skiles Jr. In 150 to 200 words, say how the sermon concluded, how the ending connected to the text, and whether the action was clear.",
                    750),
        ]),
        chapter("Final Project", [
            reflect(CID, "final", "Final Project",
                    "Prepare one sermon manuscript or outline for each of the three types: topical, textual, and expository. Also prepare one recording of a sermon you preached, for review by district leadership. Describe the three outlines here, and say where the recording can be found.",
                    400),
        ]),
    ]
    return licensed(
        CID, "L205", "Preaching 101", "How to Prepare Bible Messages", chapters,
        "The course walks through sermon preparation and the minister's partnership with the Holy Spirit. The textbook for this course is " + BOOK + ". " + URL,
    )

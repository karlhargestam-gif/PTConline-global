"""E101–E104 from the Dec 17, 2026 TalentLMS extract."""

from load_exhorter_courses import (
    article, both, chapter, key, match_set, mc, order_q, quiz, reading, reflect, shell, tf, video,
)


def e101():
    cid = "ot-survey-1"
    book = "Old Testament Survey: Part 1 by Garnett Reid and the Evangelical Training Association"
    chs = []

    def add(title, steps, questions, prompt, key_name):
        chs.append(chapter(title, steps + [
            reflect(cid, key_name, title + " Reflection", prompt),
            quiz(cid, key_name, title + " Quiz", questions),
        ]))

    add(
        "Chapter 1 - Era of Beginnings",
        [
            reading("Introduction and Chapter 1", "Read the introduction and chapter 1 of " + book + "."),
            video("Overview: TaNak/Old Testament", "ALsluAKBZ-c"),
            article("The Old Testament Main Historical Periods", "Read the article named for this chapter: The Old Testament Main Historical Periods."),
            video("Genesis 1-11", "GQI72THyO5I"),
        ],
        [
            key("Messianic line", "Shem"),
            tf("The flood destroys and renews through a remnant.", True),
            both("Genesis 3:15 is called", "First Gospel", "Protoevangelium"),
            key("Break with humanity", "All of the Above"),
            key("Non-literal days theory named in the chapter test", "Day-Age"),
            *match_set([
                ("Forming light from darkness is filled by", "days and seasons"),
                ("Forming waters above and below is filled by", "sea and sky creatures"),
                ("Forming waters and dry ground is filled by", "land creatures"),
            ]),
            tf("The creation account is a scientific account.", False),
            order_q("Order the era of beginnings", ["creation", "fall", "flood", "new beginning"]),
            both("Genesis belongs to", "Pentateuch", "Torah"),
            *match_set([
                ("Beginnings", "Genesis 1-11"),
                ("Patriarchs", "Genesis 12-50"),
                ("Nation", "Exodus-Deuteronomy"),
                ("Conquest", "Joshua, Judges, Ruth"),
                ("United Kingdom", "1-2 Samuel, 1 Chronicles, 2 Chronicles 1-9, 1 Kings 1-11"),
                ("Divided Kingdom", "1 Kings 12-2 Kings 25, 2 Chronicles 10-36"),
                ("Post-exilic", "Ezra, Esther, Nehemiah"),
            ]),
        ],
        "Answer questions 1-6 on page 113 of Old Testament Survey: Part 1.",
        "c1",
    )
    add(
        "Chapter 2 - The Patriarchs",
        [
            reading("Chapter 2 - The Patriarchs", "Read chapter 2 of " + book + "."),
            video("Genesis 12-50", "F4isSyennFo"),
            video("Israel in Egypt", "Y4M-D2VSMQA"),
            article("Who Are the Biblical Patriarchs?", "Read the article named for this chapter: Who Are the Biblical Patriarchs?"),
        ],
        [
            tf("God never honored Joseph's faithfulness.", False),
            order_q("Order Joseph's story", ["sold to Egypt", "prison", "ruler next to Pharaoh", "identifies himself", "Jacob buried in Canaan"]),
            key("Jacob's name means", "All of the above"),
            order_q("Order Jacob's story", ["Bethel dream", "parting with Laban", "reconciled with Esau", "worship at Bethel", "Isaac's burial"]),
            *match_set([
                ("Covenant confirmed", "Genesis 26:1-5"),
                ("Blessing", "Genesis 26:23-33"),
                ("Isaac favors Esau", "Genesis 26:34-27:4"),
                ("Blessing stolen", "Genesis 27:5-28:9"),
            ]),
            tf("The chapter's definition of covenant is true.", True),
            tf("Abraham was conflicted.", True),
            order_q("Order Abraham's story", ["Egypt", "land promised", "Ishmael", "Isaac", "covenant confirmed", "bride for Isaac"]),
            key("The patriarchs are", "Abraham, Isaac, and Jacob"),
        ],
        "Answer questions 1-8 on pages 113-114 of Old Testament Survey: Part 1.",
        "c2",
    )
    add(
        "Chapter 3 - God's Holy Nation",
        [
            reading("Chapter 3 - God's Holy Nation", "Read chapter 3 of " + book + "."),
            video("Exodus 1-18", "jH_aojNJM3E"),
            video("Exodus 19-40", "oNpTha80yyE"),
            video("Leviticus", "IJ-FekWUZzE"),
            video("OT Codes Oppressive to Women?", "_qCbwqQKh8o"),
            article("Is There Any Evidence of the Exodus?", "Read the article named for this chapter: Is There Any Evidence of the Exodus?"),
        ],
        [
            key("The Day of Atonement in Hebrew", "Yom Kippur"),
            order_q("Order the feasts and appointed times", ["Sabbath", "New Moon/Trumpets", "Sabbatical Year", "Jubilee", "Passover/Unleavened Bread", "Weeks", "Tabernacles", "Atonement"]),
            *match_set([
                ("Burnt offering", "total relationship"),
                ("Peace offering", "fellowship"),
                ("Sin offering", "guilt removed by substitute"),
                ("Trespass offering", "restitution"),
            ]),
            key("The first high priest", "Aaron"),
            key("Blood is placed on the mercy seat on", "the Day of Atonement"),
            *match_set([
                ("Outer Court", "altar and laver"),
                ("Holy Place", "table, lampstand, and incense"),
                ("Most Holy Place", "the Ark"),
            ]),
            key("Why a covenant with Israel", "All of the Above"),
            key("The name revealed to Moses", "I Am"),
            tf("The Egyptians initially treated Israel well.", True),
            *match_set([
                ("Enslavement", "Exodus 1-2"),
                ("To Sinai", "Exodus 3-18"),
                ("Sinai encampment", "Exodus 19-Numbers 10"),
                ("Wanderings", "Numbers 10-21"),
                ("Plains before Canaan", "Numbers 22-Deuteronomy 34"),
            ]),
        ],
        "Answer questions 3-9 on page 114 of Old Testament Survey: Part 1.",
        "c3",
    )
    add(
        "Chapter 4 - Looking Forward to Canaan",
        [
            reading("Chapter 4 - Looking Forward to Canaan", "Read chapter 4 of " + book + "."),
            article("Map of the Wilderness Wanderings", "This chapter includes the map named Map of the Wilderness Wanderings."),
            video("Numbers", "tp5MIrMZFqo"),
            video("Deuteronomy", "q5QEH9bH8AU"),
            video("40 Years of Wandering", "jbWF0HYli5c"),
            article("Why Was Israel Cursed with 40 Years", "Read the article named for this chapter: Why Was Israel Cursed with 40 Years."),
        ],
        [
            key("The successor to Moses", "Joshua"),
            tf("Deuteronomy is the most influential book in this chapter's test.", True),
            key("The tribes east of the Jordan", "Reuben, Gad, and Manasseh"),
            order_q("Order the wilderness events", ["spies", "rebellion", "Moses and Aaron's sin", "bronze serpent", "plains of Moab"]),
            order_q("Order the camp instructions", ["military census", "restrictions", "tabernacle worship", "second Passover", "human responsibility"]),
        ],
        "Answer questions 3-10 on page 115 of Old Testament Survey: Part 1.",
        "c4",
    )
    add(
        "Chapter 5 - Possessing the Promised Land",
        [
            reading("Chapter 5 - Possessing the Promised Land", "Read chapter 5 of " + book + "."),
            article("Map of the 12 Tribes", "This chapter includes the map named Map of the 12 Tribes."),
            video("Joshua", "JqOqJlFF_eU"),
            video("Judges", "kOYy8iCfIJ4"),
            video("Ruth", "kOYy8iCfIJ4"),
            video("How Can a Loving God Kill", "zvV3l_dVvFc"),
            article("Book of Judges", "Read the article named for this chapter: Book of Judges (Swindoll)."),
        ],
        [
            order_q("Order Ruth", ["Naomi leaves and returns", "Ruth gleans", "Boaz prepares to marry", "family of David"]),
            *match_set([
                ("Othniel", "Mesopotamia"),
                ("Ehud", "Moab"),
                ("Shamgar", "Philistia"),
                ("Deborah and Barak", "Canaan (Hazor)"),
                ("Gideon", "Midian"),
                ("Jephthah", "Ammon"),
                ("Samson", "Philistia"),
            ]),
            *match_set([
                ("Central campaign", "Joshua 6-8"),
                ("Southern campaign", "Joshua 9-10"),
                ("Northern campaign", "Joshua 11:1-15"),
                ("Preparation", "Joshua 5"),
                ("Tabulation", "Joshua 11:16-12:24"),
            ]),
            order_q('Order the reasons given for "utterly destroy"', ["sovereignty", "holiness", "not total genocide", "four centuries to repent"]),
            key("Old Testament history in this chapter test", "All of the Above"),
            key("The bridge books", "Joshua and Judges"),
        ],
        "Answer questions 1-6 and 13 on pages 115-116 of Old Testament Survey: Part 1.",
        "c5",
    )
    add(
        "Chapter 6 - Time of Transition",
        [
            reading("Chapter 6 - Time of Transition", "Read chapter 6 of " + book + "."),
            video("1 Samuel", "QJOju5Dw0V0"),
            article("Who was King Saul?", "Read the article named for this chapter: Who was King Saul?"),
            article("Who was Samuel?", "Read the article named for this chapter: Who was Samuel?"),
        ],
        [
            order_q("Order Saul and David", ["fame", "ensnare", "Jonathan", "flight", "Philistine refuge", "Endor", "recovers possessions", "Saul's death"]),
            tf("Saul's character flaws are named in the chapter test.", True),
            order_q("Order Samuel's story", ["Ark restored", "revival", "request for a king", "Saul anointed", "inauguration"]),
            key("The high priest in this chapter", "Eli"),
            tf("Twelfth-century BC politics were unstable, according to the chapter test.", False),
        ],
        "Answer questions 2, 5, 7, 13, and 14 on page 116 of Old Testament Survey: Part 1.",
        "c6",
    )
    add(
        "Chapter 7 - The Reign of David",
        [
            reading("Chapter 7 - The Reign of David", "Read chapter 7 of " + book + "."),
            video("2 Samuel", "YvoWDXNDJgs"),
            video("Chronicles", "HR7xaHv3Ias"),
            article("16 Facts About King David", "Read the article named for this chapter: 16 Facts About King David."),
        ],
        [
            key("David's desire", "build the temple"),
            *match_set([
                ("Crime and repentance", "2 Samuel 11-12"),
                ("Amnon", "2 Samuel 13:1-36"),
                ("Absalom", "2 Samuel 13:37-18:33"),
                ("Throne recovered", "2 Samuel 19-20"),
            ]),
            key("The usurper", "Absalom"),
            key("Years David reigned in Hebron", "7"),
            *match_set([
                ("2 Samuel", "rise and consolidation"),
                ("1 Chronicles", "genealogies, David as first king of the dynasty"),
            ]),
        ],
        "Answer questions 1, 3, 4, 7, 10, and 13 on pages 116-117 of Old Testament Survey: Part 1.",
        "c7",
    )
    add(
        "Chapter 8 - The Solomonic Kingdom",
        [
            reading("Chapter 8 - The Solomonic Kingdom", "Read chapter 8 of " + book + "."),
            article("Map of Solomon's Kingdom", "This chapter includes the map named Map of Solomon's Kingdom."),
            video("1 and 2 Kings", "bVFW3wbi9pk"),
            video("Temple", "wTnq6I3vUbU"),
            article("Beginner's Guide to King Solomon", "Read the article named for this chapter: Beginner's Guide to King Solomon."),
        ],
        [
            key("The Davidic covenant continued through", "Judah"),
            key("The sins of Solomon's downfall", "Idolatry and foreign wives"),
            key("The dedication feast", "Tabernacles"),
            tf("The temple was smaller than the tabernacle.", False),
            key("The temple location", "Mount Moriah"),
            key("Solomon prayed for", "Wisdom"),
            key("Characteristics of the reign", "All of the Above"),
        ],
        "Answer questions 1, 3, 6, 9, 11, and 13 on pages 117-118 of Old Testament Survey: Part 1.",
        "c8",
    )
    add(
        "Chapter 9 - The Northern Kingdom",
        [
            reading("Chapter 9 - The Northern Kingdom", "Read chapter 9 of " + book + "."),
            video("The Kingdom Splits", "QvnIyEVkk_Y"),
            article("Map of Israel and Judah", "This chapter includes the map named Map of Israel and Judah."),
            article("Genealogy of the Kings of Israel and Judah", "This chapter includes the chart named Genealogy of the Kings of Israel and Judah."),
            article("The Kingdom of Israel", "Read the article named for this chapter: The Kingdom of Israel (McKenzie)."),
        ],
        [
            key("Elijah's successor", "Elisha"),
            key("The prophet under Ahab", "Elijah"),
            key("The prophet under Baasha", "Jehu"),
            key("The golden-calf cities", "Dan and Bethel"),
            order_q("Order the northern dynasties", ["Jeroboam", "Baasha", "Omri", "Jehu", "last kings"]),
        ],
        "Answer questions 1, 6, 7, 10, and 14 on page 118 of Old Testament Survey: Part 1.",
        "c9",
    )
    add(
        "Chapter 10 - The Kingdom of Judah (Rehoboam-Jotham)",
        [
            reading("Chapter 10 - The Kingdom of Judah (Rehoboam-Jotham)", "Read chapter 10 of " + book + "."),
            article("Timeline of the Prophets", "This chapter includes the chart named Timeline of the Prophets."),
            video("Dispersion and Captivity", "7k3taQtklQk"),
        ],
        [
            key("The king who died a leper", "Uzziah"),
            key("The king who began to reign at age seven", "Joash"),
            key("Jehoshaphat's contemporary dynasty", "Omri"),
            key("The king who set the tone for renewal", "Asa"),
            key("The king who is not exemplary in this chapter test", "Zedekiah"),
        ],
        "Answer questions 1, 3, 5, 8, and 15 on pages 118-119 of Old Testament Survey: Part 1.",
        "c10",
    )
    add(
        "Chapter 11 - The Kingdom of Judah (Ahaz-Zedekiah)",
        [
            reading("Chapter 11 - The Kingdom of Judah (Ahaz-Zedekiah)", "Read chapter 11 of " + book + "."),
            video("The Babylonian Captivity", "ffm5zQEnxvY"),
            article("Map of Babylonian Captivity", "This chapter includes the map named Map of Babylonian Captivity."),
            video("Exile", "xSua9_WhQFE"),
            article("Beginner's Guide to Nebuchadnezzar", "Read the article named for this chapter: Beginner's Guide to Nebuchadnezzar."),
            article("What was the Babylonian Captivity/Exile?", "Read the article named for this chapter: What was the Babylonian Captivity/Exile?"),
        ],
        [
            key("The prophet of the last decades", "Jeremiah"),
            key("The last great reformation", "Josiah"),
            key("The king of the darkest idolatry", "Manasseh"),
            key("The son of Ahaz", "Hezekiah"),
            key("The prophet under Ahaz", "Isaiah"),
        ],
        "Answer questions 3, 6, 8, 10, 12, and 13 on page 119 of Old Testament Survey: Part 1.",
        "c11",
    )
    add(
        "Chapter 12 - Beyond the Exile",
        [
            reading("Chapter 12 - Beyond the Exile", "Read chapter 12 of " + book + "."),
            video("Ezra and Nehemiah", "MkETkRv9tG8"),
            video("Esther", "JydNSlufRIs"),
            article("Who Was Ezra?", "Read the article named for this chapter: Who Was Ezra?"),
        ],
        [
            key("Nehemiah's accomplishment", "rebuilding the walls"),
            tf("Ezra excelled in the law.", True),
            key("The villain in Esther", "Haman"),
            key("The temple prophets", "Haggai and Zechariah"),
            *match_set([
                ("Jerusalem reestablished", "539-515 BC"),
                ("Esther", "483 BC"),
                ("Ezra", "457 BC"),
                ("Nehemiah", "444 BC"),
            ]),
        ],
        "Answer questions 1, 2, 3, 4, 10, and 12 on page 120 of Old Testament Survey: Part 1.",
        "c12",
    )
    chs.append(chapter("Final Project", [
        reflect(
            cid, "final", "Final Project",
            "Write a 350-500 word essay on new learnings, a moment that stood out, your favorite section, and how you will apply it.",
            1750,
        ),
    ]))
    return shell(
        cid, "E101", "Old Testament Survey Pt 1", "Old Testament Survey 1", chs,
        "This course surveys Old Testament history from Genesis to Esther. The textbook is " + book + " (pcg.org/resources).",
    )


def e102():
    cid = "ot-survey-2"
    book = "Old Testament Survey: Part 2 by Garnett Reid and the Evangelical Training Association"
    chs = []

    def add(title, steps, prompt, key_name, questions=None, min_chars=40):
        acts = list(steps)
        acts.append(reflect(cid, key_name, title + " Reflection", prompt, min_chars))
        if questions:
            acts.append(quiz(cid, key_name, title + " Quiz", questions))
        chs.append(chapter(title, acts))

    add(
        "Chapter 1 - Psalms of Lament and Praise",
        [
            reading("Chapter 1", "Read chapter 1 of " + book + "."),
            video("The Bible Explained: Psalms", "L6NSw20AkJQ"),
            article("The Way of Lament", "Read the article named for this chapter: The Way of Lament (Christina Fox)."),
            video("Psalms", "j9phNEaPrv8"),
            article("What are the Psalms of Praise?", "Read the article named for this chapter: What are the Psalms of Praise?"),
        ],
        "Write 250-300 words on one theme from this chapter.",
        "c1",
        min_chars=1250,
    )
    add(
        "Chapter 2 - Special Themes in the Psalms",
        [
            reading("Chapter 2", "Read chapter 2 of " + book + "."),
            video("The Art of Biblical Poetry", "q9yp1ZXbsEg"),
            video("Book of Psalms", "dpny22k_7uk"),
            article("Penitential Psalms", "Read the article named for this chapter: Penitential Psalms."),
            article("Which Psalms Predict Jesus?", "Read the article named for this chapter: Which Psalms Predict Jesus?"),
        ],
        "Write 250-300 words on one theme from this chapter.",
        "c2",
        [
            order_q("Order the special themes", ["Historical", "Imprecatory", "Confession/Penitence", "Wisdom", "Royal", "Messianic"]),
            tf("The Psalms are a work of systematic theology.", False),
            key("The ascent hymns are", "Psalms 120-134"),
            order_q("Order the lament structure", ["invocation", "lament", "petition", "confession of trust", "vow of praise"]),
            *match_set([
                ("Wisdom psalms", "1, 37, 49, 73"),
                ("Royal psalms", "2, 45, 72, 96-99"),
                ("Historical psalms", "78, 105, 106"),
                ("Trust psalms", "23, 63, 91"),
            ]),
            tf("Later singers lack the author's context.", True),
            key("The number of divisions", "5"),
            key("The forms of the Psalms", "All of the Above"),
            tf("The Psalms are only for corporate worship.", False),
            key("The Hebrew name", "Tehillim"),
        ],
        1250,
    )
    add(
        "Chapter 3 - Wisdom (Job, Ecclesiastes)",
        [
            reading("Chapter 3", "Read chapter 3 of " + book + "."),
            video("Job", "xQwnH8th_fs"),
            video("Ecclesiastes", "lrsQ1tc-2wk"),
            video("The Bible Explained: Ecclesiastes", "mCrtxkeQE_8"),
            article("Summary of Ecclesiastes", "Read the article named for this chapter: Summary of Ecclesiastes."),
            article("Book of Job", "Read the article named for this chapter: Book of Job (Insight for Living)."),
        ],
        "On pages 29 and 32, write 150-200 words on one theme from each book.",
        "c3",
        min_chars=750,
    )
    add(
        "Chapter 4 - Instructional Wisdom (Proverbs, Song of Solomon)",
        [
            reading("Chapter 4", "Read chapter 4 of " + book + "."),
            video("Proverbs", "AzmYV8GNAIM"),
            article("Proverbs in Their Place", "Read the article named for this chapter: Proverbs in Their Place (Nielson, Gospel Coalition)."),
            video("Song of Songs", "4KC7xE4fgOw"),
            article("Song of Solomon Overview", "Read the article named for this chapter: Song of Solomon Overview (Insight for Living)."),
        ],
        "On pages 38 and 41, write one theme for each book.",
        "c4",
        [
            key("Song of Solomon is read as", "love in monogamous marriage"),
            tf("Proverbs differs from the Torah in format.", True),
            key('"The Preacher"', "Solomon"),
            key("The Hebrew title", "Qoheleth"),
            *match_set([
                ("Job 1-3", "motives"),
                ("Job 4-27", "guilty?"),
                ("Job 28", "wisdom"),
                ("Job 29-31", "innocence claim"),
                ("Job 32-37", "Elihu"),
                ("Job 38:1-42:6", "God's power"),
                ("Job 42:7-17", "restoration"),
            ]),
            key("What sets biblical wisdom apart", "fear of the Lord"),
            tf("Practical wisdom belongs in the marketplace.", True),
            tf("Reflective wisdom ignores the big questions.", False),
            key("Shades of meaning", "All of the Above"),
        ],
    )
    add(
        "Chapter 5 - Understanding and Interpreting the Prophets",
        [
            reading("Chapter 5", "Read chapter 5 of " + book + "."),
            video("Old Testament Prophecy Explained", "Iq1FTzujiZI"),
            article("How the Minor Prophets Help Us Enjoy Jesus", "Read the article named for this chapter: How the Minor Prophets Help Us Enjoy Jesus."),
            article("How to Read the Major Prophets Devotionally", "Read the article named for this chapter: How to Read the Major Prophets Devotionally (McKinley)."),
        ],
        "Write 250-300 words on page 51.",
        "c5",
        [
            tf("Prophecy is always about the future.", False),
            *match_set([
                ("Commandment 1, prophetic charge", "Jeremiah 2:10-11, 13"),
                ("Commandment 2, prophetic charge", "Hosea 8:4, 6"),
                ("Commandment 3, prophetic charge", "Jeremiah 5:12; Amos 5:21, 23-24"),
                ("Commandment 4, prophetic charge", "Jeremiah 17:24; Amos 8:5"),
                ("Commandment 5, prophetic charge", "Ezekiel 22:7; Micah 7:5-6"),
                ("Commandment 6, prophetic charge", "Habakkuk 1:2-4"),
                ("Commandment 7, prophetic charge", "Jeremiah 5:7-8; Amos 2:7"),
                ("Commandment 8, prophetic charge", "Isaiah 1:23; 10:1-2"),
                ("Commandment 9, prophetic charge", "Jeremiah 9:3-6; Hosea 10:4"),
                ("Commandment 10, prophetic charge", "Isaiah 56:11; Amos 4:1; 8:4-6"),
            ]),
            key("Which of these is not a title for a prophet", "All are titles"),
            key("The key identifier of a prophet", "God filled them with His Spirit and spoke through them"),
            tf("Women served as prophets.", True),
        ],
        1250,
    )
    add(
        "Chapter 6 - Early Prophets from Israel (Hosea, Amos, Jonah)",
        [
            reading("Chapter 6", "Read chapter 6 of " + book + "."),
            video("Hosea", "kE6SZ1ogOVU"),
            article("Summary of Hosea", "Read the article named for this chapter: Summary of Hosea."),
            video("Amos", "mGgWaPGpGz4"),
            article("Minor Prophets: Amos", "Read the article named for this chapter: Minor Prophets: Amos (John Ahn)."),
            video("Jonah", "dLIabZc0O4c"),
            article("Was Jonah Truly Swallowed by a Whale?", "Read the article named for this chapter: Was Jonah Truly Swallowed by a Whale?"),
        ],
        "Answer the chapter questions on pages 55, 58, and 61.",
        "c6",
        [
            key("The three charges", "no knowledge of the Lord, no covenant love, and no truth"),
            key("Hosea's wife", "Gomer"),
            tf("Amos was formally trained.", False),
            key("The city in Jonah", "Nineveh"),
            key("The conqueror in 722 BC", "Assyria"),
        ],
    )
    add(
        "Chapter 7 - Early Prophets from Judah (Isaiah, Micah)",
        [
            reading("Chapter 7", "Read chapter 7 of " + book + "."),
            video("Isaiah 1-39", "d0A6Uchb1F8"),
            video("Isaiah 40-66", "_TzdEPuqgQg"),
            article("Summary of Isaiah", "Read the article named for this chapter: Summary of Isaiah."),
            video("Micah", "MFEUEcylwLc"),
            article("Summary of Micah", "Read the article named for this chapter: Summary of Micah."),
        ],
        "Answer the chapter questions on pages 66 and 72.",
        "c7",
        [
            key("The key term", "Servant"),
            *match_set([
                ("Isaiah 1-6", "Isaiah 1-6"),
                ("Isaiah 7-12", "Isaiah 7-12"),
                ("Isaiah 13-27", "Isaiah 13-27"),
                ("Isaiah 28-39", "Isaiah 28-39"),
                ("Isaiah 40-48", "Isaiah 40-48"),
                ("Isaiah 49-55", "Isaiah 49-55"),
                ("Isaiah 56-66", "Isaiah 56-66"),
            ]),
            key("The son of Hezekiah", "Manasseh"),
            order_q("Order Micah's message", ["power", "new leadership", "people must come to God"]),
            *match_set([
                ("Micah", "750-700 BC"),
                ("Isaiah", "740-680 BC"),
            ]),
        ],
    )
    # The Isaiah section match is tautological. The extract lists the sections as the match key.
    # Keep it because those section ranges are the source key.
    add(
        "Chapter 8 - Late Pre-Exilic Prophets (Joel, Nahum, Habakkuk, Zephaniah)",
        [
            reading("Chapter 8", "Read chapter 8 of " + book + "."),
            video("Joel", "zQLazbgz90c"),
            article("This is That Spoken by the Prophet Joel", "Read the article named for this chapter: This is That Spoken by the Prophet Joel."),
            video("Nahum", "Y30DanA5EhU"),
            article("Nahum Overview", "Read the article named for this chapter: Nahum Overview (Insight for Living)."),
            video("Habakkuk", "OPMaRqGJPUU"),
            article("Habakkuk", "Read the article named for this chapter: Habakkuk (Insight for Living)."),
            video("Zephaniah", "oFZknKPNvz8"),
            article("Summary of Zephaniah", "Read the article named for this chapter: Summary of Zephaniah."),
        ],
        "On pages 78, 80, 82, and 84, write 100-150 words for each book.",
        "c8",
        [
            tf("Joel does not balance judgment with hope.", False),
            *match_set([
                ("Joel 1:1-2:17", "Joel 1:1-2:17"),
                ("Joel 2:18-32", "Joel 2:18-32"),
                ("Joel 3:1-17", "Joel 3:1-17"),
                ("Joel 3:18-21", "Joel 3:18-21"),
            ]),
            tf("Habakkuk is a prophetic Job.", True),
            key("Zephaniah's theme", "Day of the Lord"),
            key("Nahum's name means", "Comfort"),
        ],
        2000,
    )
    add(
        "Chapter 9 - Late Pre-Exilic Prophets (Jeremiah, Lamentations, Obadiah)",
        [
            reading("Chapter 9", "Read chapter 9 of " + book + "."),
            video("Jeremiah", "RSK36cHbrk0"),
            video("The Bible Explained: Jeremiah", "TVdLahnSY3o"),
            video("Lamentations", "p8GDFPdaQZQ"),
            article("Summary of Lamentations", "Read the article named for this chapter: Summary of Lamentations."),
            video("Obadiah", "i4ogCrEoG5s"),
            article("Obadiah Overview", "Read the article named for this chapter: Obadiah Overview (Insight for Living)."),
        ],
        "Answer the chapter questions on pages 90-94.",
        "c9",
        [
            key("The nation in Obadiah", "Edom"),
            order_q("Order Lamentations", ["grief", "day of anger", "prayer", "siege", "plea for restoration"]),
            key("The power behind Judah's fall", "God's"),
            key("Jeremiah 30-33 is called", "the book of comfort"),
            *match_set([
                ("Jeremiah 1-20", "Jeremiah 1-20"),
                ("Jeremiah 21-29", "Jeremiah 21-29"),
                ("Jeremiah 30-33", "Jeremiah 30-33"),
                ("Jeremiah 34-45", "Jeremiah 34-45"),
                ("Jeremiah 40-45", "Jeremiah 40-45"),
                ("Jeremiah 46-51", "Jeremiah 46-51"),
                ("Jeremiah 52", "Jeremiah 52"),
            ]),
        ],
    )
    add(
        "Chapter 10 - Exilic Prophet (Ezekiel)",
        [
            reading("Chapter 10", "Read chapter 10 of " + book + "."),
            video("Ezekiel 1-33", "R-CIPu1nko8"),
            video("Ezekiel 34-48", "SDeCWW_Bnyw"),
            video("The Bible Explained: Ezekiel", "EfIJsnuzHCk"),
            article("Why Study Ezekiel?", "Read the article named for this chapter: Why Study Ezekiel? (Lawrence)."),
            article("Summary of Ezekiel", "Read the article named for this chapter: Summary of Ezekiel."),
        ],
        "Write 250-300 words on page 101.",
        "c10",
        min_chars=1250,
    )
    add(
        "Chapter 11 - Exilic Prophet (Daniel)",
        [
            reading("Chapter 11", "Read chapter 11 of " + book + "."),
            video("Daniel", "9cSC9uobtPM"),
            video("The Bible Explained: Daniel", "xtrK2GnZyVg"),
            article("Daniel in the Critics' Den", "Read the article named for this chapter: Daniel in the Critics' Den."),
            article("Daniel Overview", "Read the article named for this chapter: Daniel Overview (Insight for Living)."),
        ],
        "Write 250-300 words on page 108.",
        "c11",
        [
            order_q("Order Daniel", ["wisdom in Babylon", "kingdoms destroyed", "furnace", "rules over kings", "Babylon ends", "lions"]),
            key("The languages of Daniel", "Hebrew and Aramaic"),
            tf("New Testament writers were unfamiliar with Ezekiel.", False),
            *match_set([
                ("Ezekiel 1-3", "Ezekiel 1-3"),
                ("Ezekiel 4-24", "Ezekiel 4-24"),
                ("Ezekiel 25-32", "Ezekiel 25-32"),
                ("Ezekiel 33-48", "Ezekiel 33-48"),
            ]),
            key("How many years into the exile", "5"),
        ],
        1250,
    )
    add(
        "Chapter 12 - Post-Exilic Prophets (Haggai, Zechariah, Malachi)",
        [
            reading("Chapter 12", "Read chapter 12 of " + book + "."),
            article("Destruction and Reconstruction of the Temple", "Read the article named for this chapter: Destruction and Reconstruction of the Temple (Eskenazi)."),
            video("Haggai", "juPvv_xcX-U"),
            article("Summary of Haggai", "Read the article named for this chapter: Summary of Haggai."),
            video("Zechariah", "_106IfO6Kc0"),
            article("Zechariah Overview", "Read the article named for this chapter: Zechariah Overview (Insight for Living)."),
            video("Malachi", "HPGShWZ4Jvk"),
            article("Summary of Malachi", "Read the article named for this chapter: Summary of Malachi."),
            article("Post-Exilic Prophets", "Read the article named for this chapter: Post-Exilic Prophets: Unfolding of Biblical Eschatology."),
        ],
        "Answer the chapter questions on pages 111-117. This chapter has no quiz.",
        "c12",
    )
    chs.append(chapter("Final Project", [
        reflect(cid, "final", "Final Project", "Write a 350-500 word essay on new learnings, a moment that stood out, your favorite section, and how you will apply it.", 1750),
    ]))
    return shell(cid, "E102", "Old Testament Survey Pt 2", "Old Testament Survey 2", chs, "This course surveys Old Testament writings from Job to Malachi. The textbook is " + book + " (pcg.org/resources).")


def e103():
    cid = "nt-survey"
    book = "New Testament Survey by Walter M. Dunetti and the Evangelical Training Association"
    chs = []

    def add(title, steps, prompt, key_name, questions):
        chs.append(chapter(title, steps + [
            reflect(cid, key_name, title + " Reflection", prompt),
            quiz(cid, key_name, title + " Quiz", questions),
        ]))

    add(
        "Chapter 1 - Intro and Background",
        [
            reading("Chapter 1", "Read chapter 1 of " + book + "."),
            video("Overview: New Testament", "Q0BrP8bqj0c"),
            video("New Testament Introduction", "8qgxSUA3cKM"),
            article("New Testament Introduction Notes", "This chapter includes the notes named New Testament Introduction Notes."),
            video("Intertestamental Period", "38cZayuBr4o"),
            article("Intertestamental Period Notes", "This chapter includes the notes named Intertestamental Period Notes."),
        ],
        "Answer questions 3, 4, 5, 6, and 8 on pages 11-12.",
        "c1",
        [
            key("Last book in the New Testament", "Revelation"),
            key("Books named together in this test", "Hebrews, James, and 1 Peter"),
            key("A person named in this test", "James"),
            key("An institution named in this test", "Synagogue"),
            key("A translation named in this test", "Septuagint"),
            both("What this test joins", "Monotheism", "The law of God"),
            key("A verse named in this test", "Galatians 4:4"),
            *match_set([
                ("Matthew", "King of the Jews"),
                ("Mark", "Servant of the Lord"),
                ("Luke", "Son of Man"),
                ("John", "Son of God"),
            ]),
            *match_set([
                ("Pharisees", "Old Testament teachers"),
                ("Sadducees", "political and priestly leaders of the Sanhedrin"),
                ("Alexander the Great", "united the world through Greek"),
                ("Caesar Augustus", "emperor at Christ's birth"),
                ("Herod the Great", "Roman-appointed King of the Jews"),
            ]),
        ],
    )
    add(
        "Chapter 2 - The Gospels",
        [
            reading("Chapter 2", "Read chapter 2 of " + book + "."),
            article("What Are the Synoptic Gospels?", "Read the article named for this chapter: What Are the Synoptic Gospels? (Mark Strauss)."),
            video("Matthew 1-13", "3Dv4-n6OYGI"),
            video("Matthew 14-28", "GGCF3OPWN14"),
            video("Mark", "HGHqu9-DtXk"),
            video("Luke 1-9", "XIb_dCIxzr0"),
            video("Luke 10-24", "26z_KhwNdD8"),
        ],
        "Answer questions 1, 4, 5, 7, and 8 on pages 18-19.",
        "c2",
        [
            key("A Gospel named in this test", "Mark"),
            key("A definition keyed in this test", "A story or situation in the human realm"),
            key("A people named in this test", "The Greeks"),
            key("Luke's vocation in this test", "Physician"),
            key("A word keyed in this test", "Euthos"),
            tf("The Gospel in this test is addressed primarily to Roman readers.", False),
            key("The name for these Gospels", "Synoptic Gospels"),
            *match_set([
                ("Baptism", "Matthew 3, Mark 1, Luke 3"),
                ("Temptation", "Matthew 4, Mark 1, Luke 4"),
                ("Transfiguration", "Matthew 17, Mark 9, Luke 9"),
                ("Trial, death, and burial", "Matthew 26-27, Mark 14-15, Luke 22-23"),
                ("Resurrection", "Matthew 28, Mark 16, Luke 24"),
            ]),
            order_q("Order the teaching blocks", ["Sermon on the Mount", "Commission to the Twelve", "Parables of the Kingdom", "Meaning of Greatness and Forgiveness", "Olivet Discourse"]),
        ],
    )
    add(
        "Chapter 3 - The Gospel of John",
        [
            reading("Chapter 3", "Read chapter 3 of " + book + "."),
            article("The Gospel in John", "Read the article named for this chapter: The Gospel in John."),
            video("John 1-12", "G-2e9mMf7E8"),
            video("John 13-21", "RUfh_wOsauk"),
            article("Jesus' I Am Statements", "Read the article named for this chapter: Jesus' I Am Statements."),
        ],
        "Answer questions 1-5 on page 25.",
        "c3",
        [
            key("The discourse named in this test", "Upper Room Discourse"),
            key("A Gospel named in this test", "Matthew"),
            key("Words named together", "Signs, Believe, and Life"),
            *match_set([
                ("I am the bread of life", "John 6:35"),
                ("I am the light", "John 8:12 and 9:5"),
                ("I am the door", "John 10:7 and 9"),
                ("I am the good shepherd", "John 10:11"),
                ("I am the resurrection", "John 11:25"),
                ("I am the way, the truth, and the life", "John 14:6"),
                ("I am the vine", "John 15:1"),
            ]),
            *match_set([
                ("Wine", "quality"),
                ("Nobleman's son", "distance"),
                ("Impotent man", "time"),
                ("Five thousand fed", "quantity"),
                ("Walking on water", "natural law"),
                ("Blind man", "helplessness"),
                ("Lazarus", "death"),
            ]),
        ],
    )
    add(
        "Chapter 4 - Acts",
        [
            reading("Chapter 4", "Read chapter 4 of " + book + "."),
            video("Overview of Acts", "o1MMvKxUmrk"),
            article("Overview of Acts Notes", "This chapter includes the notes named Overview of Acts Notes."),
            video("Acts 1-12", "CGbNw855ksw"),
            video("Acts 13-28", "Z-17KxpjL0Q"),
            article("The Mission of the Church", "Read the article named for this chapter: The Mission of the Church."),
        ],
        "Answer questions 1, 2, 3, 4, and 7 on page 32.",
        "c4",
        [
            key("A keyed answer in this test", "All of the Above"),
            tf("One statement in this chapter test is false.", True),
            key("A person named in this test", "Philip"),
            key("A line named in this test", "The spirit of unity"),
            key("The two people named together", "Peter and Paul"),
            tf("One statement in this chapter test is true.", True),
            key("The subject named in this test", "Person and work of the Holy Spirit"),
            key("The span of years named in this test", "60-65 years"),
            key("The person the book addresses", "Theophilus"),
            *match_set([
                ("First journey", "Galatia"),
                ("Second journey", "Macedonia"),
                ("Third journey", "Asia"),
            ]),
        ],
    )
    add(
        "Chapter 5 - Paul",
        [
            reading("Chapter 5", "Read chapter 5 of " + book + "."),
            video("Paul and His Letters", "bdn82wvzLXc"),
            article("Paul and His Letters Notes", "This chapter includes the notes for Paul and His Letters."),
            video("1 Thessalonians", "No7Nq6IX23c"),
            video("2 Thessalonians", "kbPBDKOn1cc"),
        ],
        "Answer questions 3, 4, 6, 7, and 9 on pages 39-40.",
        "c5",
        [
            key("The theme named in this test", "Return, the day of the Lord"),
            key("A region named in this test", "Macedonia"),
            key("A city named in this test", "Syrian Antioch"),
            key("A keyed answer in this test", "All of the Above"),
            *match_set([
                ("Eschatological letters", "1-2 Thessalonians"),
                ("Soteriological letters", "1-2 Corinthians, Galatians, Romans"),
                ("Christological letters", "Colossians, Philemon, Ephesians, Philippians"),
                ("Ecclesiological letters", "1-2 Timothy, Titus"),
            ]),
        ],
    )
    add(
        "Chapter 6 - Paul and Corinth",
        [
            reading("Chapter 6", "Read chapter 6 of " + book + "."),
            video("1 Corinthians", "yiHf8klCCc4"),
            video("2 Corinthians", "3lfPK2vfC54"),
        ],
        "Answer questions 2, 3, 4, 6, and 7 on page 45.",
        "c6",
        [
            tf("One statement in this chapter test is true.", True),
            key("A doctrine named in this test", "Resurrection of the dead"),
            key("A keyed answer in this test", "All of the Above"),
            key("A span of time named in this test", "18 months"),
            key("A word named in this test", "Salvation"),
        ],
    )
    add(
        "Chapter 7 - Galatians and Romans",
        [
            reading("Chapter 7", "Read chapter 7 of " + book + "."),
            video("Galatians", "vmx4UjRFp0M"),
            video("Romans 1-4", "ej_6dVdJSIU"),
            video("Romans 5-16", "0SVTl4Xa5fY"),
        ],
        "Answer questions 1, 3, 4, 6, and 8 on page 50.",
        "c7",
        [
            tf("One statement in this chapter test is false.", True),
            tf("One statement in this chapter test is true.", True),
            key("The doctrine named in this test", "Justification by Faith"),
            *match_set([
                ("Autobiographical section of Galatians", "the gospel revealed"),
                ("Doctrinal section of Galatians", "the gospel prophesied"),
                ("Practical section of Galatians", "the gospel applied"),
            ]),
        ],
    )
    add(
        "Chapter 8 - Prison Letters",
        [
            reading("Chapter 8", "Read chapter 8 of " + book + "."),
            video("Prison Letters", "vGT_D2CRQI8"),
            article("Prison Letters Notes", "This chapter includes the notes for the Prison Letters."),
            video("Ephesians", "Y71r-T98E2Q"),
            video("Philippians", "oE9qqW1-BkU"),
            video("Colossians", "pXTXlDxQsvc"),
            video("Philemon", "aW9Q3Jt6Yvk"),
        ],
        "Answer questions 1, 2, 6, 7, and 8 on page 59.",
        "c8",
        [
            key("The theme named in this test", "Incarnation and exaltation of Christ"),
            key("A letter named in this test", "Philemon"),
            key("A keyed answer in this test", "All of the Above"),
            key("The name for these letters", "Prison Epistles"),
            order_q("Order Ephesians", ["election, predestination, and purpose", "Jew and Gentile share an inheritance", "walking", "husband and wife", "warfare"]),
        ],
    )
    add(
        "Chapter 9 - Pastoral Letters",
        [
            reading("Chapter 9", "Read chapter 9 of " + book + "."),
            video("Pastoral Letters", "5X39Cb_N3rQ"),
            article("Pastoral Letters Notes", "This chapter includes the notes for the Pastoral Letters."),
            video("1 Timothy", "7RoqnGcEjcs"),
            video("2 Timothy", "urlvnxCaL00"),
            video("Titus", "PUEYCVXJM3k"),
        ],
        "Answer questions 1, 4, 5, 6, and 9 on pages 65-66.",
        "c9",
        [
            key("The theme named in this test", "Sound doctrine"),
            key("Timothy's responsibilities in this test", "personal and pastoral responsibilities"),
            key("A city named in this test", "Lystra"),
            *match_set([
                ("Child", "strong"),
                ("Soldier", "hardship"),
                ("Athlete", "obey the rules"),
                ("Farmer", "labor"),
                ("Workman", "rightly handling the Word"),
                ("Vessel", "honorable"),
                ("Servant", "gentle"),
            ]),
            order_q("Order the pastoral duties", ["prayer life", "organization", "administration"]),
        ],
    )
    add(
        "Chapter 10 - General Letters",
        [
            reading("Chapter 10", "Read chapter 10 of " + book + "."),
            article("General Epistles", "Read the article named for this chapter: General Epistles."),
            video("Hebrews", "1fNWTZZwgbs"),
            video("James", "qn-hLHWwRYY"),
            video("1 Peter", "WhP7AZQlzCg"),
        ],
        "Answer questions 2, 4, 6, 7, and 9 on page 74.",
        "c10",
        [
            key("The aim named in this test", "Encouraging believers to have hope"),
            key("The theme named in this test", "Superiority of Christ and the life of faith"),
            tf("One statement in this chapter test is false.", True),
            key("James is identified as", "James the Lord's brother"),
            *match_set([
                ("James", "trials in the church"),
                ("Hebrews", "press forward"),
                ("1 Peter", "suffering under Nero"),
            ]),
        ],
    )
    add(
        "Chapter 11 - General Letters Continued",
        [
            reading("Chapter 11", "Read chapter 11 of " + book + "."),
            video("2 Peter", "wWLv_ITyKYc"),
            video("1-3 John", "l3QkE6nKylM"),
            video("Jude", "6UoCmakZmys"),
            article("7 Traits of False Teachers", "Read the article named for this chapter: 7 Traits of False Teachers."),
        ],
        "Answer questions 1, 4, 6, 8, and 9 on page 83.",
        "c11",
        [
            tf("One statement in this chapter test is true.", True),
            key("What they believed about Christ", "They believed Christ was fully a real human"),
            key("A keyed answer in this test", "All of the Above"),
            key("The teaching named in this test", "Gnosticism"),
            order_q("Order 2 Peter", ["heed the Word given by the Spirit", "false teachers' certain judgment", "the second coming as vindication", "be diligent and be found in peace"]),
        ],
    )
    add(
        "Chapter 12 - Revelation",
        [
            reading("Chapter 12", "Read chapter 12 of " + book + "."),
            video("Revelation 1-11", "5nvVVcYD-0w"),
            video("Revelation 12-22", "QpnIrbq2bKo"),
            video("Background and Application", "kStkv0QuDZ4"),
            article("Revelation Notes", "This chapter includes the notes for Revelation."),
        ],
        "Answer questions 2, 3, 5, 7, and 8 on page 89.",
        "c12",
        [
            tf("One statement in this chapter test is true.", True),
            key("The kind of writing named in this test", "Apocalyptic"),
            *match_set([
                ("Son of Man", "the Lord amidst the churches"),
                ("Throne and Lamb", "the Lamb and the wrath of God"),
                ("Woman and beast", "King of Kings"),
                ("New Jerusalem", "the bridegroom with the bride"),
            ]),
            *match_set([
                ("Patmos", "Son of Man"),
                ("Heaven", "throne and Lamb"),
                ("Wilderness", "woman and beast"),
                ("Mountain", "New Jerusalem"),
            ]),
            *match_set([
                ("Preterist", "first-century fulfilled"),
                ("Historicist", "church and world history"),
                ("Futurist", "mostly future"),
                ("Idealist", "spiritual, not historical"),
            ]),
        ],
    )
    chs.append(chapter("Final Project", [
        reflect(cid, "final", "Final Project", "Write a 350-500 word essay on new learnings, a moment that stood out, your favorite section, and how you will apply it.", 1750),
    ]))
    return shell(cid, "E103", "New Testament Survey", "New Testament Survey", chs, "This course explores the New Testament. The textbook is " + book + " (pcg.org/product/new-testament-survey).")


def e104():
    cid = "basic-bible-truth"
    book = "Basic Bible Truth by Aaron Wilson"
    chs = []

    def add(title, steps, prompt, key_name, questions):
        chs.append(chapter(title, steps + [
            reflect(cid, key_name, title + " Reflection", prompt),
            quiz(cid, key_name, title + " Quiz", questions),
        ]))

    add("Unit One - God", [
        reading("Chapter 1 - God", "Read chapter 1 of " + book + "."),
        video("Who is God?", "Djn_etbdw7g"),
        video("How God Reveals Himself", "kuu0oTn2g7A"),
        video("The Doctrine of God", "2OhezC8u4UI"),
        video("What is God Like?", "wLDtzv6VBGg"),
        article("What Is the Doctrine of the Trinity?", "Read the article named for this chapter: one God in three Persons."),
    ], "Answer the odd-numbered review questions for this chapter.", "u1", [
        *match_set([
            ("Rapha", "heals"), ("Nissi", "banner"), ("Shalom", "peace"), ("Tsidkenu", "righteousness"),
            ("Jireh", "provides"), ("El Elyon", "Most High"), ("El Shaddai", "sufficient"),
        ]),
        *match_set([
            ("Omnipotent", "all powerful"), ("Omnipresent", "everywhere"),
            ("Omniscient", "knows everything"), ("Sovereign", "never abdicates"),
        ]),
        order_q("Order the evidences of God's existence", ["Creation", "Nature", "Miracles", "Prophecies", "Man's Need"]),
        tf("Each method of revelation heightens our understanding of God.", True),
        key("The two divisions of the Law", "Moral Law and Civil Law"),
        order_q("Order the steps of revelation", ["Personal Encounters", "Covenant and Law", "Prophets", "Scriptures", "Jesus Christ"]),
    ])
    add("Unit Two - The Bible", [
        reading("Chapter 2 - The Bible", "Read chapter 2 of " + book + "."),
        video("Is All Scripture Really God-Breathed", "gkLRXMyFot0"),
        video("Historically Reliable", "KmA6kOWwfWI"),
        video("History of Bible Translation", "rb6ceumPOh4"),
        article("The Biblical Canon", "Read the article named for this chapter: The Biblical Canon."),
    ], "Answer the even-numbered review questions for this chapter.", "u2", [
        key("Proofs of inspiration", "All of the Above"),
        tf("Inspiration means God-breathed.", True),
        key("Old Testament history writings", "Writings of Moses, Joshua, and Judges"),
        key("The New Testament canon council", "Council of Hippo"),
        key("The New Testament was written in", "Greek"),
        key("The Old Testament was written in", "Hebrew"),
        key("The writings of Moses are also called", "Pentateuch, the Law, and the Five Books"),
        key("The number of authors", "40"),
        key("Bible comes from the Greek word", "Biblos"),
        order_q("Order the New Testament divisions", ["Gospels", "History", "Pauline Epistles", "General Epistles", "Prophecy"]),
    ])
    add("Unit Three - Man", [
        reading("Chapter 3 - Man", "Read chapter 3 of " + book + "."),
        video("Doctrine of Humanity", "mC8tKu1wRgk"),
        video("Image Bearer", "yp-Ku-_ekAY"),
        video("Find My Purpose", "NUxeLTWI7oo"),
        article("What is the Fall of Man?", "Read the article named for this chapter: What is the Fall of Man? (Genesis 1-3)."),
        article("What Was the Effect of the Fall on Humanity?", "Read the article named for this chapter. Adam is the representative, and the result is death."),
    ], "Answer review questions 1, 3, 4, 5, and 6.", "u3", [
        key("Humanity continues in this until the age ends", "Spiritual Conflict"),
        tf("The answer is in God's provision, not man's will.", True),
        key("The passage on the dual nature of man", "Romans 7"),
        tf("The fall did not mar God's image.", False),
        key("What is true of man's creation", "All of the Above"),
    ])
    add("Unit Four - Sin", [
        reading("Chapter 4 - Sin", "Read chapter 4 of " + book + "."),
        video("What is Sin?", "ut0StLJU4jk"),
        video("Doctrine of Sin", "E5KvKGZBCZE"),
        article("The Truth About Sin", "Read the article named for this chapter. Hamartiology is the study of sin."),
    ], "Answer review questions 2, 4, 5, 8, and 9.", "u4", [
        *match_set([
            ("Psychological approach", "no control"),
            ("Humanistic approach", "society to blame"),
            ("Universalism", "human frailty"),
        ]),
        *match_set([
            ("Inherited guilt", "stains before choice"),
            ("Earned guilt", "even the careful sin"),
        ]),
        *match_set([
            ("Commission", "doing the forbidden"),
            ("Omission", "not doing what we should"),
        ]),
        tf("God is not measured by human standards.", True),
        key("Justification rests on", "Faith and fact"),
        key("Effects of sin", "All of the Above"),
        key("Nature of sin", "All of the Above"),
        key("Every sin is", "Disobedience toward God"),
        tf("Temptation does not promise fulfillment.", False),
        key("Satan's appeal to Eve", "Her desire to be like God"),
    ])
    add("Unit Five - Jesus Christ", [
        reading("Chapter 5 - Jesus Christ", "Read chapter 5 of " + book + "."),
        video("Who is Jesus Christ?", "HV9EuMMAMyk"),
        article("The Work of Christ", "Read the article named for this chapter: the Christ of the Cross, Galatians 6:14."),
        video("Proofs of the Resurrection", "RzNREgNC11k"),
        article("Four Reasons Jesus' Ascension Matters", "Read the article named for this chapter: Four Reasons Jesus' Ascension Matters (Ed Stetzer)."),
    ], "Answer review questions 1, 3, 4, 5, and 7.", "u5", [
        *match_set([
            ("Christian Science", "Divine Idea"),
            ("Mormonism", "the Father caused conception"),
            ("Jehovah's Witnesses", "Spirit Creature"),
            ("Modernists", "martyr only"),
        ]),
        *match_set([
            ("Prophet", "reveals the message"),
            ("Priest", "intermediary"),
            ("King", "mediates between men"),
        ]),
        *match_set([
            ("Betrayed by a friend", "Psalm 41:9"),
            ("Thirty pieces of silver", "Zechariah 11:12"),
            ("False witnesses", "Psalm 27:12"),
            ("Silent", "Isaiah 53:7"),
            ("Crucified with sinners", "Isaiah 53:12"),
            ("Hands and feet pierced", "Psalm 22:16"),
            ("Side pierced", "Zechariah 12:10"),
            ("Lots cast for his clothes", "Psalm 22:18"),
            ("No bones broken", "Psalm 34:20"),
            ("Buried with the wealthy", "Isaiah 53:9"),
        ]),
        tf("The kingdom is earthly.", False),
        tf("The resurrection confirmed his identity and authority.", True),
        key("The title for identification with humanity", "Son of Man"),
        tf("He is fully God and only partially human.", False),
        key("What is not evidence of the divine nature", "Practice of silence and solitude"),
        key("Son-of-God claims", "Matthew 11:27, John 17:5, and John 3:16"),
        tf("John teaches pre-existence and creation.", True),
    ])
    add("Unit Six - Salvation", [
        reading("Chapter 6 - Salvation", "Read chapter 6 of " + book + "."),
        video("What is Salvation?", "JcwwAx5OSwk"),
        video("Doctrine of Salvation", "kr72KrMIyR0"),
        article("Saved by Grace Through Faith?", "Read the article named for this chapter: Ephesians 2:8-9."),
    ], "Answer review questions 1, 3, 5, 7, and 10.", "u6", [
        *match_set([
            ("Spiritism", "atonement immoral"),
            ("Christian Science", "blood has no power"),
            ("Jehovah's Witnesses", "no guarantee of eternal life"),
            ("Roman Catholicism", "faith in the church"),
        ]),
        *match_set([
            ("Calvinism", "limited atonement, irresistible grace, perseverance"),
            ("Arminianism", "grace enables cooperation"),
        ]),
        *match_set([
            ("Regeneration", "create anew"),
            ("Justification", "sins removed for good"),
        ]),
        *match_set([
            ("Conversion", "ask forgiveness"),
            ("Continuation", "walk in obedience"),
            ("Consummation", "finishing the race"),
        ]),
        tf("One failure means a person is backslidden.", False),
        tf("The cross became an object of glory.", True),
        key("The redemption-price cry", "It is Finished"),
        key("The high priest is of the order of", "Melchizedec"),
        key("Sacrifices for the whole nation", "Day of Atonement"),
        key("The central theme of the covenants", "Blood"),
    ])
    add("Unit Seven - Holiness", [
        reading("Chapter 7 - Holiness", "Read chapter 7 of " + book + "."),
        video("Holiness", "l9vn5UvsHvM"),
        video("John Wesley on Holiness and Grace", "EBWNsSMtou4"),
        article("What is holiness according to the Bible?", "Read the article named for this chapter. Holiness is to be set apart. 1 Peter 1:16."),
    ], "Answer review questions 2, 3, 6, 9, and 10.", "u7", [
        order_q("Order the priorities", ["Accept Christ", "spiritual growth", "hunger for spiritual things", "become like Jesus", "identify with believers", "fulfill the commission"]),
        *match_set([
            ("Positional holiness", "relationship to God"),
            ("Personal holiness", "responsibility to God and others"),
        ]),
        key("The Spirit's role", "All of the Above"),
        tf("Body, soul, and spirit are involved.", True),
        both("What is true about holiness", "attainable", "help is available"),
        key("New Testament aspects", "Separation and purity"),
        key("Sanctification", "All of the Above"),
        tf("Holiness needs a standard.", True),
    ])
    add("Unit Eight - Holy Spirit", [
        reading("Chapter 8 - Holy Spirit", "Read chapter 8 of " + book + "."),
        video("Holy Spirit Session 1", "Mx75BWF6n2U"),
        video("Holy Spirit Session 2", "UU0ikWup9xU"),
        article("Five Truths About the Holy Spirit", "Read the article named for this chapter: Five Truths About the Holy Spirit (Alistair Begg)."),
        video("Baptism in the Holy Spirit", "XPlYA-10oC0"),
        video("Filled With the Holy Spirit", "waJRjrmFoz0"),
        article("Descent of the Dove and the Meaning of Pentecost", "Read the article named for this chapter: Descent of the Dove and the Meaning of Pentecost (Dale Coulter)."),
    ], "Answer all 10 review questions for this chapter.", "u8", [
        *match_set([
            ("Unbeliever's sins against the Spirit", "despise, resist, blaspheme"),
            ("Believer's sins against the Spirit", "lie, quench, grieve"),
        ]),
        *match_set([
            ("Information gifts", "knowledge, wisdom, discerning"),
            ("Communication gifts", "tongues, interpretation, prophecy"),
            ("Intervention gifts", "faith, miracles, healing"),
        ]),
        key("Tongues as initial evidence", "Acts 2:4"),
        key("Paraclete", "All of the Above"),
        key("Pentecost is also called", "Feast of Weeks"),
        tf("The Spirit's regenerative work is true.", True),
        key("The creed named in this test", "Nicene Creed"),
        tf("The Spirit is not fully divine.", False),
        key("Who was anointed in the Old Testament", "All of the Above"),
        key("The Spirit in creation", "Genesis 1"),
    ])
    add("Unit Nine - Ordinances", [
        reading("Chapter 9 - Ordinances", "Read chapter 9 of " + book + "."),
        video("Sacraments and Ordinances", "nJDwMwtHZYA"),
        article("The Lord's Supper", "Read the article named for this chapter: The Lord's Supper."),
        video("Is Baptism Necessary for Salvation", "75UDydZly6k"),
        article("Significance of Water Baptism", "Read the article named for this chapter: Significance of Water Baptism."),
        article("Biblical Definition of Marriage", "Read the article named for this chapter: Biblical Definition of Marriage."),
    ], "Answer review questions 2, 4, 5, 7, 8, and 10.", "u9", [
        order_q("Order the marriage patterns", ["Unity", "Relationships", "Sanctity"]),
        *match_set([
            ("Catholic view", "Transubstantiation"),
            ("Lutheran view", "Consubstantiation"),
        ]),
        tf("Marriage makes the two one.", True),
        key("Purpose of the Supper", "All of the Above"),
        tf("The early church did not understand the bread and the cup.", False),
        key("The feast the Supper is rooted in", "Passover"),
        key("The baptism formula verse", "Matthew 28:19"),
        tf("Baptism followed conversion.", True),
        both("John's baptism", "repentance", "accepting the kingdom"),
        key("Jewish baptism", "Ceremonial cleansing"),
    ])
    add("Unit Ten - The Church", [
        reading("Chapter 10 - The Church", "Read chapter 10 of " + book + "."),
        article("What is the Theological Study of Ecclesiology?", "Read the article named for this chapter: What is the Theological Study of Ecclesiology?"),
        video("What is Ecclesiology?", "W9ds87Br2X4"),
        video("Doctrine of the Church", "TY7eShHadq8"),
        article("The Organization of the Church", "Read the article named for this chapter: The Organization of the Church."),
    ], "Answer review questions 1, 3, 4, 5, 7, and 9.", "u10", [
        order_q("Order the worship patterns", ["Worshiping the Lord", "Proclaiming the Word", "Building the Saints", "Evangelizing the World"]),
        order_q("Order the organization history", ["homes and synagogue", "persecutions end and it becomes a state religion", "Episcopal", "Congregational"]),
        *match_set([
            ("Episcopal", "centralized, pastors appointed"),
            ("Congregational", "local choice"),
        ]),
        *match_set([
            ("The Congregation", "covenant body"),
            ("The tabernacle", "center of worship"),
            ("The priesthood", "approach through priests"),
        ]),
        tf("God calls those who can become qualified.", True),
        key("What is not an Ephesians ministry", "Deacons"),
        key("Nurturing ways", "All of the Above"),
        key("What is not a Great Commission text", "Romans 8:28"),
        key("Christ and the Church", "All of the Above"),
        tf("The church began at Pentecost.", True),
    ])
    add("Unit Eleven - The Unseen World", [
        reading("Chapter 11 - The Unseen World", "Read chapter 11 of " + book + "."),
        video("Angels", "0_WNJ_zembs"),
        video("Demons", "4uJ_jQG1wFM"),
        article("Suffering and the Reality of Spiritual Warfare", "Read the article named for this chapter: Ephesians 6:12 and Daniel."),
    ], "Answer review questions 2, 5, 6, 8, and 9.", "u11", [
        *match_set([
            ("Satanism", "Satan will overcome God"),
            ("Spiritism", "talking with the dead"),
            ("Modernism", "Satan is a myth"),
        ]),
        *match_set([
            ("Possession", "from a heart open to Satan"),
            ("Oppression", "influence, not control"),
        ]),
        key("Roles of angels", "All of the Above"),
        tf("Demons are enemies of redemption.", True),
        tf("Egotism was in Lucifer's fall.", True),
        key("The angel hierarchy named in this test", "Archangel, Seraphim, Cherubim"),
        key("What is false about angels", "They belong to the family of God"),
        order_q("Order Satan's work", ["Tempter", "Hinderer", "Accuser", "Liar"]),
    ])
    add("Unit Twelve - Second Coming of Christ", [
        reading("Chapter 12 - Second Coming of Christ", "Read chapter 12 of " + book + "."),
        video("Second Coming Explained", "obw5cTD-XUs"),
        video("Exposing the Antichrist", "qBuN-1VBbek"),
        article("Views of the Millennium", "Read the article named for this chapter: Views of the Millennium."),
        video("What is the Afterlife Like?", "61UQgMoF8Z0"),
    ], "Answer review questions 1, 3, 4, 5, and 8.", "u12", [
        key("The view that the thousand years are not literal", "Amillennialism"),
        key("The view that the thousand years end before Christ comes", "Postmillennialism"),
        tf('The word "rapture" is in the Bible.', False),
        key("The return of Christ", "All of the Above"),
        tf("The Old Testament does not foretell the ascension.", True),
        key("What is not taught about the death of sinners", "Hope"),
        key("The death of believers", "All of the Above"),
        order_q("Order the end-time events", ["Rapture", "Tribulation", "Antichrist", "Armageddon", "Consummation", "Christ's reign"]),
        *match_set([
            ("Post-tribulation", "the church goes through it"),
            ("Mid-tribulation", "a balance of the views"),
            ("Pre-tribulation", "Christ returns before it"),
        ]),
        *match_set([
            ("Rapture", "caught up in the air"),
            ("Return to earth", "establish the Kingdom"),
        ]),
    ])
    add("Unit Thirteen - Judgment", [
        reading("Chapter 13 - Judgment", "Read chapter 13 of " + book + "."),
        video("Final Judgment", "AQteC2x6i_A"),
        article("What is the Judgment Seat of Christ?", "Read the article named for this chapter: What is the Judgment Seat of Christ?"),
        video("What is Hell in a Nutshell?", "FIot0DtBXCs"),
    ], "Answer the odd-numbered review questions for this chapter.", "u13", [
        *match_set([
            ("Universalism", "all saved"),
            ("Temporary punishment", "annihilation"),
        ]),
        *match_set([
            ("Bema", "believers rewarded"),
            ("Judgment of the nations", "start of the millennium"),
            ("Great White Throne", "time separated from eternity"),
            ("Satan's destiny", "final judgment"),
        ]),
        tf("Eternal damnation is unjust.", False),
        tf("Judgment is not eternal.", False),
        key("The new heaven and the new earth", "Revelation 21"),
    ])
    chs.append(chapter("Final Project", [
        article("Final Project", "The final project has three steps."),
        article("Origins of the Nicene Creed", "Read the history article named Origins of the Nicene Creed. It begins in Alexandria in 320 AD."),
        video("The Nicene Creed", "jK2ZWvuZWLY"),
        reflect(cid, "final", "Nicene Creed Essay", "Write a 300-500 word essay on why the Nicene Creed still matters.", 1500),
    ]))
    return shell(cid, "E104", "Basic Bible Truth", "Basic Bible Truth", chs, "This course studies the basic Bible doctrines of the Pentecostal revival: God, the Bible, man, sin, Jesus Christ, salvation, holiness, the Holy Spirit, ordinances, the church, the unseen world, the second coming of Christ, and judgment. The textbook is " + book + ".")

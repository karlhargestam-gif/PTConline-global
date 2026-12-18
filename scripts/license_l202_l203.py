"""L202 Apologetics and L203 Introduction to the Gospels."""

from license_steps import lay, licensed, web
from load_exhorter_courses import article, chapter, reading, reflect, video

def mc(text, options, correct):
    return ("mc", text, options, correct)

def tf(title, prompt, yes, explain=""):
    return ("tf", title, prompt, yes, explain)


def l202():
    cid = "apologetics"
    book = "I Don't Have Enough Faith to Be an Atheist by Norman Geisler and Frank Turek"
    url = "https://www.pcg.org/product/i-dont-have-enough-faith-to-be-an-atheist"
    chapters = []

    def unit(title, steps):
        chapters.append(chapter(title, steps))

    unit("Introduction", [
        article("Introduction",
                "Both evolution and creation start from something that was not observed. Apologetics means a defense. Science is the study of the natural and physical world. Genesis 1:1 is treated here as the most important verse of the Bible. The textbook for this course is " + book + ". " + url),
        video("What Is Apologetics?", "h3veHIBDKRg"),
    ])
    unit("Unit 1 - Does Truth Exist?", [
        reading("Unit 1 - Does Truth Exist?", "Read chapters 1 through 3. The lesson treats truth as something discovered rather than invented, transcultural, and unchanging, and it names three premises of atheism."),
        video("Are There No Objective Truths?", "Dk166EukC_4"),
        reflect(cid, "surge", "SURGE",
                "After reading pages 76 through 83, write out the scientific cosmological principles of SURGE that the book uses to validate creation.", 200),
    ])
    lay(chapters[-1]["activities"], cid, "u1", "Unit 1 Test", [
        mc("What is the most important verse of the Bible in this course?",
           ["John 3:16", "Acts 2:4", "Genesis 1:1", "Matthew 1:1"], "Genesis 1:1"),
        mc("What does apologetics mean?",
           ["Apologizing for what you believe", "A defense", "Searching for answers", "Giving up because you do not have the answer"],
           "A defense"),
        mc("What does science mean in this unit's test?",
           ["A collection of data to show where the world came from", "A philosophical study of nature", "The study of the natural and physical world through observation and experience", "The study of life through evolutionary methods"],
           "The study of the natural and physical world through observation and experience"),
        mc("What is a good answer when someone says nothing is absolute?",
           ["Are you absolutely sure?", "You just do not know what you are talking about.", "Where did you come up with such a foolish idea?", "Let me tell you some things that are absolute."],
           "Are you absolutely sure?"),
    ])
    unit("Unit 2 - Intelligent Design", [
        reading("Unit 2 - Intelligent Design", "Read chapters 4 through 6, including the teleological argument and the secular objections named in the unit."),
        reflect(cid, "anthropic", "Anthropic constants",
                "Give five astonishing constants from pages 98 through 102 that the book says are explained only by a designer, and write your thoughts on each.", 400),
        web("Intelligent Design", "https://www.discovery.org/c/intelligent-design/",
            "Read the article Intelligent Design by Stephen C. Meyer, Not By Chance, National Post, December 1, 2005. An archive of the original page is at https://web.archive.org/web/20060629154945/http://www.canada.com/nationalpost/news/issuesideas/story.html?id=8f7f51f2-a196-4677-9399-46f4f17b5b61"),
        video("Does God Exist: The Design Argument", "yCGadbs4NcQ"),
        article("Atheist Logic", "This unit names the presentation Atheist Logic. The file is not on this page."),
        reflect(cid, "u2scripture", "Scripture Reflection",
                "Write 150 to 200 words on Psalm 19:1, Isaiah 40:25-26, and Romans 1:20-22.", 750),
    ])
    lay(chapters[-1]["activities"], cid, "u2", "Unit 2 Test", [
        mc("What does the teleological argument declare?",
           ["Telescoping the Bible", "The highly complex design of the universe had a designer", "Argue until the claim is embraced", "It is logical to declare truth"],
           "The highly complex design of the universe had a designer"),
        mc("Why is evolution not scientific, in this test?",
           ["It is refuted by most scientists", "Darwin apologized", "Most people do not believe it", "It does not meet the requirements of the definition of science"],
           "It does not meet the requirements of the definition of science"),
        mc("Psalm 19:1 points to what?",
           ["Nature", "The Bible", "Marriage", "The Resurrection"], "Nature"),
        mc("The five astonishing constants declare what?",
           ["God does not change", "Jesus is Lord", "Perfect creation can only be explained by a designer", "The psalms were written by David"],
           "Perfect creation can only be explained by a designer"),
    ])
    unit("Unit 3 - Moral Law", [
        reading("Unit 3 - Moral Law", "Read chapters 7 and 8."),
        article("4 Questions to Ask Every Atheist",
                "Read the blog by Bishop Phil L. Redding. It cites 2 Timothy 2:24-25. The full post is not on this page."),
        video("How Objective Moral Laws Point to God", "tjDa8gRA7TM"),
        reflect(cid, "eight", "8 Reasons for Moral Law", "List the eight reasons for moral law from chapter 7.", 200),
        reflect(cid, "u3scripture", "Scripture Reflection", "Write 150 to 200 words on Romans 2:14-16.", 750),
    ])
    lay(chapters[-1]["activities"], cid, "u3", "Unit 3 Test", [
        mc("What is the greatest argument for God's existence in this test?",
           ["The law of morality", "The Bible", "The love of God", "Churches on every continent"],
           "The law of morality"),
        mc("What is the greatest problem faced by atheists in this test?",
           ["The planets are an illusion", "Crime is increasing", "If there is no God, then justice for many villains will never be served", "Jesus did not live"],
           "If there is no God, then justice for many villains will never be served"),
        mc("What does moral law mean here?",
           ["Nations' laws conform to God's", "There are universal moral laws that are self-evident", "Government accountability", "People become immoral without personal laws"],
           "There are universal moral laws that are self-evident"),
        mc("Why is \"If God commanded child abuse\" a poor argument?",
           ["The laws of nations", "Culture can align", "Child abuse is an illusion", "It is logically impossible for God to go against His nature"],
           "It is logically impossible for God to go against His nature"),
    ])
    unit("Unit 4 - The New Testament and the Person of Jesus", [
        reading("Unit 4", "Read chapters 9 through 11. The lesson names ten non-Christian historians and a quotation from Josephus."),
        video("Is the New Testament Reliable?", "bs4s2i_bWEw"),
        reflect(cid, "writers", "Reasons the New Testament writers told the truth",
                "List at least six reasons we know the New Testament writers told the truth.", 200),
        article("Where Is God?", "Read the blog Where Is God? by Bishop Phil L. Redding. The full post is not on this page."),
        reflect(cid, "u4scripture", "Scripture Reflection", "Write 150 to 200 words on Acts 18:27-28.", 750),
    ])
    lay(chapters[-1]["activities"], cid, "u4", "Unit 4 Quiz", [
        mc("How many non-Christian historians mention Jesus within 150 years?",
           ["Two", "Four", "Six", "Ten"], "Ten"),
        mc("Which document has about ten times the manuscripts of the next?",
           ["Life of Alexander", "The New Testament", "Antiquities of the Jews", "The Iliad"],
           "The New Testament"),
        mc("New Testament writers confirm at least how many historically confirmed people?",
           ["Thirty", "Ten", "Twenty-one", "Seven"], "Thirty"),
        mc("How many years did the disciples spend with Christ?",
           ["One", "Two", "Three", "Thirty-three"], "Three"),
    ])
    unit("Unit 5 - The Resurrection", [
        reading("Unit 5 - The Resurrection", "Read chapters 12 through 14. The lesson includes Lord, liar, or lunatic, and the excluded middle."),
        video("Gary Habermas on the Resurrection", "GcwMuoNmY7M"),
        reflect(cid, "facts", "8 Historical Facts about the Resurrection",
                "Write eight historical facts about the resurrection from Habermas's scholarly survey in chapter 12.", 400),
    ])
    lay(chapters[-1]["activities"], cid, "u5", "Unit 5 Test", [
        mc("In 1 Corinthians 15, if Christ is not risen, our what and what are empty?",
           ["Faith and preaching", "Love and devotion", "Work and grace", "Law and prosperity"],
           "Faith and preaching"),
        mc("What is the swoon theory?",
           ["A look-alike", "The disciples lied", "Jesus was alive when placed in the tomb, then came to the disciples to convince them he had risen", "A swoon form"],
           "Jesus was alive when placed in the tomb, then came to the disciples to convince them he had risen"),
        mc("What is Habermas's minimal-facts argument?",
           ["Do not talk about it", "Use the minimum evidence and stop", "The resurrection is not important", "A person can use a few facts to show the resurrection"],
           "A person can use a few facts to show the resurrection"),
    ])
    unit("Final Assignment", [
        reflect(cid, "final", "Final Assignment",
                "Write 500 to 1000 words summarizing the book. Say what strengthened your faith and what gave you new insight for defending your faith.", 2500),
    ])
    return licensed(cid, "L202", "Apologetics", "I Don't Have Enough Faith to Be an Atheist", chapters,
                    "Believers can be equipped to share the truth of the Bible and of the natural world, with meekness and fear, ready to give a defense for the hope that is in them. The textbook for this course is " + book + ". " + url)


def l203():
    cid = "the-gospels"
    book = "Four Portraits, One Jesus by Mark L. Strauss"
    url = "https://www.pcg.org/product/four-portraits-one-jesus"
    chapters = []

    def unit(title, steps, items, key, quiz_title):
        chapters.append(chapter(title, steps))
        lay(chapters[-1]["activities"], cid, key, quiz_title, items)

    unit("Topic 1 - An Introduction to the Gospels", [
        reading("Topic 1", "Read the lecture notes for topic 1 and chapter 1. The notes file is not on this page."),
        video("Introduction to the Gospels", "xrzq_X1NNaA"),
    ], [
        mc("Who is the intended audience of Matthew?", ["Romans", "Greeks", "Jews", "None of these"], "Jews"),
        mc("Before Jesus, gospel referred to what?", ["An agricultural term", "A military term", "A religious term", "A fishing term"], "A military term"),
        mc("Which Gospel is not Synoptic?", ["Matthew", "Mark", "Luke", "John"], "John"),
        mc("Which statement is not true of the Synoptics?",
           ["They focus on the Kingdom", "They use parables", "They tell of the Galilean ministry", "They include many long conversations between Jesus and others"],
           "They include many long conversations between Jesus and others"),
        mc("What does it mean to read the Gospels horizontally?",
           ["Compare the Gospels to see distinctive theological perspectives", "Find contradictions", "Read while lying down", "Find one unique perspective only"],
           "Compare the Gospels to see distinctive theological perspectives"),
        mc("What does it mean to read vertically?",
           ["Compare the Gospels", "Read to find the unique perspective of the author", "Find a connection with the Father", "Read while standing"],
           "Read to find the unique perspective of the author"),
        mc("What is the genre of the Gospels?", ["Historical narrative", "Poetry", "Prophetic literature", "All of these"], "Historical narrative"),
        mc("What are the three genre headings in this quiz?",
           ["Historical, poetic, narrative", "Poetic, narrative, theology", "Narrative, theology, history", "Theology, history, poetic"],
           "Narrative, theology, history"),
        mc("What do you look for when reading as narrative?",
           ["Plot, characters, and the setting", "Theme, interpretation, and setting", "Theme, characters, and plot", "Interpretation, setting, and theology"],
           "Plot, characters, and the setting"),
        mc("Which statement is false?",
           ["Historical narrative can be motivated by theology", "It is not legitimate to investigate the Gospels as historical narrative", "The four Gospels testify to salvation", "The writers intended historical accuracy"],
           "It is not legitimate to investigate the Gospels as historical narrative"),
    ], "t1", "Quiz 1 - Introduction to the Gospels")

    unit("Topic 2 - The Historical Setting of the Gospels", [
        reading("Topic 2", "Read chapters 4 through 6. The objectives cover Hellenization, Roman rule, Jewish groups, and social values."),
        web("Ancient Greece and Rome", "https://www.ushistory.org/civ/",
            "Read the Ancient Greece sections a through h and the Ancient Rome sections a through f."),
        article("Jewish Groups", "This topic names the Jewish Groups presentation. The file is not on this page."),
        article("Lecture notes for topic 2", "The lecture notes for topic 2 are not on this page."),
    ], [
        mc("What was the Jewish supreme court?", ["Sadducees", "A synagogal council", "The Pharisees", "The Sanhedrin"], "The Sanhedrin"),
        mc("Whom did the Romans regard as the leader of the Jews?", ["The chief priests", "The high priest", "King Herod", "Pontius Pilate"], "The high priest"),
        mc("Which group had regular jobs and temple duties?", ["Priests", "Elders", "Scribes", "Pharisees"], "Priests"),
        mc("Which group did not believe in the resurrection?", ["Elders", "Pharisees", "Sadducees", "Zealots"], "Sadducees"),
        mc("What is Hellenization?", ["Roman cultural influence", "Becoming like Greeks", "Worship of a god named Helen", "None of these"], "Becoming like Greeks"),
        mc("What was the most common place of worship outside the temple?", ["The Sanhedrin", "The synagogue", "The priest's home", "None of these"], "The synagogue"),
        mc("What was cultural identity in first-century Palestine?", ["Individualism", "Socialism", "Federalism", "Group orientation"], "Group orientation"),
        tf("Social status in the first century", "Social status was not important in first-century Palestine.", False, "False."),
        mc("What is Herod the Great known for?",
           ["Patronage of Augustus", "Building programs", "Cruelty", "All of these"], "All of these"),
        mc("What were core Jewish beliefs?",
           ["Polytheism", "Monotheism, Israel in covenant with God, and the Torah as the standard", "The Mishnah as the only standard", "None of these"],
           "Monotheism, Israel in covenant with God, and the Torah as the standard"),
        mc("What was the most important social event?", ["Funerals", "Births", "Naming a child", "Weddings"], "Weddings"),
        mc("What is Alexander the Great known for?", ["Hellenization of conquered areas", "Roads", "Roman culture", "All of these"], "Hellenization of conquered areas"),
        mc("What was the Pax Romana?",
           ["A judicial process", "A period of about 200 years of unusual peace and prosperity", "A highway", "An agreement with Herod"],
           "A period of about 200 years of unusual peace and prosperity"),
    ], "t2", "Topic 2 Quiz")

    unit("Topic 3 - Mark", [
        reading("Topic 3", "Read Mark, the topic 3 notes, and chapter 7. The notes file is not on this page."),
        web("John Mark", "https://www.biblegateway.com/resources/encyclopedia-of-the-bible/John-Mark",
            "Read the encyclopedia entry on John Mark."),
    ], [
        mc("John Mark was a native of where?", ["Greece", "Israel", "Cyprus", "Galatia"], "Cyprus"),
        mc("Mark was a close acquaintance of whom?", ["John", "Matthew", "Luke", "Peter"], "Peter"),
        mc("Mark was written from where?", ["Jerusalem", "Antioch", "Rome", "Alexandria"], "Rome"),
        tf("Mark and the resurrection", "Mark gives more post-resurrection detail than any Gospel.", False, "False."),
        tf("Mark as the first Gospel", "Many scholars hold that Mark was the first Gospel.", True, "True."),
        mc("Which is not a theme of Mark?",
           ["The power of the Kingdom", "The Son of God", "The Servant-Messiah", "The church is comprised of Jews and Gentiles"],
           "The church is comprised of Jews and Gentiles"),
        mc("The first half describes Jesus as the mighty Son of God through what?",
           ["Healing", "Authority", "Power over demons", "All of these"], "All of these"),
        mc("How do the disciples respond to the three predictions of death?",
           ["They fail to understand him", "They understand and accept", "They try to tell him he is wrong", "None of these"],
           "They fail to understand him"),
        mc("What is Mark's writing style?",
           ["Long narratives", "Topical groups of three", "Fast-moving vivid stories", "All of these"], "All of these"),
        mc("Mark was written to show what?",
           ["A Servant-Messiah", "A call for a persecuted church to follow through suffering", "Both a Servant-Messiah and a call to follow through suffering", "None of these"],
           "Both a Servant-Messiah and a call to follow through suffering"),
    ], "t3", "Topic 3 Quiz")

    unit("Topic 4 - Matthew", [
        reading("Topic 4", "Read Matthew, the topic 4 notes, and chapter 8. The notes cover the discourses, Matthew's Christology, and the themes."),
    ], [
        mc("What is the central theme?", ["The Son of Man", "Jesus is the predicted Messiah", "The Trinity", "The Son of God"], "Jesus is the predicted Messiah"),
        tf("Matthew after the resurrection", "Matthew gives numerous post-resurrection stories.", False, "False."),
        mc("What is the main point?",
           ["The Messiah for the Jews only", "God in the flesh", "The Messiah bringing salvation to the Jews and the entire world", "A healer"],
           "The Messiah bringing salvation to the Jews and the entire world"),
        mc("Who was the original audience?",
           ["Predominantly Jewish, or a mixed audience", "Jewish only", "A Gentile church in Rome", "Antioch only"],
           "Predominantly Jewish, or a mixed audience"),
        mc("How does Matthew portray the leaders?",
           ["Evil", "Corrupt", "Blind", "All of these: evil, corrupt, blind, hypocrites, and wicked"],
           "All of these: evil, corrupt, blind, hypocrites, and wicked"),
        mc("What was familiar to a Jewish audience?", ["Old Testament language", "Miracles", "The title the Word", "All of these"], "Old Testament language"),
        mc("The Great Commission delegates what?",
           ["Baptize, build, and teach", "Make disciples, baptize, and teach them to obey", "Make disciples, baptize, and wait for the Spirit", "Preach only"],
           "Make disciples, baptize, and teach them to obey"),
        mc("What is a favorite title in Matthew?", ["Son of Man", "Son of God", "Son of David", "None of these"], "Son of David"),
        mc("Jesus challenges the leaders by what?", ["Clearing the temple", "Debates", "Woes", "All of these"], "All of these"),
        mc("Which statement is not correct?",
           ["Matthew is written in chronological order", "Genealogies name key people", "Not everyone understood the parables", "Matthew is one of two Gospels with a birth narrative"],
           "Matthew is written in chronological order"),
    ], "t4", "Topic 4 Quiz")

    unit("Topic 5 - Luke", [
        reading("Topic 5", "Read Luke, the topic 5 notes, and chapter 9. The notes cover the birth narrative, the Nazareth sermon, the portrait of Jesus, and the travel narrative."),
    ], [
        mc("Which statement is true?",
           ["Luke and Mark include John's ethical preaching", "Luke and Matthew include it", "Only Luke contains details of John's preaching", "All three contain those details"],
           "Only Luke contains details of John's preaching"),
        mc("What is the central theme of the birth narrative?",
           ["The arrival of salvation", "Fulfillment", "Power to create life in Elizabeth and Mary", "Both the arrival of salvation and power to create life in Elizabeth and Mary"],
           "Both the arrival of salvation and power to create life in Elizabeth and Mary"),
        mc("What is the significance of the Nazareth sermon?",
           ["It sets the stage", "It is the first attempt to kill him", "His hometown rejects him", "All of these"], "All of these"),
        mc("What is only in Luke?",
           ["The road to Emmaus", "The healing of the servant's ear", "Both the road to Emmaus and the healing of the servant's ear", "None of these"],
           "Both the road to Emmaus and the healing of the servant's ear"),
        mc("Why did Jesus open the disciples' minds?",
           ["To show he was not a ghost", "So they would understand the Scriptures", "To give Holy Spirit power", "So they would not be afraid"],
           "So they would understand the Scriptures"),
        mc("What is the best summary of Jesus in Luke?",
           ["Savior of Israel", "King of kings", "God in the flesh", "Savior of all people"], "Savior of all people"),
        mc("How are the religious leaders characterized?",
           ["Self-righteous, rejecting God's invitation", "Hopelessly lost", "Arrogant", "Both hopelessly lost and arrogant"],
           "Self-righteous, rejecting God's invitation"),
        mc("Salvation comes to whom?",
           ["Everyone without distinction of response", "The Jewish community only", "Outsiders, those who humble themselves", "None of these"],
           "Outsiders, those who humble themselves"),
        mc("Luke speaks more of whom?",
           ["Sinners and tax collectors", "Women", "Samaritans", "All of these, including the poor"],
           "All of these, including the poor"),
        tf("Luke the writer", "Luke is the only Gentile writer of the New Testament.", True, "True."),
    ], "t5", "Topic 5 Quiz")

    unit("Topic 6 - John", [
        reading("Topic 6", "Read John, the topic 6 notes, and chapter 10. The notes cover the portrait, the purpose, the I AM sayings, Nicodemus, the Samaritan woman, the prologue, and dualism."),
        video("Gospel of John", "QHmGcmmnSI4"),
    ], [
        mc("What is the central theme?",
           ["To testify of the Spirit", "To reveal the Father and bring others into relationship with him", "To establish the church", "None of these"],
           "To reveal the Father and bring others into relationship with him"),
        mc("How does the Gospel conclude?",
           ["By stating the purpose, that you may believe", "With an emphasis on the Father only", "Believe and be baptized", "None of these"],
           "By stating the purpose, that you may believe"),
        mc("Which statement is false?",
           ["About 90 percent of John is unique", "John focuses on the last weeks", "The author does not claim to be an eyewitness", "The author is familiar with the geography"],
           "The author does not claim to be an eyewitness"),
        mc("John the Baptist's testimony includes what?",
           ["The Father's voice", "He acknowledges the Messiah", "The dove", "Only that he acknowledges the Messiah and the dove"],
           "Only that he acknowledges the Messiah and the dove"),
        tf("John's miracles", "John contains many miracles that are not in the Synoptics.", False, "False."),
        tf("Miracles as signs", "John presents miracles as signs.", True, "True."),
        mc("What was Nicodemus's position?",
           ["A businessman", "A Pharisee", "A member of the ruling council", "A Pharisee and a member of the ruling council"],
           "A Pharisee and a member of the ruling council"),
        mc("What metaphors belong to Nicodemus and the Samaritan woman?",
           ["New birth and living water", "New birth and bread", "Bread and living water", "The Good Shepherd and living water"],
           "New birth and living water"),
        mc("What caused disciples to leave?",
           ["That he would suffer and die", "Persecution", "Unless they eat his flesh and drink his blood", "None of these"],
           "Unless they eat his flesh and drink his blood"),
        mc("Why did the religious community want him dead?",
           ["Hypocrisy", "He was dividing the people", "He claimed to be God, existing before Abraham", "None of these"],
           "He claimed to be God, existing before Abraham"),
    ], "t6", "Topic 6 Quiz")

    unit("Topic 7 - The Historical Jesus", [
        reading("Topic 7", "Read chapters 11, 12, and 17. The notes cover objections to historicity, portraits of Jesus, contradictions, and miracles. The notes file is not on this page."),
        video("Theological Liberalism", "7-utwkfgyyI"),
    ], [
        mc("What is rationalism, as this quiz words it?",
           ["Reason, or logical thought, can understand", "Emotions can understand", "Jesus used rational thought only", "Philosophy is religious"],
           "Reason, or logical thought, can understand"),
        tf("Eyewitness agreement", "All scholars believe the Gospels are eyewitness accounts.", False, "False."),
        mc("What is the result of a philosophy that trusts only the senses?",
           ["The spiritual is rejected", "Miracles are rejected", "Deity is rejected", "All of these"], "All of these"),
        mc("How do scholars who reject deity explain miracles?",
           ["Myths", "Rational explanations", "Later stories", "All of these"], "All of these"),
        mc("What is a common view of Jesus in this discussion?",
           ["An ethics teacher", "A moral teacher of brotherhood", "Delusional", "An ethics teacher and a moral teacher of brotherhood"],
           "An ethics teacher and a moral teacher of brotherhood"),
        mc("Which branch of theology came from the search for the historical Jesus?",
           ["Liberation theology", "Liberal theology", "New age thought", "A school called Historical"], "Liberal theology"),
        mc("What do some contemporary theologians believe, in this quiz?",
           ["Jesus was only a man", "Babylonian and Persian ideas were added", "Miracles were embellished over time", "All of these"],
           "All of these"),
        mc("A prominent position calls Jesus a revolutionary, an eschatological prophet, or a cynic. Which school is that?",
           ["Evangelicalism", "Liberal theology", "Fundamentalism", "Socialism"], "Liberal theology"),
        tf("Miracles and witnesses", "Miracles are attested by eyewitnesses and are consistent.", True, "True."),
        tf("Healer and exorcist", "There is near-universal agreement that Jesus was seen as a healer and an exorcist.", True, "True."),
    ], "t7", "Topic 7 Quiz")
    return licensed(
        cid, "L203", "The Gospels", "Four Portraits, One Jesus", chapters,
        "This course walks through the historical settings of the Gospels, what the authors conveyed to first-century Christians, and how these writings apply to the church today. The textbook for this course is " + book + ". " + url,
    )

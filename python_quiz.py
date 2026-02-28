class question():
    q_id = -1
    question_text = ""
    options = []
    correctOption = -1
    subject = ""
    
    def __init__(self,q_id,question_text,options,correctOption,category):
        self.q_id = q_id
        self.question= question_text
        self.options = options
        self.correctOption = correctOption
        self.subject = category
        
    def display(self):
        print(f"{self.q_id}:{self.question}")
        for option in self.options:
            print(option)
    
python_questions = [

    question(
        1,
        "What is the output of print(type(10))?",
        ["int", "float", "str", "bool"],
        1,
        "python"
    ),

    question(
        2,
        "Which keyword is used to define a function in Python?",
        ["function", "def", "fun", "define"],
        2,
        "python"
    ),

    question(
        3,
        "What is the output of print(3 * 'Hi')?",
        ["HiHiHi", "Hi*3", "Error", "3Hi"],
        1,
        "python"
    ),

    question(
        4,
        "Which data type is immutable?",
        ["list", "dictionary", "set", "tuple"],
        4,
        "python"
    ),

    question(
        5,
        "Which symbol is used for comments in Python?",
        ["//", "#", "/*", "--"],
        2,
        "python"
    ),

    question(
        6,
        "What is the output of print(len('Python'))?",
        ["5", "6", "7", "Error"],
        2,
        "python"
    ),

    question(
        7,
        "Which function is used to take user input?",
        ["input()", "get()", "read()", "scanf()"],
        1,
        "python"
    ),

    question(
        8,
        "Which operator is used for exponentiation?",
        ["^", "**", "exp", "^^"],
        2,
        "python"
    ),

    question(
        9,
        "Which keyword is used to define a class?",
        ["class", "Class", "define", "object"],
        1,
        "python"
    ),

    question(
        10,
        "What is the output of print(bool(0))?",
        ["True", "False", "0", "Error"],
        2,
        "python"
    )
]


java_questions = [

    question(
        11,
        "Which method is the entry point in Java?",
        ["start()", "main()", "run()", "init()"],
        2,
        "java"
    ),

    question(
        12,
        "Which keyword is used to create an object?",
        ["create", "new", "object", "make"],
        2,
        "java"
    ),

    question(
        13,
        "Java is which type of language?",
        ["Compiled", "Interpreted", "Both compiled and interpreted", "None"],
        3,
        "java"
    ),

    question(
        14,
        "Which keyword is used to define a class?",
        ["Class", "class", "define", "struct"],
        2,
        "java"
    ),

    question(
        15,
        "Which symbol is used for single line comments?",
        ["#", "//", "/* */", "--"],
        2,
        "java"
    ),

    question(
        16,
        "Which data type stores whole numbers?",
        ["float", "int", "char", "boolean"],
        2,
        "java"
    ),

    question(
        17,
        "Which keyword is used for inheritance?",
        ["implement", "inherits", "extends", "using"],
        3,
        "java"
    ),

    question(
        18,
        "Which package contains Scanner class?",
        ["java.io", "java.util", "java.lang", "java.net"],
        2,
        "java"
    ),

    question(
        19,
        "Which operator is used for comparison?",
        ["=", "==", "!=", ":"],
        2,
        "java"
    ),

    question(
        20,
        "Java programs run on which machine?",
        ["JVM", "CPU", "RAM", "Compiler"],
        1,
        "java"
    )
]


aptitude_questions = [

    question(
        21,
        "What is 15% of 200?",
        ["25", "30", "35", "40"],
        2,
        "aptitude"
    ),

    question(
        22,
        "If x + 5 = 12, what is x?",
        ["5", "6", "7", "8"],
        3,
        "aptitude"
    ),

    question(
        23,
        "What is the square of 12?",
        ["124", "144", "154", "164"],
        2,
        "aptitude"
    ),

    question(
        24,
        "Average of 2, 4, 6 is?",
        ["3", "4", "5", "6"],
        2,
        "aptitude"
    ),

    question(
        25,
        "What is 20% of 50?",
        ["5", "10", "15", "20"],
        2,
        "aptitude"
    ),

    question(
        26,
        "If a train travels 60 km in 1 hour, speed is?",
        ["50", "60", "70", "80"],
        2,
        "aptitude"
    ),

    question(
        27,
        "What is 9 * 9?",
        ["72", "81", "91", "99"],
        2,
        "aptitude"
    ),

    question(
        28,
        "What is cube of 3?",
        ["6", "9", "27", "81"],
        3,
        "aptitude"
    ),

    question(
        29,
        "What is 100 / 10?",
        ["5", "10", "15", "20"],
        2,
        "aptitude"
    ),

    question(
        30,
        "What is next number: 2, 4, 6, 8, ?",
        ["9", "10", "11", "12"],
        2,
        "aptitude"
    )
]

grammar_questions = [

    question(
        31,
        "Choose correct sentence",
        ["She go to school", "She goes to school", "She going school", "She gone school"],
        2,
        "grammar"
    ),

    question(
        32,
        "Choose correct past tense of go",
        ["goed", "gone", "went", "going"],
        3,
        "grammar"
    ),

    question(
        33,
        "Choose correct article: ___ apple",
        ["a", "an", "the", "no article"],
        2,
        "grammar"
    ),

    question(
        34,
        "Plural of child",
        ["childs", "childes", "children", "childrens"],
        3,
        "grammar"
    ),

    question(
        35,
        "Opposite of happy",
        ["sad", "good", "fine", "ok"],
        1,
        "grammar"
    ),

    question(
        36,
        "Choose correct verb: She ___ playing",
        ["is", "are", "am", "be"],
        1,
        "grammar"
    ),

    question(
        37,
        "Choose correct spelling",
        ["Recieve", "Receive", "Receeve", "Receve"],
        2,
        "grammar"
    ),

    question(
        38,
        "Choose correct pronoun: ___ is my book",
        ["This", "These", "Those", "Them"],
        1,
        "grammar"
    ),

    question(
        39,
        "Choose correct sentence",
        ["He don't know", "He doesn't know", "He not know", "He didn't knows"],
        2,
        "grammar"
    ),

    question(
        40,
        "Choose correct preposition: She is good ___ English",
        ["at", "on", "in", "for"],
        1,
        "grammar"
    )
]

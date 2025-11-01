import streamlit as st
import json

# Initialize session state
if 'current_week' not in st.session_state:
    st.session_state.current_week = 1
if 'user_answers' not in st.session_state:
    st.session_state.user_answers = {}
if 'quiz_submitted' not in st.session_state:
    st.session_state.quiz_submitted = {}

# Quiz data for all 12 weeks
quiz_data = {
    1: {
        "title": "Week 1: Introduction to HCI & Usability",
        "questions": [
            {
                "id": 1,
                "question": "While we talk about the evaluation phases of the computer, ___ is called the modern age of computers.",
                "options": ["1985 onwards", "1998 onwards", "2007 onwards", "2011 onwards"],
                "answer": "2011 onwards"
            },
            {
                "id": 2,
                "question": "Which among the following is NOT a generic category of users?",
                "options": ["Novice", "Super knowledgeable", "Intermittent", "Expert"],
                "answer": "Super knowledgeable"
            },
            {
                "id": 3,
                "question": "In the Spiral Model, why is the second quadrant crucial for interactive software development?",
                "options": [
                    "It defines the UI layout",
                    "It finalizes the system architecture",
                    "It identifies and mitigates usability risks via prototyping",
                    "It handles testing and deployment"
                ],
                "answer": "It identifies and mitigates usability risks via prototyping"
            },
            {
                "id": 4,
                "question": "What does the term 'utility' refer to in the context of usability?",
                "options": [
                    "Speed of task completion",
                    "Visual appeal of the design",
                    "Functional support for user needs",
                    "Frequency of feature updates"
                ],
                "answer": "Functional support for user needs"
            },
            {
                "id": 5,
                "question": "Which one of the following is NOT a computer?",
                "options": ["Desktop", "Digital Pedometer", "Smartphone", "None of the above"],
                "answer": "None of the above"
            },
            {
                "id": 6,
                "question": "Interactive software development is ___ in nature.",
                "options": ["sporadic", "iterative", "variable", "discrete"],
                "answer": "iterative"
            },
            {
                "id": 7,
                "question": "Which of the following is NOT one of the five quality components of usability proposed by Jacob Nielsen?",
                "options": ["Learnability", "Efficiency", "Satisfaction", "Memorization"],
                "answer": "Memorization"
            },
            {
                "id": 8,
                "question": "Which of the following is NOT a characteristic of the Waterfall model?",
                "options": [
                    "Feasibility study",
                    "Learnability study",
                    "System integration and testing",
                    "Maintenance"
                ],
                "answer": "Learnability study"
            },
            {
                "id": 9,
                "question": "Identify objectives and customer evaluation and planning is in the ___ and ___ quadrant of the spiral model respectively.",
                "options": ["First, Fourth", "Second, Third", "Third, Fourth", "Fourth, Second"],
                "answer": "First, Fourth"
            },
            {
                "id": 10,
                "question": "Which design approach focuses on what a programmer finds interesting to build?",
                "options": [
                    "System-Centered Design",
                    "User-Centered Design",
                    "Utility-Based Design",
                    "Participatory Design"
                ],
                "answer": "System-Centered Design"
            }
        ]
    },
    2: {
        "title": "Week 2: Requirements & Contextual Inquiry",
        "questions": [
            {
                "id": 1,
                "question": "Contextual inquiry is also known as ___.",
                "options": ["Interview", "Observation", "Semi-structured interview"],
                "answer": "Semi-structured interview"
            },
            {
                "id": 2,
                "question": "In SRS, functions are not represented as:",
                "options": ["Function name", "Input", "Output", "Description", "Motivation"],
                "answer": "Motivation"
            },
            {
                "id": 3,
                "question": "Contextual inquiry can be done in ___ and passive mode.",
                "options": ["active", "semi-active", "neutral"],
                "answer": "active"
            },
            {
                "id": 4,
                "question": "There are ___ stages in contextual inquiry.",
                "options": ["two", "five", "six", "eight"],
                "answer": "five"
            },
            {
                "id": 5,
                "question": "Which stage in the Contextual Inquiry process involves arranging for recording observations and scripting the procedure?",
                "options": ["Plan Stage", "Initiate Stage", "Execute Stage", "Reflect Stage"],
                "answer": "Plan Stage"
            },
            {
                "id": 6,
                "question": "Affinity diagram method consists of ___ steps.",
                "options": ["Three", "Two", "Six", "Five"],
                "answer": "Five"
            },
            {
                "id": 7,
                "question": "Usability requirements is one type of ___.",
                "options": ["Functional Requirement", "Non-functional requirement"],
                "answer": "Non-functional requirement"
            },
            {
                "id": 8,
                "question": "What is the primary objective of Contextual Inquiry?",
                "options": [
                    "To watch and observe users perform tasks in their natural work setting",
                    "To conduct semi-structured interviews with users",
                    "To develop design recommendations",
                    "To study user behavior using physical note-taking"
                ],
                "answer": "To watch and observe users perform tasks in their natural work setting"
            },
            {
                "id": 9,
                "question": "What is the purpose of the Reflect stage in the Contextual Inquiry process?",
                "options": [
                    "To contact the authorities for permission",
                    "To analyze the data collected and identify design goals",
                    "To script the procedure and rehearse for observations"
                ],
                "answer": "To analyze the data collected and identify design goals"
            },
            {
                "id": 10,
                "question": "How long does the Contextual Inquiry process typically continue?",
                "options": ["One to two weeks", "One to two hours", "One to two months"],
                "answer": "One to two hours"
            }
        ]
    },
    3: {
        "title": "Week 3: Design Principles & Guidelines",
        "questions": [
            {
                "id": 1,
                "question": "In SRS document the functions should describe HOW to get the output from the given input.",
                "options": ["True", "False"],
                "answer": "False"
            },
            {
                "id": 2,
                "question": "We can also add new functional requirements based on the observations made in contextual inquiry.",
                "options": ["True", "False"],
                "answer": "True"
            },
            {
                "id": 3,
                "question": "In user-centered design, we have two concerns: Interface design and ___.",
                "options": ["Machine design", "Hardware design", "Code design", "System design"],
                "answer": "Code design"
            },
            {
                "id": 4,
                "question": "The design-prototype-evaluate cycle primarily caters to ___ design.",
                "options": ["Interface", "Code", "System"],
                "answer": "Interface"
            },
            {
                "id": 5,
                "question": "Code design can be expressed in natural languages, semi-formal languages and ___.",
                "options": ["Informal languages", "Formal languages", "Context sensitive languages"],
                "answer": "Formal languages"
            },
            {
                "id": 6,
                "question": "DFD is a ___ code design language.",
                "options": ["Natural", "Semi-formal", "Informal", "Context sensitive"],
                "answer": "Semi-formal"
            },
            {
                "id": 7,
                "question": "Shneiderman proposed ___ rules that covers broad aspects of interactive systems.",
                "options": ["Five", "Seven", "Eight", "Nine"],
                "answer": "Eight"
            },
            {
                "id": 8,
                "question": "'The interface should not force users to remember too many things' - this statement falls under which golden rule proposed by Shneiderman?",
                "options": [
                    "Strive for consistency",
                    "Permit easy reversal of actions",
                    "Reduce short-term memory load",
                    "Keep users in control"
                ],
                "answer": "Reduce short-term memory load"
            },
            {
                "id": 9,
                "question": "Human interface guidelines for the apple systems are ___ design guidelines.",
                "options": ["Generic", "Specific"],
                "answer": "Specific"
            },
            {
                "id": 10,
                "question": "Identification of data structures and algorithms for different modules is done on the ___ phase of code design.",
                "options": ["Preliminary high-level design", "Detailed design"],
                "answer": "Detailed design"
            }
        ]
    },
    4: {
        "title": "Week 4: Norman's Model & Prototyping",
        "questions": [
            {
                "id": 1,
                "question": "Norman's Model of Interaction represents behavior of a user of interactive systems in terms of a series of ___.",
                "options": ["actions", "selection", "manipulation"],
                "answer": "actions"
            },
            {
                "id": 2,
                "question": "The eight golden rules for interface design were proposed by Ben Shneiderman in the year ___ (format: yyyy).",
                "options": ["1986", "1984", "1988", "1990"],
                "answer": "1986"
            },
            {
                "id": 3,
                "question": "One of the eight golden rules of Shneiderman is 'strive for consistency'. It actually refers to:",
                "options": [
                    "Both the internal and external consistency",
                    "Only external consistency",
                    "Only internal consistency",
                    "None of the above"
                ],
                "answer": "Both the internal and external consistency"
            },
            {
                "id": 4,
                "question": "There are broadly two stages of interaction: execution stage and ___ stage.",
                "options": ["design", "evaluation", "interaction"],
                "answer": "evaluation"
            },
            {
                "id": 5,
                "question": "'Perceive system state' comes under the ___ stage of interaction.",
                "options": ["execution", "design", "evaluation", "interaction"],
                "answer": "evaluation"
            },
            {
                "id": 6,
                "question": "Actions we specify to translate intentions may not be supported by the interface leading to a gap/gulf. It is called ___.",
                "options": [
                    "The gulf of execution",
                    "The gulf of evaluation",
                    "The gulf of Interaction"
                ],
                "answer": "The gulf of execution"
            },
            {
                "id": 7,
                "question": "Particularly in the context of errors during interaction is explained in terms of slips and ___.",
                "options": ["error", "mistakes", "human error"],
                "answer": "mistakes"
            },
            {
                "id": 8,
                "question": "Paper mock-ups are the example of ___ prototype.",
                "options": ["Low fidelity", "High fidelity", "Medium fidelity"],
                "answer": "Low fidelity"
            },
            {
                "id": 9,
                "question": "In Norman's Model of Interaction the actions represent the ___ and sensory-motor activities of the user.",
                "options": ["Cognitive", "Emotional", "Affective"],
                "answer": "Cognitive"
            },
            {
                "id": 10,
                "question": "Which is from the following is not valid categories of prototypes?",
                "options": ["Horizontal", "Vertical", "Storyboard"],
                "answer": "Storyboard"
            }
        ]
    },
    5: {
        "title": "Week 5: Interface Evaluation",
        "questions": [
            {
                "id": 1,
                "question": "How do we evaluate an interface?",
                "options": [
                    "by evaluating satisfaction",
                    "by evaluating memorability",
                    "by evaluating usability"
                ],
                "answer": "by evaluating usability"
            },
            {
                "id": 2,
                "question": "For expert evaluation, an evaluation team of 3-5 members is necessary.",
                "options": ["True", "False"],
                "answer": "True"
            },
            {
                "id": 3,
                "question": "In a heuristic evaluation, the items in the checklist are called ___.",
                "options": ["checkbox", "heuristics", "usability issues", "problems"],
                "answer": "heuristics"
            },
            {
                "id": 4,
                "question": "Data collected in evaluation with self-reports method is sometimes called ___ or preference data.",
                "options": ["objective", "subjective", "self data", "automation"],
                "answer": "subjective"
            },
            {
                "id": 5,
                "question": "There are many ways of collecting user feedback in evaluation with self report methods: ___, can ask them to choose from a list of system attributes, ask direct and open-ended questions.",
                "options": ["Utter the option", "Rating on a scale"],
                "answer": "Rating on a scale"
            },
            {
                "id": 6,
                "question": "ASQ is a ___.",
                "options": ["Post-task questionnaire", "Post-session questionnaire"],
                "answer": "Post-task questionnaire"
            },
            {
                "id": 7,
                "question": "It is generally assumed that an SUS score around ___ percent or higher is desirable.",
                "options": ["10", "20", "50", "70"],
                "answer": "70"
            },
            {
                "id": 8,
                "question": "In heuristic evaluation, a system is evaluated with a checklist are called ___.",
                "options": ["Heuristics", "Actions", "Statement"],
                "answer": "Heuristics"
            },
            {
                "id": 9,
                "question": "Nielsen, 1994 proposed ___ heuristics for expert evaluation.",
                "options": ["5", "7", "9", "10"],
                "answer": "10"
            },
            {
                "id": 10,
                "question": "What is the full form of SUS?",
                "options": [
                    "Software usability score",
                    "Software usability scale",
                    "System usability score",
                    "System usability scale"
                ],
                "answer": "System usability scale"
            }
        ]
    },
    6: {
        "title": "Week 6: Design Approaches & DFD",
        "questions": [
            {
                "id": 1,
                "question": "Which of the following is NOT a characteristic of Good design?",
                "options": ["Coverage", "Correctness", "Understandability", "Colorful"],
                "answer": "Colorful"
            },
            {
                "id": 2,
                "question": "If all functions perform similar operations it falls under ___ cohesion.",
                "options": ["Logical", "Temporal", "Procedural", "Sequential"],
                "answer": "Logical"
            },
            {
                "id": 3,
                "question": "If two modules share code, it falls under ___ coupling.",
                "options": ["Data", "Control", "Content"],
                "answer": "Content"
            },
            {
                "id": 4,
                "question": "There are two basic design approaches: function oriented and ___ oriented.",
                "options": ["Logic", "Folder", "Object", "Class"],
                "answer": "Object"
            },
            {
                "id": 5,
                "question": "Basic components of ER diagram are Entity, ___ and Relationship.",
                "options": ["Object", "User", "Attribute", "Class"],
                "answer": "Attribute"
            },
            {
                "id": 6,
                "question": "In DFD data can flow from store to external entity.",
                "options": ["True", "False"],
                "answer": "False"
            },
            {
                "id": 7,
                "question": "Which of the following is/are the type of cohesion?",
                "options": ["Temporal", "Functional", "Content", "All of the above"],
                "answer": "All of the above"
            },
            {
                "id": 8,
                "question": "Which one from the following are related with between modules?",
                "options": ["Cohesion", "Coupling", "Both"],
                "answer": "Coupling"
            },
            {
                "id": 9,
                "question": "Data stores are first shown at ___.",
                "options": [
                    "Level 0 context diagram",
                    "Level 1 overview diagram",
                    "Level 1 detailed diagram"
                ],
                "answer": "Level 1 overview diagram"
            },
            {
                "id": 10,
                "question": "ERD was proposed by Peter Chen in the year ___.",
                "options": ["1967", "1986", "1976"],
                "answer": "1976"
            }
        ]
    },
    7: {
        "title": "Week 7: Object-Oriented Design & UML",
        "questions": [
            {
                "id": 1,
                "question": "In functional design approach we think of the system as provider of a set of services represented as ___.",
                "options": ["Data", "Functions", "Objects"],
                "answer": "Functions"
            },
            {
                "id": 2,
                "question": "A class contains attributes and ___.",
                "options": ["Data", "Operations", "Objects"],
                "answer": "Operations"
            },
            {
                "id": 3,
                "question": "Full form of OOA is:",
                "options": [
                    "Object oriented assignment",
                    "Object oriented assistance",
                    "Object oriented analysis",
                    "Object oriented attributes"
                ],
                "answer": "Object oriented analysis"
            },
            {
                "id": 4,
                "question": "UML is a language to represent ___.",
                "options": ["OOP", "OOA", "OOD"],
                "answer": "OOD"
            },
            {
                "id": 5,
                "question": "Implementation view can be captured using ___.",
                "options": [
                    "Deployment diagram",
                    "Component diagram",
                    "Class diagram",
                    "Use case diagram"
                ],
                "answer": "Component diagram"
            },
            {
                "id": 6,
                "question": "Once interface design stabilized and no further iteration required, we can focus on code design.",
                "options": ["True", "False"],
                "answer": "True"
            },
            {
                "id": 7,
                "question": "In object-oriented design approach, we think of system as a collection of objects and their ___.",
                "options": ["Function", "Behavior", "Both"],
                "answer": "Behavior"
            },
            {
                "id": 8,
                "question": "An operation can be ___.",
                "options": ["Private", "Public", "Both"],
                "answer": "Both"
            },
            {
                "id": 9,
                "question": "UML supports ___ views of a system.",
                "options": ["3", "5", "7", "9"],
                "answer": "5"
            },
            {
                "id": 10,
                "question": "In UML diagram, structural view consists of ___ and ___.",
                "options": ["Sequence diagram", "Class diagram", "Object diagram"],
                "answer": "Class diagram"
            }
        ]
    },
    8: {
        "title": "Week 8: Coding & Testing",
        "questions": [
            {
                "id": 1,
                "question": "Following standard coding guidelines helps to improve ___.",
                "options": [
                    "Readability only",
                    "Understandability only",
                    "Teamwork only",
                    "Readability, understandability, and teamwork"
                ],
                "answer": "Readability, understandability, and teamwork"
            },
            {
                "id": 2,
                "question": "A function should have no longer than ___ lines of code.",
                "options": ["5", "16", "10", "8"],
                "answer": "10"
            },
            {
                "id": 3,
                "question": "What are some things to avoid when writing code? Choose all that apply:",
                "options": [
                    "Using lengthy functions",
                    "Using the same identifier for multiple purposes",
                    "Using goto branching statements indiscriminately",
                    "Using proper indentation"
                ],
                "answer": "Using lengthy functions"
            },
            {
                "id": 4,
                "question": "Two broad categories of code testing methods are review-based method and ___ method.",
                "options": ["Manual testing", "Execution-based"],
                "answer": "Execution-based"
            },
            {
                "id": 5,
                "question": "What are the two common methods for review-based testing? Choose all that apply:",
                "options": ["Code inspection", "Code walkthrough", "Unit testing"],
                "answer": "Code inspection"
            },
            {
                "id": 6,
                "question": "White-box testing refers to designing test cases using knowledge of internal structure of the software.",
                "options": ["True", "False"],
                "answer": "True"
            },
            {
                "id": 7,
                "question": "How many members should be present in a code walkthrough team?",
                "options": ["2-3 members", "3-5 members", "5-7 members", "7-10 members"],
                "answer": "3-5 members"
            },
            {
                "id": 8,
                "question": "Which of the following code testing method requires simulation of code execution by hand?",
                "options": [
                    "Code walkthrough",
                    "Code inspection",
                    "Black box testing",
                    "White box testing"
                ],
                "answer": "Code walkthrough"
            },
            {
                "id": 9,
                "question": "Uninitialized variable is one of the common errors in programming that can be identified through code inspection.",
                "options": ["True", "False"],
                "answer": "True"
            },
            {
                "id": 10,
                "question": "Which of the following is not required to perform black box testing?",
                "options": [
                    "Equivalence class partitioning",
                    "Boundary value analysis",
                    "Test suite creation",
                    "Knowledge of the internal structure of the code"
                ],
                "answer": "Knowledge of the internal structure of the code"
            }
        ]
    },
    9: {
        "title": "Week 9: Black Box Testing",
        "questions": [
            {
                "id": 1,
                "question": "Set of all test cases with which a given software is to be tested is known as ___.",
                "options": ["Testcase", "Test suite"],
                "answer": "Test suite"
            },
            {
                "id": 2,
                "question": "Review based testing is good for early evaluation to clean up the code before more rigorous and formal testing is done.",
                "options": ["True", "False"],
                "answer": "True"
            },
            {
                "id": 3,
                "question": "Randomly selected test cases do not necessarily contribute to significance of test suite.",
                "options": ["True", "False"],
                "answer": "True"
            },
            {
                "id": 4,
                "question": "In black box testing the two main approaches to design test cases are Equivalence class partitioning and ___.",
                "options": [
                    "Structural analysis",
                    "Boundary value analysis",
                    "Equivalence class analysis",
                    "System analysis"
                ],
                "answer": "Boundary value analysis"
            },
            {
                "id": 5,
                "question": "Testing code with ___ values of an equivalence class is as good as testing with ALL input values belonging to that class.",
                "options": ["one", "two", "five", "four"],
                "answer": "one"
            },
            {
                "id": 6,
                "question": "In black box testing, domain of input values partitioned into sets, each set is called ___.",
                "options": ["Partition class", "Equivalence class", "Program class"],
                "answer": "Equivalence class"
            },
            {
                "id": 7,
                "question": "Black box testing is a ___ testing.",
                "options": ["Functional testing", "Structural testing"],
                "answer": "Functional testing"
            },
            {
                "id": 8,
                "question": "Execution based testing can also be called as formal program testing.",
                "options": ["True", "False"],
                "answer": "True"
            },
            {
                "id": 9,
                "question": "Which of the following is/are code testing method categories?",
                "options": ["Review-based", "Execution-based", "Analysis-based"],
                "answer": "Review-based"
            },
            {
                "id": 10,
                "question": "Domain of input values partitioned into set is called equivalence class.",
                "options": ["True", "False"],
                "answer": "True"
            }
        ]
    },
    10: {
        "title": "Week 10: White Box Testing & System Testing",
        "questions": [
            {
                "id": 1,
                "question": "To do a white-box testing, knowledge of internal structure is required.",
                "options": ["True", "False"],
                "answer": "True"
            },
            {
                "id": 2,
                "question": "To construct a CFG we assign numbers to all statements of the program, create a node in the CFG for each numbered statement and ___.",
                "options": ["Complement the CFG", "Add edges", "Sort the nodes"],
                "answer": "Add edges"
            },
            {
                "id": 3,
                "question": "In path coverage, test cases should ensure all ___ in the code executed at least once.",
                "options": ["Linearly independent paths", "Linearly dependent paths"],
                "answer": "Linearly independent paths"
            },
            {
                "id": 4,
                "question": "Three main stages of system testing is alpha testing, beta testing and ___.",
                "options": ["Gama testing", "Sigma testing", "Acceptance testing", "Omega testing"],
                "answer": "Acceptance testing"
            },
            {
                "id": 5,
                "question": "There are ___ stages of empirical research.",
                "options": ["Three", "Four", "Five", "Six"],
                "answer": "Four"
            },
            {
                "id": 6,
                "question": "Data we get from observation is ___ data.",
                "options": ["Reflective", "Empirical", "Authoritative", "Experiential"],
                "answer": "Empirical"
            },
            {
                "id": 7,
                "question": "Node in a CFG for each numbered ___.",
                "options": ["Line number", "End of parentheses", "Statement"],
                "answer": "Statement"
            },
            {
                "id": 8,
                "question": "Each subsystem tested separately and then full system tested. This type of testing is known as ___.",
                "options": ["Bottom-up testing", "Top-down"],
                "answer": "Bottom-up testing"
            },
            {
                "id": 9,
                "question": "Stubs are used to simulate effect of ___ routines called by the routines under test.",
                "options": ["lower-level", "upper-level"],
                "answer": "lower-level"
            },
            {
                "id": 10,
                "question": "Friendly customers are recruited for ___.",
                "options": ["Alpha testing", "Beta testing", "Acceptance testing"],
                "answer": "Beta testing"
            }
        ]
    },
    11: {
        "title": "Week 11: Empirical Research",
        "questions": [
            {
                "id": 1,
                "question": "When we perform a controlled experiment to collect and analyze data on user behavior, the entire process is known as ___.",
                "options": [
                    "programmable research",
                    "hypothetical research",
                    "empirical research",
                    "theoretical research"
                ],
                "answer": "empirical research"
            },
            {
                "id": 2,
                "question": "There are broadly ___ stages of empirical research?",
                "options": ["Two", "three", "four", "five"],
                "answer": "four"
            },
            {
                "id": 3,
                "question": "Suppose we formed two research questions: RQ1: Is the new technique good? RQ3: Does the new interface let me enter text faster than MS Word? We call RQ3 and RQ1 as ___.",
                "options": [
                    "testable, non-testable",
                    "alternative hypothesis, null hypothesis"
                ],
                "answer": "testable, non-testable"
            },
            {
                "id": 4,
                "question": "When we form a hypothesis, essentially stating that the test condition is not going to affect the outcome judgment. This hypothesis is called ___.",
                "options": ["null hypothesis", "alternative hypothesis"],
                "answer": "null hypothesis"
            },
            {
                "id": 5,
                "question": "In ___, we assign some arbitrary codes to attributes of observational data.",
                "options": ["nominal", "ordinal", "interval", "ratio"],
                "answer": "nominal"
            },
            {
                "id": 6,
                "question": "Recording data from a thermometer is an example of interval scaled data.",
                "options": ["True", "False"],
                "answer": "True"
            },
            {
                "id": 7,
                "question": "___ are variables that influence both the independent and dependent variables in a study, potentially leading to incorrect conclusions about the relationship between the two.",
                "options": [
                    "Dependant variables",
                    "Independent variables",
                    "Confounding variables",
                    "Control variables"
                ],
                "answer": "Confounding variables"
            },
            {
                "id": 8,
                "question": "For any pilot study or small-scale studies, 5 is probably a good number.",
                "options": ["True", "False"],
                "answer": "True"
            },
            {
                "id": 9,
                "question": "To draw reliable conclusions from empirical data, we should use between ___ and ___ participants.",
                "options": ["1, 5", "2, 5", "12, 25", "10, 12"],
                "answer": "12, 25"
            },
            {
                "id": 10,
                "question": "When we distribute the tasks to participants in the way explained above, we call the study as ___.",
                "options": ["between-subject", "within-subject", "uni-subject", "center-subject"],
                "answer": "between-subject"
            }
        ]
    },
    12: {
        "title": "Week 12: Statistical Significance & Project Planning",
        "questions": [
            {
                "id": 1,
                "question": "With the significance test, we try to ___ the null hypothesis.",
                "options": ["Accept", "Refute"],
                "answer": "Refute"
            },
            {
                "id": 2,
                "question": "Type I error is also known as ___.",
                "options": ["False positive", "False negative", "True positive", "True negative"],
                "answer": "False positive"
            },
            {
                "id": 3,
                "question": "t-statistic is the ONLY way to test for statistical significance.",
                "options": ["True", "False"],
                "answer": "False"
            },
            {
                "id": 4,
                "question": "There are broadly two categories of the techniques for significance test: ___ and ___.",
                "options": ["Parametric and Non-parametric", "t-test and non t-test"],
                "answer": "Parametric and Non-parametric"
            },
            {
                "id": 5,
                "question": "Project planning involves estimation of Project size, Cost, Duration and Effort.",
                "options": ["True", "False"],
                "answer": "True"
            },
            {
                "id": 6,
                "question": "COCOMO stands for ___.",
                "options": [
                    "Conducive Cost Estimation Model",
                    "Constructive Cost Estimation Model",
                    "Constructive Category Estimation Model",
                    "Conducive Category Estimation Model"
                ],
                "answer": "Constructive Cost Estimation Model"
            },
            {
                "id": 7,
                "question": "According to Boehm, software cost estimation should be done through ___ stages.",
                "options": ["Two", "Three", "Four", "Five"],
                "answer": "Three"
            },
            {
                "id": 8,
                "question": "Agile development ensure quick turn-around of projects.",
                "options": ["True", "False"],
                "answer": "True"
            },
            {
                "id": 9,
                "question": "Scrum is a ___ method.",
                "options": ["Traditional SDLC", "Agile"],
                "answer": "Agile"
            },
            {
                "id": 10,
                "question": "In a Gantt chart the length is proportional to ___ for activity.",
                "options": ["Duration planned", "Effort", "Cost"],
                "answer": "Duration planned"
            }
        ]
    }
}

def initialize_week_state(week):
    """Initialize session state for a specific week"""
    if week not in st.session_state.user_answers:
        st.session_state.user_answers[week] = {}
    if week not in st.session_state.quiz_submitted:
        st.session_state.quiz_submitted[week] = False

def calculate_score(week):
    """Calculate the score for a specific week"""
    correct = 0
    total = len(quiz_data[week]['questions'])
    
    for q in quiz_data[week]['questions']:
        user_answer = st.session_state.user_answers[week].get(q['id'])
        if user_answer == q['answer']:
            correct += 1
    
    return correct, total

def display_quiz(week):
    """Display quiz for a specific week"""
    st.title(f"📝 {quiz_data[week]['title']}")
    st.markdown("---")
    
    initialize_week_state(week)
    
    # Display questions
    for i, q in enumerate(quiz_data[week]['questions'], 1):
        st.markdown(f"### Question {i}")
        st.markdown(f"**{q['question']}**")
        
        # Radio button for answer selection
        user_answer = st.radio(
            "Select your answer:",
            options=q['options'],
            key=f"week_{week}_q_{q['id']}",
            index=None if q['id'] not in st.session_state.user_answers[week] else q['options'].index(st.session_state.user_answers[week][q['id']]) if st.session_state.user_answers[week].get(q['id']) in q['options'] else None,
            disabled=st.session_state.quiz_submitted[week]
        )
        
        # Store the answer
        if user_answer:
            st.session_state.user_answers[week][q['id']] = user_answer
        
        # Show correct answer if submitted
        if st.session_state.quiz_submitted[week]:
            if user_answer == q['answer']:
                st.success(f"✅ Correct! Answer: {q['answer']}")
            else:
                st.error(f"❌ Wrong! Correct answer: {q['answer']}")
        
        st.markdown("---")
    
    # Submit button
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col2:
        if not st.session_state.quiz_submitted[week]:
            if st.button("Submit Quiz", key=f"submit_{week}", use_container_width=True):
                # Check if all questions are answered
                if len(st.session_state.user_answers[week]) == len(quiz_data[week]['questions']):
                    st.session_state.quiz_submitted[week] = True
                    st.rerun()
                else:
                    st.warning("⚠️ Please answer all questions before submitting!")
        else:
            if st.button("Retake Quiz", key=f"retake_{week}", use_container_width=True):
                st.session_state.user_answers[week] = {}
                st.session_state.quiz_submitted[week] = False
                st.rerun()
    
    # Show score if submitted
    if st.session_state.quiz_submitted[week]:
        correct, total = calculate_score(week)
        percentage = (correct / total) * 100
        
        st.markdown("---")
        st.markdown("## 📊 Quiz Results")
        
        # Score display
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Correct Answers", f"{correct}/{total}")
        with col2:
            st.metric("Percentage", f"{percentage:.1f}%")
        with col3:
            if percentage >= 70:
                st.metric("Status", "✅ Pass")
            else:
                st.metric("Status", "❌ Fail")
        
        # Performance feedback
        if percentage >= 90:
            st.success("🎉 Excellent! You have mastered this week's content!")
        elif percentage >= 70:
            st.success("👍 Good job! You have a solid understanding.")
        elif percentage >= 50:
            st.warning("📚 Fair performance. Consider reviewing the material.")
        else:
            st.error("📖 Keep studying! Review the topics and try again.")

def main():
    st.set_page_config(
        page_title="HCI Quiz App",
        page_icon="📚",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Sidebar navigation
    st.sidebar.title("📚 HCI Quiz Navigator")
    st.sidebar.markdown("### Select a Week")
    
    # Week selection buttons
    for week in range(1, 13):
        week_data = quiz_data[week]
        
        # Check if week is completed
        is_completed = st.session_state.quiz_submitted.get(week, False)
        
        # Display week button with status
        if is_completed:
            correct, total = calculate_score(week)
            percentage = (correct / total) * 100
            label = f"Week {week} ✅ ({percentage:.0f}%)"
        else:
            label = f"Week {week}"
        
        if st.sidebar.button(label, key=f"nav_{week}", use_container_width=True):
            st.session_state.current_week = week
            st.rerun()
    
    st.sidebar.markdown("---")
    
    # Progress overview
    st.sidebar.markdown("### 📈 Progress Overview")
    completed_weeks = sum(1 for w in range(1, 13) if st.session_state.quiz_submitted.get(w, False))
    st.sidebar.progress(completed_weeks / 12)
    st.sidebar.markdown(f"**{completed_weeks}/12 weeks completed**")
    
    # Overall statistics
    if completed_weeks > 0:
        st.sidebar.markdown("---")
        st.sidebar.markdown("### 📊 Overall Statistics")
        total_correct = 0
        total_questions = 0
        
        for week in range(1, 13):
            if st.session_state.quiz_submitted.get(week, False):
                correct, total = calculate_score(week)
                total_correct += correct
                total_questions += total
        
        overall_percentage = (total_correct / total_questions) * 100 if total_questions > 0 else 0
        st.sidebar.metric("Average Score", f"{overall_percentage:.1f}%")
        st.sidebar.metric("Total Correct", f"{total_correct}/{total_questions}")
    
    # Display current week's quiz
    display_quiz(st.session_state.current_week)
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: gray;'>"
        "📖 Design & Implementation of Human-Computer Interfaces | NPTEL Course"
        "</div>",
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()

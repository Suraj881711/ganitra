"""Multi-language UI strings for Ganitra (Wave 4).

Six languages: English (en, the fallback), Hindi (hi), Bengali (bn),
Marathi (mr), Tamil (ta), Telugu (te).

Scope, stated honestly: the UI chrome (navigation, headings, buttons,
labels, flash messages, JS status notes), the voice-input language, and
ONE summary "explanation" line on the answer page are localised. The
step-by-step working produced by the solver stays in English — full
step translation is future work (see README).

Every language dict is merged over the English one in get_strings(),
so a missing string always falls back to English instead of breaking.
"""

SUPPORTED_LANGS = ("en", "hi", "bn", "mr", "ta", "te")

LANG_NAMES = {
    "en": "English",
    "hi": "हिन्दी",
    "bn": "বাংলা",
    "mr": "मराठी",
    "ta": "தமிழ்",
    "te": "తెలుగు",
}

# SpeechRecognition language per UI language.
SPEECH_LANGS = {
    "en": "en-IN",
    "hi": "hi-IN",
    "bn": "bn-IN",
    "mr": "mr-IN",
    "ta": "ta-IN",
    "te": "te-IN",
}

_EN = {
    # base / chrome
    "tagline": "Maths, solved step by step",
    "lang_label": "Language:",
    "nav_solve": "Solve",
    "nav_practice": "Practice",
    "nav_history": "History",
    "footer_powered": "Powered by Flask + SymPy",
    # index / hero
    "hero_tag": "Ask any maths question — get a clear, step-by-step "
                "solution in seconds. Plain English or Hinglish, "
                "Class 10 to engineering level.",
    "enter_question": "Enter a math question:",
    "question_placeholder": "e.g., Solve 2x+3=7, integrate x^2 from 0 "
                            "to 1, sin 30 ka maan, plot x^2 - 3x + 2",
    "voice_btn": "🎤 Speak your question",
    "voice_call_btn": "📞 Voice call",
    "voice_call_end": "End call",
    "photo_btn": "📷 Photo question",
    "attach_gallery": "🖼️ Photo from gallery",
    "attach_file": "📎 Choose a file",
    "solve_btn": "Solve it →",
    "topics_heading": "Everything it can solve",
    "topics_sub": "17 topic areas — every answer comes with full working.",
    "how_heading": "How it works",
    "how_sub": "Three steps, no sign-up.",
    "how1_title": "Type, speak or photograph",
    "how1_text": "Type it, speak it 🎤, or send a photo of your "
                 "notebook 📷. Plain English or Hinglish works too.",
    "how2_title": "See every step",
    "how2_text": "The solver shows the full working, not just the "
                 "final answer.",
    "how3_title": "Save & practise",
    "how3_text": "Download the solution as a .txt file, revisit it in "
                 "History, or take a timed quiz in Practice.",
    # topic card titles
    "t_arithmetic": "Arithmetic",
    "t_algebra": "Algebra",
    "t_exponents_logs": "Exponents & Logs",
    "t_trigonometry": "Trigonometry",
    "t_calculus": "Calculus",
    "t_transforms": "Transforms & Series",
    "t_linear_algebra": "Linear Algebra",
    "t_geometry": "Geometry",
    "t_statistics": "Statistics & Probability",
    "t_distributions": "Distributions",
    "t_number_theory": "Number Theory",
    "t_sequences": "Sequences & Series",
    "t_complex": "Complex Numbers",
    "t_sets": "Sets",
    "t_units": "Unit Conversion",
    "t_word_problems": "Word Problems",
    "t_graphs": "Graphs",
    # answer page
    "question_heading": "Question",
    "answer_heading": "Answer",
    "understood_as": "Understood as:",
    "full_result": "Full result (JSON)",
    "download_link": "⬇ Download solution (.txt)",
    "ask_another": "← Ask another",
    "explanation_heading": "💡 Explanation",
    "photo_heading": "📷 Photo se padha gaya sawaal (question read "
                     "from your photo)",
    "photo_text": "This is the question read from your photo — if "
                  "anything looks wrong, correct it and press Solve. "
                  "(OCR sometimes misreads a number or sign, so please "
                  "check the text first.)",
    "photo_fix_btn": "Fix & Solve →",
    "photo_below": "Below is the answer to the question as read:",
    "file_heading": "📄 File se padha gaya sawaal (question read "
                    "from your file)",
    "file_text": "This is the question read from your file — if "
                 "anything looks wrong, correct it and press Solve.",
    "file_ocr_text": "This file's page was read like a photo — if "
                     "anything looks wrong, correct it and press "
                     "Solve. (OCR sometimes misreads a number or "
                     "sign, so please check the text first.)",
    # practice / quiz
    "quiz_heading": "Timed quiz 🎯",
    "quiz_intro": "Pick a topic and difficulty — you get {count} "
                  "questions and {seconds} seconds on the clock. "
                  "Answers are checked when you submit.",
    "topic_label": "Topic",
    "difficulty_label": "Difficulty",
    "start_quiz": "Start quiz",
    "restart_quiz": "Restart quiz",
    "time_left": "⏱ Time left:",
    "your_answer_ph": "Your answer",
    "submit_answers": "Submit answers",
    "practice_heading": "Practice questions",
    "practice_intro": "Try each question yourself first, then reveal "
                      "the answer. Reload the page for a fresh set.",
    "show_answer": "Show answer",
    "new_set": "↻ New set",
    "classic_prefer": "Prefer untimed practice?",
    "classic_open": "Open the classic practice set",
    "classic_note": "(answers hidden until you reveal them).",
    "back_to_solver": "← Back to solver",
    "nav_back": "Back",
    "nav_back_test_confirm": "Your test is still running. If you "
                             "leave now, your answers will be lost.",
    "result_heading": "Quiz result 🏆",
    "score_label": "Score:",
    "your_answer_label": "Your answer:",
    "correct_answer_label": "correct answer:",
    "blank": "(blank)",
    "finished_in": "finished in",
    "new_quiz": "↻ New quiz",
    "quiz_topic_arithmetic": "Arithmetic",
    "quiz_topic_algebra": "Algebra",
    "quiz_topic_trig": "Trigonometry",
    "quiz_topic_stats": "Statistics",
    "diff_easy": "Easy",
    "diff_medium": "Medium",
    "diff_hard": "Hard",
    # history
    "history_heading": "History 🕘",
    "history_intro": "Questions you solved in this session, newest "
                     "first. Click one to see its full solution again.",
    "clear_history": "Clear history",
    "history_empty": "Nothing here yet — solve a question and it will "
                     "appear in this list.",
    # flash messages
    "flash_no_question": "Please enter a question.",
    "flash_photo_empty": "Could not read any question from the photo — "
                         "please use a clearer photo, or type the "
                         "question.",
    "flash_download_first": "Solve a question first, then download "
                            "its solution.",
    "flash_start_quiz": "Start a quiz first.",
    # JS status notes (index page)
    "js_voice_listening_btn": "🎙️ Listening… speak now",
    "js_voice_no_api": "Voice input is not available in this browser "
                       "— please try Chrome.",
    "js_voice_denied": "Microphone permission was not given — please "
                       "allow the mic in your browser settings.",
    "js_voice_failed": "Could not understand the voice, please try "
                       "again.",
    "js_voice_speak": "Speak now, I am listening…",
    "js_voice_call_listening": "Voice call — listening… speak your question",
    "js_voice_call_speaking": "Ganitra is speaking…",
    "js_voice_call_thinking": "Voice call — thinking…",
    "js_photo_unavailable": "The photo feature has not loaded yet — "
                            "please refresh the page and try again.",
    "js_photo_reading": "Reading the photo… ⏳ (printed questions read "
                        "most clearly)",
    "js_photo_not_found": "No question found in the photo — send a "
                          "clear, straight photo again, or type the "
                          "question.",
    "js_photo_sending": "Question found — sending…",
    "js_photo_check": "I read this question from your photo — please check it, fix any mistake, then press Solve.",
    # Wave 67: the ONE-line not-found answer (Suraj: gibberish /
    # unsolved input gets just this line, no long guide card).
    # Wave 204 (Suraj, 20 Nov 2026): the KEY keeps its name
    # (internal label), but the text is retired forever —
    # the terminal line is now the kind clarification line.
    "answer_not_found": "I didn't understand that — type "
                        "your maths question a little "
                        "clearly and I'll solve it right "
                        "away.",
    "js_file_reading": "Reading the file… ⏳",
    "js_file_unsupported": "I can't read this file type yet — please send a photo, a PDF, a Word (.docx) or a text (.txt) file.",
    "js_file_too_large": "That file is too big — please send a file under 2 MB.",
    # Wave 144: file/PDF system messages stay English or
    # Hinglish (Roman) in EVERY language (Suraj's standing
    # rule for system messages) — every locale carries these
    # same lines, never a translated-script rendering.
    "js_file_check": "I read this from your file — please check it, fix any mistake, then press Solve.",
    "js_pdf_reading": "Reading the PDF… ⏳",
    "js_pdf_unavailable": "The PDF reader could not load — please check your connection and try again, or send a photo of the page.",
    "js_photo_error": "There was a problem reading the photo — please "
                      "try again or type the question.",
}

STRINGS = {"en": _EN}

_HI = {
    "tagline": "गणित, चरण-दर-चरण हल किया गया",
    "lang_label": "भाषा:",
    "nav_solve": "हल करें",
    "nav_practice": "अभ्यास",
    "nav_history": "इतिहास",
    "footer_powered": "Flask + SymPy द्वारा संचालित",
    "hero_tag": "कोई भी गणित का प्रश्न पूछिए — कुछ ही सेकंड में स्पष्ट, "
                "चरण-दर-चरण हल पाइए। कक्षा 10 से इंजीनियरिंग स्तर तक।",
    "enter_question": "गणित का प्रश्न लिखिए:",
    "question_placeholder": "जैसे, 2x+3=7 हल कीजिए, 0 से 1 तक x^2 का "
                            "समाकलन, sin 30 का मान, x^2 - 3x + 2 का ग्राफ़",
    "voice_btn": "🎤 बोलकर प्रश्न पूछिए",
    "voice_call_btn": "📞 वॉइस कॉल",
    "voice_call_end": "कॉल खत्म करें",
    "photo_btn": "📷 फ़ोटो से प्रश्न",
    "attach_gallery": "🖼️ गैलरी से फ़ोटो",
    "attach_file": "📎 फ़ाइल चुनो",
    "solve_btn": "हल कीजिए →",
    "topics_heading": "यह सब कुछ हल कर सकता है",
    "topics_sub": "17 विषय क्षेत्र — हर उत्तर के साथ पूरी विधि।",
    "how_heading": "यह कैसे काम करता है",
    "how_sub": "तीन चरण, कोई साइन-अप नहीं।",
    "how1_title": "लिखिए, बोलिए या फ़ोटो भेजिए",
    "how1_text": "प्रश्न लिखिए, बोलकर पूछिए 🎤, या नोटबुक की फ़ोटो भेज "
                 "दीजिए 📷।",
    "how2_title": "हर चरण देखिए",
    "how2_text": "सॉल्वर केवल अंतिम उत्तर नहीं, पूरी विधि दिखाता है।",
    "how3_title": "सहेजिए और अभ्यास कीजिए",
    "how3_text": "हल को .txt फ़ाइल में डाउनलोड कीजिए, इतिहास में फिर "
                 "देखिए, या अभ्यास में समयबद्ध क्विज़ दीजिए।",
    "t_arithmetic": "अंकगणित",
    "t_algebra": "बीजगणित",
    "t_exponents_logs": "घातांक और लघुगणक",
    "t_trigonometry": "त्रिकोणमिति",
    "t_calculus": "कलन (कैलकुलस)",
    "t_transforms": "रूपांतरण और श्रेणियाँ",
    "t_linear_algebra": "रैखिक बीजगणित",
    "t_geometry": "ज्यामिति",
    "t_statistics": "सांख्यिकी और प्रायिकता",
    "t_distributions": "प्रायिकता बंटन",
    "t_number_theory": "संख्या सिद्धांत",
    "t_sequences": "अनुक्रम और श्रेणियाँ",
    "t_complex": "सम्मिश्र संख्याएँ",
    "t_sets": "समुच्चय",
    "t_units": "इकाई रूपांतरण",
    "t_word_problems": "शाब्दिक प्रश्न",
    "t_graphs": "ग्राफ़",
    "question_heading": "प्रश्न",
    "answer_heading": "उत्तर",
    "understood_as": "इस प्रकार समझा गया:",
    "full_result": "पूरा परिणाम (JSON)",
    "download_link": "⬇ हल डाउनलोड कीजिए (.txt)",
    "ask_another": "← दूसरा प्रश्न पूछिए",
    "explanation_heading": "💡 व्याख्या",
    "photo_heading": "📷 आपकी फ़ोटो से पढ़ा गया प्रश्न",
    "photo_text": "यह प्रश्न आपकी फ़ोटो से पढ़ा गया है — यदि कुछ ग़लत "
                  "लगे तो उसे ठीक करके 'हल कीजिए' दबाइए। (OCR कभी-कभी "
                  "अंक या चिह्न ग़लत पढ़ देता है, इसलिए पहले पाठ जाँच "
                  "लीजिए।)",
    "photo_fix_btn": "ठीक करके हल कीजिए →",
    "photo_below": "नीचे पढ़े गए प्रश्न का उत्तर दिया गया है:",
    "file_heading": "📄 आपकी फ़ाइल से पढ़ा गया प्रश्न",
    "file_text": "यह प्रश्न आपकी फ़ाइल से पढ़ा गया है — यदि कुछ "
                 "ग़लत लगे तो उसे ठीक करके 'हल कीजिए' दबाइए।",
    "file_ocr_text": "इस फ़ाइल का पृष्ठ फ़ोटो की तरह पढ़ा गया है "
                     "— यदि कुछ ग़लत लगे तो उसे ठीक करके 'हल "
                     "कीजिए' दबाइए। (OCR कभी-कभी अंक या चिह्न ग़लत "
                     "पढ़ देता है, इसलिए पहले पाठ जाँच लीजिए।)",
    "quiz_heading": "समयबद्ध क्विज़ 🎯",
    "quiz_intro": "विषय और कठिनाई चुनिए — आपको {count} प्रश्न और "
                  "{seconds} सेकंड मिलेंगे। उत्तर जमा करने पर जाँचे "
                  "जाएँगे।",
    "topic_label": "विषय",
    "difficulty_label": "कठिनाई",
    "start_quiz": "क्विज़ शुरू कीजिए",
    "restart_quiz": "क्विज़ फिर शुरू कीजिए",
    "time_left": "⏱ शेष समय:",
    "your_answer_ph": "आपका उत्तर",
    "submit_answers": "उत्तर जमा कीजिए",
    "practice_heading": "अभ्यास प्रश्न",
    "practice_intro": "पहले हर प्रश्न स्वयं हल करने का प्रयास कीजिए, "
                      "फिर उत्तर देखिए। नए समूह के लिए पृष्ठ फिर से "
                      "लोड कीजिए।",
    "show_answer": "उत्तर देखिए",
    "new_set": "↻ नया समूह",
    "classic_prefer": "बिना समय-सीमा के अभ्यास चाहिए?",
    "classic_open": "क्लासिक अभ्यास समूह खोलिए",
    "classic_note": "(उत्तर तब तक छिपे रहेंगे जब तक आप उन्हें न खोलें)।",
    "back_to_solver": "← सॉल्वर पर वापस",
    "nav_back": "वापस",
    "nav_back_test_confirm": "आपकी परीक्षा अभी चल रही है। अभी जाने "
                             "पर आपके उत्तर चले जाएँगे।",
    "result_heading": "क्विज़ परिणाम 🏆",
    "score_label": "अंक:",
    "your_answer_label": "आपका उत्तर:",
    "correct_answer_label": "सही उत्तर:",
    "blank": "(खाली)",
    "finished_in": "समय लगा",
    "new_quiz": "↻ नया क्विज़",
    "quiz_topic_arithmetic": "अंकगणित",
    "quiz_topic_algebra": "बीजगणित",
    "quiz_topic_trig": "त्रिकोणमिति",
    "quiz_topic_stats": "सांख्यिकी",
    "diff_easy": "आसान",
    "diff_medium": "मध्यम",
    "diff_hard": "कठिन",
    "history_heading": "इतिहास 🕘",
    "history_intro": "इस सत्र में आपके द्वारा हल किए गए प्रश्न, नवीनतम "
                     "पहले। पूरा हल फिर देखने के लिए किसी एक पर क्लिक "
                     "कीजिए।",
    "clear_history": "इतिहास साफ़ कीजिए",
    "history_empty": "अभी यहाँ कुछ नहीं है — एक प्रश्न हल कीजिए, वह "
                     "इस सूची में दिखाई देगा।",
    "flash_no_question": "कृपया कोई प्रश्न लिखिए।",
    "flash_photo_empty": "फ़ोटो से कोई प्रश्न नहीं पढ़ा जा सका — कृपया "
                         "साफ़ फ़ोटो का उपयोग कीजिए, या प्रश्न लिख "
                         "दीजिए।",
    "flash_download_first": "पहले कोई प्रश्न हल कीजिए, फिर उसका हल "
                            "डाउनलोड कीजिए।",
    "flash_start_quiz": "पहले क्विज़ शुरू कीजिए।",
    "js_voice_listening_btn": "🎙️ सुन रहा हूँ… बोलिए",
    "js_voice_no_api": "इस ब्राउज़र में आवाज़ से प्रश्न पूछना उपलब्ध "
                       "नहीं है — Chrome में प्रयास कीजिए।",
    "js_voice_denied": "माइक की अनुमति नहीं मिली — ब्राउज़र सेटिंग में "
                       "माइक की अनुमति दीजिए।",
    "js_voice_failed": "आवाज़ समझ नहीं आई, फिर से प्रयास कीजिए।",
    "js_voice_speak": "बोलिए, मैं सुन रहा हूँ…",
    "js_voice_call_listening": "वॉइस कॉल — सुन रहा हूँ… अपना सवाल बोलिए",
    "js_voice_call_speaking": "Ganitra बोल रहा है…",
    "js_voice_call_thinking": "वॉइस कॉल — सोच रहा हूँ…",
    "js_photo_unavailable": "फ़ोटो वाला फ़ीचर अभी लोड नहीं हुआ — पृष्ठ "
                            "फिर से लोड करके प्रयास कीजिए।",
    "js_photo_reading": "फ़ोटो पढ़ा जा रहा है… ⏳ (छपा हुआ प्रश्न सबसे "
                        "साफ़ पढ़ा जाता है)",
    "js_photo_not_found": "फ़ोटो में प्रश्न नहीं मिल पाया — साफ़, सीधी "
                          "फ़ोटो फिर भेजिए, या प्रश्न लिख दीजिए।",
    "js_photo_sending": "प्रश्न मिल गया — भेजा जा रहा है…",
    "js_photo_check": "मैंने यह प्रश्न आपकी फ़ोटो से पढ़ा है — कृपया जाँच लीजिए, कोई गलती हो तो ठीक करके Solve दबाइए।",
    # Wave 204: clarification line (see the en block).
    "answer_not_found": "समझ नहीं आया — गणित का सवाल थोड़ा "
                        "साफ़ लिखकर भेजिए, मैं तुरंत हल कर "
                        "दूँगा।",
    "js_file_reading": "File padh raha hoon… ⏳",
    "js_file_unsupported": "Ye file type main abhi nahi padh sakta — photo, PDF, Word (.docx) ya text (.txt) file bhejo.",
    "js_file_too_large": "Ye file bahut badi hai — 2 MB se chhoti file bhejo.",
    # Wave 144: system messages — Hinglish (Roman) only,
    # per Suraj's standing rule (see the _EN note).
    "js_file_check": "Ye sawal maine tumhari file se padha hai — check kar lo, koi galti ho to theek karke Solve dabao.",
    "js_pdf_reading": "PDF padh raha hoon… ⏳",
    "js_pdf_unavailable": "PDF reader load nahi ho paya — connection check karke phir try karo, ya page ki photo bhej do.",
    "js_photo_error": "फ़ोटो पढ़ने में समस्या आई — फिर प्रयास कीजिए या "
                      "प्रश्न लिख दीजिए।",
}

STRINGS["hi"] = _HI

_BN = {
    "tagline": "গণিত, ধাপে ধাপে সমাধান",
    "lang_label": "ভাষা:",
    "nav_solve": "সমাধান করুন",
    "nav_practice": "অনুশীলন",
    "nav_history": "ইতিহাস",
    "footer_powered": "Flask + SymPy দ্বারা চালিত",
    "hero_tag": "যেকোনো গণিতের প্রশ্ন জিজ্ঞাসা করুন — কয়েক সেকেন্ডে "
                "স্পষ্ট, ধাপে ধাপে সমাধান পান। দশম শ্রেণি থেকে "
                "ইঞ্জিনিয়ারিং স্তর পর্যন্ত।",
    "enter_question": "গণিতের প্রশ্ন লিখুন:",
    "question_placeholder": "যেমন, 2x+3=7 সমাধান করুন, 0 থেকে 1 "
                            "পর্যন্ত x^2-এর সমাকলন, sin 30-এর মান, "
                            "x^2 - 3x + 2-এর লেখচিত্র",
    "voice_btn": "🎤 বলে প্রশ্ন করুন",
    "voice_call_btn": "📞 ভয়েস কল",
    "voice_call_end": "কল শেষ করুন",
    "photo_btn": "📷 ছবি থেকে প্রশ্ন",
    "attach_gallery": "🖼️ গ্যালারি থেকে ছবি",
    "attach_file": "📎 ফাইল বেছে নাও",
    "solve_btn": "সমাধান করুন →",
    "topics_heading": "এটি যা যা সমাধান করতে পারে",
    "topics_sub": "17টি বিষয় ক্ষেত্র — প্রতিটি উত্তরের সঙ্গে সম্পূর্ণ "
                  "পদ্ধতি।",
    "how_heading": "এটি কীভাবে কাজ করে",
    "how_sub": "তিনটি ধাপ, সাইন-আপ লাগবে না।",
    "how1_title": "লিখুন, বলুন বা ছবি তুলুন",
    "how1_text": "প্রশ্নটি লিখুন, বলে জিজ্ঞাসা করুন 🎤, বা খাতার ছবি "
                 "পাঠান 📷।",
    "how2_title": "প্রতিটি ধাপ দেখুন",
    "how2_text": "সলভার শুধু চূড়ান্ত উত্তর নয়, সম্পূর্ণ পদ্ধতি দেখায়।",
    "how3_title": "সংরক্ষণ ও অনুশীলন",
    "how3_text": "সমাধানটি .txt ফাইলে ডাউনলোড করুন, ইতিহাসে আবার "
                 "দেখুন, বা অনুশীলনে সময়ভিত্তিক কুইজ দিন।",
    "t_arithmetic": "পাটিগণিত",
    "t_algebra": "বীজগণিত",
    "t_exponents_logs": "সূচক ও লগারিদম",
    "t_trigonometry": "ত্রিকোণমিতি",
    "t_calculus": "ক্যালকুলাস",
    "t_transforms": "রূপান্তর ও ধারা",
    "t_linear_algebra": "রৈখিক বীজগণিত",
    "t_geometry": "জ্যামিতি",
    "t_statistics": "পরিসংখ্যান ও সম্ভাবনা",
    "t_distributions": "সম্ভাবনা বণ্টন",
    "t_number_theory": "সংখ্যা তত্ত্ব",
    "t_sequences": "অনুক্রম ও ধারা",
    "t_complex": "জটিল সংখ্যা",
    "t_sets": "সেট",
    "t_units": "একক রূপান্তর",
    "t_word_problems": "শব্দের অঙ্ক",
    "t_graphs": "লেখচিত্র",
    "question_heading": "প্রশ্ন",
    "answer_heading": "উত্তর",
    "understood_as": "এভাবে বোঝা হয়েছে:",
    "full_result": "সম্পূর্ণ ফলাফল (JSON)",
    "download_link": "⬇ সমাধান ডাউনলোড করুন (.txt)",
    "ask_another": "← আরেকটি প্রশ্ন করুন",
    "explanation_heading": "💡 ব্যাখ্যা",
    "photo_heading": "📷 আপনার ছবি থেকে পড়া প্রশ্ন",
    "photo_text": "এই প্রশ্নটি আপনার ছবি থেকে পড়া হয়েছে — কিছু ভুল "
                  "মনে হলে ঠিক করে 'সমাধান করুন' চাপুন। (OCR মাঝে "
                  "মাঝে সংখ্যা বা চিহ্ন ভুল পড়ে, তাই আগে লেখাটি "
                  "যাচাই করুন।)",
    "photo_fix_btn": "ঠিক করে সমাধান করুন →",
    "photo_below": "নিচে পড়া প্রশ্নটির উত্তর দেওয়া হলো:",
    "file_heading": "📄 আপনার ফাইল থেকে পড়া প্রশ্ন",
    "file_text": "এই প্রশ্নটি আপনার ফাইল থেকে পড়া হয়েছে — কিছু "
                 "ভুল মনে হলে ঠিক করে 'সমাধান করুন' চাপুন।",
    "file_ocr_text": "এই ফাইলের পৃষ্ঠাটি ছবির মতো পড়া হয়েছে — "
                     "কিছু ভুল মনে হলে ঠিক করে 'সমাধান করুন' "
                     "চাপুন। (OCR মাঝে মাঝে সংখ্যা বা চিহ্ন ভুল "
                     "পড়ে, তাই আগে লেখাটি যাচাই করুন।)",
    "quiz_heading": "সময়ভিত্তিক কুইজ 🎯",
    "quiz_intro": "বিষয় ও কঠিনতা বেছে নিন — আপনি পাবেন {count}টি "
                  "প্রশ্ন এবং {seconds} সেকেন্ড। জমা দিলে উত্তর "
                  "যাচাই করা হবে।",
    "topic_label": "বিষয়",
    "difficulty_label": "কঠিনতা",
    "start_quiz": "কুইজ শুরু করুন",
    "restart_quiz": "কুইজ আবার শুরু করুন",
    "time_left": "⏱ বাকি সময়:",
    "your_answer_ph": "আপনার উত্তর",
    "submit_answers": "উত্তর জমা দিন",
    "practice_heading": "অনুশীলনের প্রশ্ন",
    "practice_intro": "প্রথমে প্রতিটি প্রশ্ন নিজে সমাধান করার চেষ্টা "
                      "করুন, তারপর উত্তর দেখুন। নতুন সেটের জন্য "
                      "পৃষ্ঠাটি আবার লোড করুন।",
    "show_answer": "উত্তর দেখুন",
    "new_set": "↻ নতুন সেট",
    "classic_prefer": "সময়সীমা ছাড়া অনুশীলন চান?",
    "classic_open": "ক্লাসিক অনুশীলন সেট খুলুন",
    "classic_note": "(আপনি না খুললে উত্তর লুকানো থাকবে)।",
    "back_to_solver": "← সলভারে ফিরুন",
    "nav_back": "পিছনে",
    "nav_back_test_confirm": "আপনার পরীক্ষা এখনও চলছে। এখন চলে গেলে "
                             "আপনার উত্তর হারিয়ে যাবে।",
    "result_heading": "কুইজের ফলাফল 🏆",
    "score_label": "স্কোর:",
    "your_answer_label": "আপনার উত্তর:",
    "correct_answer_label": "সঠিক উত্তর:",
    "blank": "(খালি)",
    "finished_in": "সময় লেগেছে",
    "new_quiz": "↻ নতুন কুইজ",
    "quiz_topic_arithmetic": "পাটিগণিত",
    "quiz_topic_algebra": "বীজগণিত",
    "quiz_topic_trig": "ত্রিকোণমিতি",
    "quiz_topic_stats": "পরিসংখ্যান",
    "diff_easy": "সহজ",
    "diff_medium": "মাঝারি",
    "diff_hard": "কঠিন",
    "history_heading": "ইতিহাস 🕘",
    "history_intro": "এই সেশনে আপনার সমাধান করা প্রশ্নসমূহ, নতুনটি "
                     "আগে। পুরো সমাধান আবার দেখতে যেকোনো একটিতে "
                     "ক্লিক করুন।",
    "clear_history": "ইতিহাস মুছুন",
    "history_empty": "এখানে এখনো কিছু নেই — একটি প্রশ্ন সমাধান করুন, "
                     "তা এই তালিকায় দেখা যাবে।",
    "flash_no_question": "অনুগ্রহ করে একটি প্রশ্ন লিখুন।",
    "flash_photo_empty": "ছবি থেকে কোনো প্রশ্ন পড়া যায়নি — অনুগ্রহ "
                         "করে পরিষ্কার ছবি ব্যবহার করুন, বা প্রশ্নটি "
                         "লিখে দিন।",
    "flash_download_first": "প্রথমে একটি প্রশ্ন সমাধান করুন, তারপর "
                            "তার সমাধান ডাউনলোড করুন।",
    "flash_start_quiz": "প্রথমে কুইজ শুরু করুন।",
    "js_voice_listening_btn": "🎙️ শুনছি… বলুন",
    "js_voice_no_api": "এই ব্রাউজারে কণ্ঠ ইনপুট উপলভ্য নয় — Chrome-এ "
                       "চেষ্টা করুন।",
    "js_voice_denied": "মাইকের অনুমতি পাওয়া যায়নি — ব্রাউজার "
                       "সেটিংসে মাইক অনুমোদন করুন।",
    "js_voice_failed": "কণ্ঠ বোঝা যায়নি, আবার চেষ্টা করুন।",
    "js_voice_speak": "বলুন, শুনছি…",
    "js_voice_call_listening": "ভয়েস কল — শুনছি… আপনার প্রশ্ন বলুন",
    "js_voice_call_speaking": "Ganitra বলছে…",
    "js_voice_call_thinking": "ভয়েস কল — ভাবছি…",
    "js_photo_unavailable": "ছবির ফিচারটি এখনো লোড হয়নি — পৃষ্ঠাটি "
                            "আবার লোড করে চেষ্টা করুন।",
    "js_photo_reading": "ছবি পড়া হচ্ছে… ⏳ (ছাপানো প্রশ্ন সবচেয়ে "
                        "স্পষ্ট পড়া যায়)",
    "js_photo_not_found": "ছবিতে প্রশ্ন পাওয়া যায়নি — পরিষ্কার, সোজা "
                          "ছবি আবার পাঠান, বা প্রশ্নটি লিখে দিন।",
    "js_photo_sending": "প্রশ্ন পাওয়া গেছে — পাঠানো হচ্ছে…",
    "js_photo_check": "আমি এই প্রশ্নটি আপনার ছবি থেকে পড়েছি — অনুগ্রহ করে যাচাই করুন, ভুল থাকলে ঠিক করে Solve চাপুন।",
    # Wave 204: clarification line (see the en block).
    "answer_not_found": "বুঝতে পারিনি — গণিতের প্রশ্নটা "
                        "একটু পরিষ্কার করে লিখে পাঠাও, আমি "
                        "সঙ্গে সঙ্গে সমাধান করে দেব।",
    "quiz_topic_circles": "বৃত্ত",
    "parent_account_note": "দয়া করে মনে রাখবেন: এই গণনাগুলি শিক্ষার্থীর Ganitra অ্যাকাউন্ট থেকে নেওয়া হয়েছে — My Progress-এ দেখানো প্রশ্ন করা এবং উত্তর দেওয়ার একই সংখ্যা।",
    "parent_account_stars_rule": "তারকা গণনার নিয়ম: প্রতি ৫টি উত্তর দেওয়া প্রশ্নের জন্য ১টি তারকা, এবং ৮০% বা তার বেশি নম্বর পাওয়া প্রতিটি পরীক্ষার জন্য আরও ১টি তারকা।",
    "js_file_reading": "ফাইল পড়ছি… ⏳",
    "js_file_unsupported": "এই ধরনের ফাইল আমি এখনো পড়তে পারি না — ছবি, PDF, Word (.docx) বা text (.txt) ফাইল পাঠাও।",
    "js_file_too_large": "ফাইলটা খুব বড় — 2 MB-এর ছোট ফাইল পাঠাও।",
    # Wave 144: system messages stay English in every
    # language (Suraj's standing rule) — not translated.
    "js_file_check": "I read this from your file — please check it, fix any mistake, then press Solve.",
    "js_pdf_reading": "Reading the PDF… ⏳",
    "js_pdf_unavailable": "The PDF reader could not load — please check your connection and try again, or send a photo of the page.",
    "js_photo_error": "ছবি পড়তে সমস্যা হয়েছে — আবার চেষ্টা করুন বা "
                      "প্রশ্নটি লিখে দিন।",
}

STRINGS["bn"] = _BN

_MR = {
    "tagline": "गणित, टप्प्याटप्पाने सोडवलेले",
    "lang_label": "भाषा:",
    "nav_solve": "सोडवा",
    "nav_practice": "सराव",
    "nav_history": "इतिहास",
    "footer_powered": "Flask + SymPy द्वारे संचालित",
    "hero_tag": "कोणताही गणिताचा प्रश्न विचारा — काही सेकंदांत स्पष्ट, "
                "टप्प्याटप्पाने उत्तर मिळवा. इयत्ता 10वी ते अभियांत्रिकी "
                "पातळीपर्यंत.",
    "enter_question": "गणिताचा प्रश्न लिहा:",
    "question_placeholder": "उदा., 2x+3=7 सोडवा, 0 ते 1 पर्यंत x^2 चे "
                            "समाकलन, sin 30 चे मूल्य, x^2 - 3x + 2 चा "
                            "आलेख",
    "voice_btn": "🎤 बोलून प्रश्न विचारा",
    "voice_call_btn": "📞 व्हॉइस कॉल",
    "voice_call_end": "कॉल संपवा",
    "photo_btn": "📷 फोटोवरून प्रश्न",
    "attach_gallery": "🖼️ गॅलरीतून फोटो",
    "attach_file": "📎 फाइल निवडा",
    "solve_btn": "सोडवा →",
    "topics_heading": "हे सगळं सोडवू शकतं",
    "topics_sub": "17 विषय क्षेत्रे — प्रत्येक उत्तरासोबत संपूर्ण पद्धत.",
    "how_heading": "हे कसं काम करतं",
    "how_sub": "तीन टप्पे, साइन-अप नको.",
    "how1_title": "लिहा, बोला किंवा फोटो काढा",
    "how1_text": "प्रश्न लिहा, बोलून विचारा 🎤, किंवा वहीचा फोटो "
                 "पाठवा 📷.",
    "how2_title": "प्रत्येक टप्पा पहा",
    "how2_text": "सॉल्व्हर फक्त अंतिम उत्तर नाही, संपूर्ण पद्धत दाखवतो.",
    "how3_title": "जतन करा आणि सराव करा",
    "how3_text": "उत्तर .txt फाईलमध्ये डाउनलोड करा, इतिहासात पुन्हा "
                 "पहा, किंवा सरावात वेळेवर आधारित क्विझ द्या.",
    "t_arithmetic": "अंकगणित",
    "t_algebra": "बीजगणित",
    "t_exponents_logs": "घातांक आणि लॉगॅरिदम",
    "t_trigonometry": "त्रिकोणमिती",
    "t_calculus": "कलनशास्त्र (कॅल्क्युलस)",
    "t_transforms": "रूपांतरणे आणि श्रेणी",
    "t_linear_algebra": "रेषीय बीजगणित",
    "t_geometry": "भूमिती",
    "t_statistics": "सांख्यिकी आणि संभाव्यता",
    "t_distributions": "संभाव्यता वितरण",
    "t_number_theory": "संख्या सिद्धांत",
    "t_sequences": "अनुक्रम आणि श्रेणी",
    "t_complex": "संमिश्र संख्या",
    "t_sets": "संच",
    "t_units": "एकक रूपांतरण",
    "t_word_problems": "शाब्दिक उदाहरणे",
    "t_graphs": "आलेख",
    "question_heading": "प्रश्न",
    "answer_heading": "उत्तर",
    "understood_as": "असे समजले:",
    "full_result": "संपूर्ण निकाल (JSON)",
    "download_link": "⬇ उत्तर डाउनलोड करा (.txt)",
    "ask_another": "← दुसरा प्रश्न विचारा",
    "explanation_heading": "💡 स्पष्टीकरण",
    "photo_heading": "📷 तुमच्या फोटोवरून वाचलेला प्रश्न",
    "photo_text": "हा प्रश्न तुमच्या फोटोवरून वाचला आहे — काही चूक "
                  "वाटल्यास दुरुस्त करून 'सोडवा' दाबा. (OCR कधी कधी "
                  "अंक किंवा चिन्ह चुकीचे वाचते, म्हणून आधी मजकूर "
                  "तपासा.)",
    "photo_fix_btn": "दुरुस्त करून सोडवा →",
    "photo_below": "खाली वाचलेल्या प्रश्नाचे उत्तर दिले आहे:",
    "file_heading": "📄 तुमच्या फाइलवरून वाचलेला प्रश्न",
    "file_text": "हा प्रश्न तुमच्या फाइलवरून वाचला आहे — काही चूक "
                 "वाटल्यास दुरुस्त करून 'सोडवा' दाबा.",
    "file_ocr_text": "या फाइलचं पान फोटोप्रमाणे वाचलं आहे — काही "
                     "चूक वाटल्यास दुरुस्त करून 'सोडवा' दाबा. (OCR "
                     "कधी कधी अंक किंवा चिन्ह चुकीचे वाचते, म्हणून "
                     "आधी मजकूर तपासा.)",
    "quiz_heading": "वेळेवर आधारित क्विझ 🎯",
    "quiz_intro": "विषय आणि कठीणपणा निवडा — तुम्हाला {count} प्रश्न "
                  "आणि {seconds} सेकंद मिळतील. उत्तरं सबमिट केल्यावर "
                  "तपासली जातील.",
    "topic_label": "विषय",
    "difficulty_label": "कठीणपणा",
    "start_quiz": "क्विझ सुरू करा",
    "restart_quiz": "क्विझ पुन्हा सुरू करा",
    "time_left": "⏱ उरलेली वेळ:",
    "your_answer_ph": "तुमचे उत्तर",
    "submit_answers": "उत्तरे सबमिट करा",
    "practice_heading": "सराव प्रश्न",
    "practice_intro": "आधी प्रत्येक प्रश्न स्वतः सोडवण्याचा प्रयत्न "
                      "करा, मग उत्तर पहा. नवीन संचासाठी पृष्ठ पुन्हा "
                      "लोड करा.",
    "show_answer": "उत्तर पहा",
    "new_set": "↻ नवीन संच",
    "classic_prefer": "वेळेच्या मर्यादेशिवाय सराव हवा?",
    "classic_open": "क्लासिक सराव संच उघडा",
    "classic_note": "(तुम्ही उघडेपर्यंत उत्तरे लपलेली राहतील).",
    "back_to_solver": "← सॉल्व्हरकडे परत",
    "nav_back": "मागे",
    "nav_back_test_confirm": "तुमची परीक्षा अजून सुरू आहे. आता "
                             "गेल्यास तुमची उत्तरे हरवतील.",
    "result_heading": "क्विझचा निकाल 🏆",
    "score_label": "गुण:",
    "your_answer_label": "तुमचे उत्तर:",
    "correct_answer_label": "बरोबर उत्तर:",
    "blank": "(रिक्त)",
    "finished_in": "लागलेला वेळ",
    "new_quiz": "↻ नवीन क्विझ",
    "quiz_topic_arithmetic": "अंकगणित",
    "quiz_topic_algebra": "बीजगणित",
    "quiz_topic_trig": "त्रिकोणमिती",
    "quiz_topic_stats": "सांख्यिकी",
    "diff_easy": "सोपे",
    "diff_medium": "मध्यम",
    "diff_hard": "कठीण",
    "history_heading": "इतिहास 🕘",
    "history_intro": "या सत्रात तुम्ही सोडवलेले प्रश्न, नवीन आधी. "
                     "संपूर्ण उत्तर पुन्हा पाहण्यासाठी कोणत्याही "
                     "एकावर क्लिक करा.",
    "clear_history": "इतिहास साफ करा",
    "history_empty": "इथे अजून काही नाही — एक प्रश्न सोडवा, तो या "
                     "यादीत दिसेल.",
    "flash_no_question": "कृपया एक प्रश्न लिहा.",
    "flash_photo_empty": "फोटोवरून कोणताही प्रश्न वाचता आला नाही — "
                         "कृपया स्पष्ट फोटो वापरा, किंवा प्रश्न लिहा.",
    "flash_download_first": "आधी एक प्रश्न सोडवा, मग त्याचे उत्तर "
                            "डाउनलोड करा.",
    "flash_start_quiz": "आधी क्विझ सुरू करा.",
    "js_voice_listening_btn": "🎙️ ऐकतोय… बोला",
    "js_voice_no_api": "या ब्राउझरमध्ये आवाजाने प्रश्न विचारणे उपलब्ध "
                       "नाही — Chrome मध्ये प्रयत्न करा.",
    "js_voice_denied": "माइकची परवानगी मिळाली नाही — ब्राउझर सेटिंगमध्ये "
                       "माइकला परवानगी द्या.",
    "js_voice_failed": "आवाज समजला नाही, पुन्हा प्रयत्न करा.",
    "js_voice_speak": "बोला, मी ऐकतोय…",
    "js_voice_call_listening": "व्हॉइस कॉल — ऐकतोय… तुमचा प्रश्न बोला",
    "js_voice_call_speaking": "Ganitra बोलतोय…",
    "js_voice_call_thinking": "व्हॉइस कॉल — विचार करतोय…",
    "js_photo_unavailable": "फोटोचे वैशिष्ट्य अजून लोड झाले नाही — "
                            "पृष्ठ पुन्हा लोड करून प्रयत्न करा.",
    "js_photo_reading": "फोटो वाचत आहे… ⏳ (छापील प्रश्न सर्वात स्पष्ट "
                        "वाचला जातो)",
    "js_photo_not_found": "फोटोमध्ये प्रश्न सापडला नाही — स्पष्ट, सरळ "
                          "फोटो पुन्हा पाठवा, किंवा प्रश्न लिहा.",
    "js_photo_sending": "प्रश्न सापडला — पाठवत आहे…",
    "js_photo_check": "मी हा प्रश्न तुमच्या फोटोवरून वाचला आहे — कृपया तपासा, चूक असल्यास दुरुस्त करून Solve दाबा.",
    # Wave 204: clarification line (see the en block).
    "answer_not_found": "समजलं नाही — गणिताचा प्रश्न थोडा "
                        "स्पष्ट लिहून पाठवा, मी लगेच सोडवून "
                        "देईन.",
    "js_file_reading": "फाइल वाचत आहे… ⏳",
    "js_file_unsupported": "हा फाइल प्रकार मी अजून वाचू शकत नाही — फोटो, PDF, Word (.docx) किंवा text (.txt) फाइल पाठव.",
    "js_file_too_large": "ही फाइल खूप मोठी आहे — 2 MB पेक्षा लहान फाइल पाठव.",
    # Wave 144: system messages stay English in every
    # language (Suraj's standing rule) — not translated.
    "js_file_check": "I read this from your file — please check it, fix any mistake, then press Solve.",
    "js_pdf_reading": "Reading the PDF… ⏳",
    "js_pdf_unavailable": "The PDF reader could not load — please check your connection and try again, or send a photo of the page.",
    "js_photo_error": "फोटो वाचण्यात अडचण आली — पुन्हा प्रयत्न करा किंवा "
                      "प्रश्न लिहा.",
}

STRINGS["mr"] = _MR

_TA = {
    "tagline": "கணிதம் — படிப்படியான தீர்வுகள்",
    "lang_label": "மொழி:",
    "nav_solve": "தீர்க்கவும்",
    "nav_practice": "பயிற்சி",
    "nav_history": "வரலாறு",
    "footer_powered": "Flask + SymPy ஆல் இயக்கப்படுகிறது",
    "hero_tag": "எந்தக் கணிதக் கேள்வியையும் கேளுங்கள் — சில "
                "விநாடிகளில் தெளிவான, படிப்படியான தீர்வைப் "
                "பெறுங்கள். 10ஆம் வகுப்பு முதல் பொறியியல் நிலை வரை.",
    "enter_question": "கணிதக் கேள்வியை உள்ளிடவும்:",
    "question_placeholder": "எ.கா., 2x+3=7 ஐத் தீர்க்கவும், 0 முதல் 1 "
                            "வரை x^2 இன் தொகையீடு, sin 30 இன் மதிப்பு, "
                            "x^2 - 3x + 2 இன் வரைபடம்",
    "voice_btn": "🎤 பேசிக் கேளுங்கள்",
    "voice_call_btn": "📞 குரல் அழைப்பு",
    "voice_call_end": "அழைப்பை முடி",
    "photo_btn": "📷 புகைப்படத்திலிருந்து கேள்வி",
    "attach_gallery": "🖼️ கேலரியிலிருந்து புகைப்படம்",
    "attach_file": "📎 கோப்பைத் தேர்ந்தெடு",
    "solve_btn": "தீர்க்கவும் →",
    "topics_heading": "இது தீர்க்கக்கூடிய அனைத்தும்",
    "topics_sub": "17 தலைப்புப் பகுதிகள் — ஒவ்வொரு பதிலுடனும் முழு "
                  "செயல்முறையும்.",
    "how_heading": "இது எப்படி செயல்படுகிறது",
    "how_sub": "மூன்று படிகள், பதிவு தேவையில்லை.",
    "how1_title": "தட்டச்சு செய்யவும், பேசவும் அல்லது புகைப்படம் "
                  "எடுக்கவும்",
    "how1_text": "கேள்வியைத் தட்டச்சு செய்யவும், பேசிக் கேட்கவும் 🎤, "
                 "அல்லது குறிப்பேட்டின் புகைப்படத்தை அனுப்பவும் 📷.",
    "how2_title": "ஒவ்வொரு படியையும் பாருங்கள்",
    "how2_text": "தீர்வாளர் இறுதிப் பதிலை மட்டுமல்ல, முழு "
                 "செயல்முறையையும் காட்டுகிறது.",
    "how3_title": "சேமித்துப் பயிற்சி செய்யவும்",
    "how3_text": "தீர்வை .txt கோப்பாகப் பதிவிறக்கவும், வரலாற்றில் "
                 "மீண்டும் பார்க்கவும், அல்லது பயிற்சியில் நேர "
                 "வினாடிவினாவை முயற்சிக்கவும்.",
    "t_arithmetic": "எண்கணிதம்",
    "t_algebra": "இயற்கணிதம்",
    "t_exponents_logs": "அடுக்குகள் மற்றும் மடக்கைகள்",
    "t_trigonometry": "முக்கோணவியல்",
    "t_calculus": "நுண்கணிதம் (கால்குலஸ்)",
    "t_transforms": "மாற்றங்கள் மற்றும் தொடர்கள்",
    "t_linear_algebra": "நேரியல் இயற்கணிதம்",
    "t_geometry": "வடிவியல்",
    "t_statistics": "புள்ளியியல் மற்றும் நிகழ்தகவு",
    "t_distributions": "நிகழ்தகவு பரவல்கள்",
    "t_number_theory": "எண் கோட்பாடு",
    "t_sequences": "தொடர்வரிசைகள் மற்றும் தொடர்கள்",
    "t_complex": "சிக்கல் எண்கள்",
    "t_sets": "கணங்கள்",
    "t_units": "அலகு மாற்றம்",
    "t_word_problems": "வார்த்தைக் கணக்குகள்",
    "t_graphs": "வரைபடங்கள்",
    "question_heading": "கேள்வி",
    "answer_heading": "பதில்",
    "understood_as": "இவ்வாறு புரிந்துகொள்ளப்பட்டது:",
    "full_result": "முழு முடிவு (JSON)",
    "download_link": "⬇ தீர்வைப் பதிவிறக்கவும் (.txt)",
    "ask_another": "← மற்றொரு கேள்வி கேளுங்கள்",
    "explanation_heading": "💡 விளக்கம்",
    "photo_heading": "📷 உங்கள் புகைப்படத்திலிருந்து படிக்கப்பட்ட "
                     "கேள்வி",
    "photo_text": "இந்தக் கேள்வி உங்கள் புகைப்படத்திலிருந்து "
                  "படிக்கப்பட்டது — ஏதேனும் தவறாகத் தோன்றினால் "
                  "சரிசெய்து 'தீர்க்கவும்' என்பதை அழுத்தவும். (OCR "
                  "சில நேரங்களில் எண் அல்லது குறியைத் தவறாகப் "
                  "படிக்கலாம், எனவே முதலில் உரையைச் சரிபார்க்கவும்.)",
    "photo_fix_btn": "சரிசெய்து தீர்க்கவும் →",
    "photo_below": "கீழே படிக்கப்பட்ட கேள்விக்கான பதில் உள்ளது:",
    "file_heading": "📄 உங்கள் கோப்பிலிருந்து படிக்கப்பட்ட "
                    "கேள்வி",
    "file_text": "இந்தக் கேள்வி உங்கள் கோப்பிலிருந்து "
                 "படிக்கப்பட்டது — ஏதேனும் தவறாகத் தோன்றினால் "
                 "சரிசெய்து 'தீர்க்கவும்' என்பதை அழுத்தவும்.",
    "file_ocr_text": "இந்தக் கோப்பின் பக்கம் புகைப்படம் போலப் "
                     "படிக்கப்பட்டது — ஏதேனும் தவறாகத் "
                     "தோன்றினால் சரிசெய்து 'தீர்க்கவும்' என்பதை "
                     "அழுத்தவும். (OCR சில நேரங்களில் எண் அல்லது "
                     "குறியைத் தவறாகப் படிக்கலாம், எனவே முதலில் "
                     "உரையைச் சரிபார்க்கவும்.)",
    "quiz_heading": "நேர வினாடிவினா 🎯",
    "quiz_intro": "தலைப்பு மற்றும் கடினத்தைத் தேர்ந்தெடுக்கவும் — "
                  "உங்களுக்கு {count} கேள்விகளும் {seconds} "
                  "விநாடிகளும் கிடைக்கும். சமர்ப்பிக்கும்போது "
                  "பதில்கள் சரிபார்க்கப்படும்.",
    "topic_label": "தலைப்பு",
    "difficulty_label": "கடினம்",
    "start_quiz": "வினாடிவினாவைத் தொடங்கவும்",
    "restart_quiz": "வினாடிவினாவை மீண்டும் தொடங்கவும்",
    "time_left": "⏱ மீதமுள்ள நேரம்:",
    "your_answer_ph": "உங்கள் பதில்",
    "submit_answers": "பதில்களைச் சமர்ப்பிக்கவும்",
    "practice_heading": "பயிற்சிக் கேள்விகள்",
    "practice_intro": "முதலில் ஒவ்வொரு கேள்வியையும் நீங்களே தீர்க்க "
                      "முயற்சிக்கவும், பிறகு பதிலைப் பார்க்கவும். "
                      "புதிய தொகுப்புக்குப் பக்கத்தை மீண்டும் "
                      "ஏற்றவும்.",
    "show_answer": "பதிலைக் காட்டவும்",
    "new_set": "↻ புதிய தொகுப்பு",
    "classic_prefer": "நேர வரம்பில்லாத பயிற்சி வேண்டுமா?",
    "classic_open": "கிளாசிக் பயிற்சித் தொகுப்பைத் திறக்கவும்",
    "classic_note": "(நீங்கள் வெளிப்படுத்தும் வரை பதில்கள் "
                    "மறைக்கப்பட்டிருக்கும்).",
    "back_to_solver": "← தீர்வாளருக்குத் திரும்பவும்",
    "nav_back": "பின்செல்",
    "nav_back_test_confirm": "உங்கள் தேர்வு இன்னும் நடந்து "
                             "கொண்டிருக்கிறது. இப்போது வெளியேறினால் "
                             "உங்கள் பதில்கள் தொலைந்துவிடும்.",
    "result_heading": "வினாடிவினா முடிவு 🏆",
    "score_label": "மதிப்பெண்:",
    "your_answer_label": "உங்கள் பதில்:",
    "correct_answer_label": "சரியான பதில்:",
    "blank": "(காலி)",
    "finished_in": "எடுத்த நேரம்",
    "new_quiz": "↻ புதிய வினாடிவினா",
    "quiz_topic_arithmetic": "எண்கணிதம்",
    "quiz_topic_algebra": "இயற்கணிதம்",
    "quiz_topic_trig": "முக்கோணவியல்",
    "quiz_topic_stats": "புள்ளியியல்",
    "diff_easy": "எளிது",
    "diff_medium": "நடுத்தரம்",
    "diff_hard": "கடினம்",
    "history_heading": "வரலாறு 🕘",
    "history_intro": "இந்த அமர்வில் நீங்கள் தீர்த்த கேள்விகள், "
                     "புதியவை முதலில். முழுத் தீர்வை மீண்டும் "
                     "பார்க்க எதையாவது கிளிக் செய்யவும்.",
    "clear_history": "வரலாற்றை அழிக்கவும்",
    "history_empty": "இங்கே இன்னும் எதுவும் இல்லை — ஒரு கேள்வியைத் "
                     "தீர்க்கவும், அது இந்தப் பட்டியலில் தோன்றும்.",
    "flash_no_question": "தயவுசெய்து ஒரு கேள்வியை உள்ளிடவும்.",
    "flash_photo_empty": "புகைப்படத்திலிருந்து எந்தக் கேள்வியையும் "
                         "படிக்க முடியவில்லை — தெளிவான புகைப்படத்தைப் "
                         "பயன்படுத்தவும், அல்லது கேள்வியைத் தட்டச்சு "
                         "செய்யவும்.",
    "flash_download_first": "முதலில் ஒரு கேள்வியைத் தீர்க்கவும், "
                            "பிறகு அதன் தீர்வைப் பதிவிறக்கவும்.",
    "flash_start_quiz": "முதலில் வினாடிவினாவைத் தொடங்கவும்.",
    "js_voice_listening_btn": "🎙️ கேட்கிறேன்… பேசுங்கள்",
    "js_voice_no_api": "இந்த உலாவியில் குரல் உள்ளீடு கிடைக்கவில்லை — "
                       "Chrome இல் முயற்சிக்கவும்.",
    "js_voice_denied": "மைக் அனுமதி வழங்கப்படவில்லை — உலாவி "
                       "அமைப்புகளில் மைக்கை அனுமதிக்கவும்.",
    "js_voice_failed": "குரலைப் புரிந்துகொள்ள முடியவில்லை, மீண்டும் "
                       "முயற்சிக்கவும்.",
    "js_voice_speak": "பேசுங்கள், கேட்கிறேன்…",
    "js_voice_call_listening": "குரல் அழைப்பு — கேட்கிறேன்… உங்கள் கேள்வியைச் சொல்லுங்கள்",
    "js_voice_call_speaking": "Ganitra பேசுகிறது…",
    "js_voice_call_thinking": "குரல் அழைப்பு — யோசிக்கிறேன்…",
    "js_photo_unavailable": "புகைப்பட அம்சம் இன்னும் ஏற்றப்படவில்லை — "
                            "பக்கத்தைப் புதுப்பித்து மீண்டும் "
                            "முயற்சிக்கவும்.",
    "js_photo_reading": "புகைப்படத்தைப் படிக்கிறேன்… ⏳ (அச்சிடப்பட்ட "
                        "கேள்விகள் மிகத் தெளிவாகப் படிக்கப்படும்)",
    "js_photo_not_found": "புகைப்படத்தில் கேள்வி கிடைக்கவில்லை — "
                          "தெளிவான, நேரான புகைப்படத்தை மீண்டும் "
                          "அனுப்பவும், அல்லது கேள்வியைத் தட்டச்சு "
                          "செய்யவும்.",
    "js_photo_sending": "கேள்வி கிடைத்தது — அனுப்புகிறேன்…",
    "js_photo_check": "இந்தக் கேள்வியை உங்கள் புகைப்படத்திலிருந்து படித்தேன் — சரிபார்த்து, தவறு இருந்தால் திருத்தி, Solve அழுத்தவும்.",
    # Wave 204: clarification line (see the en block).
    "answer_not_found": "புரியவில்லை — கணிதக் கேள்வியை "
                        "கொஞ்சம் தெளிவாக எழுதி "
                        "அனுப்புங்கள், உடனே தீர்த்து "
                        "தருகிறேன்.",
    "js_file_reading": "கோப்பைப் படிக்கிறேன்… ⏳",
    "js_file_unsupported": "இந்த வகை கோப்பை என்னால் இன்னும் படிக்க முடியாது — புகைப்படம், PDF, Word (.docx) அல்லது text (.txt) கோப்பை அனுப்பு.",
    "js_file_too_large": "அந்தக் கோப்பு மிகப் பெரியது — 2 MB-க்கு குறைவான கோப்பை அனுப்பு.",
    # Wave 144: system messages stay English in every
    # language (Suraj's standing rule) — not translated.
    "js_file_check": "I read this from your file — please check it, fix any mistake, then press Solve.",
    "js_pdf_reading": "Reading the PDF… ⏳",
    "js_pdf_unavailable": "The PDF reader could not load — please check your connection and try again, or send a photo of the page.",
    "js_photo_error": "புகைப்படத்தைப் படிப்பதில் சிக்கல் ஏற்பட்டது — "
                      "மீண்டும் முயற்சிக்கவும் அல்லது கேள்வியைத் "
                      "தட்டச்சு செய்யவும்.",
}

STRINGS["ta"] = _TA

_TE = {
    "tagline": "గణితం, దశలవారీగా పరిష్కరించబడింది",
    "lang_label": "భాష:",
    "nav_solve": "పరిష్కరించండి",
    "nav_practice": "అభ్యాసం",
    "nav_history": "చరిత్ర",
    "footer_powered": "Flask + SymPy ద్వారా నడుస్తుంది",
    "hero_tag": "ఏ గణిత ప్రశ్ననైనా అడగండి — కొన్ని సెకన్లలో స్పష్టమైన, "
                "దశలవారీ పరిష్కారం పొందండి. 10వ తరగతి నుండి "
                "ఇంజినీరింగ్ స్థాయి వరకు.",
    "enter_question": "గణిత ప్రశ్నను నమోదు చేయండి:",
    "question_placeholder": "ఉదా., 2x+3=7 ను పరిష్కరించండి, 0 నుండి 1 "
                            "వరకు x^2 యొక్క సమాకలనం, sin 30 విలువ, "
                            "x^2 - 3x + 2 గ్రాఫ్",
    "voice_btn": "🎤 మాట్లాడి అడగండి",
    "voice_call_btn": "📞 వాయిస్ కాల్",
    "voice_call_end": "కాల్ ముగించు",
    "photo_btn": "📷 ఫోటో నుండి ప్రశ్న",
    "attach_gallery": "🖼️ గ్యాలరీ నుండి ఫోటో",
    "attach_file": "📎 ఫైల్‌ను ఎంచుకోండి",
    "solve_btn": "పరిష్కరించండి →",
    "topics_heading": "ఇది పరిష్కరించగలిగినవన్నీ",
    "topics_sub": "17 అంశాల విభాగాలు — ప్రతి సమాధానంతో పూర్తి పద్ధతి.",
    "how_heading": "ఇది ఎలా పనిచేస్తుంది",
    "how_sub": "మూడు దశలు, సైన్-అప్ అవసరం లేదు.",
    "how1_title": "టైప్ చేయండి, మాట్లాడండి లేదా ఫోటో తీయండి",
    "how1_text": "ప్రశ్నను టైప్ చేయండి, మాట్లాడి అడగండి 🎤, లేదా "
                 "నోట్‌బుక్ ఫోటో పంపండి 📷.",
    "how2_title": "ప్రతి దశను చూడండి",
    "how2_text": "సాల్వర్ చివరి సమాధానం మాత్రమే కాకుండా పూర్తి "
                 "పద్ధతిని చూపిస్తుంది.",
    "how3_title": "సేవ్ చేసి అభ్యాసం చేయండి",
    "how3_text": "పరిష్కారాన్ని .txt ఫైల్‌గా డౌన్‌లోడ్ చేయండి, "
                 "చరిత్రలో మళ్లీ చూడండి, లేదా అభ్యాసంలో సమయ క్విజ్ "
                 "ఇవ్వండి.",
    "t_arithmetic": "అంకగణితం",
    "t_algebra": "బీజగణితం",
    "t_exponents_logs": "ఘాతాంకాలు మరియు లాగరిథమ్‌లు",
    "t_trigonometry": "త్రికోణమితి",
    "t_calculus": "కలన గణితం (కాల్కులస్)",
    "t_transforms": "రూపాంతరాలు మరియు శ్రేణులు",
    "t_linear_algebra": "రేఖీయ బీజగణితం",
    "t_geometry": "జ్యామితి",
    "t_statistics": "గణాంకాలు మరియు సంభావ్యత",
    "t_distributions": "సంభావ్యత పంపిణీలు",
    "t_number_theory": "సంఖ్యా సిద్ధాంతం",
    "t_sequences": "అనుక్రమాలు మరియు శ్రేణులు",
    "t_complex": "సంకీర్ణ సంఖ్యలు",
    "t_sets": "సమితులు",
    "t_units": "ప్రమాణ మార్పిడి",
    "t_word_problems": "పద సమస్యలు",
    "t_graphs": "గ్రాఫ్‌లు",
    "question_heading": "ప్రశ్న",
    "answer_heading": "సమాధానం",
    "understood_as": "ఇలా అర్థం చేసుకుంది:",
    "full_result": "పూర్తి ఫలితం (JSON)",
    "download_link": "⬇ పరిష్కారాన్ని డౌన్‌లోడ్ చేయండి (.txt)",
    "ask_another": "← మరో ప్రశ్న అడగండి",
    "explanation_heading": "💡 వివరణ",
    "photo_heading": "📷 మీ ఫోటో నుండి చదివిన ప్రశ్న",
    "photo_text": "ఈ ప్రశ్న మీ ఫోటో నుండి చదవబడింది — ఏదైనా తప్పుగా "
                  "అనిపిస్తే సరిచేసి 'పరిష్కరించండి' నొక్కండి. (OCR "
                  "కొన్నిసార్లు సంఖ్య లేదా గుర్తును తప్పుగా "
                  "చదువుతుంది, కాబట్టి ముందుగా వచనాన్ని తనిఖీ "
                  "చేయండి.)",
    "photo_fix_btn": "సరిచేసి పరిష్కరించండి →",
    "photo_below": "క్రింద చదివిన ప్రశ్నకు సమాధానం ఇవ్వబడింది:",
    "file_heading": "📄 మీ ఫైల్ నుండి చదివిన ప్రశ్న",
    "file_text": "ఈ ప్రశ్న మీ ఫైల్ నుండి చదవబడింది — ఏదైనా "
                 "తప్పుగా అనిపిస్తే సరిచేసి 'పరిష్కరించండి' "
                 "నొక్కండి.",
    "file_ocr_text": "ఈ ఫైల్ పేజీ ఫోటోలా చదవబడింది — ఏదైనా "
                     "తప్పుగా అనిపిస్తే సరిచేసి 'పరిష్కరించండి' "
                     "నొక్కండి. (OCR కొన్నిసార్లు సంఖ్య లేదా "
                     "గుర్తును తప్పుగా చదువుతుంది, కాబట్టి "
                     "ముందుగా వచనాన్ని తనిఖీ చేయండి.)",
    "quiz_heading": "సమయ క్విజ్ 🎯",
    "quiz_intro": "అంశం మరియు కష్టతను ఎంచుకోండి — మీకు {count} "
                  "ప్రశ్నలు మరియు {seconds} సెకన్లు లభిస్తాయి. "
                  "సమర్పించినప్పుడు సమాధానాలు తనిఖీ చేయబడతాయి.",
    "topic_label": "అంశం",
    "difficulty_label": "కష్టత",
    "start_quiz": "క్విజ్ ప్రారంభించండి",
    "restart_quiz": "క్విజ్ మళ్లీ ప్రారంభించండి",
    "time_left": "⏱ మిగిలిన సమయం:",
    "your_answer_ph": "మీ సమాధానం",
    "submit_answers": "సమాధానాలు సమర్పించండి",
    "practice_heading": "అభ్యాస ప్రశ్నలు",
    "practice_intro": "ముందుగా ప్రతి ప్రశ్నను మీరే పరిష్కరించడానికి "
                      "ప్రయత్నించండి, తర్వాత సమాధానం చూడండి. కొత్త "
                      "సెట్ కోసం పేజీని మళ్లీ లోడ్ చేయండి.",
    "show_answer": "సమాధానం చూపించండి",
    "new_set": "↻ కొత్త సెట్",
    "classic_prefer": "సమయ పరిమితి లేని అభ్యాసం కావాలా?",
    "classic_open": "క్లాసిక్ అభ్యాస సెట్ తెరవండి",
    "classic_note": "(మీరు చూపించే వరకు సమాధానాలు దాగి ఉంటాయి).",
    "back_to_solver": "← సాల్వర్‌కు తిరిగి వెళ్లండి",
    "nav_back": "వెనుకకు",
    "nav_back_test_confirm": "మీ పరీక్ష ఇంకా జరుగుతోంది. ఇప్పుడు "
                             "వెళితే మీ సమాధానాలు పోతాయి.",
    "result_heading": "క్విజ్ ఫలితం 🏆",
    "score_label": "స్కోరు:",
    "your_answer_label": "మీ సమాధానం:",
    "correct_answer_label": "సరైన సమాధానం:",
    "blank": "(ఖాళీ)",
    "finished_in": "పట్టిన సమయం",
    "new_quiz": "↻ కొత్త క్విజ్",
    "quiz_topic_arithmetic": "అంకగణితం",
    "quiz_topic_algebra": "బీజగణితం",
    "quiz_topic_trig": "త్రికోణమితి",
    "quiz_topic_stats": "గణాంకాలు",
    "diff_easy": "సులభం",
    "diff_medium": "మధ్యస్థం",
    "diff_hard": "కష్టం",
    "history_heading": "చరిత్ర 🕘",
    "history_intro": "ఈ సెషన్‌లో మీరు పరిష్కరించిన ప్రశ్నలు, కొత్తవి "
                     "ముందు. పూర్తి పరిష్కారాన్ని మళ్లీ చూడటానికి "
                     "ఏదైనా ఒకదానిపై క్లిక్ చేయండి.",
    "clear_history": "చరిత్రను తుడిచివేయండి",
    "history_empty": "ఇక్కడ ఇంకా ఏమీ లేదు — ఒక ప్రశ్నను "
                     "పరిష్కరించండి, అది ఈ జాబితాలో కనిపిస్తుంది.",
    "flash_no_question": "దయచేసి ఒక ప్రశ్నను నమోదు చేయండి.",
    "flash_photo_empty": "ఫోటో నుండి ఏ ప్రశ్నను చదవలేకపోయాము — "
                         "దయచేసి స్పష్టమైన ఫోటోను ఉపయోగించండి, లేదా "
                         "ప్రశ్నను టైప్ చేయండి.",
    "flash_download_first": "ముందుగా ఒక ప్రశ్నను పరిష్కరించండి, "
                            "తర్వాత దాని పరిష్కారాన్ని డౌన్‌లోడ్ "
                            "చేయండి.",
    "flash_start_quiz": "ముందుగా క్విజ్ ప్రారంభించండి.",
    "js_voice_listening_btn": "🎙️ వింటున్నాను… మాట్లాడండి",
    "js_voice_no_api": "ఈ బ్రౌజర్‌లో వాయిస్ ఇన్‌పుట్ అందుబాటులో లేదు — "
                       "Chrome లో ప్రయత్నించండి.",
    "js_voice_denied": "మైక్ అనుమతి ఇవ్వలేదు — బ్రౌజర్ సెట్టింగ్‌లలో "
                       "మైక్‌ను అనుమతించండి.",
    "js_voice_failed": "వాయిస్ అర్థం కాలేదు, మళ్లీ ప్రయత్నించండి.",
    "js_voice_speak": "మాట్లాడండి, వింటున్నాను…",
    "js_voice_call_listening": "వాయిస్ కాల్ — వింటున్నాను… మీ ప్రశ్న చెప్పండి",
    "js_voice_call_speaking": "Ganitra మాట్లాడుతోంది…",
    "js_voice_call_thinking": "వాయిస్ కాల్ — ఆలోచిస్తున్నాను…",
    "js_photo_unavailable": "ఫోటో ఫీచర్ ఇంకా లోడ్ కాలేదు — పేజీని "
                            "రిఫ్రెష్ చేసి మళ్లీ ప్రయత్నించండి.",
    "js_photo_reading": "ఫోటో చదువుతున్నాను… ⏳ (అచ్చువేసిన ప్రశ్నలు "
                        "అత్యంత స్పష్టంగా చదవబడతాయి)",
    "js_photo_not_found": "ఫోటోలో ప్రశ్న కనబడలేదు — స్పష్టమైన, నిటారు "
                          "ఫోటోను మళ్లీ పంపండి, లేదా ప్రశ్నను టైప్ "
                          "చేయండి.",
    "js_photo_sending": "ప్రశ్న దొరికింది — పంపుతున్నాను…",
    "js_photo_check": "ఈ ప్రశ్నను మీ ఫోటో నుండి చదివాను — దయచేసి తనిఖీ చేసి, పొరపాటు ఉంటే సరిచేసి, Solve నొక్కండి.",
    # Wave 204: clarification line (see the en block).
    "answer_not_found": "అర్థం కాలేదు — గణిత ప్రశ్నను "
                        "కొంచెం స్పష్టంగా రాసి పంపండి, "
                        "వెంటనే పరిష్కరించి ఇస్తాను.",
    "js_file_reading": "ఫైల్ చదువుతున్నాను… ⏳",
    "js_file_unsupported": "ఈ రకం ఫైల్‌ను నేను ఇంకా చదవలేను — ఫోటో, PDF, Word (.docx) లేదా text (.txt) ఫైల్ పంపు.",
    "js_file_too_large": "ఆ ఫైల్ చాలా పెద్దది — 2 MB కంటే చిన్న ఫైల్ పంపు.",
    # Wave 144: system messages stay English in every
    # language (Suraj's standing rule) — not translated.
    "js_file_check": "I read this from your file — please check it, fix any mistake, then press Solve.",
    "js_pdf_reading": "Reading the PDF… ⏳",
    "js_pdf_unavailable": "The PDF reader could not load — please check your connection and try again, or send a photo of the page.",
    "js_photo_error": "ఫోటో చదవడంలో సమస్య వచ్చింది — మళ్లీ "
                      "ప్రయత్నించండి లేదా ప్రశ్నను టైప్ చేయండి.",
}

STRINGS["te"] = _TE

# ---------------------------------------------------------------------------
# Explanation lines: ONE summary sentence per result, in the chosen
# language. These are fixed templates with the final answer interpolated
# ({answer}) — deliberately NOT a free-form translation of the steps.
# Lookup order: "type:op" -> "type" -> "generic".
# ---------------------------------------------------------------------------

_EXPLAIN_EN = {
    "generic": "The final answer is {answer} — follow the steps above "
               "to see how it was worked out.",
    "algebra": "This algebra problem comes down to the final answer "
               "{answer} — the steps above show the working.",
    "algebra:equation": "Solving the equation step by step gives "
                        "{answer} — each move keeps both sides "
                        "balanced, as shown above.",
    "arithmetic": "The calculation gives {answer} — the steps above "
                  "show the arithmetic in order.",
    "calculus": "Applying the calculus rules gives {answer} — the "
                "working is shown step by step above.",
    "calculus:derivative": "Differentiating term by term gives "
                            "{answer} — the rule applied at each step "
                            "is shown above.",
    "calculus:integral": "Integrating gives {answer} — the steps above "
                         "show the antiderivative working.",
    "calculus:definite_integral": "Integrating and then substituting "
                                  "the limits gives {answer} — the "
                                  "steps above show the evaluation.",
    "calculus:limit": "Evaluating the limit carefully gives {answer} "
                      "— the steps above show how it was resolved.",
    "complex": "Working with the real and imaginary parts gives "
               "{answer} — see the steps above.",
    "distributions": "Using the distribution's formula, the result is "
                     "{answer} — the substitution is shown in the "
                     "steps above.",
    "exponents_logs": "Using the laws of exponents and logarithms, "
                      "the answer is {answer} — see the steps above.",
    "geometry": "Using the relevant area/volume formulae, the result "
                "is {answer} — the working is shown above.",
    "linear_algebra": "Carrying out the matrix operation gives "
                      "{answer} — the steps above show the working.",
    "number_theory": "The number-theory result is {answer} — the "
                     "factorisation steps above show why.",
    "plot": "The graph has been drawn for you — the key result is "
            "{answer}, and the steps above describe the curve.",
    "sequences": "Using the sequence formula, the answer is {answer} "
                 "— the steps above show the substitution.",
    "sets": "Applying the set operation gives {answer} — the steps "
            "above show which elements were picked.",
    "statistics": "From the given data, the result is {answer} — the "
                  "steps above show how it was computed.",
    "transforms": "Applying the transform gives {answer} — the steps "
                  "above show the standard-form matching.",
    "transforms:laplace_transform": "Using the standard Laplace "
                                    "table gives {answer} — the "
                                    "matching is shown in the steps "
                                    "above.",
    "trigonometry": "Using the standard trigonometric values and "
                    "identities, the answer is {answer} — see the "
                    "steps above.",
    "units": "Converting with the standard conversion factor gives "
             "{answer} — see the steps above.",
    "word_problem": "Setting up the calculation from the problem "
                    "statement gives {answer} — the steps above show "
                    "it.",
}

_EXPLAIN_HI = {
    "generic": "अंतिम उत्तर {answer} है — यह कैसे आया, यह ऊपर के "
               "चरणों में देखें।",
    "algebra": "इस बीजगणित प्रश्न का अंतिम उत्तर {answer} है — ऊपर "
               "के चरणों में पूरी विधि दी गई है।",
    "algebra:equation": "समीकरण को चरण-दर-चरण हल करने से {answer} "
                        "मिलता है — हर चरण में दोनों पक्ष संतुलित "
                        "रखे गए हैं, जैसा ऊपर दिखाया गया है।",
    "arithmetic": "गणना करने से {answer} मिलता है — ऊपर के चरणों में "
                  "गणना क्रम से दिखाई गई है।",
    "calculus": "कलन के नियम लगाने से {answer} मिलता है — पूरी विधि "
                "ऊपर चरण-दर-चरण दी गई है।",
    "calculus:derivative": "पद-दर-पद अवकलन करने से {answer} मिलता "
                           "है — हर चरण में लगाया गया नियम ऊपर "
                           "दिखाया गया है।",
    "calculus:integral": "समाकलन करने से {answer} मिलता है — ऊपर के "
                         "चरणों में प्रतिअवकलज की विधि दिखाई गई है।",
    "calculus:definite_integral": "समाकलन करके सीमाएँ रखने से "
                                  "{answer} मिलता है — ऊपर के चरणों "
                                  "में मूल्यांकन दिखाया गया है।",
    "calculus:limit": "सीमा का सावधानी से मूल्यांकन करने से {answer} "
                      "मिलता है — ऊपर के चरणों में इसकी विधि दिखाई "
                      "गई है।",
    "complex": "वास्तविक और काल्पनिक भागों के साथ कार्य करने से "
               "{answer} मिलता है — ऊपर के चरण देखें।",
    "distributions": "बंटन के सूत्र का उपयोग करने से परिणाम {answer} "
                     "है — ऊपर के चरणों में प्रतिस्थापन दिखाया गया "
                     "है।",
    "exponents_logs": "घातांक और लघुगणक के नियमों से उत्तर {answer} "
                      "है — ऊपर के चरण देखें।",
    "geometry": "संबंधित क्षेत्रफल/आयतन के सूत्रों से परिणाम "
                "{answer} है — विधि ऊपर दिखाई गई है।",
    "linear_algebra": "आव्यूह क्रिया करने से {answer} मिलता है — "
                      "ऊपर के चरणों में विधि दिखाई गई है।",
    "number_theory": "संख्या-सिद्धांत का परिणाम {answer} है — ऊपर के "
                     "गुणनखंड चरण बताते हैं कि क्यों।",
    "plot": "ग्राफ़ आपके लिए बना दिया गया है — मुख्य परिणाम "
            "{answer} है, और ऊपर के चरण वक्र का वर्णन करते हैं।",
    "sequences": "अनुक्रम के सूत्र का उपयोग करने से उत्तर {answer} "
                 "है — ऊपर के चरणों में प्रतिस्थापन दिखाया गया है।",
    "sets": "समुच्चय क्रिया लगाने से {answer} मिलता है — ऊपर के "
            "चरणों में दिखाया गया है कि कौन-से अवयव चुने गए।",
    "statistics": "दिए गए आँकड़ों से परिणाम {answer} है — ऊपर के "
                  "चरणों में गणना दिखाई गई है।",
    "transforms": "रूपांतरण लगाने से {answer} मिलता है — ऊपर के "
                  "चरणों में मानक रूप से मिलान दिखाया गया है।",
    "transforms:laplace_transform": "मानक लाप्लास सारणी का उपयोग "
                                    "करने से {answer} मिलता है — "
                                    "मिलान ऊपर के चरणों में दिखाया "
                                    "गया है।",
    "trigonometry": "मानक त्रिकोणमितीय मानों और सर्वसमिकाओं से "
                    "उत्तर {answer} है — ऊपर के चरण देखें।",
    "units": "मानक रूपांतरण गुणक से बदलने पर {answer} मिलता है — "
             "ऊपर के चरण देखें।",
    "word_problem": "प्रश्न को ध्यान से पढ़कर गणना बनाने से "
                    "{answer} मिलता है — विधि ऊपर के चरणों में है।",
}

EXPLANATIONS = {"en": _EXPLAIN_EN, "hi": _EXPLAIN_HI}

_EXPLAIN_BN = {
    "generic": "চূড়ান্ত উত্তর হলো {answer} — এটি কীভাবে এলো, তা "
               "উপরের ধাপগুলোতে দেখুন।",
    "algebra": "এই বীজগণিত প্রশ্নের চূড়ান্ত উত্তর {answer} — উপরের "
               "ধাপগুলোতে সম্পূর্ণ পদ্ধতি দেওয়া হয়েছে।",
    "algebra:equation": "সমীকরণটি ধাপে ধাপে সমাধান করলে {answer} "
                        "পাওয়া যায় — প্রতিটি ধাপে দুই পক্ষ সমান "
                        "রাখা হয়েছে, যেমন উপরে দেখানো হয়েছে।",
    "arithmetic": "হিসাব করলে {answer} পাওয়া যায় — উপরের ধাপগুলোতে "
                  "হিসাবটি ক্রমানুসারে দেখানো হয়েছে।",
    "calculus": "ক্যালকুলাসের নিয়ম প্রয়োগ করলে {answer} পাওয়া "
                "যায় — সম্পূর্ণ পদ্ধতি উপরে ধাপে ধাপে দেওয়া হয়েছে।",
    "calculus:derivative": "পদ অনুযায়ী অন্তরকলন করলে {answer} "
                           "পাওয়া যায় — প্রতিটি ধাপে প্রয়োগ করা "
                           "নিয়ম উপরে দেখানো হয়েছে।",
    "calculus:integral": "সমাকলন করলে {answer} পাওয়া যায় — উপরের "
                         "ধাপগুলোতে প্রতিঅন্তরজের পদ্ধতি দেখানো "
                         "হয়েছে।",
    "calculus:definite_integral": "সমাকলন করে তারপর সীমা বসালে "
                                  "{answer} পাওয়া যায় — উপরের "
                                  "ধাপগুলোতে মূল্যায়ন দেখানো হয়েছে।",
    "calculus:limit": "সীমাটি সতর্কভাবে মূল্যায়ন করলে {answer} "
                      "পাওয়া যায় — উপরের ধাপগুলোতে পদ্ধতি দেখানো "
                      "হয়েছে।",
    "complex": "বাস্তব ও কাল্পনিক অংশ নিয়ে কাজ করলে {answer} পাওয়া "
               "যায় — উপরের ধাপগুলো দেখুন।",
    "distributions": "বণ্টনের সূত্র ব্যবহার করলে ফলাফল {answer} — "
                     "উপরের ধাপগুলোতে প্রতিস্থাপন দেখানো হয়েছে।",
    "exponents_logs": "সূচক ও লগারিদমের নিয়ম ব্যবহার করলে উত্তর "
                      "{answer} — উপরের ধাপগুলো দেখুন।",
    "geometry": "সংশ্লিষ্ট ক্ষেত্রফল/আয়তনের সূত্র ব্যবহার করলে "
                "ফলাফল {answer} — পদ্ধতি উপরে দেখানো হয়েছে।",
    "linear_algebra": "ম্যাট্রিক্স ক্রিয়াটি করলে {answer} পাওয়া "
                      "যায় — উপরের ধাপগুলোতে পদ্ধতি দেখানো হয়েছে।",
    "number_theory": "সংখ্যা-তত্ত্বের ফলাফল {answer} — উপরের "
                     "উৎপাদকে বিশ্লেষণের ধাপগুলো কারণ ব্যাখ্যা করে।",
    "plot": "লেখচিত্রটি আপনার জন্য আঁকা হয়েছে — মূল ফলাফল {answer}, "
            "এবং উপরের ধাপগুলো বক্ররেখাটি বর্ণনা করে।",
    "sequences": "অনুক্রমের সূত্র ব্যবহার করলে উত্তর {answer} — "
                 "উপরের ধাপগুলোতে প্রতিস্থাপন দেখানো হয়েছে।",
    "sets": "সেট ক্রিয়া প্রয়োগ করলে {answer} পাওয়া যায় — উপরের "
            "ধাপগুলোতে দেখানো হয়েছে কোন উপাদানগুলো বেছে নেওয়া "
            "হয়েছে।",
    "statistics": "প্রদত্ত তথ্য থেকে ফলাফল {answer} — উপরের "
                  "ধাপগুলোতে হিসাব দেখানো হয়েছে।",
    "transforms": "রূপান্তর প্রয়োগ করলে {answer} পাওয়া যায় — "
                  "উপরের ধাপগুলোতে মানক রূপের মিল দেখানো হয়েছে।",
    "transforms:laplace_transform": "মানক ল্যাপলাস সারণি ব্যবহার "
                                    "করলে {answer} পাওয়া যায় — মিলটি "
                                    "উপরের ধাপগুলোতে দেখানো হয়েছে।",
    "trigonometry": "মানক ত্রিকোণমিতিক মান ও অভেদ ব্যবহার করলে "
                    "উত্তর {answer} — উপরের ধাপগুলো দেখুন।",
    "units": "মানক রূপান্তর গুণক দিয়ে বদলালে {answer} পাওয়া যায় — "
             "উপরের ধাপগুলো দেখুন।",
    "word_problem": "প্রশ্নটি মনোযোগ দিয়ে পড়ে হিসাব সাজালে "
                    "{answer} পাওয়া যায় — পদ্ধতি উপরের ধাপগুলোতে "
                    "আছে।",
}

_EXPLAIN_MR = {
    "generic": "अंतिम उत्तर {answer} आहे — ते कसे आले, ते वरील "
               "टप्प्यांमध्ये पहा.",
    "algebra": "या बीजगणित प्रश्नाचे अंतिम उत्तर {answer} आहे — "
               "वरील टप्प्यांमध्ये संपूर्ण पद्धत दिली आहे.",
    "algebra:equation": "समीकरण टप्प्याटप्पाने सोडवल्यास {answer} "
                        "मिळते — प्रत्येक टप्प्यात दोन्ही बाजू "
                        "संतुलित ठेवल्या आहेत, जसे वर दाखवले आहे.",
    "arithmetic": "गणना केल्यास {answer} मिळते — वरील टप्प्यांमध्ये "
                  "गणना क्रमाने दाखवली आहे.",
    "calculus": "कलनाचे नियम लावल्यास {answer} मिळते — संपूर्ण पद्धत "
                "वर टप्प्याटप्पाने दिली आहे.",
    "calculus:derivative": "पदानुसार विकलन केल्यास {answer} मिळते — "
                           "प्रत्येक टप्प्यात लावलेला नियम वर "
                           "दाखवला आहे.",
    "calculus:integral": "समाकलन केल्यास {answer} मिळते — वरील "
                         "टप्प्यांमध्ये प्रतिविकलनाची पद्धत दाखवली "
                         "आहे.",
    "calculus:definite_integral": "समाकलन करून मग मर्यादा ठेवल्यास "
                                  "{answer} मिळते — वरील टप्प्यांमध्ये "
                                  "मूल्यांकन दाखवले आहे.",
    "calculus:limit": "मर्यादेचे काळजीपूर्वक मूल्यांकन केल्यास "
                      "{answer} मिळते — वरील टप्प्यांमध्ये पद्धत "
                      "दाखवली आहे.",
    "complex": "वास्तव आणि काल्पनिक भागांसह काम केल्यास {answer} "
               "मिळते — वरील टप्पे पहा.",
    "distributions": "वितरणाचे सूत्र वापरल्यास निकाल {answer} आहे — "
                     "वरील टप्प्यांमध्ये प्रतिस्थापन दाखवले आहे.",
    "exponents_logs": "घातांक आणि लॉगॅरिदमचे नियम वापरल्यास उत्तर "
                      "{answer} आहे — वरील टप्पे पहा.",
    "geometry": "संबंधित क्षेत्रफळ/आकारमानाच्या सूत्रांनुसार निकाल "
                "{answer} आहे — पद्धत वर दाखवली आहे.",
    "linear_algebra": "मॅट्रिक्स क्रिया केल्यास {answer} मिळते — "
                      "वरील टप्प्यांमध्ये पद्धत दाखवली आहे.",
    "number_theory": "संख्या-सिद्धांताचा निकाल {answer} आहे — वरील "
                     "अवयव पाडण्याचे टप्पे कारण स्पष्ट करतात.",
    "plot": "आलेख तुमच्यासाठी काढला आहे — मुख्य निकाल {answer} आहे, "
            "आणि वरील टप्पे वक्राचे वर्णन करतात.",
    "sequences": "अनुक्रमाचे सूत्र वापरल्यास उत्तर {answer} आहे — "
                 "वरील टप्प्यांमध्ये प्रतिस्थापन दाखवले आहे.",
    "sets": "संच क्रिया लावल्यास {answer} मिळते — वरील टप्प्यांमध्ये "
            "कोणते घटक निवडले ते दाखवले आहे.",
    "statistics": "दिलेल्या माहितीवरून निकाल {answer} आहे — वरील "
                  "टप्प्यांमध्ये गणना दाखवली आहे.",
    "transforms": "रूपांतरण लावल्यास {answer} मिळते — वरील "
                  "टप्प्यांमध्ये मानक रूपाशी जुळणी दाखवली आहे.",
    "transforms:laplace_transform": "मानक लाप्लास तक्ता वापरल्यास "
                                    "{answer} मिळते — जुळणी वरील "
                                    "टप्प्यांमध्ये दाखवली आहे.",
    "trigonometry": "मानक त्रिकोणमितीय मूल्ये आणि एकरूपता वापरल्यास "
                    "उत्तर {answer} आहे — वरील टप्पे पहा.",
    "units": "मानक रूपांतरण गुणकाने बदलल्यास {answer} मिळते — वरील "
             "टप्पे पहा.",
    "word_problem": "प्रश्न काळजीपूर्वक वाचून गणना मांडल्यास "
                    "{answer} मिळते — पद्धत वरील टप्प्यांमध्ये आहे.",
}

EXPLANATIONS["bn"] = _EXPLAIN_BN
EXPLANATIONS["mr"] = _EXPLAIN_MR

_EXPLAIN_TA = {
    "generic": "இறுதிப் பதில் {answer} — அது எப்படி வந்தது என்பதை "
               "மேலே உள்ள படிகளில் பாருங்கள்.",
    "algebra": "இந்த இயற்கணிதக் கணக்கின் இறுதிப் பதில் {answer} — "
               "மேலே உள்ள படிகளில் முழு செயல்முறையும் கொடுக்கப்பட்டுள்ளது.",
    "algebra:equation": "சமன்பாட்டைப் படிப்படியாகத் தீர்த்தால் "
                        "{answer} கிடைக்கும் — ஒவ்வொரு படியிலும் "
                        "இரு பக்கங்களும் சமமாக வைக்கப்பட்டுள்ளன, "
                        "மேலே காட்டப்பட்டுள்ளது போல.",
    "arithmetic": "கணக்கிட்டால் {answer} கிடைக்கும் — மேலே உள்ள "
                  "படிகளில் கணக்கு வரிசையாகக் காட்டப்பட்டுள்ளது.",
    "calculus": "நுண்கணித விதிகளைப் பயன்படுத்தினால் {answer} "
                "கிடைக்கும் — முழு செயல்முறையும் மேலே படிப்படியாக "
                "உள்ளது.",
    "calculus:derivative": "பதம் பதமாக வகைக்கெழு காண {answer} "
                           "கிடைக்கும் — ஒவ்வொரு படியிலும் "
                           "பயன்படுத்தப்பட்ட விதி மேலே "
                           "காட்டப்பட்டுள்ளது.",
    "calculus:integral": "தொகையீடு காண {answer} கிடைக்கும் — மேலே "
                         "உள்ள படிகளில் எதிர்-வகைக்கெழு செயல்முறை "
                         "காட்டப்பட்டுள்ளது.",
    "calculus:definite_integral": "தொகையீடு கண்டு பின் வரம்புகளைப் "
                                  "பிரதியிட {answer} கிடைக்கும் — "
                                  "மேலே உள்ள படிகளில் மதிப்பீடு "
                                  "காட்டப்பட்டுள்ளது.",
    "calculus:limit": "வரம்பைக் கவனமாக மதிப்பிட {answer} கிடைக்கும் "
                      "— மேலே உள்ள படிகளில் முறை "
                      "காட்டப்பட்டுள்ளது.",
    "complex": "மெய் மற்றும் கற்பனைப் பகுதிகளுடன் வேலை செய்தால் "
               "{answer} கிடைக்கும் — மேலே உள்ள படிகளைப் பாருங்கள்.",
    "distributions": "பரவலின் சூத்திரத்தைப் பயன்படுத்தினால் முடிவு "
                     "{answer} — மேலே உள்ள படிகளில் பிரதியீடு "
                     "காட்டப்பட்டுள்ளது.",
    "exponents_logs": "அடுக்கு மற்றும் மடக்கை விதிகளைப் பயன்படுத்தினால் "
                      "பதில் {answer} — மேலே உள்ள படிகளைப் பாருங்கள்.",
    "geometry": "தொடர்புடைய பரப்பு/கனஅளவு சூத்திரங்களைப் பயன்படுத்தினால் "
                "முடிவு {answer} — செயல்முறை மேலே "
                "காட்டப்பட்டுள்ளது.",
    "linear_algebra": "அணிச் செயல்பாட்டைச் செய்தால் {answer} "
                      "கிடைக்கும் — மேலே உள்ள படிகளில் செயல்முறை "
                      "காட்டப்பட்டுள்ளது.",
    "number_theory": "எண் கோட்பாட்டு முடிவு {answer} — மேலே உள்ள "
                     "காரணிப்படுத்தல் படிகள் காரணத்தை விளக்குகின்றன.",
    "plot": "வரைபடம் உங்களுக்காக வரையப்பட்டுள்ளது — முக்கிய முடிவு "
            "{answer}, மேலே உள்ள படிகள் வளைவை விவரிக்கின்றன.",
    "sequences": "தொடர்வரிசைச் சூத்திரத்தைப் பயன்படுத்தினால் பதில் "
                 "{answer} — மேலே உள்ள படிகளில் பிரதியீடு "
                 "காட்டப்பட்டுள்ளது.",
    "sets": "கணச் செயல்பாட்டைப் பயன்படுத்தினால் {answer} கிடைக்கும் "
            "— மேலே உள்ள படிகளில் எந்த உறுப்புகள் தேர்ந்தெடுக்கப்பட்டன "
            "என்பது காட்டப்பட்டுள்ளது.",
    "statistics": "கொடுக்கப்பட்ட தரவிலிருந்து முடிவு {answer} — மேலே "
                  "உள்ள படிகளில் கணக்கீடு காட்டப்பட்டுள்ளது.",
    "transforms": "மாற்றத்தைப் பயன்படுத்தினால் {answer} கிடைக்கும் — "
                  "மேலே உள்ள படிகளில் திட்ட வடிவப் பொருத்தம் "
                  "காட்டப்பட்டுள்ளது.",
    "transforms:laplace_transform": "திட்ட லாப்லாஸ் அட்டவணையைப் "
                                    "பயன்படுத்தினால் {answer} "
                                    "கிடைக்கும் — பொருத்தம் மேலே உள்ள "
                                    "படிகளில் காட்டப்பட்டுள்ளது.",
    "trigonometry": "திட்ட முக்கோணவியல் மதிப்புகள் மற்றும் "
                    "முற்றொருமைகளைப் பயன்படுத்தினால் பதில் {answer} "
                    "— மேலே உள்ள படிகளைப் பாருங்கள்.",
    "units": "திட்ட மாற்றக் காரணியால் மாற்றினால் {answer} கிடைக்கும் "
             "— மேலே உள்ள படிகளைப் பாருங்கள்.",
    "word_problem": "கணக்கைக் கவனமாகப் படித்துக் கணக்கீட்டை "
                    "அமைத்தால் {answer} கிடைக்கும் — செயல்முறை மேலே "
                    "உள்ள படிகளில் உள்ளது.",
}

_EXPLAIN_TE = {
    "generic": "చివరి సమాధానం {answer} — అది ఎలా వచ్చిందో పైన ఉన్న "
               "దశల్లో చూడండి.",
    "algebra": "ఈ బీజగణిత సమస్య యొక్క చివరి సమాధానం {answer} — పైన "
               "ఉన్న దశల్లో పూర్తి పద్ధతి ఇవ్వబడింది.",
    "algebra:equation": "సమీకరణాన్ని దశలవారీగా పరిష్కరిస్తే {answer} "
                        "వస్తుంది — ప్రతి దశలో రెండు వైపులా సమతుల్యంగా "
                        "ఉంచబడ్డాయి, పైన చూపినట్లుగా.",
    "arithmetic": "లెక్కిస్తే {answer} వస్తుంది — పైన ఉన్న దశల్లో "
                  "లెక్క క్రమంలో చూపబడింది.",
    "calculus": "కలన గణిత నియమాలను వర్తింపజేస్తే {answer} వస్తుంది — "
                "పూర్తి పద్ధతి పైన దశలవారీగా ఇవ్వబడింది.",
    "calculus:derivative": "పదం పదంగా అవకలనం చేస్తే {answer} "
                           "వస్తుంది — ప్రతి దశలో వర్తింపజేసిన నియమం "
                           "పైన చూపబడింది.",
    "calculus:integral": "సమాకలనం చేస్తే {answer} వస్తుంది — పైన ఉన్న "
                         "దశల్లో ప్రత్యవకలజ పద్ధతి చూపబడింది.",
    "calculus:definite_integral": "సమాకలనం చేసి తర్వాత పరిమితులను "
                                  "ప్రతిక్షేపిస్తే {answer} వస్తుంది "
                                  "— పైన ఉన్న దశల్లో మూల్యాంకనం "
                                  "చూపబడింది.",
    "calculus:limit": "పరిమితిని జాగ్రత్తగా మూల్యాంకనం చేస్తే "
                      "{answer} వస్తుంది — పైన ఉన్న దశల్లో పద్ధతి "
                      "చూపబడింది.",
    "complex": "వాస్తవ మరియు ఊహా భాగాలతో పని చేస్తే {answer} "
               "వస్తుంది — పైన ఉన్న దశలను చూడండి.",
    "distributions": "పంపిణీ సూత్రాన్ని ఉపయోగిస్తే ఫలితం {answer} — "
                     "పైన ఉన్న దశల్లో ప్రతిక్షేపణ చూపబడింది.",
    "exponents_logs": "ఘాతాంకాలు మరియు లాగరిథమ్‌ల నియమాలను "
                      "ఉపయోగిస్తే సమాధానం {answer} — పైన ఉన్న దశలను "
                      "చూడండి.",
    "geometry": "సంబంధిత వైశాల్యం/ఘనపరిమాణ సూత్రాలను ఉపయోగిస్తే "
                "ఫలితం {answer} — పద్ధతి పైన చూపబడింది.",
    "linear_algebra": "మాత్రిక చర్యను చేస్తే {answer} వస్తుంది — "
                      "పైన ఉన్న దశల్లో పద్ధతి చూపబడింది.",
    "number_theory": "సంఖ్యా సిద్ధాంత ఫలితం {answer} — పైన ఉన్న "
                     "కారణాంక దశలు కారణాన్ని వివరిస్తాయి.",
    "plot": "గ్రాఫ్ మీ కోసం గీయబడింది — ముఖ్య ఫలితం {answer}, పైన "
            "ఉన్న దశలు వక్రాన్ని వివరిస్తాయి.",
    "sequences": "అనుక్రమ సూత్రాన్ని ఉపయోగిస్తే సమాధానం {answer} — "
                 "పైన ఉన్న దశల్లో ప్రతిక్షేపణ చూపబడింది.",
    "sets": "సమితి చర్యను వర్తింపజేస్తే {answer} వస్తుంది — పైన "
            "ఉన్న దశల్లో ఏ మూలకాలు ఎంచుకున్నారో చూపబడింది.",
    "statistics": "ఇచ్చిన దత్తాంశం నుండి ఫలితం {answer} — పైన ఉన్న "
                  "దశల్లో లెక్క చూపబడింది.",
    "transforms": "రూపాంతరాన్ని వర్తింపజేస్తే {answer} వస్తుంది — "
                  "పైన ఉన్న దశల్లో ప్రామాణిక రూప సరిపోలిక చూపబడింది.",
    "transforms:laplace_transform": "ప్రామాణిక లాప్లాస్ పట్టికను "
                                    "ఉపయోగిస్తే {answer} వస్తుంది — "
                                    "సరిపోలిక పైన ఉన్న దశల్లో "
                                    "చూపబడింది.",
    "trigonometry": "ప్రామాణిక త్రికోణమితి విలువలు మరియు "
                    "సర్వసమానతలను ఉపయోగిస్తే సమాధానం {answer} — పైన "
                    "ఉన్న దశలను చూడండి.",
    "units": "ప్రామాణిక మార్పిడి కారకంతో మారిస్తే {answer} వస్తుంది "
             "— పైన ఉన్న దశలను చూడండి.",
    "word_problem": "సమస్యను జాగ్రత్తగా చదివి లెక్కను ఏర్పాటు "
                    "చేస్తే {answer} వస్తుంది — పద్ధతి పైన ఉన్న "
                    "దశల్లో ఉంది.",
}

EXPLANATIONS["ta"] = _EXPLAIN_TA
EXPLANATIONS["te"] = _EXPLAIN_TE

_EXPLAIN_HINGLISH = {
    "generic": "Final answer {answer} hai — upar diye gaye steps mein dekho ki yeh kaise mila.",
    "algebra": "Is algebra question ka final answer {answer} hai — poora method upar diya hai.",
    "algebra:equation": "Equation ko step-by-step solve karne par {answer} milta hai — har step mein dono sides balanced rakhi hain.",
    "arithmetic": "Calculation karne par {answer} milta hai — upar calculation sequence mein dikhayi hai.",
    "calculus": "Calculus ke rules lagane par {answer} milta hai — poora method upar steps mein hai.",
    "calculus:derivative": "Terms ka derivative lene par {answer} milta hai — har step ka rule upar dikhaya hai.",
    "calculus:integral": "Integration karne par {answer} milta hai — upar antiderivative ka method dikhaya hai.",
    "calculus:definite_integral": "Integration ke baad limits rakhne par {answer} milta hai — evaluation upar dikhaya hai.",
    "calculus:limit": "Limit ko carefully evaluate karne par {answer} milta hai — method upar diya hai.",
    "complex": "Real aur imaginary parts par kaam karne se {answer} milta hai — upar ke steps dekho.",
    "distributions": "Distribution formula use karne par result {answer} hai — substitution upar dikhaya hai.",
    "exponents_logs": "Exponents aur logarithms ke rules se answer {answer} hai — upar ke steps dekho.",
    "geometry": "Relevant area/volume formula lagane par result {answer} hai — method upar diya hai.",
    "linear_algebra": "Matrix operation karne par {answer} milta hai — method upar dikhaya hai.",
    "number_theory": "Number theory ka result {answer} hai — factorisation ke steps reason samjhate hain.",
    "plot": "Graph aapke liye plot kiya gaya hai — main result {answer} hai; upar ke steps curve batate hain.",
    "sequences": "Sequence formula use karne par answer {answer} hai — substitution upar dikhaya hai.",
    "sets": "Set operation lagane par {answer} milta hai — upar selected elements dikhaye hain.",
    "statistics": "Diye gaye data se result {answer} hai — calculation upar dikhayi hai.",
    "transforms": "Transform lagane par {answer} milta hai — standard form se matching upar dikhayi hai.",
    "transforms:laplace_transform": "Standard Laplace table use karne par {answer} milta hai — matching upar dikhayi hai.",
    "trigonometry": "Standard trigonometric values aur identities se answer {answer} hai — upar ke steps dekho.",
    "units": "Standard conversion factor se {answer} milta hai — upar ke steps dekho.",
    "word_problem": "Question ko dhyan se padhkar calculation banane par {answer} milta hai — method upar diya hai.",
}
EXPLANATIONS["hinglish"] = _EXPLAIN_HINGLISH



# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def normalise_lang(code):
    """Return a supported language code, falling back to English."""
    code = (code or "").strip().lower()
    return code if code in SUPPORTED_LANGS else "en"


def result_unsolvable(result):
    """Wave 5b: presentation-layer flag — did the solver fail?

    The solver signals failure with op == "error" and the raw wording
    "Could not solve this one: <detail>", which is a programmer
    message and must never reach a student. app.py/api.py use this
    detector to render the friendly localised error card instead.
    Conservative on purpose: op == "error" is the solver's only
    failure signal and real solves never use it.
    """
    result = result or {}
    return (result.get("op") == "error"
            or str(result.get("answer", "")).startswith(
                "Could not solve"))


# Wave 5b: keyboard-mash / nonsense-word guard. The solver's
# arithmetic path happily "simplifies" a string of unknown words by
# multiplying their letters together ("asdf qwer zxq" ->
# a*d*e*f*q**2*r*s*w*x*z), which looks like an answer but teaches
# nothing. A result is treated as unsolvable for display when ALL of
# these hold (kept deliberately narrow so real symbolic simplifies
# like "x + y", "(x+1)(x+2)", "2x + 3x" or "abc" are NEVER flagged):
#   * the result is an arithmetic/algebra "simplify", and
#   * the question has at least two multi-letter words (len >= 3),
#     none of which is a known maths/command word, and
#   * the question has no digits and no operator characters.
_GIBBERISH_SAFE_WORDS = {
    "sin", "cos", "tan", "sec", "csc", "cot", "log", "exp", "sqrt",
    "lim", "sum", "int", "gcd", "lcm", "hcf", "mod", "abs", "max",
    "min", "mean", "mode", "median", "prime", "factor", "factors",
    "expand", "simplify", "solve", "find", "value", "graph", "plot",
    "area", "volume", "radius", "circle", "square", "triangle",
    "rectangle", "angle", "degree", "degrees", "percent", "percentage",
    "probability", "derivative", "integral", "differentiate",
    "integrate", "limit", "equation", "root", "roots", "power",
    "cube", "cubed", "the", "and", "for", "with", "from", "what",
    "when", "is", "of", "to", "in", "a", "an",
    "jodo", "ghatana", "guna", "bhaag", "pratishat", "ausat",
}


def question_looks_like_gibberish(question, result):
    """True when `question` is word-salad that the solver merely
    letter-multiplied (see the note above). Presentation-layer only:
    the solver itself is untouched."""
    result = result or {}
    if result.get("op") != "simplify":
        return False
    if result.get("type") not in ("arithmetic", "algebra"):
        return False
    q = str(question or "").lower()
    if any(ch.isdigit() for ch in q):
        return False
    if any(ch in q for ch in "+-*/^=()<>%"):
        return False
    words = [w.strip(".,?!;:") for w in q.split()]
    words = [w for w in words if w]
    long_words = [w for w in words if len(w) >= 3 and w.isalpha()]
    if len(long_words) < 2:
        return False
    return not any(w in _GIBBERISH_SAFE_WORDS for w in long_words)


def solve_failed(question, result):
    """Wave 5b: the single display-time failure test used by app.py
    and api.py — a solver error result OR word-salad input."""
    return (result_unsolvable(result)
            or question_looks_like_gibberish(question, result))


# --- Wave 139: fixed SYSTEM messages are English/Hinglish only -------------
# Suraj's standing rule (17 Nov 2026): fixed system/UI messages —
# the offline/no-internet notice, error toasts, connection/retry
# notices, status lines, form-validation errors and similar fixed
# chrome strings — render in English or Hinglish (Roman script)
# ONLY, never in Devanagari (or any other Indic script), whatever
# language the conversation is in. Answer content is NOT in this
# set: answers, steps, explanations and the not-found line keep
# following the student's language exactly as before. The keys
# below are pinned to their English text for every language —
# here in get_strings (the funnel every page/API consumer uses)
# and again at the end of this file inside STRINGS itself, so
# the translated versions are gone from the shipped tables.
SYSTEM_MESSAGE_KEYS = frozenset({
    # chat status / connection / error notices
    "chat_offline_note", "chat_waking_note", "chat_error",
    "chat_thinking", "chat_solving", "chat_loading",
    # Wave 145: the honest line for a slow/failed SERVER while the
    # student's own connection is fine (timeout, 502 page) — the
    # offline note must never blame his internet for those.
    "chat_server_slow",
    # the couldn't-solve card (a fixed system surface, not an answer)
    "error_heading", "error_intro", "error_tip1", "error_tip2",
    "error_tip3", "error_encourage", "error_encourage_name",
    "error_retry_btn",
    # server feedback flashes + the photo no-text flash
    "flash_no_question", "flash_too_long", "flash_photo_empty",
    "flash_download_first", "flash_start_quiz", "photo_no_text",
    # chat JS notices: photo/file/voice errors, status lines, notes
    "js_photo_error", "js_photo_not_found", "js_photo_unavailable",
    "js_photo_check", "js_photo_reading", "js_photo_sending",
    "js_file_reading", "js_file_too_large", "js_file_unsupported",
    "js_voice_denied", "js_voice_failed", "js_voice_no_api",
    "js_voice_speak", "js_voice_listening_btn",
    "js_chats_saved_note",
    # account / sign-in form errors + the saved confirmation
    "acct_err_old_password", "acct_err_password_wrong",
    "acct_err_photo_size", "acct_err_photo_type", "acct_err_required",
    "acct_saved_note",
    "auth_err_class", "auth_err_fav", "auth_err_fav_short",
    "auth_err_fill_all", "auth_err_lockout", "auth_err_login",
    "auth_err_name_taken", "auth_err_password_short",
    # misc fixed failure notices
    "mm_method_failed", "weak_gen_failed",
})


# Phase 5 page copy: these screens are part of the normal student UI,
# so they must follow the same six-language preference as the chat.
_PAGE_COPY = {
"en": {
"notes_title":"My Notes","notes_intro":"Personal formulas, chapter summaries and revision notes. Your notes are private and saved with your account.","notes_title_label":"Title","notes_body_label":"Your notes","notes_save":"Save note","notes_cancel":"Cancel edit","notes_edit":"Edit","notes_delete":"Delete","notes_update":"Update note","notes_saved":"Note saved.","notes_updated":"Note updated.","notes_deleted":"Note deleted.","notes_load_failed":"Could not load notes.","notes_save_failed":"Could not save note.","notes_delete_failed":"Could not delete note.","notes_empty":"No notes yet.",
"saved_questions_title":"Saved Questions","saved_questions_intro":"Save important maths questions here. This list is visible only to your account.","saved_question_label":"Question","saved_answer_label":"Answer / notes (optional)","saved_question_save":"Save question","saved_question_delete":"Delete","saved_question_saving":"Saving…","saved_questions_load_failed":"Could not load saved questions.","saved_questions_empty":"No saved questions yet.","saved_question_deleted":"Question deleted.","saved_question_saved":"Question saved.","saved_question_delete_failed":"Could not delete question.","saved_question_save_failed":"Could not save question.",
"admin_analytics_title":"Ganitra Admin Analytics","admin_analytics_intro":"Platform-level aggregate metrics only. Student identities and individual records are not displayed.","admin_analytics_loading":"Loading analytics…","admin_analytics_students":"Students with learning activity","admin_analytics_events":"Learning events","admin_analytics_assessments":"Assessed answers","admin_analytics_correct":"Correct answers","admin_analytics_notes":"Private notes","admin_analytics_topics":"Most active assessed topics","admin_analytics_no_topics":"No assessed topic data yet.","admin_analytics_loaded":"Aggregate analytics loaded.","admin_analytics_failed":"Could not load analytics.","admin_analytics_attempts":"attempts",
"help_title":"Help & Support","help_q_question":"How do I ask a question?","help_a_question":"Type a maths question in chat, or send a photo/file — Ganitra solves it step by step.","help_q_wrong":"Answer looks wrong?","help_a_wrong":"Write “this is wrong, do it again” in chat — Ganitra rechecks and gives the correct answer.","help_q_group":"How do I make a group?","help_a_group":"Open My Study Group in the menu, create the group and send the invite link to friends.","help_q_password":"Forgot your password?","help_a_password":"Use Forgot password on the login page to set a new one with an email OTP.","help_q_report":"Report a problem?","help_a_report":"Open chat and describe the problem there.","help_open_chat":"Open chat",
"about_title":"About Ganitra","about_intro":"Ganitra is a Maths-first AI teacher for Classes 1–12 and all boards. Type a question or send a photo and get a step-by-step solution in your selected language.","about_features":"Features: AI chat, maths keyboard, photo questions, chapter-wise practice, study groups, progress tracking and saved questions.","about_version":"Version: Ganitra V2","saved_view_intro":"Questions saved for practice, with the correct answer. Practise them again to make them stick.","saved_view_empty":"No saved questions yet — questions you get wrong in a quiz or chapter test will be saved here for practice.","saved_view_practice":"Start practice"
},
"hi": {
"notes_title":"मेरे नोट्स","notes_intro":"अपने सूत्र, अध्याय के सार और रिविज़न नोट्स यहाँ रखें। आपके नोट्स निजी हैं और आपके अकाउंट में सुरक्षित रहते हैं।","notes_title_label":"शीर्षक","notes_body_label":"आपके नोट्स","notes_save":"नोट सहेजें","notes_cancel":"संपादन रद्द करें","notes_edit":"संपादित करें","notes_delete":"हटाएँ","notes_update":"नोट अपडेट करें","notes_saved":"नोट सहेज लिया गया।","notes_updated":"नोट अपडेट हो गया।","notes_deleted":"नोट हटा दिया गया।","notes_load_failed":"नोट्स लोड नहीं हो पाए।","notes_save_failed":"नोट सहेजा नहीं जा सका।","notes_delete_failed":"नोट हटाया नहीं जा सका।","notes_empty":"अभी कोई नोट नहीं है।",
"saved_questions_title":"सहेजे गए प्रश्न","saved_questions_intro":"महत्वपूर्ण गणित के प्रश्न यहाँ सहेजें। यह सूची केवल आपके अकाउंट में दिखेगी।","saved_question_label":"प्रश्न","saved_answer_label":"उत्तर / नोट्स (वैकल्पिक)","saved_question_save":"प्रश्न सहेजें","saved_question_delete":"हटाएँ","saved_question_saving":"सहेजा जा रहा है…","saved_questions_load_failed":"सहेजे गए प्रश्न लोड नहीं हो पाए।","saved_questions_empty":"अभी कोई प्रश्न सहेजा नहीं है।","saved_question_deleted":"प्रश्न हटा दिया गया।","saved_question_saved":"प्रश्न सहेज लिया गया।","saved_question_delete_failed":"प्रश्न हटाया नहीं जा सका।","saved_question_save_failed":"प्रश्न सहेजा नहीं जा सका।",
"admin_analytics_title":"Ganitra एडमिन एनालिटिक्स","admin_analytics_intro":"यहाँ केवल प्लेटफ़ॉर्म के कुल आँकड़े दिखते हैं। विद्यार्थियों की पहचान या व्यक्तिगत रिकॉर्ड नहीं दिखाए जाते।","admin_analytics_loading":"एनालिटिक्स लोड हो रहा है…","admin_analytics_students":"सीखने की गतिविधि वाले विद्यार्थी","admin_analytics_events":"सीखने की गतिविधियाँ","admin_analytics_assessments":"जाँचे गए उत्तर","admin_analytics_correct":"सही उत्तर","admin_analytics_notes":"निजी नोट्स","admin_analytics_topics":"सबसे सक्रिय अभ्यास विषय","admin_analytics_no_topics":"अभी विषयों का कोई आकलन डेटा नहीं है।","admin_analytics_loaded":"कुल आँकड़े लोड हो गए।","admin_analytics_failed":"एनालिटिक्स लोड नहीं हो पाया।","admin_analytics_attempts":"प्रयास",
"help_title":"मदद और सहायता","help_q_question":"प्रश्न कैसे पूछें?","help_a_question":"चैट में गणित का प्रश्न लिखें या फ़ोटो/फ़ाइल भेजें — Ganitra उसे चरण-दर-चरण हल करेगा।","help_q_wrong":"उत्तर गलत लगे तो?","help_a_wrong":"चैट में लिखें “यह गलत है, फिर से करो” — Ganitra दोबारा जाँचकर सही उत्तर देगा।","help_q_group":"ग्रुप कैसे बनाएँ?","help_a_group":"मेन्यू में My Study Group खोलें, ग्रुप बनाएँ और दोस्तों को आमंत्रण लिंक भेजें।","help_q_password":"पासवर्ड भूल गए?","help_a_password":"लॉगिन पेज पर Forgot password चुनें और ईमेल OTP से नया पासवर्ड बनाएँ।","help_q_report":"समस्या बतानी है?","help_a_report":"चैट खोलें और अपनी समस्या लिखकर भेजें।","help_open_chat":"चैट खोलें",
"about_title":"Ganitra के बारे में","about_intro":"Ganitra कक्षा 1–12 और सभी बोर्डों के लिए Maths-first AI शिक्षक है। प्रश्न लिखें या फ़ोटो भेजें और अपनी चुनी भाषा में चरण-दर-चरण हल पाएँ।","about_features":"सुविधाएँ: AI चैट, गणित कीबोर्ड, फ़ोटो प्रश्न, अध्यायवार अभ्यास, स्टडी ग्रुप, प्रगति ट्रैकिंग और सहेजे गए प्रश्न।","about_version":"संस्करण: Ganitra V2","saved_view_intro":"अभ्यास के लिए सही उत्तर सहित सहेजे गए प्रश्न। इन्हें दोबारा हल करके याद पक्का करें।","saved_view_empty":"अभी कोई प्रश्न सहेजा नहीं है — क्विज़ या अध्याय परीक्षा में गलत हुए प्रश्न यहाँ अभ्यास के लिए मिलेंगे।","saved_view_practice":"अभ्यास शुरू करें"
},
"bn": {
"notes_title":"আমার নোট","notes_intro":"নিজের সূত্র, অধ্যায়ের সারাংশ ও রিভিশন নোট এখানে রাখুন। নোটগুলি ব্যক্তিগত এবং আপনার অ্যাকাউন্টে সংরক্ষিত থাকবে।","notes_title_label":"শিরোনাম","notes_body_label":"আপনার নোট","notes_save":"নোট সংরক্ষণ করুন","notes_cancel":"সম্পাদনা বাতিল করুন","notes_edit":"সম্পাদনা","notes_delete":"মুছুন","notes_update":"নোট আপডেট করুন","notes_saved":"নোট সংরক্ষিত হয়েছে।","notes_updated":"নোট আপডেট হয়েছে।","notes_deleted":"নোট মুছে ফেলা হয়েছে।","notes_load_failed":"নোট লোড করা যায়নি।","notes_save_failed":"নোট সংরক্ষণ করা যায়নি।","notes_delete_failed":"নোট মুছে ফেলা যায়নি।","notes_empty":"এখনও কোনো নোট নেই。",
"saved_questions_title":"সংরক্ষিত প্রশ্ন","saved_questions_intro":"গুরুত্বপূর্ণ গণিতের প্রশ্ন এখানে সংরক্ষণ করুন। এই তালিকা শুধু আপনার অ্যাকাউন্টে দেখা যাবে।","saved_question_label":"প্রশ্ন","saved_answer_label":"উত্তর / নোট (ঐচ্ছিক)","saved_question_save":"প্রশ্ন সংরক্ষণ করুন","saved_question_delete":"মুছুন","saved_question_saving":"সংরক্ষণ হচ্ছে…","saved_questions_load_failed":"সংরক্ষিত প্রশ্ন লোড করা যায়নি।","saved_questions_empty":"এখনও কোনো প্রশ্ন সংরক্ষিত নেই।","saved_question_deleted":"প্রশ্ন মুছে ফেলা হয়েছে।","saved_question_saved":"প্রশ্ন সংরক্ষিত হয়েছে।","saved_question_delete_failed":"প্রশ্ন মুছে ফেলা যায়নি।","saved_question_save_failed":"প্রশ্ন সংরক্ষণ করা যায়নি।",
"admin_analytics_title":"Ganitra অ্যাডমিন অ্যানালিটিক্স","admin_analytics_intro":"শুধু প্ল্যাটফর্মের সামগ্রিক পরিসংখ্যান দেখানো হয়। শিক্ষার্থীর পরিচয় বা ব্যক্তিগত রেকর্ড দেখানো হয় না।","admin_analytics_loading":"অ্যানালিটিক্স লোড হচ্ছে…","admin_analytics_students":"শেখার কার্যকলাপ থাকা শিক্ষার্থী","admin_analytics_events":"শেখার কার্যকলাপ","admin_analytics_assessments":"মূল্যায়িত উত্তর","admin_analytics_correct":"সঠিক উত্তর","admin_analytics_notes":"ব্যক্তিগত নোট","admin_analytics_topics":"সবচেয়ে সক্রিয় মূল্যায়িত বিষয়","admin_analytics_no_topics":"এখনও কোনো মূল্যায়িত বিষয়ের তথ্য নেই।","admin_analytics_loaded":"সামগ্রিক অ্যানালিটিক্স লোড হয়েছে।","admin_analytics_failed":"অ্যানালিটিক্স লোড করা যায়নি।","admin_analytics_attempts":"বার চেষ্টা",
"help_title":"সহায়তা","help_q_question":"প্রশ্ন কীভাবে করব?","help_a_question":"চ্যাটে গণিতের প্রশ্ন লিখুন অথবা ছবি/ফাইল পাঠান — Ganitra ধাপে ধাপে সমাধান করবে।","help_q_wrong":"উত্তর ভুল মনে হলে?","help_a_wrong":"চ্যাটে লিখুন “এটি ভুল, আবার করো” — Ganitra আবার যাচাই করে সঠিক উত্তর দেবে।","help_q_group":"গ্রুপ কীভাবে তৈরি করব?","help_a_group":"মেনুতে My Study Group খুলুন, গ্রুপ তৈরি করুন এবং বন্ধুদের আমন্ত্রণ লিঙ্ক পাঠান।","help_q_password":"পাসওয়ার্ড ভুলে গেছেন?","help_a_password":"লগইন পেজে Forgot password বেছে ইমেল OTP দিয়ে নতুন পাসওয়ার্ড তৈরি করুন।","help_q_report":"সমস্যা জানাবেন কীভাবে?","help_a_report":"চ্যাট খুলে সমস্যাটি লিখে পাঠান।","help_open_chat":"চ্যাট খুলুন",
"about_title":"Ganitra সম্পর্কে","about_intro":"Ganitra হলো ক্লাস ১–১২ এবং সব বোর্ডের জন্য গণিতভিত্তিক AI শিক্ষক। প্রশ্ন লিখুন বা ছবি পাঠান, পছন্দের ভাষায় ধাপে ধাপে সমাধান পান।","about_features":"সুবিধা: AI চ্যাট, গণিত কিবোর্ড, ছবির প্রশ্ন, অধ্যায়ভিত্তিক অনুশীলন, স্টাডি গ্রুপ, অগ্রগতি ট্র্যাকিং ও সংরক্ষিত প্রশ্ন।","about_version":"সংস্করণ: Ganitra V2","saved_view_intro":"অনুশীলনের জন্য সঠিক উত্তরসহ সংরক্ষিত প্রশ্ন। আবার অনুশীলন করে মনে রাখুন।","saved_view_empty":"এখনও কোনো প্রশ্ন সংরক্ষিত নেই — কুইজ বা অধ্যায় পরীক্ষায় ভুল করা প্রশ্ন এখানে অনুশীলনের জন্য আসবে।","saved_view_practice":"অনুশীলন শুরু করুন"
},
"mr": {
"notes_title":"माझ्या नोंदी","notes_intro":"तुमची सूत्रे, प्रकरणांचे सारांश आणि उजळणीच्या नोंदी येथे ठेवा. या नोंदी खाजगी असून तुमच्या खात्यात जतन राहतील.","notes_title_label":"शीर्षक","notes_body_label":"तुमच्या नोंदी","notes_save":"नोंद जतन करा","notes_cancel":"संपादन रद्द करा","notes_edit":"संपादित करा","notes_delete":"हटवा","notes_update":"नोंद अद्ययावत करा","notes_saved":"नोंद जतन झाली.","notes_updated":"नोंद अद्ययावत झाली.","notes_deleted":"नोंद हटवली.","notes_load_failed":"नोंदी लोड करता आल्या नाहीत.","notes_save_failed":"नोंद जतन करता आली नाही.","notes_delete_failed":"नोंद हटवता आली नाही.","notes_empty":"अजून कोणतीही नोंद नाही.",
"saved_questions_title":"जतन केलेले प्रश्न","saved_questions_intro":"महत्त्वाचे गणिताचे प्रश्न येथे जतन करा. ही यादी फक्त तुमच्या खात्यात दिसेल.","saved_question_label":"प्रश्न","saved_answer_label":"उत्तर / नोंदी (ऐच्छिक)","saved_question_save":"प्रश्न जतन करा","saved_question_delete":"हटवा","saved_question_saving":"जतन करत आहे…","saved_questions_load_failed":"जतन केलेले प्रश्न लोड करता आले नाहीत.","saved_questions_empty":"अजून कोणताही प्रश्न जतन केलेला नाही.","saved_question_deleted":"प्रश्न हटवला.","saved_question_saved":"प्रश्न जतन झाला.","saved_question_delete_failed":"प्रश्न हटवता आला नाही.","saved_question_save_failed":"प्रश्न जतन करता आला नाही.",
"admin_analytics_title":"Ganitra प्रशासक विश्लेषण","admin_analytics_intro":"फक्त प्लॅटफॉर्मची एकत्रित आकडेवारी दाखवली जाते. विद्यार्थ्यांची ओळख किंवा वैयक्तिक नोंदी दाखवल्या जात नाहीत.","admin_analytics_loading":"विश्लेषण लोड होत आहे…","admin_analytics_students":"शिकण्याची गतिविधी असलेले विद्यार्थी","admin_analytics_events":"शिकण्याच्या गतिविधी","admin_analytics_assessments":"मूल्यांकन केलेली उत्तरे","admin_analytics_correct":"बरोबर उत्तरे","admin_analytics_notes":"खाजगी नोंदी","admin_analytics_topics":"सर्वाधिक सक्रिय मूल्यांकन विषय","admin_analytics_no_topics":"अजून मूल्यांकन विषयांची माहिती नाही.","admin_analytics_loaded":"एकत्रित विश्लेषण लोड झाले.","admin_analytics_failed":"विश्लेषण लोड करता आले नाही.","admin_analytics_attempts":"प्रयत्न",
"help_title":"मदत आणि सहाय्य","help_q_question":"प्रश्न कसा विचारायचा?","help_a_question":"चॅटमध्ये गणिताचा प्रश्न लिहा किंवा फोटो/फाइल पाठवा — Ganitra टप्प्याटप्प्याने सोडवेल.","help_q_wrong":"उत्तर चुकीचे वाटल्यास?","help_a_wrong":"चॅटमध्ये “हे चुकीचे आहे, पुन्हा करा” असे लिहा — Ganitra पुन्हा तपासून योग्य उत्तर देईल.","help_q_group":"ग्रुप कसा तयार करायचा?","help_a_group":"मेनूमधील My Study Group उघडा, ग्रुप तयार करा आणि मित्रांना आमंत्रण लिंक पाठवा.","help_q_password":"पासवर्ड विसरलात?","help_a_password":"लॉगिन पेजवर Forgot password निवडा आणि ईमेल OTP वापरून नवीन पासवर्ड तयार करा.","help_q_report":"समस्या कशी कळवायची?","help_a_report":"चॅट उघडा आणि तुमची समस्या लिहून पाठवा.","help_open_chat":"चॅट उघडा",
"about_title":"Ganitra बद्दल","about_intro":"Ganitra हा इयत्ता 1–12 आणि सर्व बोर्डांसाठी Maths-first AI शिक्षक आहे. प्रश्न लिहा किंवा फोटो पाठवा आणि निवडलेल्या भाषेत टप्प्याटप्प्याने उत्तर मिळवा.","about_features":"वैशिष्ट्ये: AI चॅट, गणित कीबोर्ड, फोटो प्रश्न, प्रकरणनिहाय सराव, स्टडी ग्रुप, प्रगती ट्रॅकिंग आणि जतन केलेले प्रश्न.","about_version":"आवृत्ती: Ganitra V2","saved_view_intro":"सरावासाठी योग्य उत्तरासह जतन केलेले प्रश्न. पुन्हा सराव करून लक्षात ठेवा.","saved_view_empty":"अजून प्रश्न जतन केलेले नाहीत — क्विझ किंवा प्रकरण चाचणीत चुकलेले प्रश्न येथे सरावासाठी दिसतील.","saved_view_practice":"सराव सुरू करा"
},
"ta": {
"notes_title":"என் குறிப்புகள்","notes_intro":"உங்கள் சூத்திரங்கள், பாடச் சுருக்கங்கள் மற்றும் மறுபார்வைக் குறிப்புகளை இங்கே வைத்துக்கொள்ளுங்கள். குறிப்புகள் தனிப்பட்டவை; உங்கள் கணக்கில் சேமிக்கப்படும்.","notes_title_label":"தலைப்பு","notes_body_label":"உங்கள் குறிப்புகள்","notes_save":"குறிப்பைச் சேமிக்கவும்","notes_cancel":"திருத்தத்தை ரத்துசெய்","notes_edit":"திருத்து","notes_delete":"நீக்கு","notes_update":"குறிப்பைப் புதுப்பிக்கவும்","notes_saved":"குறிப்பு சேமிக்கப்பட்டது.","notes_updated":"குறிப்பு புதுப்பிக்கப்பட்டது.","notes_deleted":"குறிப்பு நீக்கப்பட்டது.","notes_load_failed":"குறிப்புகளை ஏற்ற முடியவில்லை.","notes_save_failed":"குறிப்பைச் சேமிக்க முடியவில்லை.","notes_delete_failed":"குறிப்பை நீக்க முடியவில்லை.","notes_empty":"இன்னும் குறிப்புகள் இல்லை.",
"saved_questions_title":"சேமித்த கேள்விகள்","saved_questions_intro":"முக்கியமான கணிதக் கேள்விகளை இங்கே சேமிக்கவும். இந்தப் பட்டியல் உங்கள் கணக்கில் மட்டும் தெரியும்.","saved_question_label":"கேள்வி","saved_answer_label":"விடை / குறிப்புகள் (விருப்பம்)","saved_question_save":"கேள்வியைச் சேமிக்கவும்","saved_question_delete":"நீக்கு","saved_question_saving":"சேமிக்கிறது…","saved_questions_load_failed":"சேமித்த கேள்விகளை ஏற்ற முடியவில்லை.","saved_questions_empty":"இன்னும் கேள்விகள் சேமிக்கப்படவில்லை.","saved_question_deleted":"கேள்வி நீக்கப்பட்டது.","saved_question_saved":"கேள்வி சேமிக்கப்பட்டது.","saved_question_delete_failed":"கேள்வியை நீக்க முடியவில்லை.","saved_question_save_failed":"கேள்வியைச் சேமிக்க முடியவில்லை.",
"admin_analytics_title":"Ganitra நிர்வாக பகுப்பாய்வு","admin_analytics_intro":"தளத்தின் மொத்தத் தரவுகள் மட்டுமே காட்டப்படும். மாணவர்களின் அடையாளங்களும் தனிப்பட்ட பதிவுகளும் காட்டப்படாது.","admin_analytics_loading":"பகுப்பாய்வு ஏற்றப்படுகிறது…","admin_analytics_students":"கற்றல் செயல்பாடு உள்ள மாணவர்கள்","admin_analytics_events":"கற்றல் நிகழ்வுகள்","admin_analytics_assessments":"மதிப்பிடப்பட்ட பதில்கள்","admin_analytics_correct":"சரியான பதில்கள்","admin_analytics_notes":"தனிப்பட்ட குறிப்புகள்","admin_analytics_topics":"அதிக செயல்பாடுள்ள மதிப்பிடப்பட்ட தலைப்புகள்","admin_analytics_no_topics":"மதிப்பீட்டு தலைப்புத் தரவு இன்னும் இல்லை.","admin_analytics_loaded":"மொத்தப் பகுப்பாய்வு ஏற்றப்பட்டது.","admin_analytics_failed":"பகுப்பாய்வை ஏற்ற முடியவில்லை.","admin_analytics_attempts":"முயற்சிகள்",
"help_title":"உதவி மற்றும் ஆதரவு","help_q_question":"கேள்வியை எப்படிக் கேட்பது?","help_a_question":"அரட்டையில் கணிதக் கேள்வியைத் தட்டச்சு செய்யுங்கள் அல்லது படம்/கோப்பை அனுப்புங்கள் — Ganitra படிப்படியாகத் தீர்க்கும்.","help_q_wrong":"விடை தவறாகத் தெரிந்தால்?","help_a_wrong":"அரட்டையில் “இது தவறு, மீண்டும் செய்” என்று எழுதுங்கள் — Ganitra மீண்டும் சரிபார்த்து சரியான விடையைத் தரும்.","help_q_group":"குழுவை எப்படித் தொடங்குவது?","help_a_group":"மெனுவில் My Study Group திறந்து குழுவை உருவாக்கி நண்பர்களுக்கு அழைப்பு இணைப்பை அனுப்புங்கள்.","help_q_password":"கடவுச்சொல்லை மறந்துவிட்டீர்களா?","help_a_password":"உள்நுழைவு பக்கத்தில் Forgot password தேர்வு செய்து மின்னஞ்சல் OTP மூலம் புதிய கடவுச்சொல்லை அமைக்கவும்.","help_q_report":"சிக்கலை எப்படித் தெரிவிப்பது?","help_a_report":"அரட்டையைத் திறந்து சிக்கலை எழுதி அனுப்புங்கள்.","help_open_chat":"அரட்டையைத் திற",
"about_title":"Ganitra பற்றி","about_intro":"Ganitra என்பது 1–12 வகுப்புகள் மற்றும் அனைத்து பாடத்திட்டங்களுக்கும் கணிதத்தை முதன்மையாகக் கற்பிக்கும் AI ஆசிரியர். கேள்வியைத் தட்டச்சு செய்யுங்கள் அல்லது படத்தை அனுப்புங்கள்; தேர்ந்தெடுத்த மொழியில் படிப்படியான தீர்வு கிடைக்கும்.","about_features":"அம்சங்கள்: AI அரட்டை, கணித விசைப்பலகை, படக் கேள்விகள், அத்தியாயப் பயிற்சி, படிப்புக் குழுக்கள், முன்னேற்றக் கண்காணிப்பு மற்றும் சேமித்த கேள்விகள்.","about_version":"பதிப்பு: Ganitra V2","saved_view_intro":"பயிற்சிக்காக சரியான விடையுடன் சேமித்த கேள்விகள். மீண்டும் பயிற்சி செய்து உறுதிப்படுத்துங்கள்.","saved_view_empty":"இன்னும் கேள்விகள் சேமிக்கப்படவில்லை — வினாடி வினா அல்லது அத்தியாயத் தேர்வில் தவறிய கேள்விகள் இங்கே பயிற்சிக்காகச் சேமிக்கப்படும்.","saved_view_practice":"பயிற்சியைத் தொடங்கு"
},
"te": {
"notes_title":"నా నోట్స్","notes_intro":"మీ సూత్రాలు, అధ్యాయ సారాంశాలు, పునశ్చరణ నోట్స్‌ను ఇక్కడ ఉంచండి. ఇవి వ్యక్తిగతమైనవి; మీ ఖాతాలో భద్రంగా ఉంటాయి.","notes_title_label":"శీర్షిక","notes_body_label":"మీ నోట్స్","notes_save":"నోట్‌ను భద్రపరచండి","notes_cancel":"సవరణను రద్దు చేయండి","notes_edit":"సవరించండి","notes_delete":"తొలగించండి","notes_update":"నోట్‌ను నవీకరించండి","notes_saved":"నోట్ భద్రపరచబడింది.","notes_updated":"నోట్ నవీకరించబడింది.","notes_deleted":"నోట్ తొలగించబడింది.","notes_load_failed":"నోట్స్‌ను లోడ్ చేయలేకపోయాం.","notes_save_failed":"నోట్‌ను భద్రపరచలేకపోయాం.","notes_delete_failed":"నోట్‌ను తొలగించలేకపోయాం.","notes_empty":"ఇంకా నోట్స్ లేవు.",
"saved_questions_title":"భద్రపరచిన ప్రశ్నలు","saved_questions_intro":"ముఖ్యమైన గణిత ప్రశ్నలను ఇక్కడ భద్రపరచండి. ఈ జాబితా మీ ఖాతాలో మాత్రమే కనిపిస్తుంది.","saved_question_label":"ప్రశ్న","saved_answer_label":"జవాబు / నోట్స్ (ఐచ్ఛికం)","saved_question_save":"ప్రశ్నను భద్రపరచండి","saved_question_delete":"తొలగించండి","saved_question_saving":"భద్రపరుస్తోంది…","saved_questions_load_failed":"భద్రపరచిన ప్రశ్నలను లోడ్ చేయలేకపోయాం.","saved_questions_empty":"ఇంకా ప్రశ్నలు భద్రపరచలేదు.","saved_question_deleted":"ప్రశ్న తొలగించబడింది.","saved_question_saved":"ప్రశ్న భద్రపరచబడింది.","saved_question_delete_failed":"ప్రశ్నను తొలగించలేకపోయాం.","saved_question_save_failed":"ప్రశ్నను భద్రపరచలేకపోయాం.",
"admin_analytics_title":"Ganitra నిర్వాహక విశ్లేషణ","admin_analytics_intro":"ప్లాట్‌ఫారమ్ మొత్తం గణాంకాలు మాత్రమే చూపబడతాయి. విద్యార్థుల గుర్తింపు లేదా వ్యక్తిగత రికార్డులు చూపబడవు.","admin_analytics_loading":"విశ్లేషణ లోడ్ అవుతోంది…","admin_analytics_students":"అభ్యాస కార్యకలాపం ఉన్న విద్యార్థులు","admin_analytics_events":"అభ్యాస సంఘటనలు","admin_analytics_assessments":"మూల్యాంకనం చేసిన సమాధానాలు","admin_analytics_correct":"సరైన సమాధానాలు","admin_analytics_notes":"వ్యక్తిగత నోట్స్","admin_analytics_topics":"ఎక్కువగా ప్రయత్నించిన మూల్యాంకన అంశాలు","admin_analytics_no_topics":"ఇంకా మూల్యాంకన అంశాల డేటా లేదు.","admin_analytics_loaded":"మొత్తం విశ్లేషణ లోడ్ అయింది.","admin_analytics_failed":"విశ్లేషణను లోడ్ చేయలేకపోయాం.","admin_analytics_attempts":"ప్రయత్నాలు",
"help_title":"సహాయం మరియు మద్దతు","help_q_question":"ప్రశ్నను ఎలా అడగాలి?","help_a_question":"చాట్‌లో గణిత ప్రశ్న టైప్ చేయండి లేదా ఫోటో/ఫైల్ పంపండి — Ganitra దశలవారీగా పరిష్కరిస్తుంది.","help_q_wrong":"సమాధానం తప్పుగా అనిపిస్తే?","help_a_wrong":"చాట్‌లో “ఇది తప్పు, మళ్లీ చేయి” అని రాయండి — Ganitra మళ్లీ తనిఖీ చేసి సరైన సమాధానం ఇస్తుంది.","help_q_group":"గ్రూప్‌ను ఎలా సృష్టించాలి?","help_a_group":"మెనూలో My Study Group తెరిచి గ్రూప్ సృష్టించి స్నేహితులకు ఆహ్వాన లింక్ పంపండి.","help_q_password":"పాస్‌వర్డ్ మర్చిపోయారా?","help_a_password":"లాగిన్ పేజీలో Forgot password ఎంచుకుని ఇమెయిల్ OTPతో కొత్త పాస్‌వర్డ్ సెట్ చేయండి.","help_q_report":"సమస్యను ఎలా తెలియజేయాలి?","help_a_report":"చాట్ తెరిచి సమస్యను రాసి పంపండి.","help_open_chat":"చాట్ తెరవండి",
"about_title":"Ganitra గురించి","about_intro":"Ganitra అనేది 1–12 తరగతులు మరియు అన్ని బోర్డుల కోసం గణితానికి ప్రాధాన్యమిచ్చే AI ఉపాధ్యాయుడు. ప్రశ్న టైప్ చేయండి లేదా ఫోటో పంపండి; ఎంచుకున్న భాషలో దశలవారీ పరిష్కారం పొందండి.","about_features":"ఫీచర్లు: AI చాట్, గణిత కీబోర్డ్, ఫోటో ప్రశ్నలు, అధ్యాయాలవారీ సాధన, స్టడీ గ్రూపులు, ప్రగతి ట్రాకింగ్ మరియు భద్రపరచిన ప్రశ్నలు.","about_version":"వెర్షన్: Ganitra V2","saved_view_intro":"సాధన కోసం సరైన సమాధానంతో భద్రపరచిన ప్రశ్నలు. మళ్లీ సాధన చేసి గుర్తుంచుకోండి.","saved_view_empty":"ఇంకా ప్రశ్నలు భద్రపరచలేదు — క్విజ్ లేదా అధ్యాయ పరీక్షలో తప్పిన ప్రశ్నలు ఇక్కడ సాధన కోసం కనిపిస్తాయి.","saved_view_practice":"సాధన ప్రారంభించండి"
}
}

_PROGRESS_COPY = {
"en": {"progress_assessment_revision":"Recommended revision from your assessments","progress_next_practice":"Next practice suggestions","progress_practise_topic":"Practise this topic","progress_start_practice":"Start practice","progress_accuracy":"accuracy","progress_incorrect_out_of":"incorrect out of","progress_questions_suggested":"questions suggested","progress_recent_results":"Recent assessment results","progress_reason_needs_revision":"Needs revision based on your assessed accuracy of","progress_reason_keep_active":"Keep this topic active with spaced practice.","progress_reason_no_assessed_topic":"No assessed topic yet; start with a short diagnostic set."},
"hi": {"progress_assessment_revision":"आपके आकलन के आधार पर दोहराने वाले विषय","progress_next_practice":"अगले अभ्यास के सुझाव","progress_practise_topic":"इस विषय का अभ्यास करें","progress_start_practice":"अभ्यास शुरू करें","progress_accuracy":"सटीकता","progress_incorrect_out_of":"गलत, कुल","progress_questions_suggested":"प्रश्न सुझाए गए","progress_recent_results":"हाल के आकलन परिणाम","progress_reason_needs_revision":"आपकी आकलित सटीकता के आधार पर दोहराने की ज़रूरत है:","progress_reason_keep_active":"इस विषय का नियमित अंतराल पर अभ्यास जारी रखें।","progress_reason_no_assessed_topic":"अभी कोई आकलित विषय नहीं है; छोटे diagnostic अभ्यास से शुरू करें।"},
"bn": {"progress_assessment_revision":"আপনার মূল্যায়নের ভিত্তিতে পুনরাবৃত্তির বিষয়","progress_next_practice":"পরবর্তী অনুশীলনের পরামর্শ","progress_practise_topic":"এই বিষয়টি অনুশীলন করুন","progress_start_practice":"অনুশীলন শুরু করুন","progress_accuracy":"নির্ভুলতা","progress_incorrect_out_of":"ভুল, মোট","progress_questions_suggested":"টি প্রশ্নের পরামর্শ","progress_recent_results":"সাম্প্রতিক মূল্যায়নের ফল","progress_reason_needs_revision":"আপনার মূল্যায়িত নির্ভুলতার ভিত্তিতে পুনরাবৃত্তি দরকার:","progress_reason_keep_active":"বিরতি দিয়ে এই বিষয়ের অনুশীলন চালিয়ে যান।","progress_reason_no_assessed_topic":"এখনও কোনো মূল্যায়িত বিষয় নেই; ছোট diagnostic অনুশীলন দিয়ে শুরু করুন।"},
"mr": {"progress_assessment_revision":"तुमच्या मूल्यांकनानुसार उजळणीचे विषय","progress_next_practice":"पुढील सरावाच्या सूचना","progress_practise_topic":"या विषयाचा सराव करा","progress_start_practice":"सराव सुरू करा","progress_accuracy":"अचूकता","progress_incorrect_out_of":"चुकीचे, एकूण","progress_questions_suggested":"प्रश्न सुचवले","progress_recent_results":"अलीकडील मूल्यांकन निकाल","progress_reason_needs_revision":"मूल्यांकनातील अचूकतेनुसार उजळणी आवश्यक:","progress_reason_keep_active":"या विषयाचा ठराविक अंतराने सराव सुरू ठेवा.","progress_reason_no_assessed_topic":"अजून मूल्यांकन केलेला विषय नाही; छोट्या diagnostic सरावाने सुरुवात करा."},
"ta": {"progress_assessment_revision":"உங்கள் மதிப்பீடுகளின் அடிப்படையிலான மறுபார்வைத் தலைப்புகள்","progress_next_practice":"அடுத்த பயிற்சிப் பரிந்துரைகள்","progress_practise_topic":"இந்தத் தலைப்பைப் பயிற்சி செய்யுங்கள்","progress_start_practice":"பயிற்சியைத் தொடங்குங்கள்","progress_accuracy":"துல்லியம்","progress_incorrect_out_of":"தவறு, மொத்தம்","progress_questions_suggested":"கேள்விகள் பரிந்துரைக்கப்பட்டன","progress_recent_results":"சமீபத்திய மதிப்பீட்டு முடிவுகள்","progress_reason_needs_revision":"மதிப்பிடப்பட்ட துல்லியத்தின் அடிப்படையில் மறுபார்வை தேவை:","progress_reason_keep_active":"இடைவெளி விட்டு இந்தத் தலைப்பைப் பயிற்சி செய்யுங்கள்.","progress_reason_no_assessed_topic":"மதிப்பிடப்பட்ட தலைப்பு இன்னும் இல்லை; சிறிய diagnostic பயிற்சியுடன் தொடங்குங்கள்."},
"te": {"progress_assessment_revision":"మీ మూల్యాంకనాల ఆధారంగా పునశ్చరణ అంశాలు","progress_next_practice":"తదుపరి సాధన సూచనలు","progress_practise_topic":"ఈ అంశాన్ని సాధన చేయండి","progress_start_practice":"సాధన ప్రారంభించండి","progress_accuracy":"ఖచ్చితత్వం","progress_incorrect_out_of":"తప్పు, మొత్తం","progress_questions_suggested":"ప్రశ్నలు సూచించబడ్డాయి","progress_recent_results":"ఇటీవలి మూల్యాంకన ఫలితాలు","progress_reason_needs_revision":"మీ మూల్యాంకన ఖచ్చితత్వం ఆధారంగా పునశ్చరణ అవసరం:","progress_reason_keep_active":"ఈ అంశాన్ని విరామాలతో సాధన చేస్తూ ఉండండి.","progress_reason_no_assessed_topic":"ఇంకా మూల్యాంకన అంశం లేదు; చిన్న diagnostic సాధనతో ప్రారంభించండి."}
}

_ASSESSMENT_SOURCE_COPY = {
"en": {"progress_source_practice_quiz":"My Practice quiz","progress_source_chapter_test":"Chapter Test","progress_source_board_test":"Board Test","progress_source_full_paper":"Full Paper (auto-checked marks)"},
"hi": {"progress_source_practice_quiz":"मेरा अभ्यास क्विज़","progress_source_chapter_test":"अध्याय परीक्षा","progress_source_board_test":"बोर्ड परीक्षा","progress_source_full_paper":"पूर्ण प्रश्नपत्र (स्वचालित जाँच वाले अंक)"},
"bn": {"progress_source_practice_quiz":"আমার অনুশীলন কুইজ","progress_source_chapter_test":"অধ্যায় পরীক্ষা","progress_source_board_test":"বোর্ড পরীক্ষা","progress_source_full_paper":"সম্পূর্ণ প্রশ্নপত্র (স্বয়ংক্রিয়ভাবে যাচাই করা নম্বর)"},
"mr": {"progress_source_practice_quiz":"माझी सराव प्रश्नमंजुषा","progress_source_chapter_test":"प्रकरण चाचणी","progress_source_board_test":"बोर्ड परीक्षा","progress_source_full_paper":"पूर्ण प्रश्नपत्रिका (स्वयंचलित तपासलेले गुण)"},
"ta": {"progress_source_practice_quiz":"எனது பயிற்சி வினாடி வினா","progress_source_chapter_test":"அத்தியாயத் தேர்வு","progress_source_board_test":"வாரியத் தேர்வு","progress_source_full_paper":"முழு வினாத்தாள் (தானாகச் சரிபார்த்த மதிப்பெண்கள்)"},
"te": {"progress_source_practice_quiz":"నా సాధన క్విజ్","progress_source_chapter_test":"అధ్యాయ పరీక్ష","progress_source_board_test":"బోర్డు పరీక్ష","progress_source_full_paper":"పూర్తి ప్రశ్నాపత్రం (ఆటోగా తనిఖీ చేసిన మార్కులు)"}
}

_EXTRA_PAGE_COPY = {
"en": {
"forgot_title":"Forgot password","forgot_otp_label":"OTP (6 digit)","forgot_verify_otp":"Verify OTP","forgot_new_password":"New password","forgot_confirm_password":"Confirm password","forgot_save_password":"Save new password","forgot_username":"Username","forgot_email":"Email","forgot_send_otp":"Send OTP",
"group_study_title":"Group Study","group_study_intro":"One group for chatting, asking questions and getting Ganitra's maths help.","group_choice_title":"Group","group_choice_desc":"All members can chat. Ask a maths question and Ganitra will reply.",
"owner_group_title":"Group Study — Owner","owner_reports":"Reports","owner_report_by":"report by","owner_no_reports":"No reports.","owner_all_groups":"All groups","owner_group_closed":"closed","owner_remove_member":"Remove member","owner_recent_activity":"Recent activity","owner_close_group":"Close group","owner_no_groups":"No groups have been created yet.","owner_no_number":"no number",
"welcome_headline":"Every maths question, step-by-step — FREE","welcome_subtitle":"Ganitra is a maths learning app for Classes 1–12. Type a question or send a photo — Ganitra explains and solves it in simple words.","welcome_robot_alt":"Ganitra robot — your maths friend","welcome_open_app":"Open Ganitra App","welcome_free_note":"No fees · No download needed · Works in your browser","welcome_steps_title":"Step-by-step solutions","welcome_steps_desc":"Not just the answer — the full method, so you can solve it yourself in exams.","welcome_photo_title":"Questions from photos","welcome_photo_desc":"Send a photo of your notebook or book; Ganitra reads and solves it.","welcome_practice_title":"Papers and practice","welcome_practice_desc":"Previous board papers, practice questions and chapter tests.","welcome_group_title":"Group Study","welcome_group_desc":"Create a group with friends, study together and ask Ganitra for help.","welcome_kind_title":"Always kind","welcome_kind_desc":"If you make a mistake, Ganitra explains again without scolding, like a good teacher.","welcome_start":"Start now","welcome_footer":"Ganitra — Maths, explained with care."
},
"hi": {
"forgot_title":"पासवर्ड भूल गए?","forgot_otp_label":"OTP (6 अंक)","forgot_verify_otp":"OTP सत्यापित करें","forgot_new_password":"नया पासवर्ड","forgot_confirm_password":"पासवर्ड की पुष्टि करें","forgot_save_password":"नया पासवर्ड सहेजें","forgot_username":"यूज़रनेम","forgot_email":"ईमेल","forgot_send_otp":"OTP भेजें",
"group_study_title":"ग्रुप स्टडी","group_study_intro":"एक ही ग्रुप में चैट करें, प्रश्न पूछें और Ganitra से गणित की मदद पाएँ।","group_choice_title":"ग्रुप","group_choice_desc":"सभी सदस्य चैट कर सकते हैं। गणित का प्रश्न पूछें, Ganitra जवाब देगा।",
"owner_group_title":"ग्रुप स्टडी — मालिक","owner_reports":"रिपोर्ट","owner_report_by":"रिपोर्ट करने वाले","owner_no_reports":"कोई रिपोर्ट नहीं है।","owner_all_groups":"सभी ग्रुप","owner_group_closed":"बंद है","owner_remove_member":"सदस्य हटाएँ","owner_recent_activity":"हाल की गतिविधि","owner_close_group":"ग्रुप बंद करें","owner_no_groups":"अभी कोई ग्रुप नहीं बनाया गया है।","owner_no_number":"नंबर उपलब्ध नहीं",
"welcome_headline":"गणित का हर सवाल, चरण-दर-चरण जवाब — बिल्कुल मुफ़्त","welcome_subtitle":"Ganitra कक्षा 1–12 के लिए गणित सीखने का ऐप है। प्रश्न लिखें या फ़ोटो भेजें — Ganitra आसान शब्दों में समझाकर हल करता है।","welcome_robot_alt":"Ganitra रोबोट — आपका गणित दोस्त","welcome_open_app":"Ganitra ऐप खोलें","welcome_free_note":"कोई फीस नहीं · डाउनलोड की ज़रूरत नहीं · ब्राउज़र में चलता है","welcome_steps_title":"चरण-दर-चरण हल","welcome_steps_desc":"सिर्फ उत्तर नहीं — पूरा तरीका, ताकि परीक्षा में आप खुद हल कर सकें।","welcome_photo_title":"फ़ोटो से प्रश्न","welcome_photo_desc":"कॉपी या किताब की फ़ोटो भेजें; Ganitra पढ़कर हल करेगा।","welcome_practice_title":"पेपर और अभ्यास","welcome_practice_desc":"पिछले वर्षों के बोर्ड पेपर, अभ्यास प्रश्न और अध्याय परीक्षाएँ।","welcome_group_title":"ग्रुप स्टडी","welcome_group_desc":"दोस्तों के साथ ग्रुप बनाएँ, साथ पढ़ें और Ganitra से मदद लें।","welcome_kind_title":"हमेशा प्यार से","welcome_kind_desc":"गलती होने पर Ganitra बिना डाँटे, अच्छे शिक्षक की तरह फिर से समझाता है।","welcome_start":"अभी शुरू करें","welcome_footer":"Ganitra — गणित, प्यार से समझाया गया।"
},
"bn": {
"forgot_title":"পাসওয়ার্ড ভুলে গেছেন?","forgot_otp_label":"OTP (৬ সংখ্যা)","forgot_verify_otp":"OTP যাচাই করুন","forgot_new_password":"নতুন পাসওয়ার্ড","forgot_confirm_password":"পাসওয়ার্ড নিশ্চিত করুন","forgot_save_password":"নতুন পাসওয়ার্ড সংরক্ষণ করুন","forgot_username":"ব্যবহারকারীর নাম","forgot_email":"ইমেল","forgot_send_otp":"OTP পাঠান",
"group_study_title":"গ্রুপ স্টাডি","group_study_intro":"একটি গ্রুপে চ্যাট করুন, প্রশ্ন করুন এবং Ganitra-র কাছ থেকে গণিতের সাহায্য নিন।","group_choice_title":"গ্রুপ","group_choice_desc":"সব সদস্য চ্যাট করতে পারবেন। গণিতের প্রশ্ন করলে Ganitra উত্তর দেবে।",
"owner_group_title":"গ্রুপ স্টাডি — মালিক","owner_reports":"রিপোর্ট","owner_report_by":"রিপোর্ট করেছেন","owner_no_reports":"কোনো রিপোর্ট নেই।","owner_all_groups":"সব গ্রুপ","owner_group_closed":"বন্ধ","owner_remove_member":"সদস্য সরান","owner_recent_activity":"সাম্প্রতিক কার্যকলাপ","owner_close_group":"গ্রুপ বন্ধ করুন","owner_no_groups":"এখনও কোনো গ্রুপ তৈরি হয়নি।","owner_no_number":"নম্বর নেই",
"welcome_headline":"গণিতের প্রতিটি প্রশ্নের ধাপে ধাপে উত্তর — সম্পূর্ণ বিনামূল্যে","welcome_subtitle":"Ganitra ক্লাস ১–১২-এর গণিত শেখার অ্যাপ। প্রশ্ন লিখুন বা ছবি পাঠান — Ganitra সহজ ভাষায় বুঝিয়ে সমাধান করে।","welcome_robot_alt":"Ganitra রোবট — আপনার গণিতের বন্ধু","welcome_open_app":"Ganitra অ্যাপ খুলুন","welcome_free_note":"কোনো ফি নেই · ডাউনলোডের দরকার নেই · ব্রাউজারেই চলে","welcome_steps_title":"ধাপে ধাপে সমাধান","welcome_steps_desc":"শুধু উত্তর নয় — সম্পূর্ণ পদ্ধতি, যাতে পরীক্ষায় নিজে সমাধান করতে পারেন।","welcome_photo_title":"ছবি থেকে প্রশ্ন","welcome_photo_desc":"খাতা বা বইয়ের ছবি পাঠান; Ganitra পড়ে সমাধান করবে।","welcome_practice_title":"প্রশ্নপত্র ও অনুশীলন","welcome_practice_desc":"আগের বছরের বোর্ড প্রশ্নপত্র, অনুশীলনী ও অধ্যায় পরীক্ষা।","welcome_group_title":"গ্রুপ স্টাডি","welcome_group_desc":"বন্ধুদের সঙ্গে গ্রুপ তৈরি করুন, একসঙ্গে পড়ুন এবং Ganitra-র সাহায্য নিন।","welcome_kind_title":"সবসময় সহায়ক","welcome_kind_desc":"ভুল হলে Ganitra বকাঝকা না করে ভালো শিক্ষকের মতো আবার বুঝিয়ে দেয়।","welcome_start":"এখনই শুরু করুন","welcome_footer":"Ganitra — যত্ন নিয়ে বোঝানো গণিত।"
},
"mr": {
"forgot_title":"पासवर्ड विसरलात?","forgot_otp_label":"OTP (६ अंक)","forgot_verify_otp":"OTP पडताळा","forgot_new_password":"नवीन पासवर्ड","forgot_confirm_password":"पासवर्डची पुष्टी करा","forgot_save_password":"नवीन पासवर्ड जतन करा","forgot_username":"वापरकर्तानाव","forgot_email":"ईमेल","forgot_send_otp":"OTP पाठवा",
"group_study_title":"ग्रुप स्टडी","group_study_intro":"एका ग्रुपमध्ये गप्पा मारा, प्रश्न विचारा आणि Ganitra कडून गणिताची मदत घ्या.","group_choice_title":"ग्रुप","group_choice_desc":"सर्व सदस्य चॅट करू शकतात. गणिताचा प्रश्न विचारा, Ganitra उत्तर देईल.",
"owner_group_title":"ग्रुप स्टडी — मालक","owner_reports":"तक्रारी","owner_report_by":"तक्रारदार","owner_no_reports":"कोणतीही तक्रार नाही.","owner_all_groups":"सर्व ग्रुप","owner_group_closed":"बंद","owner_remove_member":"सदस्य काढा","owner_recent_activity":"अलीकडील हालचाल","owner_close_group":"ग्रुप बंद करा","owner_no_groups":"अजून कोणताही ग्रुप तयार केलेला नाही.","owner_no_number":"क्रमांक नाही",
"welcome_headline":"गणितातील प्रत्येक प्रश्नाचे टप्प्याटप्प्याने उत्तर — पूर्णपणे मोफत","welcome_subtitle":"Ganitra हे इयत्ता 1–12 साठी गणित शिकण्याचे अॅप आहे. प्रश्न लिहा किंवा फोटो पाठवा — Ganitra सोप्या भाषेत समजावून सोडवतो.","welcome_robot_alt":"Ganitra रोबोट — तुमचा गणिताचा मित्र","welcome_open_app":"Ganitra अॅप उघडा","welcome_free_note":"कोणतेही शुल्क नाही · डाउनलोडची गरज नाही · ब्राउझरमध्ये चालते","welcome_steps_title":"टप्प्याटप्प्याने सोडवणूक","welcome_steps_desc":"फक्त उत्तर नाही — पूर्ण पद्धत, जेणेकरून परीक्षेत स्वतः सोडवू शकाल.","welcome_photo_title":"फोटोमधील प्रश्न","welcome_photo_desc":"वही किंवा पुस्तकाचा फोटो पाठवा; Ganitra वाचून सोडवेल.","welcome_practice_title":"पेपर आणि सराव","welcome_practice_desc":"मागील वर्षांचे बोर्ड पेपर, सराव प्रश्न आणि प्रकरण चाचण्या.","welcome_group_title":"ग्रुप स्टडी","welcome_group_desc":"मित्रांसोबत ग्रुप तयार करा, एकत्र अभ्यास करा आणि Ganitra ची मदत घ्या.","welcome_kind_title":"नेहमी प्रेमाने","welcome_kind_desc":"चूक झाली तर Ganitra न रागावता चांगल्या शिक्षकासारखे पुन्हा समजावतो.","welcome_start":"आत्ताच सुरू करा","welcome_footer":"Ganitra — गणित प्रेमाने समजावलेले."
},
"ta": {
"forgot_title":"கடவுச்சொல்லை மறந்துவிட்டீர்களா?","forgot_otp_label":"OTP (6 இலக்கங்கள்)","forgot_verify_otp":"OTP-ஐ சரிபார்க்கவும்","forgot_new_password":"புதிய கடவுச்சொல்","forgot_confirm_password":"கடவுச்சொல்லை உறுதிப்படுத்தவும்","forgot_save_password":"புதிய கடவுச்சொல்லைச் சேமிக்கவும்","forgot_username":"பயனர் பெயர்","forgot_email":"மின்னஞ்சல்","forgot_send_otp":"OTP அனுப்பவும்",
"group_study_title":"குழுப் படிப்பு","group_study_intro":"ஒரே குழுவில் அரட்டையாடுங்கள், கேள்விகள் கேளுங்கள், Ganitra-விடம் கணித உதவி பெறுங்கள்.","group_choice_title":"குழு","group_choice_desc":"அனைத்து உறுப்பினர்களும் அரட்டையாடலாம். கணிதக் கேள்வி கேட்டால் Ganitra பதிலளிக்கும்.",
"owner_group_title":"குழுப் படிப்பு — உரிமையாளர்","owner_reports":"புகார்கள்","owner_report_by":"புகார் அளித்தவர்","owner_no_reports":"புகார்கள் இல்லை.","owner_all_groups":"அனைத்து குழுக்கள்","owner_group_closed":"மூடப்பட்டது","owner_remove_member":"உறுப்பினரை நீக்கவும்","owner_recent_activity":"சமீபத்திய செயல்பாடு","owner_close_group":"குழுவை மூடவும்","owner_no_groups":"இன்னும் குழுக்கள் உருவாக்கப்படவில்லை.","owner_no_number":"எண் இல்லை",
"welcome_headline":"ஒவ்வொரு கணிதக் கேள்விக்கும் படிப்படியான விடை — முற்றிலும் இலவசம்","welcome_subtitle":"Ganitra என்பது 1–12 வகுப்புகளுக்கான கணிதக் கற்றல் செயலி. கேள்வியைத் தட்டச்சு செய்யுங்கள் அல்லது படத்தை அனுப்புங்கள் — எளிய சொற்களில் விளக்கித் தீர்க்கும்.","welcome_robot_alt":"Ganitra ரோபோ — உங்கள் கணித நண்பர்","welcome_open_app":"Ganitra செயலியைத் திறக்கவும்","welcome_free_note":"கட்டணம் இல்லை · பதிவிறக்கம் தேவையில்லை · உலாவியிலேயே இயங்கும்","welcome_steps_title":"படிப்படியான தீர்வு","welcome_steps_desc":"விடை மட்டும் அல்ல — முழு முறையும் கிடைக்கும்; தேர்வில் நீங்களே தீர்க்கலாம்.","welcome_photo_title":"படத்திலிருந்து கேள்வி","welcome_photo_desc":"நோட்டு அல்லது புத்தகத்தின் படத்தை அனுப்புங்கள்; Ganitra வாசித்து தீர்க்கும்.","welcome_practice_title":"வினாத்தாள்கள் மற்றும் பயிற்சி","welcome_practice_desc":"முந்தைய ஆண்டு வாரிய வினாத்தாள்கள், பயிற்சிக் கேள்விகள் மற்றும் அத்தியாயத் தேர்வுகள்.","welcome_group_title":"குழுப் படிப்பு","welcome_group_desc":"நண்பர்களுடன் குழு உருவாக்கி ஒன்றாகப் படித்து Ganitra உதவியைப் பெறுங்கள்.","welcome_kind_title":"எப்போதும் அன்புடன்","welcome_kind_desc":"தவறு செய்தால் Ganitra திட்டாமல் நல்ல ஆசிரியரைப் போல மீண்டும் விளக்கும்.","welcome_start":"இப்போதே தொடங்குங்கள்","welcome_footer":"Ganitra — அக்கறையுடன் விளக்கப்படும் கணிதம்."
},
"te": {
"forgot_title":"పాస్‌వర్డ్ మర్చిపోయారా?","forgot_otp_label":"OTP (6 అంకెలు)","forgot_verify_otp":"OTPని ధృవీకరించండి","forgot_new_password":"కొత్త పాస్‌వర్డ్","forgot_confirm_password":"పాస్‌వర్డ్‌ను నిర్ధారించండి","forgot_save_password":"కొత్త పాస్‌వర్డ్‌ను భద్రపరచండి","forgot_username":"వినియోగదారు పేరు","forgot_email":"ఇమెయిల్","forgot_send_otp":"OTP పంపండి",
"group_study_title":"గ్రూప్ స్టడీ","group_study_intro":"ఒకే గ్రూప్‌లో చాట్ చేయండి, ప్రశ్నలు అడగండి, Ganitra నుంచి గణిత సహాయం పొందండి.","group_choice_title":"గ్రూప్","group_choice_desc":"అందరూ చాట్ చేయవచ్చు. గణిత ప్రశ్న అడిగితే Ganitra సమాధానం ఇస్తుంది.",
"owner_group_title":"గ్రూప్ స్టడీ — యజమాని","owner_reports":"ఫిర్యాదులు","owner_report_by":"ఫిర్యాదు చేసినవారు","owner_no_reports":"ఫిర్యాదులు లేవు.","owner_all_groups":"అన్ని గ్రూపులు","owner_group_closed":"మూసివేయబడింది","owner_remove_member":"సభ్యుడిని తొలగించండి","owner_recent_activity":"ఇటీవలి కార్యకలాపం","owner_close_group":"గ్రూప్‌ను మూసివేయండి","owner_no_groups":"ఇంకా గ్రూపులు సృష్టించలేదు.","owner_no_number":"నంబర్ లేదు",
"welcome_headline":"ప్రతి గణిత ప్రశ్నకు దశలవారీ సమాధానం — పూర్తిగా ఉచితం","welcome_subtitle":"Ganitra అనేది 1–12 తరగతుల కోసం గణితం నేర్చుకునే యాప్. ప్రశ్న టైప్ చేయండి లేదా ఫోటో పంపండి — సులభమైన మాటల్లో వివరించి పరిష్కరిస్తుంది.","welcome_robot_alt":"Ganitra రోబో — మీ గణిత స్నేహితుడు","welcome_open_app":"Ganitra యాప్ తెరవండి","welcome_free_note":"ఫీజు లేదు · డౌన్‌లోడ్ అవసరం లేదు · బ్రౌజర్‌లోనే పనిచేస్తుంది","welcome_steps_title":"దశలవారీ పరిష్కారం","welcome_steps_desc":"సమాధానం మాత్రమే కాదు — పూర్తి విధానం, పరీక్షలో మీరే పరిష్కరించగలిగేలా.","welcome_photo_title":"ఫోటో నుంచి ప్రశ్నలు","welcome_photo_desc":"నోట్‌బుక్ లేదా పుస్తకం ఫోటో పంపండి; Ganitra చదివి పరిష్కరిస్తుంది.","welcome_practice_title":"పేపర్లు మరియు సాధన","welcome_practice_desc":"గత సంవత్సరాల బోర్డు పేపర్లు, సాధన ప్రశ్నలు మరియు అధ్యాయ పరీక్షలు.","welcome_group_title":"గ్రూప్ స్టడీ","welcome_group_desc":"స్నేహితులతో గ్రూప్ సృష్టించి కలిసి చదవండి, Ganitra సహాయం పొందండి.","welcome_kind_title":"ఎల్లప్పుడూ స్నేహపూర్వకంగా","welcome_kind_desc":"తప్పు చేస్తే Ganitra మందలించకుండా మంచి ఉపాధ్యాయుడిలా మళ్లీ వివరిస్తుంది.","welcome_start":"ఇప్పుడే ప్రారంభించండి","welcome_footer":"Ganitra — శ్రద్ధతో వివరించే గణితం."
}
}

_FALLBACK_COPY = {
"en": {
"greeting_default":"Hello! 😊 I'm doing great. Send me a maths question and I'll solve it step by step.","greeting_thanks":"You're welcome! 😊 Send me another maths question any time.","greeting_who":"I'm Ganitra — your maths friend. Type or photograph any maths question and I'll solve it step by step.","greeting_bye":"Bye! 👋 Whenever maths gets stuck, I'm right here.",
"nonmaths_line":"That's not a maths question — Ganitra only solves Maths.","vague_line":"Of course! 😊 Just send me your full maths question — like 'solve 2x + 3 = 7' — and I'll solve it step by step.",
"science_light":"This is a Physics (Light / Optics) question — Ganitra only solves Maths, so I won't fake an answer for it. 😊","science_motion":"This is a Physics (Motion / Force) question — Ganitra only solves Maths, so I won't fake an answer for it. 😊","science_electricity":"This is a Physics (Electricity) question — Ganitra only solves Maths, so I won't fake an answer for it. 😊","science_generic":"This is a Science question — Ganitra only solves Maths, so I won't fake an answer for it. 😊",
"science_light_step1":"Formula (guidance): refractive index of B with respect to A, n = (speed of light in A) ÷ (speed of light in B).","science_light_step2":"So speed in B = (speed in A) ÷ n — put your values into this formula and the Physics answer follows.","science_motion_step1":"Useful formulas (guidance): speed v = distance ÷ time; acceleration a = (v − u) ÷ t; force F = mass × acceleration.","science_electricity_step1":"Useful formula (guidance): Ohm's law — V = I × R (voltage = current × resistance)."
},
"hi": {
"greeting_default":"नमस्ते! 😊 मैं बिल्कुल ठीक हूँ। अपना गणित का सवाल भेजिए — मैं चरण-दर-चरण हल दूँगा।","greeting_thanks":"कोई बात नहीं! 😊 और कोई गणित का सवाल हो तो भेजिए।","greeting_who":"मैं Ganitra हूँ — आपका गणित दोस्त। कोई भी गणित का सवाल लिखिए या फ़ोटो भेजिए, मैं चरण-दर-चरण हल दूँगा।","greeting_bye":"अलविदा! 👋 जब भी गणित में अटकें, मैं यहीं हूँ।",
"nonmaths_line":"यह गणित का सवाल नहीं है — Ganitra सिर्फ़ गणित के सवाल हल करता है। 😊 कोई गणित का सवाल भेजिए, चरण-दर-चरण हल दूँगा।","vague_line":"बिल्कुल! 😊 अपना गणित का सवाल पूरा लिखकर भेजिए — जैसे '2x + 3 = 7 हल कीजिए' — मैं चरण-दर-चरण हल दूँगा।",
"science_light":"यह Physics (प्रकाश / Optics) का सवाल है — Ganitra सिर्फ़ Maths के सवाल हल करता है, इसलिए मैं इसका नकली हल नहीं दूँगा। 😊","science_motion":"यह Physics (गति / बल) का सवाल है — Ganitra सिर्फ़ Maths के सवाल हल करता है, इसलिए मैं इसका नकली हल नहीं दूँगा। 😊","science_electricity":"यह Physics (बिजली / Electricity) का सवाल है — Ganitra सिर्फ़ Maths के सवाल हल करता है, इसलिए मैं इसका नकली हल नहीं दूँगा। 😊","science_generic":"यह Science का सवाल है — Ganitra सिर्फ़ Maths के सवाल हल करता है, इसलिए मैं इसका नकली हल नहीं दूँगा। 😊",
"science_light_step1":"सूत्र (मार्गदर्शन): A के सापेक्ष B का refractive index, n = (A में प्रकाश की गति) ÷ (B में प्रकाश की गति)।","science_light_step2":"इसलिए B में गति = (A में गति) ÷ n — मान इस सूत्र में रखें।","science_motion_step1":"उपयोगी सूत्र: speed v = distance ÷ time; acceleration a = (v − u) ÷ t; force F = mass × acceleration।","science_electricity_step1":"उपयोगी सूत्र: Ohm's law — V = I × R (voltage = current × resistance)।"
},
"bn": {
"greeting_default":"নমস্কার! 😊 আমি ভালো আছি। আপনার গণিতের প্রশ্ন পাঠান — ধাপে ধাপে সমাধান করে দেব।","greeting_thanks":"স্বাগতম! 😊 আরেকটি গণিতের প্রশ্ন যেকোনো সময় পাঠান।","greeting_who":"আমি Ganitra — আপনার গণিতের বন্ধু। প্রশ্ন লিখুন বা ছবি পাঠান, আমি ধাপে ধাপে সমাধান করব।","greeting_bye":"বিদায়! 👋 গণিতে আটকে গেলে আমি এখানেই আছি।",
"nonmaths_line":"এটি গণিতের প্রশ্ন নয় — Ganitra শুধু গণিতের প্রশ্ন সমাধান করে। 😊 একটি গণিতের প্রশ্ন পাঠান।","vague_line":"অবশ্যই! 😊 আপনার সম্পূর্ণ গণিতের প্রশ্নটি লিখে পাঠান — যেমন '2x + 3 = 7 সমাধান করুন' — আমি ধাপে ধাপে সমাধান করব।",
"science_light":"এটি Physics (Light / Optics)-এর প্রশ্ন — Ganitra শুধু গণিত সমাধান করে, তাই ভুল উত্তর বানিয়ে দেবে না। 😊","science_motion":"এটি Physics (Motion / Force)-এর প্রশ্ন — Ganitra শুধু গণিত সমাধান করে, তাই ভুল উত্তর বানিয়ে দেবে না। 😊","science_electricity":"এটি Physics (Electricity)-এর প্রশ্ন — Ganitra শুধু গণিত সমাধান করে, তাই ভুল উত্তর বানিয়ে দেবে না। 😊","science_generic":"এটি Science-এর প্রশ্ন — Ganitra শুধু গণিত সমাধান করে, তাই ভুল উত্তর বানিয়ে দেবে না। 😊",
"science_light_step1":"সূত্র (সহায়তা): A-এর সাপেক্ষে B-এর refractive index, n = (A-তে আলোর গতি) ÷ (B-তে আলোর গতি)।","science_light_step2":"তাই B-তে গতি = (A-তে গতি) ÷ n — এই সূত্রে মান বসান।","science_motion_step1":"উপকারী সূত্র: speed v = distance ÷ time; acceleration a = (v − u) ÷ t; force F = mass × acceleration।","science_electricity_step1":"উপকারী সূত্র: Ohm's law — V = I × R (voltage = current × resistance)।"
},
"mr": {
"greeting_default":"नमस्कार! 😊 मी छान आहे. तुमचा गणिताचा प्रश्न पाठवा — मी टप्प्याटप्प्याने सोडवेन.","greeting_thanks":"काही हरकत नाही! 😊 आणखी गणिताचा प्रश्न कधीही पाठवा.","greeting_who":"मी Ganitra — तुमचा गणिताचा मित्र. प्रश्न लिहा किंवा फोटो पाठवा, मी टप्प्याटप्प्याने सोडवेन.","greeting_bye":"पुन्हा भेटू! 👋 गणितात अडकलात तर मी इथेच आहे.",
"nonmaths_line":"हा गणिताचा प्रश्न नाही — Ganitra फक्त गणिताचे प्रश्न सोडवतो. 😊 गणिताचा प्रश्न पाठवा.","vague_line":"नक्की! 😊 तुमचा पूर्ण गणिताचा प्रश्न लिहून पाठवा — उदाहरणार्थ '2x + 3 = 7 सोडवा' — मी टप्प्याटप्प्याने सोडवेन.",
"science_light":"हा Physics (Light / Optics) चा प्रश्न आहे — Ganitra फक्त Maths सोडवतो, त्यामुळे चुकीचे उत्तर बनवणार नाही. 😊","science_motion":"हा Physics (Motion / Force) चा प्रश्न आहे — Ganitra फक्त Maths सोडवतो, त्यामुळे चुकीचे उत्तर बनवणार नाही. 😊","science_electricity":"हा Physics (Electricity) चा प्रश्न आहे — Ganitra फक्त Maths सोडवतो, त्यामुळे चुकीचे उत्तर बनवणार नाही. 😊","science_generic":"हा Science चा प्रश्न आहे — Ganitra फक्त Maths सोडवतो, त्यामुळे चुकीचे उत्तर बनवणार नाही. 😊",
"science_light_step1":"सूत्र (मार्गदर्शन): A च्या संदर्भात B चा refractive index, n = (A मधील प्रकाशाचा वेग) ÷ (B मधील प्रकाशाचा वेग).","science_light_step2":"म्हणून B मधील वेग = (A मधील वेग) ÷ n — या सूत्रात मूल्ये ठेवा.","science_motion_step1":"उपयुक्त सूत्रे: speed v = distance ÷ time; acceleration a = (v − u) ÷ t; force F = mass × acceleration.","science_electricity_step1":"उपयुक्त सूत्र: Ohm's law — V = I × R (voltage = current × resistance)."
},
"ta": {
"greeting_default":"வணக்கம்! 😊 நான் நன்றாக இருக்கிறேன். உங்கள் கணிதக் கேள்வியை அனுப்புங்கள் — படிப்படியாகத் தீர்க்கிறேன்.","greeting_thanks":"பரவாயில்லை! 😊 இன்னொரு கணிதக் கேள்வியையும் எப்போது வேண்டுமானாலும் அனுப்புங்கள்.","greeting_who":"நான் Ganitra — உங்கள் கணித நண்பன். கேள்வியைத் தட்டச்சு செய்யுங்கள் அல்லது படத்தை அனுப்புங்கள்; படிப்படியாகத் தீர்க்கிறேன்.","greeting_bye":"மீண்டும் சந்திப்போம்! 👋 கணிதத்தில் சிக்கினால் நான் இங்கே இருக்கிறேன்.",
"nonmaths_line":"இது கணிதக் கேள்வி அல்ல — Ganitra கணிதக் கேள்விகளை மட்டுமே தீர்க்கும். 😊 கணிதக் கேள்வியை அனுப்புங்கள்.","vague_line":"நிச்சயமாக! 😊 உங்கள் முழுக் கணிதக் கேள்வியையும் எழுதுங்கள் — உதாரணமாக '2x + 3 = 7-ஐ தீர்க்கவும்' — படிப்படியாகத் தீர்க்கிறேன்.",
"science_light":"இது Physics (Light / Optics) கேள்வி — Ganitra கணிதத்தை மட்டுமே தீர்க்கும்; தவறான விடையை உருவாக்காது. 😊","science_motion":"இது Physics (Motion / Force) கேள்வி — Ganitra கணிதத்தை மட்டுமே தீர்க்கும்; தவறான விடையை உருவாக்காது. 😊","science_electricity":"இது Physics (Electricity) கேள்வி — Ganitra கணிதத்தை மட்டுமே தீர்க்கும்; தவறான விடையை உருவாக்காது. 😊","science_generic":"இது Science கேள்வி — Ganitra கணிதத்தை மட்டுமே தீர்க்கும்; தவறான விடையை உருவாக்காது. 😊",
"science_light_step1":"சூத்திரம் (வழிகாட்டல்): A-ஐ ஒப்பிடும்போது B-ன் refractive index, n = (A-இல் ஒளியின் வேகம்) ÷ (B-இல் ஒளியின் வேகம்).","science_light_step2":"எனவே B-இல் வேகம் = (A-இல் வேகம்) ÷ n — இந்தச் சூத்திரத்தில் மதிப்புகளை இடுங்கள்.","science_motion_step1":"பயனுள்ள சூத்திரங்கள்: speed v = distance ÷ time; acceleration a = (v − u) ÷ t; force F = mass × acceleration.","science_electricity_step1":"பயனுள்ள சூத்திரம்: Ohm's law — V = I × R (voltage = current × resistance)."
},
"te": {
"greeting_default":"నమస్కారం! 😊 నేను బాగున్నాను. మీ గణిత ప్రశ్నను పంపండి — దశలవారీగా పరిష్కరిస్తాను.","greeting_thanks":"పర్లేదు! 😊 మరో గణిత ప్రశ్నను ఎప్పుడైనా పంపండి.","greeting_who":"నేను Ganitra — మీ గణిత స్నేహితుడిని. ప్రశ్న టైప్ చేయండి లేదా ఫోటో పంపండి; దశలవారీగా పరిష్కరిస్తాను.","greeting_bye":"మళ్లీ కలుద్దాం! 👋 గణితంలో ఇరుక్కుంటే నేను ఇక్కడే ఉంటాను.",
"nonmaths_line":"ఇది గణిత ప్రశ్న కాదు — Ganitra గణిత ప్రశ్నలను మాత్రమే పరిష్కరిస్తుంది. 😊 గణిత ప్రశ్న పంపండి.","vague_line":"తప్పకుండా! 😊 మీ పూర్తి గణిత ప్రశ్నను రాసి పంపండి — ఉదాహరణకు '2x + 3 = 7 పరిష్కరించండి' — దశలవారీగా పరిష్కరిస్తాను.",
"science_light":"ఇది Physics (Light / Optics) ప్రశ్న — Ganitra గణితాన్ని మాత్రమే పరిష్కరిస్తుంది; తప్పుడు జవాబు కల్పించదు. 😊","science_motion":"ఇది Physics (Motion / Force) ప్రశ్న — Ganitra గణితాన్ని మాత్రమే పరిష్కరిస్తుంది; తప్పుడు జవాబు కల్పించదు. 😊","science_electricity":"ఇది Physics (Electricity) ప్రశ్న — Ganitra గణితాన్ని మాత్రమే పరిష్కరిస్తుంది; తప్పుడు జవాబు కల్పించదు. 😊","science_generic":"ఇది Science ప్రశ్న — Ganitra గణితాన్ని మాత్రమే పరిష్కరిస్తుంది; తప్పుడు జవాబు కల్పించదు. 😊",
"science_light_step1":"సూత్రం (మార్గదర్శకం): A తో పోలిస్తే B యొక్క refractive index, n = (A లో కాంతి వేగం) ÷ (B లో కాంతి వేగం).","science_light_step2":"కాబట్టి B లో వేగం = (A లో వేగం) ÷ n — ఈ సూత్రంలో విలువలను పెట్టండి.","science_motion_step1":"ఉపయోగకరమైన సూత్రాలు: speed v = distance ÷ time; acceleration a = (v − u) ÷ t; force F = mass × acceleration.","science_electricity_step1":"ఉపయోగకరమైన సూత్రం: Ohm's law — V = I × R (voltage = current × resistance)."
},
"hinglish": {
"greeting_default":"Namaste! 😊 Main bilkul theek hoon. Apna maths ka sawal bhejo — main step-by-step hal dunga.","greeting_thanks":"Koi baat nahi! 😊 Aur koi maths ka sawal ho to bhejo.","greeting_who":"Main Ganitra hoon — tumhara maths dost. Sawal likho ya photo bhejo, main step-by-step hal dunga.","greeting_bye":"Bye! 👋 Jab bhi maths mein atko, main yahin hoon.",
"nonmaths_line":"Ye maths ka sawal nahi hai — Ganitra sirf Maths ke sawal hal karta hai. 😊 Koi maths ka sawal bhejo.","vague_line":"Bilkul! 😊 Apna maths ka poora sawal likh kar bhejo — jaise '2x + 3 = 7 solve karo' — main step-by-step hal dunga.","answer_not_found":"Samajh nahi aaya — maths ka sawal thoda saaf likh kar bhejo, main turant solve kar dunga.",
"science_light":"Ye Physics (Light / Optics) ka sawal hai — Ganitra sirf Maths solve karta hai, isliye main iska fake answer nahi dunga. 😊","science_motion":"Ye Physics (Motion / Force) ka sawal hai — Ganitra sirf Maths solve karta hai, isliye main iska fake answer nahi dunga. 😊","science_electricity":"Ye Physics (Electricity) ka sawal hai — Ganitra sirf Maths solve karta hai, isliye main iska fake answer nahi dunga. 😊","science_generic":"Ye Science ka sawal hai — Ganitra sirf Maths solve karta hai, isliye main iska fake answer nahi dunga. 😊",
"science_light_step1":"Formula (guidance): A ke respect mein B ka refractive index, n = (A mein speed of light) ÷ (B mein speed of light).","science_light_step2":"Isliye B mein speed = (A mein speed) ÷ n — values is formula mein put karo.","science_motion_step1":"Useful formulas: speed v = distance ÷ time; acceleration a = (v − u) ÷ t; force F = mass × acceleration.","science_electricity_step1":"Useful formula: Ohm's law — V = I × R (voltage = current × resistance)."
}
}

def get_strings(lang):
    """UI strings for `lang`, merged over English (fallback)."""
    merged = dict(STRINGS["en"])
    if lang in STRINGS and lang != "en":
        merged.update(STRINGS[lang])
    # Additional student-facing Phase 5 pages have dedicated translations.
    merged.update(_PAGE_COPY.get(lang, {}))
    merged.update(_PROGRESS_COPY.get(lang, {}))
    merged.update(_ASSESSMENT_SOURCE_COPY.get(lang, {}))
    merged.update(_EXTRA_PAGE_COPY.get(lang, {}))
    merged.update(_FALLBACK_COPY.get(lang, {}))
    # Wave 139: system messages are pinned to English/Hinglish
    # for every language (see SYSTEM_MESSAGE_KEYS above).
    for key in SYSTEM_MESSAGE_KEYS:
        if key in STRINGS["en"]:
            merged[key] = STRINGS["en"][key]
    return merged


def result_is_plain(result):
    """Wave 67: True for the minimal one-line responses — the
    not-found line (fallback_kind == "not_found") and the
    maths-only guard lines (plain=True: science / nonmaths).
    They carry NO explanation, NO Teacher's Advice and NO Teach
    lines; the chat renders them as a plain one-line bubble."""
    result = result or {}
    return (result.get("fallback_kind") == "not_found"
            or bool(result.get("plain")))


def explanation_for(result, lang):
    """One localised summary sentence for a solver result dict.

    Template lookup: "type:op" -> "type" -> "generic", always with the
    final answer interpolated. Never raises.
    """
    if result_is_plain(result):
        return ""
    table = EXPLANATIONS.get(lang) or EXPLANATIONS["en"]
    fallback = EXPLANATIONS["en"]
    answer = str((result or {}).get("answer", "")).strip()
    rtype = (result or {}).get("type", "") or ""
    rop = (result or {}).get("op", "") or ""
    template = (table.get(f"{rtype}:{rop}") or table.get(rtype)
                or fallback.get(f"{rtype}:{rop}") or fallback.get(rtype)
                or table.get("generic") or fallback["generic"])
    try:
        return template.format(answer=answer)
    except (KeyError, IndexError, ValueError):
        return fallback["generic"].format(answer=answer)


# ---------------------------------------------------------------------------
# Wave 5 strings: chat homepage, Board Mode, Mistake Notebook, PDF/print.
# Kept as one block per language and merged into the main dicts below so
# the completeness rule still holds: every key exists in all 6 languages
# (get_strings() additionally falls back to English for anything missed).
# ---------------------------------------------------------------------------

_EN_W5 = {
    "nav_board": "Board Mode",
    "nav_mistakes": "Mistakes",
    # chat homepage
    "chat_welcome": "Namaste! 🙏 Ask me any maths question — type it, "
                    "speak it 🎤, or send a photo 📷 — and I will solve "
                    "it step by step, right here in the chat.",
    "chat_solving": "Solving…",
    "chat_full_solution": "Full solution page →",
    "chat_guided": "Learn step by step",
    "chat_error": "Something went wrong — please try again.",
    "chat_server_slow": "Server is slow right now — please try again in a moment.",
    # board mode
    "board_heading": "Board Mode 📚",
    "board_intro": "NCERT maths chapters for Classes 6–12. The chapter "
                   "list is the same for CBSE, ICSE and state boards, "
                   "so pick your board, choose your class, and practise "
                   "chapter by chapter.",
    "board_choose_board": "Your board",
    "board_choose_class": "Choose your class",
    "board_class_word": "Class",
    "board_chapters_heading": "Chapters",
    "board_practice_btn": "Practice (untimed)",
    "board_test_btn": "Chapter test (timed)",
    "board_back": "← Board Mode",
    "board_test_heading": "Chapter test 🎯",
    "board_start_test": "Start chapter test",
    "board_topic_label": "Questions from:",
    "board_fallback_note": "Closest topic match — a dedicated "
                           "generator for this chapter is still "
                           "to come.",
    "quiz_topic_sequences": "Sequences & Series",
    "quiz_topic_probability": "Probability",
    "quiz_topic_calculus": "Calculus",
    "quiz_topic_linear_algebra": "Linear Algebra",
    "quiz_topic_geometry": "Geometry",
    "quiz_topic_circles": "Circles",
    # mistake notebook
    "mistakes_heading": "Mistake Notebook 📒",
    "mistakes_intro": "Questions you got wrong in quizzes and chapter "
                      "tests, newest first. This notebook is kept "
                      "only in your browser session — it clears when "
                      "the session ends.",
    "mistakes_empty": "No mistakes recorded yet — take a quiz or a "
                      "chapter test and the questions you miss will "
                      "appear here.",
    "mistakes_practice_btn": "↻ Practice these again",
    "mistakes_clear_btn": "Clear notebook",
    "mistakes_correct_is": "Correct answer:",
    # pdf / print
    "pdf_link": "🖨 Download PDF",
    "print_btn": "Print / Save as PDF",
    "print_footer": "Solved by Ganitra",
}

_HI_W5 = {
    "nav_board": "बोर्ड मोड",
    "nav_mistakes": "ग़लतियाँ",
    "chat_welcome": "नमस्ते! 🙏 कोई भी गणित का प्रश्न पूछिए — लिखकर, "
                    "बोलकर 🎤, या फ़ोटो भेजकर 📷 — और मैं उसे यहीं "
                    "चैट में चरण-दर-चरण हल कर दूँगा।",
    "chat_solving": "हल हो रहा है…",
    "chat_full_solution": "पूरे हल का पृष्ठ →",
    "chat_guided": "सीखकर हल करो",
    "chat_error": "कुछ गड़बड़ हो गई — कृपया फिर प्रयास कीजिए।",
    "chat_server_slow": "Server is slow right now — please try again in a moment.",
    "board_heading": "बोर्ड मोड 📚",
    "board_intro": "कक्षा 6–12 के NCERT गणित अध्याय। अध्याय सूची "
                   "CBSE, ICSE और राज्य बोर्डों के लिए एक समान है — "
                   "अपना बोर्ड चुनिए, कक्षा चुनिए और अध्याय-दर-अध्याय "
                   "अभ्यास कीजिए।",
    "board_choose_board": "आपका बोर्ड",
    "board_choose_class": "अपनी कक्षा चुनिए",
    "board_class_word": "कक्षा",
    "board_chapters_heading": "अध्याय",
    "board_practice_btn": "अभ्यास (बिना समय सीमा)",
    "board_test_btn": "अध्याय परीक्षा (समयबद्ध)",
    "board_back": "← बोर्ड मोड",
    "board_test_heading": "अध्याय परीक्षा 🎯",
    "board_start_test": "अध्याय परीक्षा शुरू कीजिए",
    "board_topic_label": "प्रश्न इस विषय से:",
    "board_fallback_note": "सबसे निकट विषय मेल — इस अध्याय के लिए "
                           "अलग जनरेटर अभी आना बाकी है।",
    "quiz_topic_sequences": "अनुक्रम और श्रेणियाँ",
    "quiz_topic_probability": "प्रायिकता",
    "quiz_topic_calculus": "कलन (कैलकुलस)",
    "quiz_topic_linear_algebra": "रैखिक बीजगणित",
    "quiz_topic_geometry": "ज्यामिति",
    "quiz_topic_circles": "वृत्त",
    "mistakes_heading": "ग़लतियों की नोटबुक 📒",
    "mistakes_intro": "क्विज़ और अध्याय परीक्षाओं में ग़लत हुए "
                      "प्रश्न, सबसे नए पहले। यह नोटबुक केवल आपके "
                      "ब्राउज़र सत्र में रहती है — सत्र समाप्त होते "
                      "ही साफ़ हो जाती है।",
    "mistakes_empty": "अभी कोई ग़लती दर्ज नहीं है — क्विज़ या अध्याय "
                      "परीक्षा दीजिए, ग़लत हुए प्रश्न यहाँ आएँगे।",
    "mistakes_practice_btn": "↻ इन्हें फिर से अभ्यास कीजिए",
    "mistakes_clear_btn": "नोटबुक साफ़ कीजिए",
    "mistakes_correct_is": "सही उत्तर:",
    "pdf_link": "🖨 PDF डाउनलोड कीजिए",
    "print_btn": "प्रिंट / PDF के रूप में सहेजिए",
    "print_footer": "Ganitra द्वारा हल किया गया",
}

_BN_W5 = {
    "nav_board": "বোর্ড মোড",
    "nav_mistakes": "ভুলগুলি",
    "chat_welcome": "নমস্কার! 🙏 যেকোনো গণিতের প্রশ্ন জিজ্ঞাসা করুন — "
                    "লিখে, বলে 🎤, বা ছবি পাঠিয়ে 📷 — আমি এখানেই "
                    "চ্যাটে ধাপে ধাপে সমাধান করে দেব।",
    "chat_solving": "সমাধান হচ্ছে…",
    "chat_full_solution": "সম্পূর্ণ সমাধানের পৃষ্ঠা →",
    "chat_guided": "ধাপে ধাপে শেখো",
    "chat_error": "কিছু একটা ভুল হয়েছে — আবার চেষ্টা করুন।",
    "chat_server_slow": "Server is slow right now — please try again in a moment.",
    "board_heading": "বোর্ড মোড 📚",
    "board_intro": "ষষ্ঠ থেকে দ্বাদশ শ্রেণির NCERT গণিত অধ্যায়। "
                   "অধ্যায়ের তালিকা CBSE, ICSE ও রাজ্য বোর্ডগুলির "
                   "জন্য একই — আপনার বোর্ড বেছে নিন, শ্রেণি বেছে "
                   "নিন এবং অধ্যায় অনুযায়ী অনুশীলন করুন।",
    "board_choose_board": "আপনার বোর্ড",
    "board_choose_class": "আপনার শ্রেণি বেছে নিন",
    "board_class_word": "শ্রেণি",
    "board_chapters_heading": "অধ্যায়সমূহ",
    "board_practice_btn": "অনুশীলন (সময়সীমা ছাড়া)",
    "board_test_btn": "অধ্যায় পরীক্ষা (সময়বদ্ধ)",
    "board_back": "← বোর্ড মোড",
    "board_test_heading": "অধ্যায় পরীক্ষা 🎯",
    "board_start_test": "অধ্যায় পরীক্ষা শুরু করুন",
    "board_topic_label": "প্রশ্ন এই বিষয় থেকে:",
    "board_fallback_note": "সবচেয়ে কাছের বিষয়ের মিল — এই অধ্যায়ের "
                           "জন্য আলাদা জেনারেটর এখনও আসতে বাকি।",
    "quiz_topic_sequences": "অনুক্রম ও ধারা",
    "quiz_topic_probability": "সম্ভাবনা",
    "quiz_topic_calculus": "ক্যালকুলাস",
    "quiz_topic_linear_algebra": "রৈখিক বীজগণিত",
    "quiz_topic_geometry": "জ্যামিতি",
    "mistakes_heading": "ভুলের খাতা 📒",
    "mistakes_intro": "কুইজ ও অধ্যায় পরীক্ষায় ভুল করা প্রশ্নগুলি, "
                      "সবচেয়ে নতুন আগে। এই খাতাটি শুধু আপনার "
                      "ব্রাউজার সেশনে থাকে — সেশন শেষ হলেই মুছে "
                      "যায়।",
    "mistakes_empty": "এখনও কোনো ভুল লেখা নেই — কুইজ বা অধ্যায় "
                      "পরীক্ষা দিন, ভুল করা প্রশ্নগুলি এখানে আসবে।",
    "mistakes_practice_btn": "↻ এগুলি আবার অনুশীলন করুন",
    "mistakes_clear_btn": "খাতা পরিষ্কার করুন",
    "mistakes_correct_is": "সঠিক উত্তর:",
    "pdf_link": "🖨 PDF ডাউনলোড করুন",
    "print_btn": "প্রিন্ট / PDF হিসেবে সংরক্ষণ করুন",
    "print_footer": "Ganitra দ্বারা সমাধান করা হয়েছে",
}

_MR_W5 = {
    "nav_board": "बोर्ड मोड",
    "nav_mistakes": "चुका",
    "chat_welcome": "नमस्कार! 🙏 कोणताही गणिताचा प्रश्न विचारा — "
                    "लिहून, बोलून 🎤, किंवा फोटो पाठवून 📷 — आणि "
                    "मी तो इथेच चॅटमध्ये टप्प्याटप्प्यात सोडवून "
                    "देईन.",
    "chat_solving": "सोडवत आहे…",
    "chat_full_solution": "संपूर्ण उत्तराचे पान →",
    "chat_guided": "पायरीपायरीने शिका",
    "chat_error": "काहीतरी चुकले — कृपया पुन्हा प्रयत्न करा.",
    "chat_server_slow": "Server is slow right now — please try again in a moment.",
    "board_heading": "बोर्ड मोड 📚",
    "board_intro": "इयत्ता ६–१२ साठी NCERT गणित प्रकरणे. "
                   "प्रकरणांची यादी CBSE, ICSE आणि राज्य बोर्डांसाठी "
                   "सारखीच आहे — तुमचे बोर्ड निवडा, इयत्ता निवडा "
                   "आणि प्रकरणानुसार सराव करा.",
    "board_choose_board": "तुमचे बोर्ड",
    "board_choose_class": "तुमची इयत्ता निवडा",
    "board_class_word": "इयत्ता",
    "board_chapters_heading": "प्रकरणे",
    "board_practice_btn": "सराव (वेळेमर्यादेशिवाय)",
    "board_test_btn": "प्रकरण चाचणी (वेळेबद्ध)",
    "board_back": "← बोर्ड मोड",
    "board_test_heading": "प्रकरण चाचणी 🎯",
    "board_start_test": "प्रकरण चाचणी सुरू करा",
    "board_topic_label": "प्रश्न या विषयातून:",
    "board_fallback_note": "सर्वात जवळचा विषय जुळतो — या प्रकरणासाठी "
                           "स्वतंत्र जनरेटर अजून यायचा आहे.",
    "quiz_topic_sequences": "अनुक्रम व श्रेणी",
    "quiz_topic_probability": "संभाव्यता",
    "quiz_topic_calculus": "कलनशास्त्र (कॅल्क्युलस)",
    "quiz_topic_linear_algebra": "रेषीय बीजगणित",
    "quiz_topic_geometry": "भूमिती",
    "mistakes_heading": "चुकांची वही 📒",
    "mistakes_intro": "क्विझ आणि प्रकरण चाचण्यांमध्ये चुकलेले "
                      "प्रश्न, सर्वात नवीन आधी. ही वही फक्त तुमच्या "
                      "ब्राउझर सत्रात राहते — सत्र संपताच ती साफ "
                      "होते.",
    "mistakes_empty": "अजून एकही चूक नोंदवलेली नाही — क्विझ किंवा "
                      "प्रकरण चाचणी द्या, चुकलेले प्रश्न इथे येतील.",
    "mistakes_practice_btn": "↻ हे पुन्हा सराव करा",
    "mistakes_clear_btn": "वही साफ करा",
    "mistakes_correct_is": "बरोबर उत्तर:",
    "pdf_link": "🖨 PDF डाउनलोड करा",
    "print_btn": "प्रिंट / PDF म्हणून जतन करा",
    "print_footer": "Ganitra ने सोडवले",
}

_TA_W5 = {
    "nav_board": "போர்டு பயன்முறை",
    "nav_mistakes": "தவறுகள்",
    "chat_welcome": "வணக்கம்! 🙏 எந்தக் கணிதக் கேள்வியையும் "
                    "கேளுங்கள் — தட்டச்சு செய்து, பேசி 🎤, அல்லது "
                    "புகைப்படம் அனுப்பி 📷 — நான் இங்கேயே "
                    "அரட்டையில் படிப்படியாகத் தீர்த்து வைப்பேன்.",
    "chat_solving": "தீர்த்து வருகிறது…",
    "chat_full_solution": "முழு தீர்வுப் பக்கம் →",
    "chat_guided": "படிப்படியாகக் கற்கவும்",
    "chat_error": "ஏதோ தவறு நடந்துவிட்டது — மீண்டும் முயற்சிக்கவும்.",
    "chat_server_slow": "Server is slow right now — please try again in a moment.",
    "board_heading": "போர்டு பயன்முறை 📚",
    "board_intro": "6–12 ஆம் வகுப்புகளுக்கான NCERT கணித "
                   "அத்தியாயங்கள். அத்தியாயப் பட்டியல் CBSE, ICSE "
                   "மற்றும் மாநில போர்டுகளுக்கு ஒன்றே — உங்கள் "
                   "போர்டைத் தேர்ந்தெடுத்து, வகுப்பைத் "
                   "தேர்ந்தெடுத்து, அத்தியாயம் வாரியாகப் பயிற்சி "
                   "செய்யுங்கள்.",
    "board_choose_board": "உங்கள் போர்டு",
    "board_choose_class": "உங்கள் வகுப்பைத் தேர்ந்தெடுங்கள்",
    "board_class_word": "வகுப்பு",
    "board_chapters_heading": "அத்தியாயங்கள்",
    "board_practice_btn": "பயிற்சி (நேர வரம்பின்றி)",
    "board_test_btn": "அத்தியாயத் தேர்வு (நேர அடிப்படையில்)",
    "board_back": "← போர்டு பயன்முறை",
    "board_test_heading": "அத்தியாயத் தேர்வு 🎯",
    "board_start_test": "அத்தியாயத் தேர்வைத் தொடங்குங்கள்",
    "board_topic_label": "கேள்விகள் இந்தத் தலைப்பிலிருந்து:",
    "board_fallback_note": "மிக அருகிலுள்ள தலைப்புப் பொருத்தம் — "
                           "இந்த அத்தியாயத்திற்கான தனி ஜெனரேட்டர் "
                           "இன்னும் வரவில்லை.",
    "quiz_topic_sequences": "தொடர்கள் & தொடர்வரிசைகள்",
    "quiz_topic_probability": "நிகழ்தகவு",
    "quiz_topic_calculus": "கால்குலஸ்",
    "quiz_topic_linear_algebra": "நேரியல் இயற்கணிதம்",
    "quiz_topic_geometry": "வடிவியல்",
    "mistakes_heading": "தவறுகள் குறிப்பேடு 📒",
    "mistakes_intro": "வினாடி வினாக்கள் மற்றும் அத்தியாயத் "
                      "தேர்வுகளில் நீங்கள் தவறவிட்ட கேள்விகள், "
                      "புதியவை முதலில். இந்தக் குறிப்பேடு உங்கள் "
                      "உலாவி அமர்வில் மட்டுமே இருக்கும் — அமர்வு "
                      "முடிந்ததும் அழிந்துவிடும்.",
    "mistakes_empty": "இன்னும் தவறுகள் எதுவும் பதிவாகவில்லை — ஒரு "
                      "வினாடி வினா அல்லது அத்தியாயத் தேர்வு "
                      "எழுதுங்கள், தவறவிட்ட கேள்விகள் இங்கே வரும்.",
    "mistakes_practice_btn": "↻ இவற்றை மீண்டும் பயிற்சி செய்யுங்கள்",
    "mistakes_clear_btn": "குறிப்பேட்டை அழிக்கவும்",
    "mistakes_correct_is": "சரியான விடை:",
    "pdf_link": "🖨 PDF பதிவிறக்கவும்",
    "print_btn": "அச்சிடு / PDF ஆகச் சேமி",
    "print_footer": "Ganitra ஆல் தீர்க்கப்பட்டது",
}

_TE_W5 = {
    "nav_board": "బోర్డు మోడ్",
    "nav_mistakes": "తప్పులు",
    "chat_welcome": "నమస్తే! 🙏 ఏ గణిత ప్రశ్ననైనా అడగండి — టైప్ "
                    "చేసి, మాట్లాడి 🎤, లేదా ఫోటో పంపి 📷 — నేను "
                    "ఇక్కడే చాట్‌లో దశలవారీగా పరిష్కరిస్తాను.",
    "chat_solving": "పరిష్కరిస్తోంది…",
    "chat_full_solution": "పూర్తి పరిష్కార పేజీ →",
    "chat_guided": "దశలవారీగా నేర్చుకో",
    "chat_error": "ఏదో తప్పు జరిగింది — దయచేసి మళ్లీ ప్రయత్నించండి.",
    "chat_server_slow": "Server is slow right now — please try again in a moment.",
    "board_heading": "బోర్డు మోడ్ 📚",
    "board_intro": "6–12 తరగతుల కోసం NCERT గణిత అధ్యాయాలు. "
                   "అధ్యాయాల జాబితా CBSE, ICSE మరియు రాష్ట్ర "
                   "బోర్డులకు ఒకటే — మీ బోర్డును ఎంచుకోండి, "
                   "తరగతిని ఎంచుకోండి, అధ్యాయాల వారీగా సాధన "
                   "చేయండి.",
    "board_choose_board": "మీ బోర్డు",
    "board_choose_class": "మీ తరగతిని ఎంచుకోండి",
    "board_class_word": "తరగతి",
    "board_chapters_heading": "అధ్యాయాలు",
    "board_practice_btn": "సాధన (సమయ పరిమితి లేకుండా)",
    "board_test_btn": "అధ్యాయ పరీక్ష (సమయంతో)",
    "board_back": "← బోర్డు మోడ్",
    "board_test_heading": "అధ్యాయ పరీక్ష 🎯",
    "board_start_test": "అధ్యాయ పరీక్ష ప్రారంభించండి",
    "board_topic_label": "ప్రశ్నలు ఈ అంశం నుండి:",
    "board_fallback_note": "అత్యంత దగ్గరి అంశ సరిపోలిక — ఈ అధ్యాయం "
                           "కోసం ప్రత్యేక జనరేటర్ ఇంకా రావాలి.",
    "quiz_topic_sequences": "శ్రేణులు & క్రమాలు",
    "quiz_topic_probability": "సంభావ్యత",
    "quiz_topic_calculus": "కాల్కులస్",
    "quiz_topic_linear_algebra": "రేఖీయ బీజగణితం",
    "quiz_topic_geometry": "జ్యామితి",
    "mistakes_heading": "తప్పుల నోట్‌బుక్ 📒",
    "mistakes_intro": "క్విజ్‌లు మరియు అధ్యాయ పరీక్షల్లో మీరు "
                      "తప్పు చేసిన ప్రశ్నలు, కొత్తవి ముందు. ఈ "
                      "నోట్‌బుక్ మీ బ్రౌజర్ సెషన్‌లో మాత్రమే "
                      "ఉంటుంది — సెషన్ ముగిస్తే తుడిచిపోతుంది.",
    "mistakes_empty": "ఇంకా తప్పులు ఏవీ నమోదు కాలేదు — ఒక క్విజ్ "
                      "లేదా అధ్యాయ పరీక్ష రాయండి, తప్పు చేసిన "
                      "ప్రశ్నలు ఇక్కడ వస్తాయి.",
    "mistakes_practice_btn": "↻ వీటిని మళ్లీ సాధన చేయండి",
    "mistakes_clear_btn": "నోట్‌బుక్ తుడిచేయండి",
    "mistakes_correct_is": "సరైన సమాధానం:",
    "pdf_link": "🖨 PDF డౌన్‌లోడ్ చేయండి",
    "print_btn": "ప్రింట్ / PDF గా సేవ్ చేయండి",
    "print_footer": "Ganitra చే పరిష్కరించబడింది",
}

STRINGS["en"].update(_EN_W5)
STRINGS["hi"].update(_HI_W5)
STRINGS["bn"].update(_BN_W5)
STRINGS["mr"].update(_MR_W5)
STRINGS["ta"].update(_TA_W5)
STRINGS["te"].update(_TE_W5)


# ---------------------------------------------------------------------------
# Wave 5b: Teacher's Advice — curated study tips per solver topic.
# Same pattern as EXPLANATIONS: lookup "type:op" -> quadratic special
# case (below) -> "type" -> English fallback -> "generic". Each line
# combines the concept to revise, the classic student mistake on this
# question type, and a practice suggestion. These are standard,
# generic teaching points — no curriculum claims are made.
# ---------------------------------------------------------------------------

_ADVICE_EN = {
    "generic": "Read the question twice and underline what is "
               "actually asked. After solving, put your answer back "
               "into the question to check it — this one habit "
               "catches most silly mistakes.",
    "arithmetic": "Do one operation per line and follow BODMAS "
                  "strictly. Common mistake: rushing the sign when "
                  "subtracting a negative — put brackets around "
                  "negatives until it becomes habit.",
    "algebra": "Write each step on its own line and keep the equation "
               "balanced. Most algebra marks are lost to sign slips, "
               "not hard ideas — slow down at every minus sign.",
    "algebra:equation": "Revise balancing: whatever you do to one "
                        "side, do to the other. The most common slip "
                        "is a sign error when a term crosses the "
                        "'=' — always check by putting your answer "
                        "back into the original equation. Try 2 more "
                        "like this in Practice.",
    "algebra:quadratic": "For quadratics, first try factorising; if "
                         "that fails, the quadratic formula always "
                         "works. Common mistakes: dropping the ± and "
                         "sign errors with b. The discriminant "
                         "(b²−4ac) tells you how many real roots to "
                         "expect — check it before you start.",
    "trigonometry": "Revise the standard values (sin/cos/tan of 0°, "
                    "30°, 45°, 60°, 90°) until they are automatic. "
                    "Common mistake: mixing up sin and cos, or using "
                    "radians when the question is in degrees.",
    "calculus": "Learn the basic rules (power rule, chain rule, "
                "standard integrals) as a small table and revise it "
                "weekly — calculus rewards steady practice more than "
                "last-minute cramming.",
    "calculus:derivative": "Revise the power rule: the derivative of "
                           "x^n is n·x^(n−1). Common mistake: "
                           "forgetting the chain rule for brackets "
                           "like (2x+1)^3 — differentiate the outside, "
                           "then multiply by the derivative of the "
                           "inside.",
    "calculus:integral": "Integration is differentiation backwards — "
                         "check any integral by differentiating your "
                         "answer. Common mistake: forgetting the "
                         "constant of integration (+C).",
    "calculus:definite_integral": "Integration is differentiation "
                                  "backwards — check the indefinite "
                                  "integral by differentiating it. "
                                  "Then substitute the top limit "
                                  "minus the bottom limit carefully; "
                                  "sign slips there are the classic "
                                  "mistake.",
    "statistics": "First decide what is being asked — mean, median "
                  "and mode are different tools. Common mistake: "
                  "computing the mean when the question wants the "
                  "median (the middle value, after sorting).",
    "statistics:probability": "Probability = favourable outcomes ÷ "
                              "total outcomes, and the total must "
                              "count equally likely cases. Common "
                              "mistake: with two dice, treating sums "
                              "as equally likely — they are not; "
                              "list the pairs.",
    "distributions": "For the normal distribution, always convert to "
                     "a z-score first and sketch the curve — the "
                     "picture prevents most errors. Common mistake: "
                     "using the variance where the standard deviation "
                     "belongs.",
    "geometry": "Write the formula first, then substitute — and keep "
                "units with every number. Common mistake: using the "
                "diameter where the formula needs the radius.",
    "sequences": "Identify whether it is an AP (same difference) or "
                 "GP (same ratio) before touching a formula. Common "
                 "mistake: using n instead of (n−1) in the nth-term "
                 "formula.",
}

_ADVICE_HI = {
    "generic": "प्रश्न दो बार पढ़िए और जो पूछा है उसे रेखांकित "
               "कीजिए। हल के बाद उत्तर को प्रश्न में वापस रखकर "
               "जाँचिए — यही एक आदत अधिकांश छोटी ग़लतियाँ पकड़ "
               "लेती है।",
    "arithmetic": "एक पंक्ति में एक ही संक्रिया कीजिए और BODMAS "
                  "क्रम का कड़ाई से पालन कीजिए। आम ग़लती: "
                  "ऋणात्मक संख्या घटाते समय जल्दबाज़ी — आदत बनने "
                  "तक ऋणात्मक संख्याओं पर कोष्ठक लगाइए।",
    "algebra": "हर चरण अलग पंक्ति में लिखिए और समीकरण संतुलित "
               "रखिए। बीजगणित में अधिकांश अंक कठिन विचारों से "
               "नहीं, चिह्न की छोटी भूलों से कटते हैं — हर ऋण "
               "चिह्न पर धीरे चलिए।",
    "algebra:equation": "संतुलन याद रखिए: जो एक तरफ करें, वही "
                        "दूसरी तरफ भी। सबसे आम ग़लती है पद को '=' "
                        "के पार ले जाते समय चिह्न की भूल — अपना "
                        "उत्तर मूल समीकरण में रखकर हमेशा जाँचिए। "
                        "अभ्यास में ऐसे 2 प्रश्न और हल कीजिए।",
    "algebra:quadratic": "द्विघात समीकरणों में पहले गुणनखंड "
                         "आज़माइए; न बने तो द्विघात सूत्र हमेशा "
                         "काम करता है। आम ग़लतियाँ: ± भूल जाना और "
                         "b के चिह्न की भूल। विविक्तकर (b²−4ac) "
                         "बता देता है कि कितने वास्तविक मूल "
                         "आएँगे — शुरू करने से पहले उसे देख "
                         "लीजिए।",
    "trigonometry": "मानक मान (0°, 30°, 45°, 60°, 90° के sin/cos/"
                    "tan) इतने अभ्यास कीजिए कि वे अपने आप याद आ "
                    "जाएँ। आम ग़लती: sin और cos में गड़बड़ी, या "
                    "डिग्री वाले प्रश्न में रेडियन का उपयोग।",
    "calculus": "बुनियादी नियमों (घात नियम, शृंखला नियम, मानक "
                "समाकल) की छोटी-सी तालिका बनाकर हर सप्ताह "
                "दोहराइए — कलन अंतिम समय की घबराहट से नहीं, "
                "नियमित अभ्यास से आता है।",
    "calculus:derivative": "घात नियम याद रखिए: x^n का अवकलज "
                           "n·x^(n−1) होता है। आम ग़लती: (2x+1)^3 "
                           "जैसे कोष्ठकों में शृंखला नियम भूल "
                           "जाना — पहले बाहर का अवकलज, फिर अंदर "
                           "के अवकलज से गुणा।",
    "calculus:integral": "समाकलन अवकलन का उल्टा है — अपने उत्तर "
                         "का अवकलन करके हर समाकल जाँचिए। आम "
                         "ग़लती: समाकलन स्थिरांक (+C) भूल जाना।",
    "calculus:definite_integral": "समाकलन अवकलन का उल्टा है — "
                                  "अनिश्चित समाकल को अवकलन करके "
                                  "जाँचिए। फिर ऊपर की सीमा घटा "
                                  "नीचे की सीमा सावधानी से रखिए; "
                                  "वहीं चिह्न की भूल सबसे आम "
                                  "है।",
    "statistics": "पहले तय कीजिए कि पूछा क्या है — माध्य, माध्यक "
                  "और बहुलक अलग-अलग साधन हैं। आम ग़लती: जहाँ "
                  "माध्यक (क्रम में रखने पर बीच का मान) चाहिए, "
                  "वहाँ माध्य निकाल देना।",
    "statistics:probability": "प्रायिकता = अनुकूल परिणाम ÷ कुल "
                              "परिणाम, और कुल में सभी समान "
                              "संभावना वाले मामले गिनने चाहिए। "
                              "आम ग़लती: दो पासों के योगों को "
                              "समान संभावना मान लेना — वे नहीं "
                              "होते; जोड़ियाँ लिखकर गिनिए।",
    "distributions": "सामान्य बंटन में पहले z-स्कोर बनाइए और वक्र "
                     "का चित्र अवश्य बनाइए — चित्र अधिकांश "
                     "ग़लतियाँ रोक देता है। आम ग़लती: जहाँ मानक "
                     "विचलन चाहिए, वहाँ प्रसरण रख देना।",
    "geometry": "पहले सूत्र लिखिए, फिर मान रखिए — और हर संख्या के "
                "साथ इकाई भी। आम ग़लती: जहाँ सूत्र में त्रिज्या "
                "चाहिए, वहाँ व्यास रख देना।",
    "sequences": "सूत्र छूने से पहले पहचानिए कि यह AP है (समान "
                 "अंतर) या GP (समान अनुपात)। आम ग़लती: nवें पद "
                 "के सूत्र में (n−1) की जगह n रख देना।",
}

ADVICE = {"en": _ADVICE_EN, "hi": _ADVICE_HI}

_ADVICE_BN = {
    "generic": "প্রশ্নটি দুবার পড়ুন এবং যা চাওয়া হয়েছে তার "
               "নিচে দাগ দিন। সমাধানের পর উত্তরটি প্রশ্নে ফিরিয়ে "
               "বসিয়ে যাচাই করুন — এই একটি অভ্যাসই বেশিরভাগ "
               "ছোট ভুল ধরে ফেলে।",
    "arithmetic": "এক লাইনে একটি করে ক্রিয়া করুন এবং BODMAS "
                  "ক্রম কঠোরভাবে মানুন। সাধারণ ভুল: ঋণাত্মক "
                  "সংখ্যা বিয়োগের সময় তাড়াহুড়ো — অভ্যাস না "
                  "হওয়া পর্যন্ত ঋণাত্মক সংখ্যায় বন্ধনী দিন।",
    "algebra": "প্রতিটি ধাপ আলাদা লাইনে লিখুন এবং সমীকরণের "
               "ভারসাম্য রাখুন। বীজগণিতের বেশিরভাগ নম্বর কঠিন "
               "ধারণায় নয়, চিহ্নের ছোট ভুলে কাটা যায় — "
               "প্রতিটি বিয়োগ চিহ্নে ধীরে চলুন।",
    "algebra:equation": "ভারসাম্য মনে রাখুন: এক পাশে যা করবেন, "
                        "অন্য পাশেও তাই। সবচেয়ে সাধারণ ভুল হলো "
                        "পদকে '=' চিহ্নের ওপারে নেওয়ার সময় "
                        "চিহ্নের ভুল — আপনার উত্তরটি মূল সমীকরণে "
                        "বসিয়ে সবসময় যাচাই করুন। অনুশীলনে এমন "
                        "আরও ২টি প্রশ্ন করুন।",
    "algebra:quadratic": "দ্বিঘাত সমীকরণে প্রথমে উৎপাদকে "
                         "বিশ্লেষণ চেষ্টা করুন; না হলে দ্বিঘাত "
                         "সূত্র সবসময় কাজ করে। সাধারণ ভুল: ± "
                         "ভুলে যাওয়া এবং b-এর চিহ্নের ভুল। "
                         "নিরূপক (b²−4ac) বলে দেয় কয়টি বাস্তব "
                         "মূল আসবে — শুরু করার আগে তা দেখে নিন।",
    "trigonometry": "মানক মানগুলি (0°, 30°, 45°, 60°, 90°-এর "
                    "sin/cos/tan) এতটাই অনুশীলন করুন যেন সেগুলি "
                    "নিজে থেকেই মনে থাকে। সাধারণ ভুল: sin ও cos "
                    "গুলিয়ে ফেলা, কিংবা ডিগ্রির প্রশ্নে রেডিয়ান "
                    "ব্যবহার করা।",
    "calculus": "মৌলিক নিয়মগুলির (ঘাত নিয়ম, শৃঙ্খল নিয়ম, মানক "
                "সমাকল) একটি ছোট তালিকা তৈরি করে প্রতি সপ্তাহে "
                "পুনরাবৃত্তি করুন — ক্যালকুলাস শেষ মুহূর্তের "
                "তাড়ায় নয়, নিয়মিত অনুশীলনে আসে।",
    "calculus:derivative": "ঘাত নিয়মটি মনে রাখুন: x^n-এর "
                           "অন্তরকলজ n·x^(n−1)। সাধারণ ভুল: "
                           "(2x+1)^3-এর মতো বন্ধনীতে শৃঙ্খল নিয়ম "
                           "ভুলে যাওয়া — প্রথমে বাইরের অন্তরকলজ, "
                           "তারপর ভেতরের অন্তরকলজ দিয়ে গুণ।",
    "calculus:integral": "সমাকলন হলো অন্তরকলনের উল্টো — আপনার "
                         "উত্তরকে অন্তরকলন করে প্রতিটি সমাকল "
                         "যাচাই করুন। সাধারণ ভুল: সমাকলন ধ্রুবক "
                         "(+C) ভুলে যাওয়া।",
    "calculus:definite_integral": "সমাকলন হলো অন্তরকলনের উল্টো — "
                                  "অনির্দিষ্ট সমাকলকে অন্তরকলন "
                                  "করে যাচাই করুন। তারপর ঊর্ধ্ব "
                                  "সীমা বিয়োগ নিম্ন সীমা "
                                  "সাবধানে বসান; চিহ্নের ভুল "
                                  "সেখানেই সবচেয়ে বেশি হয়।",
    "statistics": "প্রথমে ঠিক করুন কী চাওয়া হয়েছে — গড়, মধ্যক "
                  "ও প্রচুরক আলাদা হাতিয়ার। সাধারণ ভুল: যেখানে "
                  "মধ্যক (সাজানোর পর মাঝের মান) চাই, সেখানে গড় "
                  "বের করা।",
    "statistics:probability": "সম্ভাবনা = অনুকূল ফলাফল ÷ মোট "
                              "ফলাফল, এবং মোটে সম-সম্ভাব্য সব "
                              "ক্ষেত্র গুনতে হবে। সাধারণ ভুল: "
                              "দুটি পাশার যোগফলগুলিকে সম-সম্ভাব্য "
                              "ধরা — তারা তা নয়; জোড়গুলি লিখে "
                              "গুনুন।",
    "distributions": "স্বাভাবিক বণ্টনে প্রথমে z-স্কোর বের করুন "
                     "এবং বক্ররেখার ছবি আঁকুন — ছবিই বেশিরভাগ "
                     "ভুল আটকায়। সাধারণ ভুল: যেখানে প্রমাণ "
                     "বিচ্যুতি দরকার, সেখানে ভেদাঙ্ক ব্যবহার "
                     "করা।",
    "geometry": "প্রথমে সূত্র লিখুন, তারপর মান বসান — প্রতিটি "
                "সংখ্যার সঙ্গে একক রাখুন। সাধারণ ভুল: যেখানে "
                "সূত্রে ব্যাসার্ধ দরকার, সেখানে ব্যাস ব্যবহার "
                "করা।",
    "sequences": "সূত্র ছোঁয়ার আগে চিনুন এটি AP (সমান অন্তর) "
                 "নাকি GP (সমান অনুপাত)। সাধারণ ভুল: n-তম পদের "
                 "সূত্রে (n−1)-এর বদলে n ব্যবহার করা।",
}

_ADVICE_MR = {
    "generic": "प्रश्न दोनदा वाचा आणि जे विचारले आहे त्याखाली "
               "रेघ ओढा। सोडवल्यानंतर उत्तर प्रश्नात परत ठेवून "
               "तपासा — ही एकच सवय बहुतेक छोट्या चुका पकडते.",
    "arithmetic": "एका ओळीत एकच क्रिया करा आणि BODMAS क्रम "
                  "काटेकोरपणे पाळा। सामान्य चूक: ऋण संख्या वजा "
                  "करताना घाई — सवय होईपर्यंत ऋण संख्यांभोवती "
                  "कंस घाला.",
    "algebra": "प्रत्येक पायरी वेगळ्या ओळीत लिहा आणि समीकरण "
               "संतुलित ठेवा। बीजगणितातील बहुतेक गुण कठीण "
               "कल्पनांमुळे नाही, तर चिन्हांच्या छोट्या "
               "चुकांमुळे जातात — प्रत्येक वजाबाकीच्या "
               "चिन्हाजवळ सावकाश व्हा.",
    "algebra:equation": "संतुलन लक्षात ठेवा: एका बाजूला जे कराल "
                        "तेच दुसऱ्या बाजूलाही। सर्वात सामान्य चूक "
                        "म्हणजे पद '=' चिन्हाच्या पलीकडे नेताना "
                        "चिन्हाची चूक — तुमचे उत्तर मूळ समीकरणात "
                        "ठेवून नेहमी तपासा। सरावात अशी आणखी २ "
                        "उदाहरणे सोडवा.",
    "algebra:quadratic": "वर्ग समीकरणांमध्ये आधी अवयव पाडून "
                         "पाहा; जमले नाही तर वर्ग सूत्र नेहमी "
                         "काम करते। सामान्य चुका: ± विसरणे आणि "
                         "b च्या चिन्हाची चूक। विवेचक (b²−4ac) "
                         "किती वास्तव मुळे येतील ते सांगतो — "
                         "सुरुवात करण्याआधी तो पाहा.",
    "trigonometry": "प्रमाण मूल्ये (0°, 30°, 45°, 60°, 90° चे "
                    "sin/cos/tan) आपोआप आठवतील इतका सराव करा। "
                    "सामान्य चूक: sin आणि cos ची गल्लत, किंवा "
                    "अंशांच्या प्रश्नात रेडियन वापरणे.",
    "calculus": "मूलभूत नियमांची (घात नियम, साखळी नियम, प्रमाण "
                "समाकले) छोटी यादी करून दर आठवड्याला उजळणी "
                "करा — कॅल्क्युलस शेवटच्या क्षणाच्या गडबडीने "
                "नाही, तर नियमित सरावाने येते.",
    "calculus:derivative": "घात नियम लक्षात ठेवा: x^n चे विकलज "
                           "n·x^(n−1)। सामान्य चूक: (2x+1)^3 "
                           "सारख्या कंसांमध्ये साखळी नियम "
                           "विसरणे — आधी बाहेरचे विकलज, मग "
                           "आतल्या विकलजाने गुणा.",
    "calculus:integral": "समाकलन म्हणजे विकलनाची उलटी क्रिया — "
                         "तुमच्या उत्तराचे विकलज काढून प्रत्येक "
                         "समाकल तपासा। सामान्य चूक: समाकलन स्थिरांक "
                         "(+C) विसरणे.",
    "calculus:definite_integral": "समाकलन म्हणजे विकलनाची उलटी "
                                  "क्रिया — अनिश्चित समाकलाचे "
                                  "विकलज काढून ते तपासा। मग वरची "
                                  "मर्यादा वजा खालची मर्यादा "
                                  "काळजीपूर्वक ठेवा; चिन्हाची "
                                  "चूक तिथेच सर्वाधिक होते.",
    "statistics": "आधी ठरवा काय विचारले आहे — मध्य, मध्यक आणि "
                  "बहुलक ही वेगळी साधने आहेत। सामान्य चूक: जिथे "
                  "मध्यक (क्रम लावल्यानंतरचे मधले मूल्य) हवा "
                  "असतो तिथे मध्य काढणे.",
    "statistics:probability": "संभाव्यता = अनुकूल निष्पत्ती ÷ "
                              "एकूण निष्पत्ती, आणि एकूणमध्ये "
                              "सर्व समान-शक्य प्रकरणे मोजली "
                              "पाहिजेत। सामान्य चूक: दोन "
                              "फाशांच्या बेरजांना समान-शक्य मानणे "
                              "— त्या नसतात; जोड्या लिहून मोजा.",
    "distributions": "सामान्य वितरणात आधी z-गुण काढा आणि "
                     "वक्राची आकृती अवश्य काढा — आकृती "
                     "बहुतेक चुका टाळते। सामान्य चूक: जिथे "
                     "प्रमाण विचलन हवे तिथे प्रसरण वापरणे.",
    "geometry": "आधी सूत्र लिहा, मग किमती ठेवा — आणि प्रत्येक "
                "संख्येसोबत एकक ठेवा। सामान्य चूक: सूत्रात "
                "त्रिज्या हवी असताना व्यास वापरणे.",
    "sequences": "सूत्राला हात लावण्याआधी ओळखा की ही AP आहे "
                 "(समान फरक) की GP (समान गुणोत्तर)। सामान्य "
                 "चूक: n व्या पदाच्या सूत्रात (n−1) ऐवजी n "
                 "वापरणे.",
}

ADVICE["bn"] = _ADVICE_BN
ADVICE["mr"] = _ADVICE_MR

_ADVICE_TA = {
    "generic": "கேள்வியை இருமுறை படித்து, என்ன கேட்கப்படுகிறது "
               "என்பதை அடிக்கோடிடுங்கள். தீர்த்த பின் உங்கள் "
               "விடையைக் கேள்வியில் மீண்டும் இட்டுச் "
               "சரிபாருங்கள் — இந்த ஒரு பழக்கமே பெரும்பாலான "
               "சிறு தவறுகளைப் பிடிக்கும்.",
    "arithmetic": "ஒரு வரியில் ஒரு செயலை மட்டும் செய்து "
                  "BODMAS வரிசையைக் கடுமையாகப் பின்பற்றுங்கள். "
                  "பொதுவான தவறு: எதிர்மறை எண்ணைக் "
                  "கழிக்கும்போது அவசரம் — பழக்கமாகும் வரை "
                  "எதிர்மறை எண்களை அடைப்புக்குள் வைக்கவும்.",
    "algebra": "ஒவ்வொரு படியையும் தனி வரியில் எழுதி "
               "சமன்பாட்டைச் சமநிலையில் வைக்கவும். இயற்கணித "
               "மதிப்பெண்கள் பெரும்பாலும் கடினமான கருத்துகளால் "
               "அல்ல, குறியீட்டுச் சிறு பிழைகளால் "
               "இழக்கப்படுகின்றன — ஒவ்வொரு கழித்தல் "
               "குறியிடமும் மெதுவாகச் செல்லுங்கள்.",
    "algebra:equation": "சமநிலையை நினைவில் கொள்ளுங்கள்: ஒரு "
                        "பக்கத்தில் என்ன செய்கிறீர்களோ அதையே "
                        "மறு பக்கத்திலும் செய்யுங்கள். மிகப் "
                        "பொதுவான தவறு, உறுப்பை '=' குறியின் "
                        "மறுபுறம் கொண்டு செல்லும்போது ஏற்படும் "
                        "குறியீட்டுப் பிழை — உங்கள் விடையை "
                        "மூலச் சமன்பாட்டில் இட்டு எப்போதும் "
                        "சரிபாருங்கள். பயிற்சியில் இது போல் "
                        "மேலும் 2 கேள்விகளை முயற்சிக்கவும்.",
    "algebra:quadratic": "இருபடிச் சமன்பாடுகளில் முதலில் "
                         "காரணிப்படுத்திப் பாருங்கள்; "
                         "முடியாவிட்டால் இருபடி சூத்திரம் "
                         "எப்போதும் வேலை செய்யும். பொதுவான "
                         "தவறுகள்: ± ஐ மறப்பது மற்றும் b இன் "
                         "குறியீட்டுப் பிழை. பிரித்தறிவான் "
                         "(b²−4ac) எத்தனை மெய் மூலங்கள் வரும் "
                         "என்பதைச் சொல்லும் — தொடங்குவதற்கு "
                         "முன் அதைப் பாருங்கள்.",
    "trigonometry": "நிலையான மதிப்புகளை (0°, 30°, 45°, 60°, "
                    "90° இன் sin/cos/tan) தானாகவே நினைவுக்கு "
                    "வரும் அளவுக்குப் பயிற்சி செய்யுங்கள். "
                    "பொதுவான தவறு: sin மற்றும் cos ஐக் "
                    "குழப்புவது, அல்லது டிகிரி கேள்வியில் "
                    "ரேடியனைப் பயன்படுத்துவது.",
    "calculus": "அடிப்படை விதிகளை (அடுக்கு விதி, சங்கிலி விதி, "
                "நிலையான தொகையீடுகள்) சிறு அட்டவணையாக்கி "
                "வாரந்தோறும் மீள்பார்வை செய்யுங்கள் — "
                "கால்குலஸ் கடைசி நிமிட அவசரத்தால் அல்ல, "
                "தொடர் பயிற்சியால் வரும்.",
    "calculus:derivative": "அடுக்கு விதியை நினைவில் "
                           "கொள்ளுங்கள்: x^n இன் வகைக்கெழு "
                           "n·x^(n−1). பொதுவான தவறு: (2x+1)^3 "
                           "போன்ற அடைப்புகளில் சங்கிலி விதியை "
                           "மறப்பது — முதலில் வெளிப்புறத்தின் "
                           "வகைக்கெழு, பின் உட்புறத்தின் "
                           "வகைக்கெழுவால் பெருக்கவும்.",
    "calculus:integral": "தொகையீடு என்பது வகையீட்டின் "
                         "எதிர்மறை — உங்கள் விடையை வகைக்கெழு "
                         "எடுத்து ஒவ்வொரு தொகையீட்டையும் "
                         "சரிபாருங்கள். பொதுவான தவறு: தொகையீட்டு "
                         "மாறிலியை (+C) மறப்பது.",
    "calculus:definite_integral": "தொகையீடு என்பது வகையீட்டின் "
                                  "எதிர்மறை — வரையறா "
                                  "தொகையீட்டை வகைக்கெழு எடுத்து "
                                  "சரிபாருங்கள். பின் மேல் "
                                  "எல்லை கழித்தல் கீழ் எல்லையை "
                                  "கவனமாக இடுங்கள்; குறியீட்டுப் "
                                  "பிழை அங்கேயே அதிகம் "
                                  "நடக்கும்.",
    "statistics": "முதலில் என்ன கேட்கப்படுகிறது என்பதை "
                  "முடிவு செய்யுங்கள் — சராசரி, இடைநிலை, "
                  "ஆகாரம் வெவ்வேறு கருவிகள். பொதுவான தவறு: "
                  "இடைநிலை (வரிசைப்படுத்திய பின் நடு மதிப்பு) "
                  "வேண்டிய இடத்தில் சராசரியைக் கணக்கிடுவது.",
    "statistics:probability": "நிகழ்தகவு = சாதகமான விளைவுகள் ÷ "
                              "மொத்த விளைவுகள், மொத்தத்தில் சம "
                              "வாய்ப்புள்ள எல்லா நிகழ்வுகளும் "
                              "எண்ணப்பட வேண்டும். பொதுவான "
                              "தவறு: இரு பகடைகளின் "
                              "கூட்டுத்தொகைகளை சம வாய்ப்புள்ளவை "
                              "எனக் கருதுவது — அவை அப்படியல்ல; "
                              "இணைகளை எழுதி எண்ணுங்கள்.",
    "distributions": "இயல்புப் பரவலில் முதலில் z-மதிப்பெண்ணாக "
                     "மாற்றி வளைவரையின் படத்தை வரையுங்கள் — "
                     "படமே பெரும்பாலான பிழைகளைத் தடுக்கும். "
                     "பொதுவான தவறு: நிலையான விலக்கம் வேண்டிய "
                     "இடத்தில் மாறுபாட்டைப் பயன்படுத்துவது.",
    "geometry": "முதலில் சூத்திரத்தை எழுதி, பின் மதிப்புகளை "
                "இடுங்கள் — ஒவ்வொரு எண்ணுடனும் அலகையும் "
                "வைக்கவும். பொதுவான தவறு: சூத்திரத்தில் ஆரம் "
                "வேண்டிய இடத்தில் விட்டத்தைப் பயன்படுத்துவது.",
    "sequences": "சூத்திரத்தைத் தொடுவதற்கு முன் அது AP (சம "
                 "வித்தியாசம்) அல்லது GP (சம விகிதம்) என்பதை "
                 "அடையாளம் காணுங்கள். பொதுவான தவறு: n-ஆம் "
                 "உறுப்பு சூத்திரத்தில் (n−1) க்குப் பதில் n "
                 "ஐப் பயன்படுத்துவது.",
}

_ADVICE_TE = {
    "generic": "ప్రశ్నను రెండుసార్లు చదివి, ఏమి అడుగుతున్నారో "
               "దాని కింద గీత గీయండి. పరిష్కరించిన తరువాత మీ "
               "సమాధానాన్ని ప్రశ్నలో తిరిగి ఉంచి పరీక్షించండి "
               "— ఈ ఒక్క అలవాటే చాలా చిన్న తప్పులను "
               "పట్టుకుంటుంది.",
    "arithmetic": "ఒక వరుసలో ఒకే క్రియ చేసి BODMAS క్రమాన్ని "
                  "కఠినంగా పాటించండి. సాధారణ తప్పు: రుణ "
                  "సంఖ్యను తీసివేసేటప్పుడు తొందర — అలవాటయ్యే "
                  "వరకు రుణ సంఖ్యల చుట్టూ బ్రాకెట్లు వేయండి.",
    "algebra": "ప్రతి దశను ప్రత్యేక వరుసలో రాసి సమీకరణాన్ని "
               "సమతుల్యంగా ఉంచండి. బీజగణిత మార్కులు ఎక్కువగా "
               "కఠినమైన ఆలోచనల వల్ల కాక, గుర్తుల చిన్న "
               "పొరపాట్ల వల్లే పోతాయి — ప్రతి మైనస్ గుర్తు "
               "దగ్గర నెమ్మదిగా వెళ్లండి.",
    "algebra:equation": "సమతుల్యతను గుర్తుంచుకోండి: ఒక వైపు "
                        "ఏది చేస్తారో అదే మరో వైపు కూడా "
                        "చేయండి. అత్యంత సాధారణ తప్పు, పదాన్ని "
                        "'=' గుర్తుకు అవతలికి తీసుకెళ్లేటప్పుడు "
                        "గుర్తు పొరపాటు — మీ సమాధానాన్ని అసలు "
                        "సమీకరణంలో ఉంచి ఎప్పుడూ పరీక్షించండి. "
                        "సాధనలో ఇలాంటివి మరో 2 ప్రయత్నించండి.",
    "algebra:quadratic": "వర్గ సమీకరణాల్లో ముందు కారణాంకాలుగా "
                         "విడగొట్టి చూడండి; కుదరకపోతే వర్గ "
                         "సూత్రం ఎప్పుడూ పనిచేస్తుంది. సాధారణ "
                         "తప్పులు: ± ను మరచిపోవడం మరియు b గుర్తు "
                         "పొరపాటు. విచక్షణి (b²−4ac) ఎన్ని "
                         "వాస్తవ మూలాలు వస్తాయో చెబుతుంది — "
                         "మొదలుపెట్టే ముందు దాన్ని చూడండి.",
    "trigonometry": "ప్రామాణిక విలువలను (0°, 30°, 45°, 60°, "
                    "90° ల sin/cos/tan) అవి స్వయంచాలకంగా "
                    "గుర్తుకు వచ్చేంతగా సాధన చేయండి. సాధారణ "
                    "తప్పు: sin మరియు cos లను కలగలపడం, లేదా "
                    "డిగ్రీల ప్రశ్నలో రేడియన్లు వాడటం.",
    "calculus": "ప్రాథమిక నియమాలను (ఘాత నియమం, శృంఖల నియమం, "
                "ప్రామాణిక సమాకలనులు) చిన్న పట్టికగా చేసి "
                "ప్రతి వారం పునరావృతం చేయండి — కాల్కులస్ "
                "చివరి నిమిషపు హడావుడితో కాక, క్రమ సాధనతో "
                "వస్తుంది.",
    "calculus:derivative": "ఘాత నియమాన్ని గుర్తుంచుకోండి: x^n "
                           "యొక్క అవకలజం n·x^(n−1). సాధారణ "
                           "తప్పు: (2x+1)^3 వంటి బ్రాకెట్లలో "
                           "శృంఖల నియమాన్ని మరచిపోవడం — "
                           "ముందు బయటి అవకలజం, తరువాత లోపలి "
                           "అవకలజంతో గుణించండి.",
    "calculus:integral": "సమాకలనం అంటే అవకలనానికి వ్యతిరేకం — "
                         "మీ సమాధానాన్ని అవకలజం చేసి ప్రతి "
                         "సమాకలనిని పరీక్షించండి. సాధారణ "
                         "తప్పు: సమాకలన స్థిరాంకాన్ని (+C) "
                         "మరచిపోవడం.",
    "calculus:definite_integral": "సమాకలనం అంటే అవకలనానికి "
                                  "వ్యతిరేకం — అనిశ్చిత "
                                  "సమాకలనిని అవకలజం చేసి "
                                  "పరీక్షించండి. తరువాత పై "
                                  "హద్దు మైనస్ కింది హద్దును "
                                  "జాగ్రత్తగా ఉంచండి; గుర్తు "
                                  "పొరపాటు అక్కడే ఎక్కువగా "
                                  "జరుగుతుంది.",
    "statistics": "ముందు ఏమి అడుగుతున్నారో నిర్ణయించండి — "
                  "సగటు, మధ్యగతం, బాహుళ్యం వేర్వేరు సాధనాలు. "
                  "సాధారణ తప్పు: మధ్యగతం (క్రమంలో పెట్టిన "
                  "తరువాత మధ్య విలువ) కావలసిన చోట సగటును "
                  "లెక్కించడం.",
    "statistics:probability": "సంభావ్యత = అనుకూల ఫలితాలు ÷ "
                              "మొత్తం ఫలితాలు, మొత్తంలో సమాన "
                              "అవకాశం ఉన్న అన్ని సందర్భాలను "
                              "లెక్కించాలి. సాధారణ తప్పు: రెండు "
                              "పాచికల మొత్తాలను సమాన అవకాశం "
                              "ఉన్నవిగా భావించడం — అవి అలా కావు; "
                              "జతలను రాసి లెక్కించండి.",
    "distributions": "సాధారణ పంపిణీలో ముందు z-స్కోరుగా మార్చి "
                     "వక్రరేఖ చిత్రాన్ని తప్పకుండా గీయండి — "
                     "చిత్రమే చాలా తప్పులను ఆపుతుంది. సాధారణ "
                     "తప్పు: ప్రామాణిక విచలనం కావలసిన చోట "
                     "విస్తృతిని వాడటం.",
    "geometry": "ముందు సూత్రాన్ని రాయండి, తరువాత విలువలు "
                "ఉంచండి — ప్రతి సంఖ్యతో పాటు ప్రమాణాన్ని "
                "కూడా ఉంచండి. సాధారణ తప్పు: సూత్రంలో "
                "వ్యాసార్థం కావలసిన చోట వ్యాసాన్ని వాడటం.",
    "sequences": "సూత్రాన్ని తాకే ముందు అది AP (సమాన భేదం) "
                 "లేక GP (సమాన నిష్పత్తి) అనేది గుర్తించండి. "
                 "సాధారణ తప్పు: nవ పద సూత్రంలో (n−1) కు "
                 "బదులు n ను వాడటం.",
}

ADVICE["ta"] = _ADVICE_TA
ADVICE["te"] = _ADVICE_TE

_ADVICE_HINGLISH = {
    "generic": "Question ko do baar padho aur jo find karna hai use mark karo. Solve karne ke baad answer ko original question mein put karke check karo.",
    "arithmetic": "Ek line mein ek operation karo aur BODMAS order follow karo. Negative number subtract karte waqt brackets use karo.",
    "algebra": "Har step alag line mein likho aur equation balanced rakho. Minus sign ko dhyan se check karo.",
    "algebra:equation": "Balance yaad rakho: ek side par jo karoge, wahi doosri side par bhi karo. Answer ko original equation mein substitute karke verify karo.",
    "algebra:quadratic": "Quadratic equation mein pehle factorisation try karo; warna quadratic formula use karo. ± aur b ka sign miss mat karo.",
    "trigonometry": "0°, 30°, 45°, 60°, 90° ke sin/cos/tan values practice karo. Degree aur radian ko mix mat karo.",
    "calculus": "Power rule, chain rule aur standard integrals ki short list banao aur har week revise karo.",
    "calculus:derivative": "Power rule yaad rakho: x^n ka derivative n·x^(n−1). Brackets mein chain rule mat bhoolo.",
    "calculus:integral": "Integration derivative ka reverse hai. Answer ka derivative lekar check karo aur +C mat bhoolo.",
    "calculus:definite_integral": "Upper limit minus lower limit carefully apply karo; sign error yahin common hoti hai.",
    "statistics": "Pehle decide karo ki mean, median ya mode mein se kya poochha gaya hai. Median ke liye data sort karo.",
    "statistics:probability": "Probability = favourable outcomes ÷ total equally likely outcomes. Dice ke sums ko equally likely mat samjho.",
    "distributions": "Normal distribution mein pehle z-score nikalo aur curve ka sketch banao. Standard deviation aur variance mix mat karo.",
    "geometry": "Pehle formula likho, phir values substitute karo aur units saath likho. Radius aur diameter confuse mat karo.",
    "sequences": "Formula lagane se pehle identify karo ki sequence AP hai ya GP. nth-term formula mein n−1 check karo.",
}
ADVICE["hinglish"] = _ADVICE_HINGLISH



def advice_for(result, lang):
    """The curated teacher's-advice line for a solver result dict.

    Fallback chain: "type:op" -> (algebra equations whose steps use
    the discriminant/quadratic formula -> "algebra:quadratic") ->
    "type" -> English equivalents -> "generic". Never raises.
    """
    if result_is_plain(result):
        return ""
    # Simple ek-step arithmetic (2+2 jaisa) par generic
    # Teacher Advice nahi — woh sawal se match nahi karti thi.
    _r = result or {}
    if (_r.get("type") == "arithmetic"
            and len(_r.get("steps") or []) <= 2):
        return ""
    table = ADVICE.get(lang) or ADVICE["en"]
    fallback = ADVICE["en"]
    result = result or {}
    rtype = result.get("type", "") or ""
    rop = result.get("op", "") or ""
    key = f"{rtype}:{rop}"
    # Wave 370: applied-path equation/speed/mensuration results
    # were falling to the generic "applied" unitary tip — a
    # linear equation is NOT a unitary sum. Route by op family
    # to the advice that actually matches the question.
    if rtype == "applied":
        if "equation" in rop:
            key = "algebra:equation"
        elif "speed" in rop or rop in ("train_crossing",
                                       "two_trains_crossing",
                                       "train_pole_time",
                                       "train_pole_length",
                                       "train_length",
                                       "train_bridge",
                                       "time_from_speed"):
            key = "applied:speed"
        elif "mensuration" in rop or "circle" in rop \
                or "area" in rop:
            key = "geometry"
    if key == "algebra:equation":
        steps_text = " ".join(result.get("steps") or []).lower()
        if "discriminant" in steps_text or "quadratic" in steps_text:
            key = "algebra:quadratic"
    return (table.get(key) or table.get(rtype)
            or fallback.get(key) or fallback.get(rtype)
            or table.get("generic") or fallback["generic"])


# ---------------------------------------------------------------------------
# Wave 5b UI strings: Teacher's Advice headings, the Listen button,
# and the rotating Advice of the Day (7 tips, one per weekday cycle).
# ---------------------------------------------------------------------------

_EN_W5B = {
    "advice_heading": "👩‍🏫 Teacher's Advice",
    "advice_day_heading": "👩‍🏫 Teacher's Advice of the Day",
    "listen_btn": "🔊 Listen",
    "tip_day_0": "Revise a little every day — 20 focused minutes "
                 "beat 3 hours the night before an exam.",
    "tip_day_1": "Keep a mistake notebook: write every question you "
                 "got wrong and redo it after two days.",
    "tip_day_2": "Always check your answer by putting it back into "
                 "the question.",
    "tip_day_3": "Draw the diagram. Half of geometry and "
                 "trigonometry becomes easy once the picture is on "
                 "paper.",
    "tip_day_4": "Learn formulas by using them: solve two questions "
                 "right after learning any new formula.",
    "tip_day_5": "In the exam, attempt the questions you know first "
                 "and mark the hard ones for later.",
    "tip_day_6": "Write every step — in board exams, correct steps "
                 "earn marks even if the final answer slips.",
}

_HI_W5B = {
    "advice_heading": "👩‍🏫 शिक्षक की सलाह",
    "advice_day_heading": "👩‍🏫 आज की शिक्षक सलाह",
    "listen_btn": "🔊 सुनिए",
    "tip_day_0": "रोज़ थोड़ा-थोड़ा दोहराइए — परीक्षा से पहली रात "
                 "के 3 घंटे से 20 मिनट का नियमित अभ्यास बेहतर "
                 "है।",
    "tip_day_1": "ग़लतियों की नोटबुक रखिए: जो प्रश्न ग़लत हो उसे "
                 "लिखिए और दो दिन बाद फिर हल कीजिए।",
    "tip_day_2": "अपना उत्तर हमेशा प्रश्न में वापस रखकर जाँचिए।",
    "tip_day_3": "चित्र बनाइए। ज्यामिति और त्रिकोणमिति का आधा "
                 "हिस्सा काग़ज़ पर चित्र बनते ही आसान हो जाता "
                 "है।",
    "tip_day_4": "सूत्र उन्हें इस्तेमाल करके सीखिए: नया सूत्र "
                 "सीखते ही तुरंत दो प्रश्न हल कीजिए।",
    "tip_day_5": "परीक्षा में पहले वे प्रश्न कीजिए जो आते हैं, "
                 "कठिन प्रश्नों को बाद के लिए चिह्नित कीजिए।",
    "tip_day_6": "हर चरण लिखिए — बोर्ड परीक्षा में अंतिम उत्तर "
                 "फिसल भी जाए तो सही चरणों के अंक मिलते हैं।",
}

_BN_W5B = {
    "advice_heading": "👩‍🏫 শিক্ষকের পরামর্শ",
    "advice_day_heading": "👩‍🏫 আজকের শিক্ষকের পরামর্শ",
    "listen_btn": "🔊 শুনুন",
    "tip_day_0": "রোজ অল্প অল্প করে পুনরাবৃত্তি করুন — পরীক্ষার "
                 "আগের রাতের ৩ ঘণ্টার চেয়ে ২০ মিনিটের নিয়মিত "
                 "অনুশীলন ভালো।",
    "tip_day_1": "ভুলের খাতা রাখুন: যে প্রশ্ন ভুল হবে তা লিখে "
                 "রাখুন এবং দুদিন পরে আবার করুন।",
    "tip_day_2": "আপনার উত্তর সর্বদা প্রশ্নে ফিরিয়ে বসিয়ে "
                 "যাচাই করুন।",
    "tip_day_3": "ছবি আঁকুন। কাগজে ছবি আঁকলেই জ্যামিতি ও "
                 "ত্রিকোণমিতির অর্ধেক সহজ হয়ে যায়।",
    "tip_day_4": "সূত্র ব্যবহার করে শিখুন: নতুন সূত্র শেখার "
                 "সঙ্গে সঙ্গে দুটি প্রশ্ন সমাধান করুন।",
    "tip_day_5": "পরীক্ষায় প্রথমে জানা প্রশ্নগুলি করুন এবং "
                 "কঠিনগুলি পরে করার জন্য চিহ্নিত রাখুন।",
    "tip_day_6": "প্রতিটি ধাপ লিখুন — বোর্ড পরীক্ষায় শেষ উত্তর "
                 "ভুল হলেও সঠিক ধাপের জন্য নম্বর মেলে।",
}

_MR_W5B = {
    "advice_heading": "👩‍🏫 शिक्षकांचा सल्ला",
    "advice_day_heading": "👩‍🏫 आजचा शिक्षकांचा सल्ला",
    "listen_btn": "🔊 ऐका",
    "tip_day_0": "रोज थोडा थोडा अभ्यास करा — परीक्षेच्या आदल्या "
                 "रात्रीच्या ३ तासांपेक्षा २० मिनिटांचा नियमित "
                 "सराव चांगला.",
    "tip_day_1": "चुकांची वही ठेवा: जे उदाहरण चुकेल ते लिहा आणि "
                 "दोन दिवसांनी पुन्हा सोडवा.",
    "tip_day_2": "तुमचे उत्तर नेहमी प्रश्नात परत ठेवून तपासा.",
    "tip_day_3": "आकृती काढा। कागदावर आकृती आली की भूमिती आणि "
                 "त्रिकोणमितीचा अर्धा भाग सोपा होतो.",
    "tip_day_4": "सूत्रे वापरून शिका: नवीन सूत्र शिकताच लगेच "
                 "दोन उदाहरणे सोडवा.",
    "tip_day_5": "परीक्षेत आधी येत असलेली उदाहरणे सोडवा आणि "
                 "कठीण उदाहरणे नंतरसाठी चिन्हांकित करा.",
    "tip_day_6": "प्रत्येक पायरी लिहा — बोर्ड परीक्षेत अंतिम "
                 "उत्तर चुकले तरी बरोबर पायऱ्यांना गुण मिळतात.",
}

_TA_W5B = {
    "advice_heading": "👩‍🏫 ஆசிரியரின் அறிவுரை",
    "advice_day_heading": "👩‍🏫 இன்றைய ஆசிரியர் அறிவுரை",
    "listen_btn": "🔊 கேளுங்கள்",
    "tip_day_0": "தினமும் கொஞ்சம் கொஞ்சமாக மீள்பார்வை "
                 "செய்யுங்கள் — தேர்வுக்கு முந்தைய இரவின் 3 "
                 "மணி நேரத்தை விட 20 நிமிட தொடர் பயிற்சி "
                 "சிறந்தது.",
    "tip_day_1": "தவறுகள் குறிப்பேட்டை வைத்திருங்கள்: "
                 "தவறவிட்ட கேள்வியை எழுதி, இரண்டு "
                 "நாட்களுக்குப் பின் மீண்டும் செய்யுங்கள்.",
    "tip_day_2": "உங்கள் விடையை எப்போதும் கேள்வியில் மீண்டும் "
                 "இட்டுச் சரிபாருங்கள்.",
    "tip_day_3": "படத்தை வரையுங்கள். வடிவியல் மற்றும் "
                 "முக்கோணவியலின் பாதி, காகிதத்தில் படம் "
                 "வந்ததுமே எளிதாகிவிடும்.",
    "tip_day_4": "சூத்திரங்களைப் பயன்படுத்திக் கற்றுக் "
                 "கொள்ளுங்கள்: புதிய சூத்திரத்தைக் கற்ற உடனே "
                 "இரண்டு கேள்விகளைத் தீர்க்கவும்.",
    "tip_day_5": "தேர்வில் முதலில் தெரிந்த கேள்விகளை "
                 "முயற்சித்து, கடினமானவற்றைப் பின்னர் செய்யக் "
                 "குறித்து வைக்கவும்.",
    "tip_day_6": "ஒவ்வொரு படியையும் எழுதுங்கள் — போர்டு "
                 "தேர்வுகளில் இறுதி விடை தவறினாலும் சரியான "
                 "படிகளுக்கு மதிப்பெண் கிடைக்கும்.",
}

_TE_W5B = {
    "advice_heading": "👩‍🏫 గురువు సలహా",
    "advice_day_heading": "👩‍🏫 ఈ రోజు గురువు సలహా",
    "listen_btn": "🔊 వినండి",
    "tip_day_0": "రోజూ కొంచెం కొంచెంగా పునరావృతం చేయండి — "
                 "పరీక్షకు ముందు రాత్రి 3 గంటల కంటే 20 నిమిషాల "
                 "క్రమ సాధన మేలు.",
    "tip_day_1": "తప్పుల నోట్‌బుక్ ఉంచండి: తప్పు చేసిన "
                 "ప్రశ్నను రాసి, రెండు రోజుల తరువాత మళ్లీ "
                 "చేయండి.",
    "tip_day_2": "మీ సమాధానాన్ని ఎప్పుడూ ప్రశ్నలో తిరిగి ఉంచి "
                 "పరీక్షించండి.",
    "tip_day_3": "చిత్రాన్ని గీయండి. కాగితంపై చిత్రం వస్తే "
                 "జ్యామితి మరియు త్రికోణమితిలో సగం "
                 "సులభమవుతుంది.",
    "tip_day_4": "సూత్రాలను వాడుతూ నేర్చుకోండి: కొత్త సూత్రం "
                 "నేర్చుకున్న వెంటనే రెండు ప్రశ్నలు "
                 "పరిష్కరించండి.",
    "tip_day_5": "పరీక్షలో ముందు తెలిసిన ప్రశ్నలను "
                 "ప్రయత్నించి, కఠినమైన వాటిని తరువాత కోసం "
                 "గుర్తు పెట్టండి.",
    "tip_day_6": "ప్రతి దశను రాయండి — బోర్డు పరీక్షల్లో తుది "
                 "సమాధానం తప్పినా సరైన దశలకు మార్కులు "
                 "వస్తాయి.",
}

STRINGS["en"].update(_EN_W5B)
STRINGS["hi"].update(_HI_W5B)
STRINGS["bn"].update(_BN_W5B)
STRINGS["mr"].update(_MR_W5B)
STRINGS["ta"].update(_TA_W5B)
STRINGS["te"].update(_TE_W5B)


# Wave 5c: stop label for the step-by-step Suno (Listen) control.
_STRINGS_STOP = {
    "en": "⏸ Stop",
    "hi": "⏸ रुकिए",
    "bn": "⏸ থামুন",
    "mr": "⏸ थांबा",
    "ta": "⏸ நிறுத்துங்கள்",
    "te": "⏸ ఆపండి",
}
for _code, _label in _STRINGS_STOP.items():
    STRINGS[_code]["listen_stop_btn"] = _label


# ---------------------------------------------------------------------------
# Wave 5b: student-proofing strings — friendly solve errors (no raw
# error text ever), the chat slow-server note, the too-long note, the
# photo no-text message and the generic "no questions here yet" empty
# state. Same completeness rule as every wave: every key exists in
# all 6 languages (get_strings() also falls back to English).
# ---------------------------------------------------------------------------

_EN_W5C = {
    "error_heading": "🤔 Hmm, I couldn't solve this one",
    "error_intro": "No problem — this can happen when the question is "
                   "unclear or in a form I don't recognise yet. "
                   "Try once more like this:",
    "error_tip1": "Check the question once for any typing mistake.",
    "error_tip2": "Write powers like this: x^2 (not x2 or x²).",
    "error_tip3": "Ask one question at a time, with all its numbers.",
    "error_retry_btn": "↻ Try again",
    "try_again_link": "✏️ Ask again",
    "chat_waking_note": "⏳ The first answer can take a little time — "
                        "the free server wakes up. Please wait a "
                        "moment.",
    "flash_too_long": "That question is a bit long — please keep it "
                      "under about 500 characters and ask one part at "
                      "a time.",
    "photo_no_text": "📷 I couldn't read any text in that photo. "
                     "Please pick a clearer photo of the question.",
    "empty_no_questions": "No questions here yet — check back in a "
                          "moment.",
}

_HI_W5C = {
    "error_heading": "🤔 हम्म, यह प्रश्न हल नहीं हो पाया",
    "error_intro": "कोई बात नहीं — ऐसा तब होता है जब प्रश्न स्पष्ट "
                   "न हो या ऐसे रूप में हो जिसे मैं अभी पहचान "
                   "नहीं पाया। एक बार ऐसे आज़माएँ:",
    "error_tip1": "प्रश्न को एक बार ध्यान से देखें — कोई लिखने की "
                  "ग़लती तो नहीं।",
    "error_tip2": "घात इस तरह लिखें: x^2 (x2 या x² नहीं)।",
    "error_tip3": "एक बार में एक ही प्रश्न पूछें, सारे अंकों के साथ।",
    "error_retry_btn": "↻ फिर से कोशिश करें",
    "try_again_link": "✏️ फिर से पूछें",
    "chat_waking_note": "⏳ पहला उत्तर आने में थोड़ा समय लग सकता है — "
                        "मुफ़्त सर्वर जागता है। कृपया थोड़ा "
                        "रुकें।",
    "flash_too_long": "यह प्रश्न थोड़ा लंबा है — कृपया इसे लगभग 500 "
                      "अक्षरों से छोटा रखें और एक बार में एक भाग "
                      "पूछें।",
    "photo_no_text": "📷 इस फ़ोटो में कोई प्रश्न नहीं पढ़ा जा सका। "
                     "कृपया प्रश्न की साफ़ फ़ोटो चुनें।",
    "empty_no_questions": "यहाँ अभी कोई प्रश्न नहीं है — थोड़ी देर "
                          "में फिर देखें।",
}

_BN_W5C = {
    "error_heading": "🤔 হুম, এই প্রশ্নটি সমাধান করা গেল না",
    "error_intro": "কোনো সমস্যা নেই — প্রশ্নটি অস্পষ্ট হলে বা আমি "
                   "এখনও চিনতে পারি না এমন আকারে থাকলে এমন হয়। "
                   "আরেকবার এভাবে চেষ্টা করুন:",
    "error_tip1": "প্রশ্নটি একবার দেখে নিন — কোনো লেখার ভুল আছে "
                  "কিনা।",
    "error_tip2": "ঘাত এভাবে লিখুন: x^2 (x2 বা x² নয়)।",
    "error_tip3": "একবারে একটি প্রশ্নই করুন, সব সংখ্যাসহ।",
    "error_retry_btn": "↻ আবার চেষ্টা করুন",
    "try_again_link": "✏️ আবার জিজ্ঞাসা করুন",
    "chat_waking_note": "⏳ প্রথম উত্তরে একটু সময় লাগতে পারে — "
                        "ফ্রি সার্ভার জেগে ওঠে। একটু অপেক্ষা "
                        "করুন।",
    "flash_too_long": "এই প্রশ্নটি একটু লম্বা — অনুগ্রহ করে এটি "
                      "প্রায় 500 অক্ষরের মধ্যে রাখুন এবং একবারে "
                      "একটি অংশ জিজ্ঞাসা করুন।",
    "photo_no_text": "📷 এই ছবিতে কোনো লেখা পড়া গেল না। অনুগ্রহ করে "
                     "প্রশ্নের আরও পরিষ্কার ছবি বেছে নিন।",
    "empty_no_questions": "এখানে এখনও কোনো প্রশ্ন নেই — একটু পরে আবার "
                          "দেখুন।",
}

_MR_W5C = {
    "error_heading": "🤔 हं, हा प्रश्न सोडवता आला नाही",
    "error_intro": "काही हरकत नाही — प्रश्न स्पष्ट नसल्यास किंवा मी "
                   "अजून ओळखत नाही अशा रूपात असल्यास असं होतं. "
                   "एकदा असा प्रयत्न करा:",
    "error_tip1": "प्रश्न एकदा नीट पाहा — लिहिताना काही चूक झाली "
                  "आहे का.",
    "error_tip2": "घात असा लिहा: x^2 (x2 किंवा x² नाही).",
    "error_tip3": "एकावेळी एकच प्रश्न विचारा, सर्व संख्यांसह.",
    "error_retry_btn": "↻ पुन्हा प्रयत्न करा",
    "try_again_link": "✏️ पुन्हा विचारा",
    "chat_waking_note": "⏳ पहिल्या उत्तराला थोडा वेळ लागू शकतो — "
                        "मोफत सर्व्हर जागा होतो. कृपया थोडं "
                        "थांबा.",
    "flash_too_long": "हा प्रश्न थोडा लांब आहे — कृपया तो सुमारे 500 "
                      "अक्षरांपेक्षा कमी ठेवा आणि एकावेळी एक भाग "
                      "विचारा.",
    "photo_no_text": "📷 या फोटोत काही मजकूर वाचता आला नाही. कृपया "
                     "प्रश्नाचा अधिक स्पष्ट फोटो निवडा.",
    "empty_no_questions": "इथे अजून एकही प्रश्न नाही — थोड्या वेळाने "
                          "पुन्हा पाहा.",
}

_TA_W5C = {
    "error_heading": "🤔 ம்ம், இந்த கேள்வியை தீர்க்க முடியவில்லை",
    "error_intro": "பரவாயில்லை — கேள்வி தெளிவில்லாமல் இருந்தாலோ, "
                   "நான் இன்னும் அடையாளம் காணாத வடிவில் இருந்தாலோ "
                   "இப்படி நடக்கும். இப்படி மீண்டும் முயற்சிக்கவும்:",
    "error_tip1": "கேள்வியை ஒருமுறை சரிபார்க்கவும் — தட்டச்சுப் "
                  "பிழை உள்ளதா என்று.",
    "error_tip2": "அடுக்குகளை இப்படி எழுதவும்: x^2 (x2 அல்லது x² "
                  "அல்ல).",
    "error_tip3": "ஒரு நேரத்தில் ஒரு கேள்வி மட்டும், எல்லா "
                  "எண்களுடன் கேட்கவும்.",
    "error_retry_btn": "↻ மீண்டும் முயற்சிக்கவும்",
    "try_again_link": "✏️ மீண்டும் கேட்கவும்",
    "chat_waking_note": "⏳ முதல் பதில் வர சிறிது நேரம் ஆகலாம் — "
                        "இலவச சர்வர் விழித்தெழுகிறது. சற்று "
                        "காத்திருக்கவும்.",
    "flash_too_long": "இந்த கேள்வி சற்று நீளமானது — சுமார் 500 "
                      "எழுத்துகளுக்குள் வைத்து, ஒரு நேரத்தில் ஒரு "
                      "பகுதியைக் கேட்கவும்.",
    "photo_no_text": "📷 இந்த புகைப்படத்தில் எந்த உரையும் படிக்க "
                     "முடியவில்லை. கேள்வியின் தெளிவான புகைப்படத்தைத் "
                     "தேர்ந்தெடுக்கவும்.",
    "empty_no_questions": "இங்கே இன்னும் கேள்விகள் இல்லை — சற்று "
                          "நேரத்தில் மீண்டும் பார்க்கவும்.",
}

_TE_W5C = {
    "error_heading": "🤔 హ్మ్, ఈ ప్రశ్నను పరిష్కరించలేకపోయాను",
    "error_intro": "పర్వాలేదు — ప్రశ్న స్పష్టంగా లేకపోతే లేదా నేను "
                   "ఇంకా గుర్తించని రూపంలో ఉంటే ఇలా జరుగుతుంది. "
                   "ఇలా మళ్ళీ ప్రయత్నించండి:",
    "error_tip1": "ప్రశ్నను ఒక్కసారి సరిచూడండి — టైపింగ్ పొరపాటు "
                  "ఉందేమో.",
    "error_tip2": "ఘాతాలను ఇలా రాయండి: x^2 (x2 లేదా x² కాదు).",
    "error_tip3": "ఒకసారి ఒకే ప్రశ్న, అన్ని సంఖ్యలతో అడగండి.",
    "error_retry_btn": "↻ మళ్ళీ ప్రయత్నించండి",
    "try_again_link": "✏️ మళ్ళీ అడగండి",
    "chat_waking_note": "⏳ మొదటి సమాధానం రావడానికి కొంచెం సమయం "
                        "పట్టవచ్చు — ఉచిత సర్వర్ మేల్కొంటుంది. "
                        "కొంచెం వేచి ఉండండి.",
    "flash_too_long": "ఈ ప్రశ్న కొంచెం పొడవుగా ఉంది — దయచేసి దీన్ని "
                      "సుమారు 500 అక్షరాల్లోపు ఉంచి, ఒకసారి ఒక "
                      "భాగాన్ని అడగండి.",
    "photo_no_text": "📷 ఈ ఫోటోలో ఏ వచనమూ చదవలేకపోయాను. దయచేసి "
                     "ప్రశ్న యొక్క స్పష్టమైన ఫోటోను ఎంచుకోండి.",
    "empty_no_questions": "ఇక్కడ ఇంకా ప్రశ్నలు లేవు — కొంచెం సేపట్లో "
                          "మళ్ళీ చూడండి.",
}

STRINGS["en"].update(_EN_W5C)
STRINGS["hi"].update(_HI_W5C)
STRINGS["bn"].update(_BN_W5C)
STRINGS["mr"].update(_MR_W5C)
STRINGS["ta"].update(_TA_W5C)
STRINGS["te"].update(_TE_W5C)


# ---------------------------------------------------------------------------
# Wave 5d: ✍️ Copy Style (handwriting) strings — the steps can be read
# like a teacher's hand-written copy. Label + the print-in-copy-style
# link, in all 6 languages (same completeness rule as every wave).
# ---------------------------------------------------------------------------

_EN_W5D = {
    "handwriting_btn": "✍️ Copy Style (handwriting)",
    "print_copy_link": "🖨 Print in copy style",
}

_HI_W5D = {
    "handwriting_btn": "✍️ कॉपी शैली (हस्तलेख)",
    "print_copy_link": "🖨 कॉपी शैली में प्रिंट करें",
}

_BN_W5D = {
    "handwriting_btn": "✍️ খাতার শৈলী (হাতের লেখা)",
    "print_copy_link": "🖨 খাতার শৈলীতে প্রিন্ট করুন",
}

_MR_W5D = {
    "handwriting_btn": "✍️ वही शैली (हस्ताक्षर)",
    "print_copy_link": "🖨 वही शैलीत प्रिंट करा",
}

_TA_W5D = {
    "handwriting_btn": "✍️ நோட்டு பாணி (கையெழுத்து)",
    "print_copy_link": "🖨 நோட்டு பாணியில் அச்சிடவும்",
}

_TE_W5D = {
    "handwriting_btn": "✍️ నోట్‌బుక్ శైలి (చేతిరాత)",
    "print_copy_link": "🖨 నోట్‌బుక్ శైలిలో ప్రింట్ చేయండి",
}

STRINGS["en"].update(_EN_W5D)
STRINGS["hi"].update(_HI_W5D)
STRINGS["bn"].update(_BN_W5D)
STRINGS["mr"].update(_MR_W5D)
STRINGS["ta"].update(_TA_W5D)
STRINGS["te"].update(_TE_W5D)


# ---------------------------------------------------------------------------
# Wave 5e: board-style copy check + Badhai celebration.
# (Wave 106 removed the Dhyaan meter on Suraj's order.)
# Copy check = the teacher-checked answer copy after a quiz/test:
# marks, a remark by score band, where marks were lost (topics) — it
# checks FINAL ANSWERS only, honestly; no handwriting/step claims.
# Badhai = the gentle congratulations shown on >= 80% results and on
# finishing a mistakes-retry round. All 6 languages, zero missing.
# ---------------------------------------------------------------------------

_EN_W5E = {
    "copycheck_heading": "📋 Copy Check (teacher style)",
    "copycheck_note": "Your answers were checked like a copy — "
                      "final answers only.",
    "copycheck_lost_label": "Marks were lost in these topics:",
    "copycheck_all_clear": "No marks lost anywhere — every topic "
                           "is clear. 🎉",
    "copycheck_practice_link": "Practise the lost topics",
    "remark_perfect": "Perfect — every answer is right. Bahut "
                      "badhiya! 🌟",
    "remark_great": "Bahut badhiya — almost everything is right!",
    "remark_good": "Achha kiya — keep going, a little more practice "
                   "and it will be perfect.",
    "remark_keep": "Good effort — marks were lost in a few places. "
                   "Check them below and practise those topics.",
    "remark_try": "Koi baat nahi — every mistake teaches you. Look "
                  "at the correct answers and try once more.",
    "celebrate_msg": "🎉 Badhai ho! Excellent work — keep this "
                     "rhythm going!",
    "mistakes_done_msg": "🎉 Badhai ho! You finished the mistakes "
                         "practice round.",
}

_HI_W5E = {
    "copycheck_heading": "📋 कॉपी जाँच (शिक्षक शैली)",
    "copycheck_note": "आपके उत्तर कॉपी की तरह जाँचे गए — केवल अंतिम "
                      "उत्तर।",
    "copycheck_lost_label": "इन विषयों में अंक कटे:",
    "copycheck_all_clear": "कहीं अंक नहीं कटे — हर विषय स्पष्ट है। 🎉",
    "copycheck_practice_link": "कटे हुए विषयों का अभ्यास करें",
    "remark_perfect": "एकदम सही — हर उत्तर सही है। बहुत बढ़िया! 🌟",
    "remark_great": "बहुत बढ़िया — लगभग सब कुछ सही है!",
    "remark_good": "अच्छा किया — ऐसे ही आगे बढ़ें, थोड़ा और अभ्यास "
                   "और सब एकदम सही होगा।",
    "remark_keep": "अच्छा प्रयास — कुछ जगहों पर अंक कटे हैं। नीचे "
                   "देखें और उन विषयों का अभ्यास करें।",
    "remark_try": "कोई बात नहीं — हर ग़लती कुछ सिखाती है। सही उत्तर "
                  "देखें और एक बार फिर कोशिश करें।",
    "celebrate_msg": "🎉 बधाई हो! शानदार काम — यही लय बनाए रखें!",
    "mistakes_done_msg": "🎉 बधाई हो! आपने ग़लतियों के अभ्यास का दौर "
                         "पूरा किया।",
}

_BN_W5E = {
    "copycheck_heading": "📋 খাতা যাচাই (শিক্ষকের শৈলী)",
    "copycheck_note": "আপনার উত্তরগুলো খাতার মতো যাচাই করা হয়েছে — "
                      "শুধু চূড়ান্ত উত্তর।",
    "copycheck_lost_label": "এই বিষয়গুলোতে নম্বর কাটা গেছে:",
    "copycheck_all_clear": "কোথাও নম্বর কাটা যায়নি — সব বিষয় পরিষ্কার। 🎉",
    "copycheck_practice_link": "কাটা যাওয়া বিষয়গুলো অনুশীলন করুন",
    "remark_perfect": "নিখুঁত — সব উত্তর সঠিক। বাহ, খুব ভালো! 🌟",
    "remark_great": "খুব ভালো — প্রায় সবকিছুই সঠিক!",
    "remark_good": "ভালো করেছেন — এগিয়ে যান, আরেকটু অনুশীলনেই "
                   "সব নিখুঁত হবে।",
    "remark_keep": "ভালো চেষ্টা — কয়েক জায়গায় নম্বর কেটেছে। নীচে "
                   "দেখুন এবং ওই বিষয়গুলো অনুশীলন করুন।",
    "remark_try": "কোনো সমস্যা নেই — প্রতিটি ভুল কিছু শেখায়। সঠিক "
                  "উত্তর দেখুন এবং আরেকবার চেষ্টা করুন।",
    "celebrate_msg": "🎉 অভিনন্দন! দুর্দান্ত কাজ — এই ছন্দ ধরে "
                     "রাখুন!",
    "mistakes_done_msg": "🎉 অভিনন্দন! আপনি ভুলের অনুশীলন পর্ব শেষ "
                         "করেছেন।",
}

_MR_W5E = {
    "copycheck_heading": "📋 वही तपासणी (शिक्षक शैली)",
    "copycheck_note": "तुमची उत्तरं वहीसारखी तपासली — फक्त अंतिम "
                      "उत्तरं.",
    "copycheck_lost_label": "या विषयांमध्ये गुण कटले:",
    "copycheck_all_clear": "कुठेही गुण कटले नाहीत — प्रत्येक विषय "
                           "स्पष्ट आहे. 🎉",
    "copycheck_practice_link": "कटलेल्या विषयांचा सराव करा",
    "remark_perfect": "अगदी अचूक — प्रत्येक उत्तर बरोबर. खूप छान! 🌟",
    "remark_great": "खूप छान — जवळजवळ सर्व काही बरोबर आहे!",
    "remark_good": "छान केलंत — असंच पुढे चला, थोडा आणखी सराव आणि "
                   "सर्व अचूक होईल.",
    "remark_keep": "चांगला प्रयत्न — काही ठिकाणी गुण कटले. खाली "
                   "पाहा आणि त्या विषयांचा सराव करा.",
    "remark_try": "काही हरकत नाही — प्रत्येक चूक काहीतरी शिकवते. "
                  "बरोबर उत्तरं पाहा आणि पुन्हा एकदा प्रयत्न करा.",
    "celebrate_msg": "🎉 अभिनंदन! अप्रतिम काम — हीच लय कायम ठेवा!",
    "mistakes_done_msg": "🎉 अभिनंदन! तुम्ही चुकांच्या सरावाची फेरी "
                         "पूर्ण केली.",
}

_TA_W5E = {
    "copycheck_heading": "📋 நோட்டு சரிபார்ப்பு (ஆசிரியர் பாணி)",
    "copycheck_note": "உங்கள் விடைகள் நோட்டைப் போல சரிபார்க்கப்பட்டன "
                      "— இறுதி விடைகள் மட்டும்.",
    "copycheck_lost_label": "இந்த தலைப்புகளில் மதிப்பெண்கள் "
                            "குறைந்தன:",
    "copycheck_all_clear": "எங்கும் மதிப்பெண் குறையவில்லை — ஒவ்வொரு "
                           "தலைப்பும் தெளிவு. 🎉",
    "copycheck_practice_link": "குறைந்த தலைப்புகளைப் பயிற்சி செய்யவும்",
    "remark_perfect": "சரியானது — ஒவ்வொரு விடையும் சரி. மிகவும் "
                      "நன்று! 🌟",
    "remark_great": "மிகவும் நன்று — கிட்டத்தட்ட எல்லாமே சரி!",
    "remark_good": "நன்றாகச் செய்தீர்கள் — தொடரவும், இன்னும் கொஞ்சம் "
                   "பயிற்சி செய்தால் எல்லாம் சரியாகும்.",
    "remark_keep": "நல்ல முயற்சி — சில இடங்களில் மதிப்பெண்கள் "
                   "குறைந்தன. கீழே பார்த்து அந்த தலைப்புகளைப் "
                   "பயிற்சி செய்யவும்.",
    "remark_try": "பரவாயில்லை — ஒவ்வொரு தவறும் கற்றுத் தரும். சரியான "
                  "விடைகளைப் பார்த்து மீண்டும் முயற்சிக்கவும்.",
    "celebrate_msg": "🎉 வாழ்த்துகள்! அருமையான வேலை — இந்த வேகத்தைத் "
                     "தொடரவும்!",
    "mistakes_done_msg": "🎉 வாழ்த்துகள்! தவறுகள் பயிற்சிச் சுற்றை "
                         "முடித்தீர்கள்.",
}

_TE_W5E = {
    "copycheck_heading": "📋 నోట్‌బుక్ తనిఖీ (ఉపాధ్యాయ శైలి)",
    "copycheck_note": "మీ సమాధానాలు నోట్‌బుక్‌లా తనిఖీ చేయబడ్డాయి — "
                      "చివరి సమాధానాలు మాత్రమే.",
    "copycheck_lost_label": "ఈ అంశాలలో మార్కులు తగ్గాయి:",
    "copycheck_all_clear": "ఎక్కడా మార్కులు తగ్గలేదు — ప్రతి అంశం "
                           "స్పష్టంగా ఉంది. 🎉",
    "copycheck_practice_link": "తగ్గిన అంశాలను సాధన చేయండి",
    "remark_perfect": "పరిపూర్ణం — ప్రతి సమాధానం సరైనదే. చాలా "
                      "బాగుంది! 🌟",
    "remark_great": "చాలా బాగుంది — దాదాపు అన్నీ సరైనవే!",
    "remark_good": "బాగా చేశారు — ఇలాగే కొనసాగండి, కొంచెం ఎక్కువ "
                   "సాధన చేస్తే అన్నీ సరిగ్గా వస్తాయి.",
    "remark_keep": "మంచి ప్రయత్నం — కొన్ని చోట్ల మార్కులు తగ్గాయి. "
                   "క్రింద చూసి ఆ అంశాలను సాధన చేయండి.",
    "remark_try": "పర్వాలేదు — ప్రతి తప్పు ఏదో నేర్పుతుంది. సరైన "
                  "సమాధానాలు చూసి మళ్ళీ ప్రయత్నించండి.",
    "celebrate_msg": "🎉 అభినందనలు! అద్భుతమైన పని — ఈ లయను "
                     "కొనసాగించండి!",
    "mistakes_done_msg": "🎉 అభినందనలు! మీరు తప్పుల సాధన రౌండ్‌ను "
                         "పూర్తి చేశారు.",
}

STRINGS["en"].update(_EN_W5E)
STRINGS["hi"].update(_HI_W5E)
STRINGS["bn"].update(_BN_W5E)
STRINGS["mr"].update(_MR_W5E)
STRINGS["ta"].update(_TA_W5E)
STRINGS["te"].update(_TE_W5E)


def remark_key_for(score, total):
    """Wave 5e: the teacher-style remark for a score band.

    Bands (share of total): 100% -> perfect; >= 80% -> great;
    >= 60% -> good; >= 40% -> keep going; below -> try again.
    """
    if total <= 0:
        return "remark_good"
    ratio = score / total
    if ratio >= 1.0:
        return "remark_perfect"
    if ratio >= 0.8:
        return "remark_great"
    if ratio >= 0.6:
        return "remark_good"
    if ratio >= 0.4:
        return "remark_keep"
    return "remark_try"


# ---------------------------------------------------------------------------
# Wave 6: Mera Saathi (optional first name + class, friendly personal
# greeting and never-scolding encouragement) and the Parent Report
# (this device/session only). Every key exists in all 6 languages.
# ---------------------------------------------------------------------------

_EN_W6 = {
    "saathi_card_heading": "🧒 Mera Saathi",
    "saathi_card_text": "Tell Ganitra your first name, and it will "
                        "greet you like a friend. This is optional — "
                        "you can skip it and keep learning.",
    "saathi_name_label": "Your first name",
    "saathi_name_placeholder": "e.g. Aarav",
    "saathi_class_label": "Class (optional)",
    "saathi_class_any": "No class selected",
    "saathi_class_word": "Class",
    "saathi_save_btn": "Save — let's learn",
    "saathi_skip_btn": "Skip for now",
    "saathi_edit": "Edit",
    "saathi_welcome_name": "Hello {name}! What shall we solve today?",
    "saathi_wrong_name": "No problem, {name} — mistakes are how we "
                         "learn. Look at the correct answer once, "
                         "then try again!",
    "saathi_wrong": "No problem — mistakes are how we learn. Look at "
                    "the correct answer once, then try again!",
    "error_encourage_name": "Don't give up, {name} — try once more "
                            "with the tips below.",
    "error_encourage": "Don't give up — try once more with the tips "
                       "below.",
    "nav_parents": "For Parents",
    "parent_heading": "👨‍👩‍👧 Parent Report",
    "parent_intro_name": "A calm summary of {name}'s learning on "
                         "Ganitra.",
    "parent_intro": "A calm summary of your child's learning on "
                    "Ganitra.",
    "parent_student_label": "Student",
    "parent_solved_label": "Questions in this session's history",
    # Signed-in: Parent Report ka count My Progress wala hi hai
    # (ek definition — asked/answered account record se), session
    # wala label/note tab galat padta tha (user check 12 Dec).
    "parent_account_note": "Please note: these counts come from "
                           "the student's Ganitra account — the "
                           "same questions-asked and "
                           "questions-answered counts shown in "
                           "My Progress.",
    "parent_account_stars_rule": "How stars are counted: 1 star "
                                 "for every 5 questions answered, "
                                 "plus 1 star for each test scored "
                                 "at 80% or more.",
    "parent_today_heading": "Today on this device",
    "parent_minutes_label": "Minutes studied today",
    "parent_today_questions_label": "Questions solved today",
    "parent_record_loading": "Reading today's record from this "
                             "device…",
    "parent_mistakes_heading": "Mistake Notebook",
    "parent_mistakes_count_label": "Questions waiting to practise",
    "parent_topics_label": "Topics",
    "parent_none": "None yet",
    "parent_last_test_heading": "Last test",
    "parent_last_test_label": "Last test score",
    "parent_last_test_none": "No test has been completed in this "
                             "session yet.",
    "parent_stars_heading": "Stars & progress",
    "parent_stars_count": "{stars} stars",
    "parent_stars_rule": "How stars are counted: 1 star for every 5 "
                         "questions in this session's history, plus "
                         "1 star for each test scored at 80% or more.",
    "parent_scope_note": "Please note: this report is made on this "
                         "device and browser. It covers this session "
                         "and today's record stored here — there is "
                         "no account or cloud record yet, so activity "
                         "on another phone will not appear here.",
    "parent_share_btn": "📤 Share on WhatsApp",
}

_HI_W6 = {
    "saathi_card_heading": "🧒 मेरा साथी",
    "saathi_card_text": "अपना पहला नाम बताइए, Ganitra आपको दोस्त की "
                        "तरह बुलाएगा। यह वैकल्पिक है — आप इसे "
                        "छोड़कर भी पढ़ाई जारी रख सकते हैं।",
    "saathi_name_label": "आपका पहला नाम",
    "saathi_name_placeholder": "जैसे आरव",
    "saathi_class_label": "कक्षा (वैकल्पिक)",
    "saathi_class_any": "कोई कक्षा नहीं चुनी",
    "saathi_class_word": "कक्षा",
    "saathi_save_btn": "सहेजें — चलिए सीखते हैं",
    "saathi_skip_btn": "अभी छोड़ें",
    "saathi_edit": "बदलें",
    "saathi_welcome_name": "नमस्ते {name}! आज क्या हल करें?",
    "saathi_wrong_name": "कोई बात नहीं, {name} — गलतियों से ही सीखते "
                         "हैं। सही उत्तर एक बार देखें, फिर फिर से "
                         "कोशिश करें!",
    "saathi_wrong": "कोई बात नहीं — गलतियों से ही सीखते हैं। सही "
                    "उत्तर एक बार देखें, फिर फिर से कोशिश करें!",
    "error_encourage_name": "हार मत मानो, {name} — नीचे दिए सुझावों "
                            "के साथ एक बार फिर कोशिश करो।",
    "error_encourage": "हार मत मानो — नीचे दिए सुझावों के साथ एक बार "
                       "फिर कोशिश करो।",
    "nav_parents": "माता-पिता के लिए",
    "parent_heading": "👨‍👩‍👧 अभिभावक रिपोर्ट",
    "parent_intro_name": "{name} की Ganitra पर पढ़ाई का शांत सारांश।",
    "parent_intro": "आपके बच्चे की Ganitra पर पढ़ाई का शांत सारांश।",
    "parent_student_label": "छात्र",
    "parent_solved_label": "इस सत्र के इतिहास में प्रश्न",
    "parent_account_note": "कृपया ध्यान दें: ये संख्या छात्र के "
                           "Ganitra खाते से है — वही पूछे गए और "
                           "जवाब मिले सवालों की संख्या जो My "
                           "Progress में दिखती है।",
    "parent_account_stars_rule": "सितारे ऐसे गिने जाते हैं: हर 5 "
                                 "जवाब मिले सवालों पर 1 सितारा, "
                                 "और 80% या अधिक अंक वाली हर "
                                 "परीक्षा पर 1 सितारा।",
    "parent_today_heading": "आज इस डिवाइस पर",
    "parent_minutes_label": "आज पढ़ाई के मिनट",
    "parent_today_questions_label": "आज हल किए गए प्रश्न",
    "parent_record_loading": "इस डिवाइस से आज का रिकॉर्ड पढ़ा जा रहा "
                             "है…",
    "parent_mistakes_heading": "गलतियों की कॉपी",
    "parent_mistakes_count_label": "अभ्यास के लिए बचे प्रश्न",
    "parent_topics_label": "विषय",
    "parent_none": "अभी कोई नहीं",
    "parent_last_test_heading": "पिछली परीक्षा",
    "parent_last_test_label": "पिछली परीक्षा का अंक",
    "parent_last_test_none": "इस सत्र में अभी कोई परीक्षा पूरी नहीं "
                             "हुई है।",
    "parent_stars_heading": "सितारे और प्रगति",
    "parent_stars_count": "{stars} सितारे",
    "parent_stars_rule": "सितारे ऐसे गिने जाते हैं: इस सत्र के इतिहास "
                         "में हर 5 प्रश्नों पर 1 सितारा, और 80% या "
                         "अधिक अंक वाली हर परीक्षा पर 1 सितारा।",
    "parent_scope_note": "कृपया ध्यान दें: यह रिपोर्ट इसी डिवाइस और "
                         "ब्राउज़र पर बनी है। इसमें यह सत्र और यहाँ "
                         "सहेजा आज का रिकॉर्ड शामिल है — अभी कोई खाता "
                         "या क्लाउड रिकॉर्ड नहीं है, इसलिए दूसरे फ़ोन "
                         "की गतिविधि यहाँ नहीं दिखेगी।",
    "parent_share_btn": "📤 WhatsApp पर साझा करें",
}

_BN_W6 = {
    "saathi_card_heading": "🧒 আমার সাথি",
    "saathi_card_text": "Ganitra-কে তোমার প্রথম নাম বলো, সে তোমাকে "
                        "বন্ধুর মতো ডাকবে। এটি ঐচ্ছিক — এড়িয়ে "
                        "গিয়েও শেখা চালিয়ে যেতে পারো।",
    "saathi_name_label": "তোমার প্রথম নাম",
    "saathi_name_placeholder": "যেমন আরভ",
    "saathi_class_label": "শ্রেণি (ঐচ্ছিক)",
    "saathi_class_any": "কোনো শ্রেণি বাছা হয়নি",
    "saathi_class_word": "শ্রেণি",
    "saathi_save_btn": "সংরক্ষণ করো — চলো শিখি",
    "saathi_skip_btn": "এখন এড়িয়ে যাও",
    "saathi_edit": "বদলাও",
    "saathi_welcome_name": "নমস্কার {name}! আজ কী সমাধান করব?",
    "saathi_wrong_name": "কোনো সমস্যা নেই, {name} — ভুল থেকেই আমরা "
                         "শিখি। সঠিক উত্তরটি একবার দেখে আবার চেষ্টা "
                         "করো!",
    "saathi_wrong": "কোনো সমস্যা নেই — ভুল থেকেই আমরা শিখি। সঠিক "
                    "উত্তরটি একবার দেখে আবার চেষ্টা করো!",
    "error_encourage_name": "হাল ছেড়ো না, {name} — নীচের পরামর্শসহ "
                            "আরেকবার চেষ্টা করো।",
    "error_encourage": "হাল ছেড়ো না — নীচের পরামর্শসহ আরেকবার চেষ্টা "
                       "করো।",
    "nav_parents": "অভিভাবকদের জন্য",
    "parent_heading": "👨‍👩‍👧 অভিভাবক প্রতিবেদন",
    "parent_intro_name": "{name}-এর Ganitra-তে শেখার শান্ত সারাংশ।",
    "parent_intro": "আপনার সন্তানের Ganitra-তে শেখার শান্ত সারাংশ।",
    "parent_student_label": "শিক্ষার্থী",
    "parent_solved_label": "এই সেশনের ইতিহাসে প্রশ্ন",
    "parent_today_heading": "আজ এই ডিভাইসে",
    "parent_minutes_label": "আজ পড়াশোনার মিনিট",
    "parent_today_questions_label": "আজ সমাধান করা প্রশ্ন",
    "parent_record_loading": "এই ডিভাইস থেকে আজকের রেকর্ড পড়া হচ্ছে…",
    "parent_mistakes_heading": "ভুলের খাতা",
    "parent_mistakes_count_label": "অনুশীলনের জন্য অপেক্ষমাণ প্রশ্ন",
    "parent_topics_label": "বিষয়",
    "parent_none": "এখনও নেই",
    "parent_last_test_heading": "শেষ পরীক্ষা",
    "parent_last_test_label": "শেষ পরীক্ষার নম্বর",
    "parent_last_test_none": "এই সেশনে এখনও কোনো পরীক্ষা শেষ হয়নি।",
    "parent_stars_heading": "তারা ও অগ্রগতি",
    "parent_stars_count": "{stars}টি তারা",
    "parent_stars_rule": "তারা এভাবে গণনা হয়: এই সেশনের ইতিহাসে "
                         "প্রতি 5টি প্রশ্নে 1টি তারা, এবং 80% বা "
                         "তার বেশি নম্বর পাওয়া প্রতিটি পরীক্ষায় "
                         "1টি তারা।",
    "parent_scope_note": "মনে রাখবেন: এই প্রতিবেদন এই ডিভাইস ও "
                         "ব্রাউজারেই তৈরি। এতে এই সেশন এবং এখানে "
                         "সংরক্ষিত আজকের রেকর্ড আছে — এখনও কোনো "
                         "অ্যাকাউন্ট বা ক্লাউড রেকর্ড নেই, তাই অন্য "
                         "ফোনের কার্যকলাপ এখানে দেখা যাবে না।",
    "parent_share_btn": "📤 WhatsApp-এ শেয়ার করুন",
}

_MR_W6 = {
    "saathi_card_heading": "🧒 माझा साथी",
    "saathi_card_text": "Ganitra ला तुझं पहिलं नाव सांग, तो तुला "
                        "मित्रासारखा हाक मारेल. हे ऐच्छिक आहे — "
                        "वगळूनही शिकणं सुरू ठेवता येईल.",
    "saathi_name_label": "तुझं पहिलं नाव",
    "saathi_name_placeholder": "उदा. आरव",
    "saathi_class_label": "वर्ग (ऐच्छिक)",
    "saathi_class_any": "वर्ग निवडलेला नाही",
    "saathi_class_word": "वर्ग",
    "saathi_save_btn": "जतन करा — चला शिकूया",
    "saathi_skip_btn": "आता वगळा",
    "saathi_edit": "बदला",
    "saathi_welcome_name": "नमस्कार {name}! आज काय सोडवूया?",
    "saathi_wrong_name": "काही हरकत नाही, {name} — चुकांमधूनच शिकतो. "
                         "बरोबर उत्तर एकदा पाहा आणि पुन्हा प्रयत्न "
                         "करा!",
    "saathi_wrong": "काही हरकत नाही — चुकांमधूनच शिकतो. बरोबर उत्तर "
                    "एकदा पाहा आणि पुन्हा प्रयत्न करा!",
    "error_encourage_name": "हार मानू नकोस, {name} — खालील सूचनांसह "
                            "पुन्हा एकदा प्रयत्न कर.",
    "error_encourage": "हार मानू नकोस — खालील सूचनांसह पुन्हा एकदा "
                       "प्रयत्न कर.",
    "nav_parents": "पालकांसाठी",
    "parent_heading": "👨‍👩‍👧 पालक अहवाल",
    "parent_intro_name": "{name} च्या Ganitra वरील शिकण्याचा शांत "
                         "सारांश.",
    "parent_intro": "तुमच्या मुलाच्या Ganitra वरील शिकण्याचा शांत "
                    "सारांश.",
    "parent_student_label": "विद्यार्थी",
    "parent_solved_label": "या सत्राच्या इतिहासातील प्रश्न",
    "parent_today_heading": "आज या डिव्हाइसवर",
    "parent_minutes_label": "आज अभ्यासाची मिनिटे",
    "parent_today_questions_label": "आज सोडवलेले प्रश्न",
    "parent_record_loading": "या डिव्हाइसवरून आजचा रेकॉर्ड वाचत आहे…",
    "parent_mistakes_heading": "चुकांची वही",
    "parent_mistakes_count_label": "सरावासाठी राहिलेले प्रश्न",
    "parent_topics_label": "विषय",
    "parent_none": "अजून एकही नाही",
    "parent_last_test_heading": "शेवटची चाचणी",
    "parent_last_test_label": "शेवटच्या चाचणीचे गुण",
    "parent_last_test_none": "या सत्रात अजून एकही चाचणी पूर्ण झालेली "
                             "नाही.",
    "parent_stars_heading": "तारे आणि प्रगती",
    "parent_stars_count": "{stars} तारे",
    "parent_stars_rule": "तारे असे मोजले जातात: या सत्राच्या "
                         "इतिहासातील प्रत्येक 5 प्रश्नांसाठी 1 "
                         "तारा, आणि 80% किंवा अधिक गुण मिळालेल्या "
                         "प्रत्येक चाचणीसाठी 1 तारा.",
    "parent_scope_note": "कृपया लक्षात घ्या: हा अहवाल याच डिव्हाइस आणि "
                         "ब्राउझरवर तयार होतो. यात हे सत्र आणि इथे "
                         "जतन केलेला आजचा रेकॉर्ड आहे — अजून खाते "
                         "किंवा क्लाउड रेकॉर्ड नाही, त्यामुळे दुसऱ्या "
                         "फोनवरील हालचाल इथे दिसणार नाही.",
    "parent_share_btn": "📤 WhatsApp वर शेअर करा",
}

_TA_W6 = {
    "saathi_card_heading": "🧒 என் தோழன்",
    "saathi_card_text": "உங்கள் முதல் பெயரை Ganitra-விடம் சொல்லுங்கள்; "
                        "அது உங்களை நண்பரைப் போல அழைக்கும். இது "
                        "விருப்பமானது — தவிர்த்துவிட்டும் கற்றுக் "
                        "கொள்ளலாம்.",
    "saathi_name_label": "உங்கள் முதல் பெயர்",
    "saathi_name_placeholder": "எ.கா. ஆரவ்",
    "saathi_class_label": "வகுப்பு (விருப்பம்)",
    "saathi_class_any": "வகுப்பு தேர்ந்தெடுக்கப்படவில்லை",
    "saathi_class_word": "வகுப்பு",
    "saathi_save_btn": "சேமிக்கவும் — கற்றுக் கொள்ளலாம்",
    "saathi_skip_btn": "இப்போது தவிர்க்கவும்",
    "saathi_edit": "மாற்றவும்",
    "saathi_welcome_name": "வணக்கம் {name}! இன்று எதைத் தீர்க்கலாம்?",
    "saathi_wrong_name": "பரவாயில்லை, {name} — தவறுகளிலிருந்தே "
                         "கற்றுக்கொள்கிறோம். சரியான விடையை ஒருமுறை "
                         "பார்த்து மீண்டும் முயற்சிக்கவும்!",
    "saathi_wrong": "பரவாயில்லை — தவறுகளிலிருந்தே கற்றுக்கொள்கிறோம். "
                    "சரியான விடையை ஒருமுறை பார்த்து மீண்டும் "
                    "முயற்சிக்கவும்!",
    "error_encourage_name": "விட்டுவிடாதீர்கள், {name} — கீழே உள்ள "
                            "குறிப்புகளுடன் மீண்டும் முயற்சிக்கவும்.",
    "error_encourage": "விட்டுவிடாதீர்கள் — கீழே உள்ள குறிப்புகளுடன் "
                       "மீண்டும் முயற்சிக்கவும்.",
    "nav_parents": "பெற்றோருக்கு",
    "parent_heading": "👨‍👩‍👧 பெற்றோர் அறிக்கை",
    "parent_intro_name": "Ganitra-இல் {name} கற்றதின் அமைதியான "
                         "சுருக்கம்.",
    "parent_intro": "Ganitra-இல் உங்கள் குழந்தை கற்றதின் அமைதியான "
                    "சுருக்கம்.",
    "parent_student_label": "மாணவர்",
    "parent_solved_label": "இந்த அமர்வின் வரலாற்றில் உள்ள கேள்விகள்",
    "parent_today_heading": "இன்று இந்த சாதனத்தில்",
    "parent_minutes_label": "இன்று படித்த நிமிடங்கள்",
    "parent_today_questions_label": "இன்று தீர்க்கப்பட்ட கேள்விகள்",
    "parent_record_loading": "இந்த சாதனத்திலிருந்து இன்றைய பதிவைப் "
                             "படிக்கிறது…",
    "parent_mistakes_heading": "தவறுகள் குறிப்பேடு",
    "parent_mistakes_count_label": "பயிற்சிக்காக காத்திருக்கும் "
                                   "கேள்விகள்",
    "parent_topics_label": "தலைப்புகள்",
    "parent_none": "இன்னும் இல்லை",
    "parent_last_test_heading": "கடைசி தேர்வு",
    "parent_last_test_label": "கடைசி தேர்வு மதிப்பெண்",
    "parent_last_test_none": "இந்த அமர்வில் இன்னும் எந்த தேர்வும் "
                             "முடிக்கப்படவில்லை.",
    "parent_stars_heading": "நட்சத்திரங்கள் & முன்னேற்றம்",
    "parent_stars_count": "{stars} நட்சத்திரங்கள்",
    "parent_stars_rule": "நட்சத்திரங்கள் இப்படி கணக்கிடப்படுகின்றன: "
                         "இந்த அமர்வின் வரலாற்றில் ஒவ்வொரு 5 "
                         "கேள்விகளுக்கும் 1 நட்சத்திரம், மற்றும் 80% "
                         "அல்லது அதற்கு மேல் மதிப்பெண் பெற்ற "
                         "ஒவ்வொரு தேர்வுக்கும் 1 நட்சத்திரம்.",
    "parent_scope_note": "கவனிக்கவும்: இந்த அறிக்கை இந்த சாதனம் "
                         "மற்றும் உலாவியிலேயே உருவாக்கப்படுகிறது. "
                         "இதில் இந்த அமர்வு மற்றும் இங்கு "
                         "சேமிக்கப்பட்ட இன்றைய பதிவு உள்ளது — இன்னும் "
                         "கணக்கு அல்லது கிளவுட் பதிவு இல்லை, எனவே "
                         "மற்றொரு தொலைபேசியின் செயல்பாடு இங்கே "
                         "தெரியாது.",
    "parent_share_btn": "📤 WhatsApp இல் பகிரவும்",
}

_TE_W6 = {
    "saathi_card_heading": "🧒 నా స్నేహితుడు",
    "saathi_card_text": "మీ మొదటి పేరును Ganitra కి చెప్పండి; అది "
                        "మిమ్మల్ని స్నేహితుడిలా పిలుస్తుంది. ఇది "
                        "ఐచ్ఛికం — దాటవేసి కూడా నేర్చుకోవచ్చు.",
    "saathi_name_label": "మీ మొదటి పేరు",
    "saathi_name_placeholder": "ఉదా. ఆరవ్",
    "saathi_class_label": "తరగతి (ఐచ్ఛికం)",
    "saathi_class_any": "తరగతి ఎంచుకోలేదు",
    "saathi_class_word": "తరగతి",
    "saathi_save_btn": "సేవ్ చేయండి — నేర్చుకుందాం",
    "saathi_skip_btn": "ఇప్పుడు దాటవేయండి",
    "saathi_edit": "మార్చండి",
    "saathi_welcome_name": "నమస్తే {name}! ఈరోజు ఏమి పరిష్కరిద్దాం?",
    "saathi_wrong_name": "పర్వాలేదు, {name} — తప్పుల నుండే "
                         "నేర్చుకుంటాం. సరైన సమాధానాన్ని ఒకసారి "
                         "చూసి మళ్ళీ ప్రయత్నించండి!",
    "saathi_wrong": "పర్వాలేదు — తప్పుల నుండే నేర్చుకుంటాం. సరైన "
                    "సమాధానాన్ని ఒకసారి చూసి మళ్ళీ ప్రయత్నించండి!",
    "error_encourage_name": "వదిలిపెట్టకండి, {name} — క్రింది "
                            "సూచనలతో మళ్ళీ ప్రయత్నించండి.",
    "error_encourage": "వదిలిపెట్టకండి — క్రింది సూచనలతో మళ్ళీ "
                       "ప్రయత్నించండి.",
    "nav_parents": "తల్లిదండ్రుల కోసం",
    "parent_heading": "👨‍👩‍👧 తల్లిదండ్రుల నివేదిక",
    "parent_intro_name": "Ganitra లో {name} నేర్చుకున్నదాని ప్రశాంత "
                         "సారాంశం.",
    "parent_intro": "Ganitra లో మీ పిల్లలు నేర్చుకున్నదాని ప్రశాంత "
                    "సారాంశం.",
    "parent_student_label": "విద్యార్థి",
    "parent_solved_label": "ఈ సెషన్ చరిత్రలోని ప్రశ్నలు",
    "parent_today_heading": "ఈరోజు ఈ పరికరంలో",
    "parent_minutes_label": "ఈరోజు చదివిన నిమిషాలు",
    "parent_today_questions_label": "ఈరోజు పరిష్కరించిన ప్రశ్నలు",
    "parent_record_loading": "ఈ పరికరం నుండి ఈరోజు రికార్డును "
                             "చదువుతోంది…",
    "parent_mistakes_heading": "తప్పుల నోట్‌బుక్",
    "parent_mistakes_count_label": "సాధన కోసం వేచి ఉన్న ప్రశ్నలు",
    "parent_topics_label": "అంశాలు",
    "parent_none": "ఇంకా లేవు",
    "parent_last_test_heading": "చివరి పరీక్ష",
    "parent_last_test_label": "చివరి పరీక్ష స్కోరు",
    "parent_last_test_none": "ఈ సెషన్‌లో ఇంకా ఏ పరీక్ష పూర్తి "
                             "కాలేదు.",
    "parent_stars_heading": "నక్షత్రాలు & పురోగతి",
    "parent_stars_count": "{stars} నక్షత్రాలు",
    "parent_stars_rule": "నక్షత్రాలు ఇలా లెక్కించబడతాయి: ఈ సెషన్ "
                         "చరిత్రలోని ప్రతి 5 ప్రశ్నలకు 1 నక్షత్రం, "
                         "మరియు 80% లేదా అంతకంటే ఎక్కువ స్కోరు "
                         "సాధించిన ప్రతి పరీక్షకు 1 నక్షత్రం.",
    "parent_scope_note": "గమనించండి: ఈ నివేదిక ఈ పరికరం మరియు "
                         "బ్రౌజర్‌లోనే తయారవుతుంది. ఇందులో ఈ సెషన్ "
                         "మరియు ఇక్కడ నిల్వ ఉన్న ఈరోజు రికార్డు "
                         "ఉంటుంది — ఇంకా ఖాతా లేదా క్లౌడ్ రికార్డు "
                         "లేదు, కాబట్టి మరో ఫోన్‌లోని కార్యకలాపం "
                         "ఇక్కడ కనిపించదు.",
    "parent_share_btn": "📤 WhatsApp లో పంచుకోండి",
}

STRINGS["en"].update(_EN_W6)
STRINGS["hi"].update(_HI_W6)
STRINGS["bn"].update(_BN_W6)
STRINGS["mr"].update(_MR_W6)
STRINGS["ta"].update(_TA_W6)
STRINGS["te"].update(_TE_W6)

# ---------------------------------------------------------------------------
# Wave 7 strings: the pure chat-screen homepage (ChatGPT-style — slim
# top bar, message thread, bottom composer, nothing else) and the
# /topics page that now holds the topic list. Every key exists in
# all 6 languages.
# ---------------------------------------------------------------------------

_EN_W7 = {
    "nav_topics": "Topics",
    "menu_label": "Menu",
    "chat_greeting_plain": "Namaste! 👋",
    "chat_empty_sub": "Type it, speak it 🎤, or send a photo 📷 — "
                      "step-by-step solution, right here.",
    "chat_thinking": "Ganitra is thinking…",
    "chat_loading": "Loading your chat…",
}

_HI_W7 = {
    "nav_topics": "विषय",
    "menu_label": "मेनू",
    "chat_greeting_plain": "नमस्ते! 👋",
    "chat_empty_sub": "लिखिए, बोलिए 🎤 या फ़ोटो भेजिए 📷 — "
                      "चरण-दर-चरण हल, यहीं।",
    "chat_thinking": "Ganitra सोच रहा है…",
    "chat_loading": "Loading your chat…",
}

_BN_W7 = {
    "nav_topics": "বিষয়সমূহ",
    "menu_label": "মেনু",
    "chat_greeting_plain": "নমস্কার! 👋",
    "chat_empty_sub": "লিখুন, বলুন 🎤 বা ছবি পাঠান 📷 — "
                      "ধাপে ধাপে সমাধান, এখানেই।",
    "chat_thinking": "Ganitra ভাবছে…",
    "chat_loading": "Loading your chat…",
}

_MR_W7 = {
    "nav_topics": "विषय",
    "menu_label": "मेनू",
    "chat_greeting_plain": "नमस्कार! 👋",
    "chat_empty_sub": "लिहा, बोला 🎤 किंवा फोटो पाठवा 📷 — "
                      "टप्प्याटप्प्याने उत्तर, इथेच.",
    "chat_thinking": "Ganitra विचार करत आहे…",
    "chat_loading": "Loading your chat…",
}

_TA_W7 = {
    "nav_topics": "தலைப்புகள்",
    "menu_label": "பட்டி",
    "chat_greeting_plain": "வணக்கம்! 👋",
    "chat_empty_sub": "தட்டச்சு செய்யுங்கள், பேசுங்கள் 🎤 அல்லது "
                      "புகைப்படம் அனுப்புங்கள் 📷 — படிப்படியான "
                      "தீர்வு, இங்கேயே.",
    "chat_thinking": "Ganitra யோசித்து வருகிறது…",
    "chat_loading": "Loading your chat…",
}

_TE_W7 = {
    "nav_topics": "అంశాలు",
    "menu_label": "మెను",
    "chat_greeting_plain": "నమస్తే! 👋",
    "chat_empty_sub": "టైప్ చేయండి, మాట్లాడండి 🎤 లేదా ఫోటో "
                      "పంపండి 📷 — దశలవారీ పరిష్కారం, ఇక్కడే.",
    "chat_thinking": "Ganitra ఆలోచిస్తోంది…",
    "chat_loading": "Loading your chat…",
}

STRINGS["en"].update(_EN_W7)
STRINGS["hi"].update(_HI_W7)
STRINGS["bn"].update(_BN_W7)
STRINGS["mr"].update(_MR_W7)
STRINGS["ta"].update(_TA_W7)
STRINGS["te"].update(_TE_W7)

# --- Wave 9 additions: auto-language switch toast — REMOVED, Wave 139 -----
# Wave 9 added a "lang_switched_toast" string per language, shown
# once in the chat after an automatic language switch. Wave 139
# (Suraj's direct order, 17 Nov 2026): the announcement must NOT
# be shown — the language switches AUTOMATICALLY and SILENTLY, and
# when a student asks in chat for another language the answer
# simply comes in that language. No banner, toast or pill, ever.
# The strings, the api.py `lang_notice` field and the client
# bubble are all removed; the switch behaviour itself (and the
# full chat-UI string set in the NEW language inside the
# /api/solve response, so the client can re-skin without a
# reload) is unchanged.

# --- Wave 10 additions: the first-page sign-in ---------------------------
# Suraj's approved design (one page, one background, logo on top):
# name + class + board are all TYPE-IN fields (no ready-made chips),
# then the gold "Your 3 Favourite Things" card (goal, hobby,
# favourite) with the password inside it, one big button, and the
# forgot line. Returning students use the Welcome-back mode on the
# same page: name + password, or name + ANY ONE favourite thing
# (+ a new password) when the password is forgotten. Every key
# exists in all 6 languages.
_EN_W10 = {
    "nav_logout": "Log out",
    "auth_name_label": "Your name",
    "auth_name_placeholder": "Enter your name",
    "auth_class_label": "Class",
    "auth_class_placeholder": "Write your class (4 to 12)",
    "auth_board_label": "Board",
    "auth_board_placeholder": "Write your board (CBSE, ICSE...)",
    "auth_fav_heading": "Your 3 Favourite Things",
    "auth_goal_label": "Goal",
    "auth_hobby_label": "Hobby",
    "auth_fav_label": "Favourite",
    "auth_password_label": "Password",
    # Wave 232: the password rule, stated on the form itself.
    "auth_password_hint": "At least 6 characters — pick one "
                          "you will remember.",
    "auth_new_password_label": "New password",
    "auth_signup_btn": "Create my account",
    "auth_forgot_line": "Forgot password? Any one favourite thing "
                        "will log you in",
    "auth_welcome_back": "Welcome back",
    "auth_have_account": "Already have an account? Log in",
    "auth_new_here": "New here? Create your account",
    "auth_login_btn": "Log in",
    "auth_login_fav_link": "Forgot password? Log in with a "
                           "favourite thing",
    "auth_fav_field_label": "Any one of your 3 favourite things",
    "auth_fav_login_btn": "Log in & set new password",
    "auth_err_fill_all": "Please fill every field — name, class, "
                         "board, all 3 favourite things and a "
                         "password.",
    "auth_err_class": "Class must be between 6 and 12 — please "
                      "write it like 8 or Class 8.",
    "auth_err_password_short": "Password needs at least 6 "
                               "characters — pick one you will "
                               "remember.",
    "auth_err_name_taken": "This name is already registered. Add "
                           "something to your name to make it "
                           "yours — like Aarav S. — and try again.",
    "auth_err_login": "Name or password did not match. Please "
                      "check and try again.",
    "auth_err_fav": "That does not match any of your 3 favourite "
                    "things. Try another one, exactly as you "
                    "wrote it.",
    "auth_err_lockout": "Too many tries — please wait a little "
                        "and try again.",
    "auth_err_fav_short": "Each favourite thing needs at least "
                          "3 letters — write the full word, like "
                          "Cricket or Pizza.",
}

_HI_W10 = {
    "nav_logout": "लॉग आउट",
    "auth_name_label": "तुम्हारा नाम",
    "auth_name_placeholder": "अपना नाम लिखो",
    "auth_class_label": "कक्षा",
    "auth_class_placeholder": "अपनी कक्षा लिखो (4 से 12)",
    "auth_board_label": "बोर्ड",
    "auth_board_placeholder": "अपना बोर्ड लिखो (CBSE, ICSE...)",
    "auth_fav_heading": "तुम्हारी 3 पसंदीदा चीज़ें",
    "auth_goal_label": "मेरा लक्ष्य",
    "auth_hobby_label": "मेरा शौक",
    "auth_fav_label": "मेरी पसंदीदा चीज़",
    "auth_password_label": "पासवर्ड",
    "auth_password_hint": "कम से कम 6 अक्षर — ऐसा चुनो जो "
                          "याद रहे।",
    "auth_new_password_label": "नया पासवर्ड",
    "auth_signup_btn": "मेरा खाता बनाओ",
    "auth_forgot_line": "पासवर्ड भूल गए? कोई एक पसंदीदा चीज़ "
                        "तुम्हें लॉग इन करा देगी",
    "auth_welcome_back": "फिर से स्वागत है",
    "auth_have_account": "पहले से खाता है? लॉग इन करो",
    "auth_new_here": "यहाँ नए हो? अपना खाता बनाओ",
    "auth_login_btn": "लॉग इन",
    "auth_login_fav_link": "पासवर्ड भूल गए? पसंदीदा चीज़ से "
                           "लॉग इन करो",
    "auth_fav_field_label": "तुम्हारी 3 पसंदीदा चीज़ों में से "
                            "कोई एक",
    "auth_fav_login_btn": "लॉग इन करो और नया पासवर्ड बनाओ",
    "auth_err_fill_all": "कृपया हर खाना भरो — नाम, कक्षा, बोर्ड, "
                         "तीनों पसंदीदा चीज़ें और पासवर्ड।",
    "auth_err_class": "कक्षा 6 से 12 के बीच होनी चाहिए — ऐसे "
                      "लिखो जैसे 8 या Class 8।",
    "auth_err_password_short": "पासवर्ड कम से कम 6 अक्षरों का हो "
                               "— ऐसा चुनो जो याद रहे।",
    "auth_err_name_taken": "यह नाम पहले से दर्ज है। अपने नाम में "
                           "कुछ जोड़कर उसे अपना बनाओ — जैसे "
                           "Aarav S. — और फिर कोशिश करो।",
    "auth_err_login": "नाम या पासवर्ड मेल नहीं खाया। जाँचकर फिर "
                      "कोशिश करो।",
    "auth_err_fav": "यह तुम्हारी 3 पसंदीदा चीज़ों में से किसी से "
                    "मेल नहीं खाता। कोई और, बिल्कुल वैसी ही "
                    "लिखकर देखो जैसी लिखी थी।",
    "auth_err_lockout": "बहुत कोशिशें हो गईं — थोड़ी देर रुककर "
                        "फिर कोशिश करो।",
    "auth_err_fav_short": "हर पसंदीदा चीज़ कम से कम 3 अक्षरों "
                          "की हो — पूरा शब्द लिखो, जैसे Cricket "
                          "या Pizza।",
}

_BN_W10 = {
    "nav_logout": "লগ আউট",
    "auth_name_label": "তোমার নাম",
    "auth_name_placeholder": "তোমার নাম লেখো",
    "auth_class_label": "শ্রেণি",
    "auth_class_placeholder": "তোমার শ্রেণি লেখো (4 থেকে 12)",
    "auth_board_label": "বোর্ড",
    "auth_board_placeholder": "তোমার বোর্ড লেখো (CBSE, ICSE...)",
    "auth_fav_heading": "তোমার 3টি প্রিয় জিনিস",
    "auth_goal_label": "আমার লক্ষ্য",
    "auth_hobby_label": "আমার শখ",
    "auth_fav_label": "আমার প্রিয় জিনিস",
    "auth_password_label": "পাসওয়ার্ড",
    "auth_password_hint": "অন্তত 6 অক্ষর — এমন একটি বেছে "
                          "নাও যা মনে থাকবে।",
    "auth_new_password_label": "নতুন পাসওয়ার্ড",
    "auth_signup_btn": "আমার অ্যাকাউন্ট তৈরি করো",
    "auth_forgot_line": "পাসওয়ার্ড ভুলে গেছো? যেকোনো একটি প্রিয় "
                        "জিনিস দিয়েই লগ ইন হয়ে যাবে",
    "auth_welcome_back": "আবার স্বাগতম",
    "auth_have_account": "আগে থেকেই অ্যাকাউন্ট আছে? লগ ইন করো",
    "auth_new_here": "এখানে নতুন? তোমার অ্যাকাউন্ট তৈরি করো",
    "auth_login_btn": "লগ ইন",
    "auth_login_fav_link": "পাসওয়ার্ড ভুলে গেছো? প্রিয় জিনিস "
                           "দিয়ে লগ ইন করো",
    "auth_fav_field_label": "তোমার 3টি প্রিয় জিনিসের যেকোনো একটি",
    "auth_fav_login_btn": "লগ ইন করো ও নতুন পাসওয়ার্ড বসাও",
    "auth_err_fill_all": "অনুগ্রহ করে প্রতিটি ঘর পূরণ করো — নাম, "
                         "শ্রেণি, বোর্ড, 3টি প্রিয় জিনিসই এবং "
                         "পাসওয়ার্ড।",
    "auth_err_class": "শ্রেণি 6 থেকে 12-এর মধ্যে হতে হবে — "
                      "এভাবে লেখো যেমন 8 বা Class 8।",
    "auth_err_password_short": "পাসওয়ার্ড অন্তত 6 অক্ষরের হতে "
                               "হবে — এমন একটি বেছে নাও যা মনে "
                               "থাকবে।",
    "auth_err_name_taken": "এই নামটি আগেই নথিভুক্ত আছে। তোমার "
                           "নামের সঙ্গে কিছু যোগ করে সেটাকে "
                           "তোমার নিজের করে নাও — যেমন Aarav S. "
                           "— তারপর আবার চেষ্টা করো।",
    "auth_err_login": "নাম বা পাসওয়ার্ড মেলেনি। যাচাই করে আবার "
                      "চেষ্টা করো।",
    "auth_err_fav": "এটি তোমার 3টি প্রিয় জিনিসের কোনোটির সঙ্গে "
                    "মিলছে না। অন্যটি, ঠিক যেমন লিখেছিলে "
                    "তেমনভাবেই লিখে দেখো।",
    "auth_err_lockout": "অনেকবার চেষ্টা হয়ে গেছে — একটু অপেক্ষা "
                        "করে আবার চেষ্টা করো।",
    "auth_err_fav_short": "প্রতিটি প্রিয় জিনিস অন্তত 3 অক্ষরের "
                          "হতে হবে — পুরো শব্দটি লেখো, যেমন "
                          "Cricket বা Pizza।",
}

_MR_W10 = {
    "nav_logout": "लॉग आउट",
    "auth_name_label": "तुमचे नाव",
    "auth_name_placeholder": "तुमचे नाव लिहा",
    "auth_class_label": "इयत्ता",
    "auth_class_placeholder": "तुमची इयत्ता लिहा (4 ते 12)",
    "auth_board_label": "बोर्ड",
    "auth_board_placeholder": "तुमचे बोर्ड लिहा (CBSE, ICSE...)",
    "auth_fav_heading": "तुमच्या 3 आवडत्या गोष्टी",
    "auth_goal_label": "माझे ध्येय",
    "auth_hobby_label": "माझा छंद",
    "auth_fav_label": "माझी आवडती गोष्ट",
    "auth_password_label": "पासवर्ड",
    "auth_password_hint": "किमान 6 अक्षरे — लक्षात राहील "
                          "असा निवडा.",
    "auth_new_password_label": "नवीन पासवर्ड",
    "auth_signup_btn": "माझे खाते तयार करा",
    "auth_forgot_line": "पासवर्ड विसरलात? कोणतीही एक आवडती गोष्ट "
                        "तुम्हाला लॉग इन करेल",
    "auth_welcome_back": "पुन्हा स्वागत आहे",
    "auth_have_account": "आधीपासून खाते आहे? लॉग इन करा",
    "auth_new_here": "इथे नवीन आहात? तुमचे खाते तयार करा",
    "auth_login_btn": "लॉग इन",
    "auth_login_fav_link": "पासवर्ड विसरलात? आवडत्या गोष्टीने "
                           "लॉग इन करा",
    "auth_fav_field_label": "तुमच्या 3 आवडत्या गोष्टींपैकी "
                            "कोणतीही एक",
    "auth_fav_login_btn": "लॉग इन करा आणि नवीन पासवर्ड ठेवा",
    "auth_err_fill_all": "कृपया प्रत्येक रकाना भरा — नाव, "
                         "इयत्ता, बोर्ड, तिन्ही आवडत्या गोष्टी "
                         "आणि पासवर्ड.",
    "auth_err_class": "इयत्ता 6 ते 12 च्या दरम्यान हवी — अशी "
                      "लिहा जसे 8 किंवा Class 8.",
    "auth_err_password_short": "पासवर्ड किमान 6 अक्षरांचा हवा "
                               "— लक्षात राहील असा निवडा.",
    "auth_err_name_taken": "हे नाव आधीच नोंदवलेले आहे. तुमच्या "
                           "नावात काही जोडून ते तुमचे स्वतःचे "
                           "करा — जसे Aarav S. — आणि पुन्हा "
                           "प्रयत्न करा.",
    "auth_err_login": "नाव किंवा पासवर्ड जुळला नाही. तपासून "
                      "पुन्हा प्रयत्न करा.",
    "auth_err_fav": "हे तुमच्या 3 आवडत्या गोष्टींपैकी कोणत्याही "
                    "गोष्टीशी जुळत नाही. दुसरी गोष्ट, जशी "
                    "लिहिली होती तशीच लिहून पहा.",
    "auth_err_lockout": "खूप प्रयत्न झाले — थोडा वेळ थांबून "
                        "पुन्हा प्रयत्न करा.",
    "auth_err_fav_short": "प्रत्येक आवडती गोष्ट किमान 3 "
                          "अक्षरांची हवी — पूर्ण शब्द लिहा, जसे "
                          "Cricket किंवा Pizza.",
}

_TA_W10 = {
    "nav_logout": "வெளியேறு",
    "auth_name_label": "உங்கள் பெயர்",
    "auth_name_placeholder": "உங்கள் பெயரை எழுதுங்கள்",
    "auth_class_label": "வகுப்பு",
    "auth_class_placeholder": "உங்கள் வகுப்பை எழுதுங்கள் (4 முதல் 12)",
    "auth_board_label": "வாரியம்",
    "auth_board_placeholder": "உங்கள் வாரியத்தை எழுதுங்கள் (CBSE, ICSE...)",
    "auth_fav_heading": "உங்களுக்குப் பிடித்த 3 விஷயங்கள்",
    "auth_goal_label": "என் இலக்கு",
    "auth_hobby_label": "என் பொழுதுபோக்கு",
    "auth_fav_label": "எனக்கு மிகவும் பிடித்தது",
    "auth_password_label": "கடவுச்சொல்",
    "auth_password_hint": "குறைந்தது 6 எழுத்துகள் — "
                          "நினைவில் இருக்கும் ஒன்றைத் "
                          "தேர்ந்தெடுங்கள்.",
    "auth_new_password_label": "புதிய கடவுச்சொல்",
    "auth_signup_btn": "என் கணக்கை உருவாக்கு",
    "auth_forgot_line": "கடவுச்சொல் மறந்துவிட்டதா? ஏதேனும் "
                        "ஒரு பிடித்த விஷயம் உங்களை உள்நுழைய "
                        "வைக்கும்",
    "auth_welcome_back": "மீண்டும் வருக",
    "auth_have_account": "ஏற்கனவே கணக்கு உள்ளதா? உள்நுழையுங்கள்",
    "auth_new_here": "இங்கு புதியவரா? உங்கள் கணக்கை உருவாக்குங்கள்",
    "auth_login_btn": "உள்நுழை",
    "auth_login_fav_link": "கடவுச்சொல் மறந்துவிட்டதா? பிடித்த "
                           "விஷயத்தால் உள்நுழையுங்கள்",
    "auth_fav_field_label": "உங்களுக்குப் பிடித்த 3 விஷயங்களில் "
                            "ஏதேனும் ஒன்று",
    "auth_fav_login_btn": "உள்நுழைந்து புதிய கடவுச்சொல் "
                          "அமைக்கவும்",
    "auth_err_fill_all": "ஒவ்வொரு புலத்தையும் நிரப்புங்கள் — "
                         "பெயர், வகுப்பு, வாரியம், பிடித்த "
                         "3 விஷயங்களும் மற்றும் கடவுச்சொல்.",
    "auth_err_class": "வகுப்பு 6 முதல் 12 வரை இருக்க வேண்டும் "
                      "— 8 அல்லது Class 8 என எழுதுங்கள்.",
    "auth_err_password_short": "கடவுச்சொல் குறைந்தது 6 "
                               "எழுத்துகள் இருக்க வேண்டும் — "
                               "நினைவில் இருக்கும் ஒன்றைத் "
                               "தேர்ந்தெடுங்கள்.",
    "auth_err_name_taken": "இந்தப் பெயர் ஏற்கனவே பதிவு "
                           "செய்யப்பட்டுள்ளது. Aarav S. போல "
                           "உங்கள் பெயருடன் ஏதாவது சேர்த்து "
                           "அதை உங்களுடையதாக்கி மீண்டும் "
                           "முயற்சிக்கவும்.",
    "auth_err_login": "பெயர் அல்லது கடவுச்சொல் பொருந்தவில்லை. "
                      "சரிபார்த்து மீண்டும் முயற்சிக்கவும்.",
    "auth_err_fav": "இது உங்களுக்குப் பிடித்த 3 விஷயங்களில் "
                    "எதுவும் பொருந்தவில்லை. மற்றொன்றை, "
                    "எழுதியது போலவே எழுதி முயற்சிக்கவும்.",
    "auth_err_lockout": "பல முயற்சிகள் ஆகிவிட்டன — சிறிது "
                        "காத்திருந்து மீண்டும் முயற்சிக்கவும்.",
    "auth_err_fav_short": "ஒவ்வொரு பிடித்த விஷயமும் குறைந்தது "
                          "3 எழுத்துகள் இருக்க வேண்டும் — "
                          "Cricket அல்லது Pizza போல முழு "
                          "வார்த்தையை எழுதுங்கள்.",
}

_TE_W10 = {
    "nav_logout": "లాగ్ అవుట్",
    "auth_name_label": "మీ పేరు",
    "auth_name_placeholder": "మీ పేరు రాయండి",
    "auth_class_label": "తరగతి",
    "auth_class_placeholder": "మీ తరగతి రాయండి (4 నుండి 12)",
    "auth_board_label": "బోర్డు",
    "auth_board_placeholder": "మీ బోర్డు రాయండి (CBSE, ICSE...)",
    "auth_fav_heading": "మీకు ఇష్టమైన 3 విషయాలు",
    "auth_goal_label": "నా లక్ష్యం",
    "auth_hobby_label": "నా అభిరుచి",
    "auth_fav_label": "నాకు అత్యంత ఇష్టమైనది",
    "auth_password_label": "పాస్‌వర్డ్",
    "auth_password_hint": "కనీసం 6 అక్షరాలు — గుర్తుండే "
                          "దాన్ని ఎంచుకోండి.",
    "auth_new_password_label": "కొత్త పాస్‌వర్డ్",
    "auth_signup_btn": "నా ఖాతాను సృష్టించు",
    "auth_forgot_line": "పాస్‌వర్డ్ మర్చిపోయారా? ఏదైనా ఒక "
                        "ఇష్టమైన విషయం మిమ్మల్ని లాగిన్ చేస్తుంది",
    "auth_welcome_back": "మళ్లీ స్వాగతం",
    "auth_have_account": "ఇప్పటికే ఖాతా ఉందా? లాగిన్ చేయండి",
    "auth_new_here": "ఇక్కడ కొత్తవారా? మీ ఖాతాను సృష్టించండి",
    "auth_login_btn": "లాగిన్",
    "auth_login_fav_link": "పాస్‌వర్డ్ మర్చిపోయారా? ఇష్టమైన "
                           "విషయంతో లాగిన్ చేయండి",
    "auth_fav_field_label": "మీకు ఇష్టమైన 3 విషయాలలో ఏదైనా ఒకటి",
    "auth_fav_login_btn": "లాగిన్ చేసి కొత్త పాస్‌వర్డ్ పెట్టండి",
    "auth_err_fill_all": "ప్రతి ఫీల్డ్ నింపండి — పేరు, తరగతి, "
                         "బోర్డు, ఇష్టమైన 3 విషయాలు మరియు "
                         "పాస్‌వర్డ్.",
    "auth_err_class": "తరగతి 6 నుండి 12 మధ్య ఉండాలి — 8 లేదా "
                      "Class 8 అని రాయండి.",
    "auth_err_password_short": "పాస్‌వర్డ్ కనీసం 6 అక్షరాలు "
                               "ఉండాలి — గుర్తుండే దాన్ని "
                               "ఎంచుకోండి.",
    "auth_err_name_taken": "ఈ పేరు ఇప్పటికే నమోదైంది. Aarav S. "
                           "లాగా మీ పేరుకు ఏదైనా జోడించి దాన్ని "
                           "మీ స్వంతం చేసుకుని మళ్లీ "
                           "ప్రయత్నించండి.",
    "auth_err_login": "పేరు లేదా పాస్‌వర్డ్ సరిపోలలేదు. "
                      "సరిచూసి మళ్లీ ప్రయత్నించండి.",
    "auth_err_fav": "ఇది మీకు ఇష్టమైన 3 విషయాలలో దేనితోనూ "
                    "సరిపోలలేదు. మరొకటి, రాసినట్లుగానే రాసి "
                    "ప్రయత్నించండి.",
    "auth_err_lockout": "చాలా ప్రయత్నాలు అయ్యాయి — కొంచెం "
                        "ఆగి మళ్లీ ప్రయత్నించండి.",
    "auth_err_fav_short": "ప్రతి ఇష్టమైన విషయం కనీసం 3 అక్షరాలు "
                          "ఉండాలి — Cricket లేదా Pizza లాగా "
                          "పూర్తి పదం రాయండి.",
}

STRINGS["en"].update(_EN_W10)
STRINGS["hi"].update(_HI_W10)
STRINGS["bn"].update(_BN_W10)
STRINGS["mr"].update(_MR_W10)
STRINGS["ta"].update(_TA_W10)
STRINGS["te"].update(_TE_W10)

# --- Wave 11 additions: multiple chats (Brave-style all-chats view) -------
# Suraj's approved design (from his own Brave screenshot): the
# chat top bar loses the name–class pill and gains a plain "+" at
# the far right; tapping it opens the all-chats view — a chats
# count chip, a "Search your chats" bar that really filters, the
# chats as a 2-column grid of preview cards (mini logo + title +
# ✕ + a preview body), a big blue "+" button bottom-centre for a
# new chat, and a ⋮ menu holding "Close all chats". Chats belong
# to the signed-in account (server-side, see chats.py). Every key
# exists in all 6 languages.
_EN_W11 = {
    "chats_heading": "Your chats",
    "chats_search_placeholder": "Search your chats",
    "chats_new": "New chat",
    "chats_new_label": "New chat",
    "chats_open_label": "All chats",
    "chats_count_label": "{count} chats",
    "chats_open_now": "Open now",
    "chats_answer_snippet": "Ganitra's answer",
    "chats_no_results": "No chat matches your search.",
    "chats_none_yet": "No chats yet — tap + to start your first chat!",
    "chats_close_one_label": "Close this chat",
    "chats_delete_confirm": "Delete this chat? Its questions and "
                            "answers will be gone.",
    "chats_close_all": "Close all chats",
    "chats_close_all_confirm": "Close ALL your chats? Every chat's "
                               "questions and answers will be gone.",
    "chats_menu_label": "More options",
    "chats_view_label": "Grid or list view",
    "file_btn": "📎 Choose a file",
    "js_chats_saved_note": "Chats are saved to your account.",
}

_HI_W11 = {
    "chats_heading": "तुम्हारी चैट्स",
    "chats_search_placeholder": "अपनी चैट खोजो",
    "chats_new": "नई चैट",
    "chats_new_label": "नई चैट",
    "chats_open_label": "सारी चैट्स",
    "chats_count_label": "{count} चैट्स",
    "chats_open_now": "अभी खुली है",
    "chats_answer_snippet": "Ganitra का जवाब",
    "chats_no_results": "तुम्हारी खोज से कोई चैट नहीं मिली।",
    "chats_none_yet": "अभी कोई चैट नहीं — + दबाकर अपनी पहली चैट "
                      "शुरू करो!",
    "chats_close_one_label": "यह चैट बंद करो",
    "chats_delete_confirm": "यह चैट हटा दें? इसके सवाल और जवाब "
                            "चले जाएँगे।",
    "chats_close_all": "सारी चैट्स बंद करो",
    "chats_close_all_confirm": "तुम्हारी सारी चैट्स बंद कर दें? "
                               "हर चैट के सवाल-जवाब चले जाएँगे।",
    "chats_menu_label": "और विकल्प",
    "chats_view_label": "ग्रिड या सूची दृश्य",
    "file_btn": "📎 फ़ाइल चुनो",
    "js_chats_saved_note": "चैट्स तुम्हारे खाते में सहेजी जाती हैं।",
}

_BN_W11 = {
    "chats_heading": "তোমার চ্যাটগুলো",
    "chats_search_placeholder": "তোমার চ্যাট খোঁজো",
    "chats_new": "নতুন চ্যাট",
    "chats_new_label": "নতুন চ্যাট",
    "chats_open_label": "সব চ্যাট",
    "chats_count_label": "{count}টি চ্যাট",
    "chats_open_now": "এখন খোলা আছে",
    "chats_answer_snippet": "Ganitra-র উত্তর",
    "chats_no_results": "তোমার খোঁজের সঙ্গে কোনো চ্যাট মেলেনি।",
    "chats_none_yet": "এখনো কোনো চ্যাট নেই — + চেপে তোমার প্রথম "
                      "চ্যাট শুরু করো!",
    "chats_close_one_label": "এই চ্যাটটি বন্ধ করো",
    "chats_delete_confirm": "এই চ্যাটটি মুছে ফেলবে? এর প্রশ্ন ও "
                            "উত্তর চলে যাবে।",
    "chats_close_all": "সব চ্যাট বন্ধ করো",
    "chats_close_all_confirm": "তোমার সব চ্যাট বন্ধ করবে? প্রতিটি "
                               "চ্যাটের প্রশ্ন ও উত্তর চলে যাবে।",
    "chats_menu_label": "আরও বিকল্প",
    "chats_view_label": "গ্রিড বা তালিকা দৃশ্য",
    "file_btn": "📎 ফাইল বেছে নাও",
    "js_chats_saved_note": "চ্যাটগুলো তোমার অ্যাকাউন্টে সংরক্ষিত হয়।",
}

_MR_W11 = {
    "chats_heading": "तुमच्या चॅट्स",
    "chats_search_placeholder": "तुमच्या चॅट्स शोधा",
    "chats_new": "नवीन चॅट",
    "chats_new_label": "नवीन चॅट",
    "chats_open_label": "सर्व चॅट्स",
    "chats_count_label": "{count} चॅट्स",
    "chats_open_now": "आता उघडी आहे",
    "chats_answer_snippet": "Ganitra चे उत्तर",
    "chats_no_results": "तुमच्या शोधाशी कोणतीही चॅट जुळली नाही.",
    "chats_none_yet": "अजून एकही चॅट नाही — + दाबून तुमची पहिली "
                      "चॅट सुरू करा!",
    "chats_close_one_label": "ही चॅट बंद करा",
    "chats_delete_confirm": "ही चॅट हटवायची? तिचे प्रश्न आणि "
                            "उत्तरे जातील.",
    "chats_close_all": "सर्व चॅट्स बंद करा",
    "chats_close_all_confirm": "तुमच्या सर्व चॅट्स बंद करायच्या? "
                               "प्रत्येक चॅटचे प्रश्न-उत्तरे जातील.",
    "chats_menu_label": "अधिक पर्याय",
    "chats_view_label": "ग्रिड किंवा यादी दृश्य",
    "file_btn": "📎 फाइल निवडा",
    "js_chats_saved_note": "चॅट्स तुमच्या खात्यात जतन होतात.",
}

_TA_W11 = {
    "chats_heading": "உங்கள் அரட்டைகள்",
    "chats_search_placeholder": "உங்கள் அரட்டைகளைத் தேடுங்கள்",
    "chats_new": "புதிய அரட்டை",
    "chats_new_label": "புதிய அரட்டை",
    "chats_open_label": "எல்லா அரட்டைகளும்",
    "chats_count_label": "{count} அரட்டைகள்",
    "chats_open_now": "இப்போது திறந்துள்ளது",
    "chats_answer_snippet": "Ganitra-வின் பதில்",
    "chats_no_results": "உங்கள் தேடலுடன் எந்த அரட்டையும் "
                        "பொருந்தவில்லை.",
    "chats_none_yet": "இன்னும் அரட்டைகள் இல்லை — + ஐத் தட்டி "
                      "உங்கள் முதல் அரட்டையைத் தொடங்குங்கள்!",
    "chats_close_one_label": "இந்த அரட்டையை மூடு",
    "chats_delete_confirm": "இந்த அரட்டையை நீக்கவா? அதன் "
                            "கேள்விகளும் பதில்களும் போய்விடும்.",
    "chats_close_all": "எல்லா அரட்டைகளையும் மூடு",
    "chats_close_all_confirm": "உங்கள் எல்லா அரட்டைகளையும் "
                               "மூடவா? ஒவ்வொரு அரட்டையின் "
                               "கேள்விகளும் பதில்களும் போய்விடும்.",
    "chats_menu_label": "மேலும் விருப்பங்கள்",
    "chats_view_label": "கட்டம் அல்லது பட்டியல் காட்சி",
    "file_btn": "📎 கோப்பைத் தேர்ந்தெடு",
    "js_chats_saved_note": "அரட்டைகள் உங்கள் கணக்கில் "
                           "சேமிக்கப்படுகின்றன.",
}

_TE_W11 = {
    "chats_heading": "మీ చాట్‌లు",
    "chats_search_placeholder": "మీ చాట్‌లను వెతకండి",
    "chats_new": "కొత్త చాట్",
    "chats_new_label": "కొత్త చాట్",
    "chats_open_label": "అన్ని చాట్‌లు",
    "chats_count_label": "{count} చాట్‌లు",
    "chats_open_now": "ఇప్పుడు తెరిచి ఉంది",
    "chats_answer_snippet": "Ganitra సమాధానం",
    "chats_no_results": "మీ శోధనకు ఏ చాట్ సరిపోలలేదు.",
    "chats_none_yet": "ఇంకా చాట్‌లు లేవు — + నొక్కి మీ మొదటి "
                      "చాట్‌ను ప్రారంభించండి!",
    "chats_close_one_label": "ఈ చాట్‌ను మూసివేయి",
    "chats_delete_confirm": "ఈ చాట్‌ను తొలగించాలా? దాని "
                            "ప్రశ్నలు, సమాధానాలు పోతాయి.",
    "chats_close_all": "అన్ని చాట్‌లను మూసివేయి",
    "chats_close_all_confirm": "మీ అన్ని చాట్‌లను మూసివేయాలా? "
                               "ప్రతి చాట్ ప్రశ్నలు, సమాధానాలు "
                               "పోతాయి.",
    "chats_menu_label": "మరిన్ని ఎంపికలు",
    "chats_view_label": "గ్రిడ్ లేదా జాబితా వీక్షణ",
    "file_btn": "📎 ఫైల్‌ను ఎంచుకోండి",
    "js_chats_saved_note": "చాట్‌లు మీ ఖాతాలో సేవ్ అవుతాయి.",
}

STRINGS["en"].update(_EN_W11)
STRINGS["hi"].update(_HI_W11)
STRINGS["bn"].update(_BN_W11)
STRINGS["mr"].update(_MR_W11)
STRINGS["ta"].update(_TA_W11)
STRINGS["te"].update(_TE_W11)

# --- Wave 12 additions: menu-inside package + My Account + methods --------
# Suraj's approved full-page menu (LinkedIn-style): the profile block
# links to the new My Account page, where the student can change
# EVERYTHING (name, class, board, the 3 favourite things, password)
# and add his own photo. Log out lives ONLY on that page. The menu
# also carries the real stats lines ("{n} questions solved",
# "{n} chats") filled from /account/stats.json. The mm_* keys label
# the Wave-12 multi-method chips on chat bubbles and the answer
# page. Every key exists in all 6 languages.
_EN_W12 = {
    "acct_heading": "My Account",
    "acct_student_line": "Class {class} Student",
    "acct_stats_questions": "{count} questions solved",
    "acct_stats_chats": "{count} chats",
    "acct_verified_line": "Ganitra Maths student",
    "acct_questions_word": "questions solved",
    "acct_chats_word": "chats",
    "menu_new_here": "New chat",
    "menu_keep_line": "Keep learning, keep shining",
    "menu_settings": "Settings",
    "menu_language": "Language",
    "menu_copy_style": "Copy Style",
    "menu_your_chats": "Your chats",
    "mm_more": "More methods",
    "mm_more_prefix": "More methods available —",
    "mm_methods_suffix": "more ways to solve this",
    "mm_other_heading": "Other methods:",
    "mm_method_failed": "This method could not be opened. Please try again.",
    "mm_method_label": "Method",
    "mm_method_word": "method",
    "mm_listen": "Listen",
    "mm_suno": "Listen",
    "mm_teach_btn": "Teach me",
    "mm_teacher_mode": "Teacher mode",
    "mm_solve_btn": "Solve",
    "mm_solution_label": "Solution",
    "mm_steps_word": "steps",
    "field_name": "Name",
    "field_class": "Class",
    "field_board": "Board",
    "field_goal": "Goal",
    "field_hobby": "Hobby",
    "field_favourite": "Favourite",
    "field_password": "Password",
    "field_old_password": "Old password",
    "field_new_password": "New password",
    "acct_edit_btn": "Edit",
    "acct_save_btn": "Save changes",
    "acct_change_btn": "Change",
    "acct_change_photo": "Change photo",
    "acct_upload_photo": "Upload photo",
    "acct_remove_photo": "Remove photo",
    "acct_saved_note": "Saved ✓",
    "acct_current_password_label": "Current password",
    "acct_photo_hint": "PNG or JPG, up to 2 MB",
    "acct_err_required": "Please fill this in.",
    "acct_err_photo_type": "Please choose a PNG or JPG photo.",
    "acct_err_photo_size": "That photo is too big — please pick "
                           "one under 2 MB.",
    "acct_err_password_wrong": "That password did not match. "
                               "Please check and try again.",
    "acct_err_old_password": "Please type your current password "
                             "first.",
}

_HI_W12 = {
    "acct_heading": "मेरा खाता",
    "acct_student_line": "कक्षा {class} का छात्र",
    "acct_stats_questions": "{count} सवाल हल किए",
    "acct_stats_chats": "{count} चैट्स",
    "acct_verified_line": "Ganitra Maths का छात्र",
    "acct_questions_word": "सवाल हल किए",
    "acct_chats_word": "चैट्स",
    "menu_new_here": "नई चैट",
    "menu_keep_line": "पढ़ते रहो, चमकते रहो",
    "menu_settings": "सेटिंग्स",
    "menu_language": "भाषा",
    "menu_copy_style": "कॉपी स्टाइल",
    "menu_your_chats": "तुम्हारी चैट्स",
    "mm_more": "और तरीक़े",
    "mm_more_prefix": "और तरीक़े उपलब्ध हैं —",
    "mm_methods_suffix": "इसे हल करने के और तरीक़े",
    "mm_other_heading": "दूसरे तरीक़े:",
    "mm_method_failed": "यह तरीक़ा अभी नहीं खुल पाया। कृपया फिर से कोशिश करो।",
    "mm_method_label": "तरीक़ा",
    "mm_method_word": "तरीक़ा",
    "mm_listen": "सुनो",
    "mm_suno": "सुनो",
    "mm_teach_btn": "मुझे पढ़ाओ",
    "mm_teacher_mode": "टीचर मोड",
    "mm_solve_btn": "हल करो",
    "mm_solution_label": "हल",
    "mm_steps_word": "कदम",
    "field_name": "नाम",
    "field_class": "कक्षा",
    "field_board": "बोर्ड",
    "field_goal": "मेरा लक्ष्य",
    "field_hobby": "मेरा शौक",
    "field_favourite": "मेरी पसंदीदा चीज़",
    "field_password": "पासवर्ड",
    "field_old_password": "पुराना पासवर्ड",
    "field_new_password": "नया पासवर्ड",
    "acct_edit_btn": "बदलो",
    "acct_save_btn": "बदलाव सहेजो",
    "acct_change_btn": "बदलो",
    "acct_change_photo": "फ़ोटो बदलो",
    "acct_upload_photo": "फ़ोटो लगाओ",
    "acct_remove_photo": "फ़ोटो हटाओ",
    "acct_saved_note": "सहेजा गया ✓",
    "acct_current_password_label": "मौजूदा पासवर्ड",
    "acct_photo_hint": "PNG या JPG, 2 MB तक",
    "acct_err_required": "कृपया यह भर दो।",
    "acct_err_photo_type": "कृपया PNG या JPG फ़ोटो चुनो।",
    "acct_err_photo_size": "यह फ़ोटो बहुत बड़ी है — 2 MB से छोटी "
                           "फ़ोटो चुनो।",
    "acct_err_password_wrong": "यह पासवर्ड मेल नहीं खाया। जाँचकर "
                               "फिर कोशिश करो।",
    "acct_err_old_password": "पहले अपना मौजूदा पासवर्ड लिखो।",
}

_BN_W12 = {
    "acct_heading": "আমার অ্যাকাউন্ট",
    "acct_student_line": "{class} শ্রেণির ছাত্র",
    "acct_stats_questions": "{count}টি প্রশ্ন সমাধান হয়েছে",
    "acct_stats_chats": "{count}টি চ্যাট",
    "acct_verified_line": "Ganitra Maths-এর ছাত্র",
    "acct_questions_word": "প্রশ্ন সমাধান হয়েছে",
    "acct_chats_word": "চ্যাট",
    "menu_new_here": "নতুন চ্যাট",
    "menu_keep_line": "শিখতে থাকো, উজ্জ্বল হতে থাকো",
    "menu_settings": "সেটিংস",
    "menu_language": "ভাষা",
    "menu_copy_style": "কপি স্টাইল",
    "menu_your_chats": "তোমার চ্যাটগুলো",
    "mm_more": "আরও পদ্ধতি",
    "mm_more_prefix": "আরও পদ্ধতি আছে —",
    "mm_methods_suffix": "এটি সমাধানের আরও উপায়",
    "mm_other_heading": "অন্যান্য পদ্ধতি:",
    "mm_method_failed": "এই পদ্ধতিটি এখন খোলা যায়নি। অনুগ্রহ করে আবার চেষ্টা করো।",
    "mm_method_label": "পদ্ধতি",
    "mm_method_word": "পদ্ধতি",
    "mm_listen": "শোনো",
    "mm_suno": "শোনো",
    "mm_teach_btn": "আমাকে শেখাও",
    "mm_teacher_mode": "শিক্ষক মোড",
    "mm_solve_btn": "সমাধান করো",
    "mm_solution_label": "সমাধান",
    "mm_steps_word": "ধাপ",
    "field_name": "নাম",
    "field_class": "শ্রেণি",
    "field_board": "বোর্ড",
    "field_goal": "আমার লক্ষ্য",
    "field_hobby": "আমার শখ",
    "field_favourite": "আমার প্রিয় জিনিস",
    "field_password": "পাসওয়ার্ড",
    "field_old_password": "পুরোনো পাসওয়ার্ড",
    "field_new_password": "নতুন পাসওয়ার্ড",
    "acct_edit_btn": "বদলাও",
    "acct_save_btn": "পরিবর্তন সংরক্ষণ করো",
    "acct_change_btn": "বদলাও",
    "acct_change_photo": "ছবি বদলাও",
    "acct_upload_photo": "ছবি দাও",
    "acct_remove_photo": "ছবি সরাও",
    "acct_saved_note": "সংরক্ষিত হয়েছে ✓",
    "acct_current_password_label": "বর্তমান পাসওয়ার্ড",
    "acct_photo_hint": "PNG বা JPG, 2 MB পর্যন্ত",
    "acct_err_required": "অনুগ্রহ করে এটি পূরণ করো।",
    "acct_err_photo_type": "অনুগ্রহ করে PNG বা JPG ছবি বেছে নাও।",
    "acct_err_photo_size": "এই ছবিটি খুব বড় — 2 MB-এর ছোট ছবি "
                           "বেছে নাও।",
    "acct_err_password_wrong": "পাসওয়ার্ডটি মেলেনি। যাচাই করে "
                               "আবার চেষ্টা করো।",
    "acct_err_old_password": "আগে তোমার বর্তমান পাসওয়ার্ড লেখো।",
}

_MR_W12 = {
    "acct_heading": "माझे खाते",
    "acct_student_line": "इयत्ता {class} चा विद्यार्थी",
    "acct_stats_questions": "{count} प्रश्न सोडवले",
    "acct_stats_chats": "{count} चॅट्स",
    "acct_verified_line": "Ganitra Maths चा विद्यार्थी",
    "acct_questions_word": "प्रश्न सोडवले",
    "acct_chats_word": "चॅट्स",
    "menu_new_here": "नवीन चॅट",
    "menu_keep_line": "शिकत राहा, चमकत राहा",
    "menu_settings": "सेटिंग्ज",
    "menu_language": "भाषा",
    "menu_copy_style": "कॉपी स्टाइल",
    "menu_your_chats": "तुमच्या चॅट्स",
    "mm_more": "आणखी पद्धती",
    "mm_more_prefix": "आणखी पद्धती उपलब्ध आहेत —",
    "mm_methods_suffix": "हे सोडवण्याचे आणखी मार्ग",
    "mm_other_heading": "इतर पद्धती:",
    "mm_method_failed": "ही पद्धत आत्ता उघडता आली नाही. कृपया पुन्हा प्रयत्न करा.",
    "mm_method_label": "पद्धत",
    "mm_method_word": "पद्धत",
    "mm_listen": "ऐका",
    "mm_suno": "ऐका",
    "mm_teach_btn": "मला शिकवा",
    "mm_teacher_mode": "शिक्षक मोड",
    "mm_solve_btn": "सोडवा",
    "mm_solution_label": "उत्तर",
    "mm_steps_word": "पायऱ्या",
    "field_name": "नाव",
    "field_class": "इयत्ता",
    "field_board": "बोर्ड",
    "field_goal": "माझे ध्येय",
    "field_hobby": "माझा छंद",
    "field_favourite": "माझी आवडती गोष्ट",
    "field_password": "पासवर्ड",
    "field_old_password": "जुना पासवर्ड",
    "field_new_password": "नवीन पासवर्ड",
    "acct_edit_btn": "बदला",
    "acct_save_btn": "बदल जतन करा",
    "acct_change_btn": "बदला",
    "acct_change_photo": "फोटो बदला",
    "acct_upload_photo": "फोटो लावा",
    "acct_remove_photo": "फोटो काढा",
    "acct_saved_note": "जतन झाले ✓",
    "acct_current_password_label": "सध्याचा पासवर्ड",
    "acct_photo_hint": "PNG किंवा JPG, 2 MB पर्यंत",
    "acct_err_required": "कृपया हे भरा.",
    "acct_err_photo_type": "कृपया PNG किंवा JPG फोटो निवडा.",
    "acct_err_photo_size": "हा फोटो खूप मोठा आहे — 2 MB पेक्षा "
                           "लहान फोटो निवडा.",
    "acct_err_password_wrong": "पासवर्ड जुळला नाही. तपासून "
                               "पुन्हा प्रयत्न करा.",
    "acct_err_old_password": "आधी तुमचा सध्याचा पासवर्ड लिहा.",
}

_TA_W12 = {
    "acct_heading": "என் கணக்கு",
    "acct_student_line": "{class} ஆம் வகுப்பு மாணவன்",
    "acct_stats_questions": "{count} கேள்விகள் தீர்க்கப்பட்டன",
    "acct_stats_chats": "{count} அரட்டைகள்",
    "acct_verified_line": "Ganitra Maths மாணவன்",
    "acct_questions_word": "கேள்விகள் தீர்க்கப்பட்டன",
    "acct_chats_word": "அரட்டைகள்",
    "menu_new_here": "புதிய அரட்டை",
    "menu_keep_line": "கற்றுக்கொண்டே இரு, ஒளிர்ந்துகொண்டே இரு",
    "menu_settings": "அமைப்புகள்",
    "menu_language": "மொழி",
    "menu_copy_style": "நகல் பாணி",
    "menu_your_chats": "உங்கள் அரட்டைகள்",
    "mm_more": "மேலும் முறைகள்",
    "mm_more_prefix": "மேலும் முறைகள் உள்ளன —",
    "mm_methods_suffix": "இதைத் தீர்க்க மேலும் வழிகள்",
    "mm_other_heading": "பிற முறைகள்:",
    "mm_method_failed": "இந்த முறையை இப்போது திறக்க முடியவில்லை. தயவுசெய்து மீண்டும் முயற்சிக்கவும்.",
    "mm_method_label": "முறை",
    "mm_method_word": "முறை",
    "mm_listen": "கேளுங்கள்",
    "mm_suno": "கேளுங்கள்",
    "mm_teach_btn": "எனக்குக் கற்பியுங்கள்",
    "mm_teacher_mode": "ஆசிரியர் முறை",
    "mm_solve_btn": "தீர்வு காண்",
    "mm_solution_label": "தீர்வு",
    "mm_steps_word": "படிகள்",
    "field_name": "பெயர்",
    "field_class": "வகுப்பு",
    "field_board": "வாரியம்",
    "field_goal": "என் இலக்கு",
    "field_hobby": "என் பொழுதுபோக்கு",
    "field_favourite": "எனக்கு மிகவும் பிடித்தது",
    "field_password": "கடவுச்சொல்",
    "field_old_password": "பழைய கடவுச்சொல்",
    "field_new_password": "புதிய கடவுச்சொல்",
    "acct_edit_btn": "திருத்து",
    "acct_save_btn": "மாற்றங்களைச் சேமி",
    "acct_change_btn": "மாற்று",
    "acct_change_photo": "புகைப்படத்தை மாற்று",
    "acct_upload_photo": "புகைப்படம் சேர்",
    "acct_remove_photo": "புகைப்படத்தை நீக்கு",
    "acct_saved_note": "சேமிக்கப்பட்டது ✓",
    "acct_current_password_label": "தற்போதைய கடவுச்சொல்",
    "acct_photo_hint": "PNG அல்லது JPG, 2 MB வரை",
    "acct_err_required": "தயவுசெய்து இதை நிரப்புங்கள்.",
    "acct_err_photo_type": "தயவுசெய்து PNG அல்லது JPG "
                           "புகைப்படத்தைத் தேர்ந்தெடுங்கள்.",
    "acct_err_photo_size": "இந்தப் புகைப்படம் மிகப் பெரியது — "
                           "2 MB க்கும் குறைவான ஒன்றைத் "
                           "தேர்ந்தெடுங்கள்.",
    "acct_err_password_wrong": "கடவுச்சொல் பொருந்தவில்லை. "
                               "சரிபார்த்து மீண்டும் முயற்சிக்கவும்.",
    "acct_err_old_password": "முதலில் உங்கள் தற்போதைய "
                             "கடவுச்சொல்லை எழுதுங்கள்.",
}

_TE_W12 = {
    "acct_heading": "నా ఖాతా",
    "acct_student_line": "{class}వ తరగతి విద్యార్థి",
    "acct_stats_questions": "{count} ప్రశ్నలు పరిష్కరించబడ్డాయి",
    "acct_stats_chats": "{count} చాట్‌లు",
    "acct_verified_line": "Ganitra Maths విద్యార్థి",
    "acct_questions_word": "ప్రశ్నలు పరిష్కరించబడ్డాయి",
    "acct_chats_word": "చాట్‌లు",
    "menu_new_here": "కొత్త చాట్",
    "menu_keep_line": "నేర్చుకుంటూ ఉండండి, మెరుస్తూ ఉండండి",
    "menu_settings": "సెట్టింగ్‌లు",
    "menu_language": "భాష",
    "menu_copy_style": "కాపీ స్టైల్",
    "menu_your_chats": "మీ చాట్‌లు",
    "mm_more": "మరిన్ని పద్ధతులు",
    "mm_more_prefix": "మరిన్ని పద్ధతులు అందుబాటులో ఉన్నాయి —",
    "mm_methods_suffix": "దీన్ని పరిష్కరించే మరిన్ని మార్గాలు",
    "mm_other_heading": "ఇతర పద్ధతులు:",
    "mm_method_failed": "ఈ పద్ధతిని ఇప్పుడు తెరవలేకపోయాము. దయచేసి మళ్లీ ప్రయత్నించండి.",
    "mm_method_label": "పద్ధతి",
    "mm_method_word": "పద్ధతి",
    "mm_listen": "వినండి",
    "mm_suno": "వినండి",
    "mm_teach_btn": "నాకు నేర్పించండి",
    "mm_teacher_mode": "టీచర్ మోడ్",
    "mm_solve_btn": "పరిష్కరించు",
    "mm_solution_label": "పరిష్కారం",
    "mm_steps_word": "దశలు",
    "field_name": "పేరు",
    "field_class": "తరగతి",
    "field_board": "బోర్డు",
    "field_goal": "నా లక్ష్యం",
    "field_hobby": "నా అభిరుచి",
    "field_favourite": "నాకు అత్యంత ఇష్టమైనది",
    "field_password": "పాస్‌వర్డ్",
    "field_old_password": "పాత పాస్‌వర్డ్",
    "field_new_password": "కొత్త పాస్‌వర్డ్",
    "acct_edit_btn": "మార్చు",
    "acct_save_btn": "మార్పులను సేవ్ చేయి",
    "acct_change_btn": "మార్చు",
    "acct_change_photo": "ఫోటో మార్చు",
    "acct_upload_photo": "ఫోటో పెట్టు",
    "acct_remove_photo": "ఫోటో తీసెయ్",
    "acct_saved_note": "సేవ్ అయింది ✓",
    "acct_current_password_label": "ప్రస్తుత పాస్‌వర్డ్",
    "acct_photo_hint": "PNG లేదా JPG, 2 MB వరకు",
    "acct_err_required": "దయచేసి ఇది నింపండి.",
    "acct_err_photo_type": "దయచేసి PNG లేదా JPG ఫోటోను "
                           "ఎంచుకోండి.",
    "acct_err_photo_size": "ఆ ఫోటో చాలా పెద్దది — 2 MB కంటే "
                           "తక్కువది ఎంచుకోండి.",
    "acct_err_password_wrong": "పాస్‌వర్డ్ సరిపోలలేదు. సరిచూసి "
                               "మళ్లీ ప్రయత్నించండి.",
    "acct_err_old_password": "ముందు మీ ప్రస్తుత పాస్‌వర్డ్ "
                             "రాయండి.",
}

STRINGS["en"].update(_EN_W12)
STRINGS["hi"].update(_HI_W12)
STRINGS["bn"].update(_BN_W12)
STRINGS["mr"].update(_MR_W12)
STRINGS["ta"].update(_TA_W12)
STRINGS["te"].update(_TE_W12)


# ---------------------------------------------------------------------------
# Wave 12: "Teach me" — short teacher-style concept lines per topic.
#
# TEACH[lang][key] is a list of 3-5 short lines: what the question
# type is really asking, the key idea/formula in words, one line of
# guidance for the steps above, and a tiny practice line. Lookup
# mirrors explanation_for: "type:op" -> "type" -> "generic".
# Full content exists for en + hi; the other four languages fall
# back to the English lines (same documented fallback style as
# get_strings merging English underneath).
# ---------------------------------------------------------------------------

TEACH = {
    "en": {
        "algebra:equation": [
            "An equation is a balance: both sides must stay equal, "
            "like the two pans of a weighing scale.",
            "Whatever you do to one side, do the same to the other "
            "side — that is the whole secret.",
            "Bring the letter (variable) alone on one side, step by "
            "step, and the number on the other side is your answer.",
            "Quick check: put the answer back into the question — "
            "both sides should come out equal.",
            "Practice: try solving 3x + 4 = 19 the same way.",
        ],
        "algebra": [
            "Algebra is arithmetic with a letter standing in for a "
            "number you do not know yet.",
            "Treat the letter like a hidden number: collect its "
            "terms together and simplify slowly.",
            "Work bracket by bracket, and keep every '=' line "
            "balanced — nothing appears or disappears for free.",
            "Practice: simplify 2(x + 3) + 4x on your own first.",
        ],
        "arithmetic:percentage": [
            "Percent simply means 'out of 100' — 15% is 15 out of "
            "every 100.",
            "To find a percentage of a number, change the percent "
            "into a fraction (15% = 15/100) and multiply.",
            "The unitary way also works: find 1% first, then "
            "multiply by how many percent you need.",
            "Practice: find 20% of 150 using both ways.",
        ],
        "arithmetic": [
            "Arithmetic questions are solved in a fixed order — "
            "BODMAS: Brackets, Orders (powers), Division and "
            "Multiplication, then Addition and Subtraction.",
            "Do one small step at a time and rewrite the whole line "
            "after each step; most mistakes come from rushing.",
            "Equal-priority steps (x and ÷, + and -) are done left "
            "to right.",
            "Practice: work out 6 + 2 x 3 - remembering the order!",
        ],
        "calculus": [
            "Calculus studies change: a derivative measures how "
            "fast something is changing at one exact moment.",
            "For x^n the rule is friendly: bring the power down and "
            "reduce the power by 1 (x^3 becomes 3x^2).",
            "Integration is the reverse journey — it collects "
            "change back into a total, like area under a curve.",
            "Practice: differentiate x^4 using the power rule.",
        ],
        "trigonometry": [
            "Trigonometry links the angles of a triangle with the "
            "lengths of its sides.",
            "Remember SOH-CAH-TOA: sin = Opposite/Hypotenuse, "
            "cos = Adjacent/Hypotenuse, tan = Opposite/Adjacent.",
            "The famous values (0°, 30°, 45°, 60°, 90°) are worth "
            "learning by heart — exams love them.",
            "Practice: write sin, cos and tan for a 3-4-5 triangle.",
        ],
        "geometry": [
            "Geometry questions usually hide in one picture and one "
            "formula — draw the figure first, always.",
            "Write the formula down (area, perimeter, volume) "
            "before putting any numbers in.",
            "Keep the units with the numbers: cm for length, cm² "
            "for area, cm³ for volume.",
            "Practice: find the area of a circle with radius 7.",
        ],
        "statistics": [
            "Statistics turns a list of numbers into a story: its "
            "centre (mean, median, mode) and its spread.",
            "Mean = total of all values ÷ how many values there "
            "are. Median is the middle value after sorting.",
            "For probability: favourable outcomes ÷ total possible "
            "outcomes — count both carefully.",
            "Practice: find the mean and median of 2, 5, 5, 8, 10.",
        ],
        "generic": [
            "Every maths question has a pattern — first ask "
            "yourself: what is given, and what is being asked?",
            "Solve slowly, one honest step at a time, and write "
            "each step down; a written step can be checked, a "
            "rushed one cannot.",
            "When you get an answer, do a 10-second sense check: "
            "is it roughly the size you expected?",
            "Practice: re-solve this same question on paper "
            "without looking at the steps.",
        ],
    },
    "hi": {
        "algebra:equation": [
            "Equation ek tarazu jaisi hoti hai — dono taraf hamesha "
            "barabar rehna chahiye।",
            "Jo ek taraf karo, wahi dusri taraf bhi karo — yahi "
            "poora raaz hai।",
            "Akshar (variable) ko ek taraf akela karo, kadam-dar-"
            "kadam; dusri taraf bachi sankhya hi jawaab hai।",
            "Jaanch: jawaab ko sawaal me wapas rakho — dono taraf "
            "barabar aana chahiye।",
            "Abhyaas: 3x + 4 = 19 ko isi tareeke se hal karo।",
        ],
        "algebra": [
            "Algebra me ek akshar us sankhya ki jagah khada hota "
            "hai jo abhi pata nahi hai।",
            "Akshar ko chhupi hui sankhya samjho: uske hisse ek "
            "saath jodo aur dheere-dheere saral karo।",
            "Koshthak (bracket) ek-ek karke kholo, aur har '=' "
            "wali line ko santulit rakho।",
            "Abhyaas: 2(x + 3) + 4x ko khud saral karke dekho।",
        ],
        "arithmetic:percentage": [
            "Percent ka matlab hai 'har 100 me se' — 15% matlab "
            "har 100 me se 15।",
            "Kisi sankhya ka percent nikaalne ke liye percent ko "
            "bhinn (fraction) bana lo (15% = 15/100) aur guna kar "
            "do।",
            "Unitary tareeka bhi chalega: pehle 1% nikaalo, phir "
            "jitne percent chahiye utne se guna kar do।",
            "Abhyaas: 150 ka 20% dono tareeko se nikaalo।",
        ],
        "arithmetic": [
            "Arithmetic ke sawaal ek tay kram se bante hai — "
            "BODMAS: pehle koshthak, phir ghaat (powers), phir "
            "bhaag aur guna, aakhir me jod aur ghata।",
            "Ek baar me ek chhota kadam lo aur har kadam ke baad "
            "poori line dobara likho; galti aksar jaldi se hoti "
            "hai।",
            "Barabar mahatva wale kadam (x aur ÷, + aur -) baaye "
            "se daaye kiye jaate hai।",
            "Abhyaas: 6 + 2 x 3 ko kram yaad rakhkar hal karo!",
        ],
        "calculus": [
            "Calculus badlav ka adhyayan hai: derivative batata "
            "hai ki koi cheez ek pal me kitni tezi se badal rahi "
            "hai।",
            "x^n ke liye niyam aasan hai: ghaat ko neeche le aao "
            "aur ghaat 1 kam kar do (x^3 banta hai 3x^2)।",
            "Integration iski ulti yatra hai — badlav ko jodkar "
            "kul me badalna, jaise vakr ke neeche ka kshetrafal।",
            "Abhyaas: power rule se x^4 ka derivative nikaalo।",
        ],
        "trigonometry": [
            "Trigonometry tribhuj ke kono ko uski bhujaon ki "
            "lambai se jodti hai।",
            "SOH-CAH-TOA yaad rakho: sin = Lamb/Karn, cos = "
            "Aadhar/Karn, tan = Lamb/Aadhar।",
            "Khaas maan (0°, 30°, 45°, 60°, 90°) rat lene layak "
            "hai — pareeksha me aksar aate hai।",
            "Abhyaas: 3-4-5 wale tribhuj ke liye sin, cos, tan "
            "likho।",
        ],
        "geometry": [
            "Geometry ke sawaal aksar ek chitra aur ek sutra me "
            "chhupe hote hai — pehle aakriti banao, hamesha।",
            "Sankhyaye rakhne se pehle sutra (kshetrafal, parimap, "
            "aayatan) likh lo।",
            "Ikaai (unit) sankhya ke saath rakho: lambai cm, "
            "kshetrafal cm², aayatan cm³।",
            "Abhyaas: trijya 7 wale vritt ka kshetrafal nikaalo।",
        ],
        "statistics": [
            "Statistics sankhyao ki list ko ek kahani banati hai: "
            "uska kendra (mean, median, mode) aur uska phailav।",
            "Mean = saari sankhyao ka yog ÷ kul sankhyaye। "
            "Median kram me lagi list ka beech wala maan hai।",
            "Probability ke liye: anukool parinaam ÷ kul sambhav "
            "parinaam — dono dhyaan se gino।",
            "Abhyaas: 2, 5, 5, 8, 10 ka mean aur median nikaalo।",
        ],
        "generic": [
            "Har maths sawaal ka ek pattern hota hai — pehle khud "
            "se poochho: diya kya hai, aur poochha kya gaya hai?",
            "Dheere, ek-ek imandaar kadam se hal karo aur har "
            "kadam likho; likha hua kadam jaancha ja sakta hai, "
            "jaldi wala nahi।",
            "Jawaab milne par 10-second ki samajh-jaanch karo: "
            "kya ye lagbhag utna hi bada hai jitna socha tha?",
            "Abhyaas: isi sawaal ko kadam dekhe bina copy par "
            "dobara hal karo।",
        ],
    },
}


# Wave 12 locale completion: Teach me must not silently fall back to English
# for Bengali, Marathi, Tamil or Telugu. Keep formulas and standard terms intact.
TEACH["bn"] = {
    "algebra:equation": [
        "সমীকরণ একটি ভারসাম্য: দুই পাশ সমান রাখতে হবে।",
        "এক পাশে যা করবেন, অন্য পাশেও একই কাজ করুন।",
        "চলককে এক পাশে এবং সংখ্যাকে অন্য পাশে আনুন।",
        "যাচাই: উত্তরটি মূল সমীকরণে বসিয়ে দুই পাশ মিলিয়ে দেখুন।",
    ],
    "algebra": [
        "Algebra হলো অজানা সংখ্যার বদলে অক্ষর ব্যবহার করে হিসাব করা।",
        "একই ধরনের পদ একসঙ্গে আনুন এবং ধীরে ধীরে সরল করুন।",
        "প্রতিটি ধাপে সমতার চিহ্নের দুই পাশের ভারসাম্য বজায় রাখুন।",
    ],
    "arithmetic:percentage": [
        "Percent মানে প্রতি 100-এ — 15% হলো প্রতি 100-এ 15।",
        "শতাংশকে ভগ্নাংশে লিখে সংখ্যার সঙ্গে গুণ করুন।",
        "Unitary method-এ আগে 1% বের করুন, তারপর প্রয়োজনীয় শতাংশে গুণ করুন।",
    ],
    "arithmetic": [
        "BODMAS ক্রম মানুন: Brackets, Orders, Division, Multiplication, Addition, Subtraction।",
        "একবারে একটি ছোট ধাপ করুন এবং প্রতিবার পুরো লাইনটি আবার লিখুন।",
        "সমান অগ্রাধিকারের কাজগুলো বাম দিক থেকে ডান দিকে করুন।",
    ],
    "calculus": [
        "Calculus পরিবর্তন নিয়ে কাজ করে; derivative নির্দিষ্ট মুহূর্তে পরিবর্তনের হার জানায়।",
        "x^n-এর derivative হলো n·x^(n−1)।",
        "Integration হলো derivative-এর উল্টো প্রক্রিয়া; এটি মোট পরিবর্তন বা ক্ষেত্রফল বোঝায়।",
    ],
    "trigonometry": [
        "Trigonometry-তে কোণ ও ত্রিভুজের বাহুর সম্পর্ক শেখা হয়।",
        "sin = opposite/hypotenuse, cos = adjacent/hypotenuse, tan = opposite/adjacent।",
        "প্রশ্নে degree না radian আছে তা আগে যাচাই করুন।",
    ],
    "geometry": [
        "প্রথমে উপযুক্ত formula লিখুন, তারপর মান বসান।",
        "প্রতিটি সংখ্যার সঙ্গে সঠিক unit লিখুন।",
        "Radius ও diameter গুলিয়ে ফেলবেন না: diameter = 2 × radius।",
    ],
    "statistics": [
        "Mean হলো গড়, median হলো সাজানো তালিকার মাঝের মান, mode হলো সবচেয়ে বেশি আসা মান।",
        "Median বের করার আগে সংখ্যাগুলো ছোট থেকে বড় ক্রমে সাজান।",
        "প্রশ্নে কোন মাপটি চাওয়া হয়েছে তা আগে ঠিক করুন।",
    ],
    "generic": [
        "প্রশ্নটি দুবার পড়ুন এবং কী বের করতে হবে তা চিহ্নিত করুন।",
        "প্রতিটি ধাপ লিখুন; এতে ভুল খুঁজে পাওয়া সহজ হয়।",
        "শেষে উত্তরটি মূল প্রশ্নে বসিয়ে যাচাই করুন।",
    ],
}
TEACH["mr"] = {
    "algebra:equation": [
        "समीकरण म्हणजे समतोल: दोन्ही बाजू समान ठेवा.",
        "एका बाजूला जी क्रिया कराल तीच दुसऱ्या बाजूलाही करा.",
        "चल एका बाजूला आणि संख्या दुसऱ्या बाजूला आणा.",
        "तपासा: उत्तर मूळ समीकरणात ठेवून दोन्ही बाजू समान येतात का पाहा.",
    ],
    "algebra": [
        "Algebra मध्ये अज्ञात संख्येऐवजी अक्षर वापरले जाते.",
        "समान प्रकारची पदे एकत्र करा आणि हळूहळू सोपे करा.",
        "प्रत्येक टप्प्यावर '=' च्या दोन्ही बाजूंचा समतोल ठेवा.",
    ],
    "arithmetic:percentage": [
        "Percent म्हणजे प्रत्येक 100 मधील भाग — 15% म्हणजे 100 पैकी 15.",
        "टक्केवारीला fraction मध्ये बदला आणि संख्येने गुणा करा.",
        "Unitary method मध्ये आधी 1% काढा आणि मग आवश्यक टक्केवारीने गुणा करा.",
    ],
    "arithmetic": [
        "BODMAS क्रम पाळा: Brackets, Orders, Division, Multiplication, Addition, Subtraction.",
        "एका वेळी एकच छोटी क्रिया करा आणि प्रत्येक टप्प्यानंतर पूर्ण ओळ पुन्हा लिहा.",
        "समान प्राधान्याच्या क्रिया डावीकडून उजवीकडे करा.",
    ],
    "calculus": [
        "Calculus मध्ये बदलाचा अभ्यास होतो; derivative एखाद्या क्षणी बदलाचा दर सांगतो.",
        "x^n चा derivative म्हणजे n·x^(n−1).",
        "Integration ही derivative ची उलट प्रक्रिया आहे; ती एकूण बदल किंवा वक्राखालील क्षेत्रफळ देते.",
    ],
    "trigonometry": [
        "Trigonometry मध्ये कोन आणि त्रिकोणाच्या बाजू यांचा संबंध अभ्यासला जातो.",
        "sin = opposite/hypotenuse, cos = adjacent/hypotenuse, tan = opposite/adjacent.",
        "प्रश्नात degree आहे की radian हे आधी तपासा.",
    ],
    "geometry": [
        "आधी योग्य formula लिहा आणि मग दिलेली मूल्ये ठेवा.",
        "प्रत्येक संख्येसोबत योग्य unit लिहा.",
        "Radius आणि diameter गोंधळू नका: diameter = 2 × radius.",
    ],
    "statistics": [
        "Mean म्हणजे सरासरी, median म्हणजे क्रम लावल्यानंतर मधले मूल्य आणि mode म्हणजे सर्वाधिक वेळा येणारे मूल्य.",
        "Median काढण्यापूर्वी संख्या लहान ते मोठ्या क्रमाने लावा.",
        "प्रश्नात कोणते मापन विचारले आहे ते आधी ठरवा.",
    ],
    "generic": [
        "प्रश्न दोनदा वाचा आणि नेमके काय शोधायचे आहे ते ओळखा.",
        "प्रत्येक पायरी लिहा; त्यामुळे चूक शोधणे सोपे होते.",
        "शेवटी उत्तर मूळ प्रश्नात ठेवून तपासा.",
    ],
}
TEACH["ta"] = {
    "algebra:equation": [
        "சமன்பாடு ஒரு சமநிலை: இரு பக்கங்களும் சமமாக இருக்க வேண்டும்.",
        "ஒரு பக்கத்தில் செய்வதையே மறுபக்கத்திலும் செய்யுங்கள்.",
        "மாறியை ஒரு பக்கத்திலும் எண்ணை மறுபக்கத்திலும் தனியாக்குங்கள்.",
        "சரிபார்ப்பு: விடையை மூலச் சமன்பாட்டில் வைத்து இரு பக்கங்களையும் ஒப்பிடுங்கள்.",
    ],
    "algebra": [
        "Algebra என்பது தெரியாத எண்ணுக்குப் பதிலாக எழுத்தைப் பயன்படுத்தும் கணிதம்.",
        "ஒரே வகை உறுப்புகளை ஒன்றாகச் சேர்த்து மெதுவாக எளிமைப்படுத்துங்கள்.",
        "ஒவ்வொரு படியிலும் '=' குறியின் இரு பக்கங்களின் சமநிலையைப் பாதுகாக்கவும்.",
    ],
    "arithmetic:percentage": [
        "Percent என்பது 100-இல் ஒரு பங்கு — 15% என்பது 100-இல் 15.",
        "சதவீதத்தை fraction ஆக மாற்றி எண்ணால் பெருக்குங்கள்.",
        "Unitary method-இல் முதலில் 1% காண்க; பின்னர் தேவையான சதவீதத்தால் பெருக்குங்கள்.",
    ],
    "arithmetic": [
        "BODMAS வரிசையைப் பின்பற்றுங்கள்: Brackets, Orders, Division, Multiplication, Addition, Subtraction.",
        "ஒரு நேரத்தில் ஒரு சிறிய செயலைச் செய்து, ஒவ்வொரு படியிலும் முழு வரியையும் மீண்டும் எழுதுங்கள்.",
        "ஒரே முன்னுரிமையுள்ள செயல்களை இடமிருந்து வலமாகச் செய்யுங்கள்.",
    ],
    "calculus": [
        "Calculus மாற்றத்தைப் படிக்கிறது; derivative ஒரு குறிப்பிட்ட கணத்தில் மாற்றத்தின் வேகத்தைக் காட்டுகிறது.",
        "x^n-ன் derivative என்பது n·x^(n−1).",
        "Integration என்பது derivative-ன் தலைகீழ் செயல்; இது மொத்த மாற்றம் அல்லது வளைவுக்குக் கீழுள்ள பரப்பளவைத் தருகிறது.",
    ],
    "trigonometry": [
        "Trigonometry கோணங்களுக்கும் முக்கோணத்தின் பக்கங்களுக்கும் உள்ள தொடர்பைப் படிக்கிறது.",
        "sin = opposite/hypotenuse, cos = adjacent/hypotenuse, tan = opposite/adjacent.",
        "கேள்வியில் degree அல்லது radian எது கொடுக்கப்பட்டுள்ளது என்பதை முதலில் சரிபாருங்கள்.",
    ],
    "geometry": [
        "முதலில் சரியான formula-வை எழுதிவிட்டு மதிப்புகளைப் பதிலிடுங்கள்.",
        "ஒவ்வொரு எண்ணுடனும் சரியான unit-ஐ எழுதுங்கள்.",
        "Radius மற்றும் diameter-ஐ குழப்ப வேண்டாம்: diameter = 2 × radius.",
    ],
    "statistics": [
        "Mean என்பது சராசரி, median என்பது வரிசைப்படுத்திய பட்டியலின் நடு மதிப்பு, mode என்பது அதிகம் வரும் மதிப்பு.",
        "Median காணும் முன் எண்களைச் சிறியது முதல் பெரியது வரை வரிசைப்படுத்துங்கள்.",
        "கேள்வி எந்த அளவைக் கேட்கிறது என்பதை முதலில் முடிவு செய்யுங்கள்.",
    ],
    "generic": [
        "கேள்வியை இருமுறை படித்து, எதை கண்டுபிடிக்க வேண்டும் என்பதை அடையாளம் காணுங்கள்.",
        "ஒவ்வொரு படியையும் எழுதுங்கள்; தவறைக் கண்டுபிடிப்பது எளிதாகும்.",
        "இறுதியில் விடையை மூலக் கேள்வியில் பதிலிட்டு சரிபாருங்கள்.",
    ],
}
TEACH["te"] = {
    "algebra:equation": [
        "సమీకరణం ఒక సమతుల్యత: రెండు వైపులూ సమానంగా ఉండాలి.",
        "ఒక వైపు ఏది చేస్తారో అదే మరో వైపున కూడా చేయండి.",
        "చరరాశిని ఒక వైపు, సంఖ్యను మరో వైపు ఒంటరిగా ఉంచండి.",
        "తనిఖీ: జవాబును అసలు సమీకరణంలో ఉంచి రెండు వైపులనూ పోల్చండి.",
    ],
    "algebra": [
        "Algebra లో తెలియని సంఖ్యకు బదులుగా అక్షరాన్ని ఉపయోగిస్తారు.",
        "ఒకే రకమైన పదాలను కలిపి నెమ్మదిగా సరళీకరించండి.",
        "ప్రతి దశలో '=' గుర్తుకు ఇరువైపుల సమతుల్యతను కాపాడండి.",
    ],
    "arithmetic:percentage": [
        "Percent అంటే ప్రతి 100లో భాగం — 15% అంటే 100లో 15.",
        "శాతాన్ని fraction గా మార్చి సంఖ్యతో గుణించండి.",
        "Unitary method లో ముందుగా 1% కనుక్కొని, అవసరమైన శాతంతో గుణించండి.",
    ],
    "arithmetic": [
        "BODMAS క్రమాన్ని పాటించండి: Brackets, Orders, Division, Multiplication, Addition, Subtraction.",
        "ఒకేసారి ఒక చిన్న చర్య చేయండి; ప్రతి దశ తర్వాత పూర్తి పంక్తిని మళ్లీ రాయండి.",
        "సమాన ప్రాధాన్యత గల చర్యలను ఎడమ నుంచి కుడికి చేయండి.",
    ],
    "calculus": [
        "Calculus మార్పును అధ్యయనం చేస్తుంది; derivative ఒక క్షణంలో మార్పు రేటును చూపుతుంది.",
        "x^n యొక్క derivative n·x^(n−1).",
        "Integration అనేది derivative కు విరుద్ధ ప్రక్రియ; ఇది మొత్తం మార్పు లేదా వక్రరేఖ కింద వైశాల్యాన్ని ఇస్తుంది.",
    ],
    "trigonometry": [
        "Trigonometry కోణాలు మరియు త్రిభుజ భుజాల మధ్య సంబంధాన్ని వివరిస్తుంది.",
        "sin = opposite/hypotenuse, cos = adjacent/hypotenuse, tan = opposite/adjacent.",
        "ప్రశ్నలో degree ఉందా radian ఉందా ముందుగా తనిఖీ చేయండి.",
    ],
    "geometry": [
        "ముందుగా సరైన formula రాసి, తర్వాత ఇచ్చిన విలువలను ప్రతిస్థాపించండి.",
        "ప్రతి సంఖ్యతో పాటు సరైన unit రాయండి.",
        "Radius, diameter ఒకటి కావు: diameter = 2 × radius.",
    ],
    "statistics": [
        "Mean అంటే సగటు, median అంటే క్రమపరిచిన జాబితాలో మధ్య విలువ, mode అంటే ఎక్కువసార్లు వచ్చే విలువ.",
        "Median కనుక్కోకముందు సంఖ్యలను చిన్నది నుంచి పెద్దదిగా అమర్చండి.",
        "ప్రశ్న ఏ కొలమానాన్ని అడుగుతోందో ముందుగా నిర్ణయించండి.",
    ],
    "generic": [
        "ప్రశ్నను రెండుసార్లు చదివి, ఏమి కనుక్కోవాలో గుర్తించండి.",
        "ప్రతి దశను రాయండి; అప్పుడు తప్పును గుర్తించడం సులభం.",
        "చివరగా జవాబును అసలు ప్రశ్నలో ఉంచి తనిఖీ చేయండి.",
    ],
}

TEACH["hinglish"] = {
    "algebra:equation": ["Equation ek balance hai: dono sides equal rehni chahiye.", "Ek side par jo operation karoge, wahi doosri side par bhi karo.", "Variable ko ek side aur number ko doosri side akela rakho.", "Check: answer ko original equation mein substitute karo."],
    "algebra": ["Algebra mein unknown number ki jagah letter use hota hai.", "Same type ke terms ko saath lao aur slowly simplify karo.", "Har '=' line par dono sides ka balance maintain rakho."],
    "arithmetic:percentage": ["Percent ka matlab out of 100 — 15% means har 100 mein 15.", "Percent ko fraction mein badlo aur number se multiply karo.", "Unitary method mein pehle 1% nikalo, phir required percent se multiply karo."],
    "arithmetic": ["Arithmetic mein BODMAS order follow hota hai: Brackets, Orders, Division, Multiplication, Addition, Subtraction.", "Ek time par ek small step karo aur har step ke baad full line likho.", "Same priority wale operations left se right solve hote hain."],
    "calculus": ["Calculus change ko study karta hai; derivative kisi moment par change ki speed batata hai.", "x^n ka derivative n·x^(n−1) hota hai.", "Integration derivative ka reverse hai — yeh total change ya curve ke neeche ka area deta hai."],
    "trigonometry": ["Trigonometry angles aur triangle ki sides ke beech relation batata hai.", "sin = opposite/hypotenuse, cos = adjacent/hypotenuse, tan = opposite/adjacent.", "Question mein degree hai ya radian, pehle check karo."],
    "geometry": ["Pehle correct formula likho, phir given values substitute karo.", "Har number ke saath correct unit likho.", "Radius aur diameter alag hain: diameter = 2 × radius."],
    "statistics": ["Mean average hai, median sorted list ka middle value hai, aur mode sabse frequent value hai.", "Median nikalne se pehle numbers ko ascending order mein sort karo.", "Pehle identify karo ki question kaunsa measure pooch raha hai."],
    "generic": ["Question ko do baar padho aur identify karo ki kya find karna hai.", "Har step likho; isse mistake pakadna easy hota hai.", "End mein answer ko original question mein put karke verify karo."],
}


_TEACH_INDIC_FALLBACK = {
    "bn": {
        "generic": [
            "গণিতের ধারণাটি আগে বুঝে নিন; তারপর ধাপে ধাপে সমাধান করুন।",
            "প্রতিটি ধাপে কী দেওয়া আছে এবং কী বের করতে হবে তা লিখুন।",
            "শেষে উত্তরটি মূল প্রশ্নে বসিয়ে যাচাই করুন।",
        ],
        "trigonometry": [
            "ত্রিকোণমিতি ত্রিভুজের কোণ ও বাহুর দৈর্ঘ্যের সম্পর্ক নিয়ে আলোচনা করে।",
            "এখানে অনুপাতগুলো হলো: সাইন = লম্ব বাহু ও অতিভুজের অনুপাত, কোসাইন = ভূমি ও অতিভুজের অনুপাত, ট্যান = লম্ব ও ভূমির অনুপাত।",
            "প্রশ্নে degree না radian আছে তা আগে যাচাই করুন।",
        ],
    },
    "mr": {
        "generic": [
            "गणितातील संकल्पना आधी समजून घ्या; मग टप्प्याटप्प्याने सोडवा.",
            "प्रत्येक टप्प्यात काय दिले आहे आणि काय शोधायचे आहे ते लिहा.",
            "शेवटी उत्तर मूळ प्रश्नात ठेवून तपासा.",
        ],
        "trigonometry": [
            "त्रिकोणमितीमध्ये कोन आणि त्रिकोणाच्या बाजूंचा संबंध अभ्यासला जातो.",
            "येथे गुणोत्तर असे आहेत: साइन = लंब आणि कर्ण यांचे गुणोत्तर, कोसाइन = पाया आणि कर्ण यांचे गुणोत्तर, टॅन = लंब आणि पाया यांचे गुणोत्तर.",
            "प्रश्नात degree आहे की radian हे आधी तपासा.",
        ],
    },
    "ta": {
        "generic": [
            "கணிதக் கருத்தை முதலில் புரிந்துகொண்டு, பின்னர் படிப்படியாகத் தீர்க்கவும்.",
            "ஒவ்வொரு படியிலும் கொடுக்கப்பட்டவை மற்றும் கண்டுபிடிக்க வேண்டியதை எழுதவும்.",
            "இறுதியில் விடையை அசல் கேள்வியில் வைத்து சரிபார்க்கவும்.",
        ],
        "trigonometry": [
            "முக்கோணவியல் கோணங்களுக்கும் முக்கோணத்தின் பக்கங்களுக்கும் உள்ள தொடர்பைப் படிக்கிறது.",
            "இங்கு விகிதங்கள்: சைன் = எதிர்ப்பக்கம் மற்றும் கர்ணத்தின் விகிதம், கோசைன் = அடுத்த பக்கம் மற்றும் கர்ணத்தின் விகிதம், டேன் = எதிர்ப்பக்கம் மற்றும் அடுத்த பக்கத்தின் விகிதம்.",
            "கேள்வியில் degree அல்லது radian எது கொடுக்கப்பட்டுள்ளது என்பதை முதலில் சரிபாருங்கள்.",
        ],
    },
    "te": {
        "generic": [
            "గణిత భావనను ముందుగా అర్థం చేసుకొని, తర్వాత దశలవారీగా పరిష్కరించండి.",
            "ప్రతి దశలో ఇచ్చిన వివరాలు మరియు కనుగొనాల్సిన విషయాన్ని రాయండి.",
            "చివరగా సమాధానాన్ని అసలు ప్రశ్నలో పెట్టి సరిచూడండి.",
        ],
        "trigonometry": [
            "త్రికోణమితి కోణాలు మరియు త్రిభుజ భుజాల మధ్య సంబంధాన్ని వివరిస్తుంది.",
            "ఇక్కడ నిష్పత్తులు: సైన్ = ఎదురుబాహువు మరియు కర్ణం నిష్పత్తి, కోసైన్ = ఆనుకుని ఉన్న బాహువు మరియు కర్ణం నిష్పత్తి, టాన్ = ఎదురుబాహువు మరియు ఆనుకుని ఉన్న బాహువు నిష్పత్తి.",
            "ప్రశ్నలో degree ఉందా radian ఉందా ముందుగా తనిఖీ చేయండి.",
        ],
    },
}


def teach_for(result, lang):
    """Wave 12 'Teach me': short teacher-style concept lines for a
    solver result. Lookup mirrors explanation_for ("type:op" ->
    "type" -> "generic"); languages without their own TEACH table
    use the English lines. Never raises; always returns a list."""
    if result_is_plain(result):
        return []
    try:
        result = result or {}
        rtype = result.get("type", "") or ""
        rop = result.get("op", "") or ""
        table = TEACH.get(lang) or TEACH["en"]
        fallback = TEACH["en"]
        indic = _TEACH_INDIC_FALLBACK.get(lang, {})
        # Prefer a complete script-specific teaching entry whenever one
        # exists.  The generic TEACH table can contain mixed-script
        # formula notation (for example English sin/cos/tan labels),
        # which breaks the all-lines-localized contract for Indic UI.
        lines = (indic.get(f"{rtype}:{rop}") or indic.get(rtype)
                 or table.get(f"{rtype}:{rop}") or table.get(rtype)
                 or indic.get("generic")
                 or fallback.get(f"{rtype}:{rop}")
                 or fallback.get(rtype) or fallback["generic"])
        return list(lines)
    except Exception:
        return list(TEACH["en"]["generic"])


# ---------------------------------------------------------------------------
# Wave 13: Classes 0-12 coverage expansion. Method labels for the
# new Wave-13 methods (plus bank entries for the Wave-12 ids) as
# STRINGS keys in all 6 languages — app.py already exposes every
# "mm_" key to the chat JS as js_t. Explanation and advice keys
# for the new "junior"/"applied" result types are added to ALL
# six tables because explanation/advice lookups require the key
# sets to stay identical across languages (verify_wave5 asserts
# this for ADVICE; the same discipline is kept for EXPLANATIONS).
# TEACH has dedicated localized lines for all six UI languages and Hinglish.
# ---------------------------------------------------------------------------

_EN_W13 = {
    "mm_label_transposition": "Transposition method",
    "mm_label_proportion": "Proportion method",
    "mm_label_yearly_breakup": "Year-by-year method",
    "mm_label_euclid": "Euclid's division method",
    "mm_label_hcf_relation": "Using the HCF relation",
    "mm_label_graph": "Graph method",
    "mm_label_half_rectangle": "Half of a rectangle method",
    "mm_label_listing": "Writing out the terms",
    "mm_label_assumed_mean": "Assumed mean method",
    "mm_label_factor": "Factorisation method",
    "mm_label_complete_square": "Completing the square",
    "mm_label_formula": "Quadratic formula",
    "mm_label_fraction": "Fraction method",
    "mm_label_unitary": "Unitary method",
    "mm_label_bodmas_grouped": "Step-by-step BODMAS",
}

_HI_W13 = {
    "mm_label_transposition": "स्थानांतरण विधि (Transposition)",
    "mm_label_proportion": "समानुपात विधि (Proportion)",
    "mm_label_yearly_breakup": "वर्ष-दर-वर्ष विधि",
    "mm_label_euclid": "यूक्लिड विभाजन विधि",
    "mm_label_hcf_relation": "HCF संबंध से",
    "mm_label_graph": "ग्राफ़ विधि",
    "mm_label_half_rectangle": "आयत के आधे वाली विधि",
    "mm_label_listing": "पद लिखकर निकालना",
    "mm_label_assumed_mean": "कल्पित माध्य विधि",
    "mm_label_factor": "गुणनखंड विधि",
    "mm_label_complete_square": "पूर्ण वर्ग विधि",
    "mm_label_formula": "द्विघात सूत्र",
    "mm_label_fraction": "भिन्न विधि",
    "mm_label_unitary": "ऐकिक विधि (Unitary)",
    "mm_label_bodmas_grouped": "चरण-दर-चरण BODMAS",
}

_BN_W13 = {
    "mm_label_transposition": "পক্ষান্তর পদ্ধতি (Transposition)",
    "mm_label_proportion": "সমানুপাত পদ্ধতি (Proportion)",
    "mm_label_yearly_breakup": "বছর-ধরে-বছর পদ্ধতি",
    "mm_label_euclid": "ইউক্লিডের ভাগ পদ্ধতি",
    "mm_label_hcf_relation": "HCF সম্পর্ক ব্যবহার করে",
    "mm_label_graph": "গ্রাফ পদ্ধতি",
    "mm_label_half_rectangle": "আয়তক্ষেত্রের অর্ধেক পদ্ধতি",
    "mm_label_listing": "পদগুলো লিখে বের করা",
    "mm_label_assumed_mean": "অনুমিত গড় পদ্ধতি",
    "mm_label_factor": "উৎপাদকে বিশ্লেষণ পদ্ধতি",
    "mm_label_complete_square": "পূর্ণবর্গ পদ্ধতি",
    "mm_label_formula": "দ্বিঘাত সূত্র",
    "mm_label_fraction": "ভগ্নাংশ পদ্ধতি",
    "mm_label_unitary": "ঐকিক পদ্ধতি (Unitary)",
    "mm_label_bodmas_grouped": "ধাপে ধাপে BODMAS",
}

_MR_W13 = {
    "mm_label_transposition": "पक्षांतर पद्धत (Transposition)",
    "mm_label_proportion": "प्रमाण पद्धत (Proportion)",
    "mm_label_yearly_breakup": "वर्ष-दर-वर्ष पद्धत",
    "mm_label_euclid": "युक्लिडची भागाकार पद्धत",
    "mm_label_hcf_relation": "HCF संबंध वापरून",
    "mm_label_graph": "आलेख पद्धत",
    "mm_label_half_rectangle": "आयताच्या निम्म्या भागाची पद्धत",
    "mm_label_listing": "पदे लिहून काढणे",
    "mm_label_assumed_mean": "गृहित मध्य पद्धत",
    "mm_label_factor": "अवयव पद्धत",
    "mm_label_complete_square": "पूर्ण वर्ग पद्धत",
    "mm_label_formula": "वर्ग सूत्र",
    "mm_label_fraction": "अपूर्णांक पद्धत",
    "mm_label_unitary": "एकक पद्धत (Unitary)",
    "mm_label_bodmas_grouped": "पायरी-पायरी BODMAS",
}

_TA_W13 = {
    "mm_label_transposition": "இடமாற்று முறை (Transposition)",
    "mm_label_proportion": "விகித முறை (Proportion)",
    "mm_label_yearly_breakup": "ஆண்டு வாரியான முறை",
    "mm_label_euclid": "யூக்ளிட் வகுத்தல் முறை",
    "mm_label_hcf_relation": "HCF தொடர்பைப் பயன்படுத்தி",
    "mm_label_graph": "வரைபட முறை",
    "mm_label_half_rectangle": "செவ்வகத்தின் பாதி முறை",
    "mm_label_listing": "உறுப்புகளை எழுதி காணுதல்",
    "mm_label_assumed_mean": "ஊக சராசரி முறை",
    "mm_label_factor": "காரணிப்படுத்தும் முறை",
    "mm_label_complete_square": "வர்க்கத்தை நிறைவு செய்தல்",
    "mm_label_formula": "இருபடி சூத்திரம்",
    "mm_label_fraction": "பின்ன முறை",
    "mm_label_unitary": "அலகு முறை (Unitary)",
    "mm_label_bodmas_grouped": "படிப்படியான BODMAS",
}

_TE_W13 = {
    "mm_label_transposition": "స్థానమార్పిడి పద్ధతి (Transposition)",
    "mm_label_proportion": "నిష్పత్తి పద్ధతి (Proportion)",
    "mm_label_yearly_breakup": "సంవత్సరాల వారీ పద్ధతి",
    "mm_label_euclid": "యూక్లిడ్ భాగహార పద్ధతి",
    "mm_label_hcf_relation": "HCF సంబంధం ఉపయోగించి",
    "mm_label_graph": "గ్రాఫ్ పద్ధతి",
    "mm_label_half_rectangle": "దీర్ఘచతురస్రంలో సగం పద్ధతి",
    "mm_label_listing": "పదాలను వ్రాసి కనుగొనడం",
    "mm_label_assumed_mean": "ఊహించిన సగటు పద్ధతి",
    "mm_label_factor": "కారణాంక పద్ధతి",
    "mm_label_complete_square": "వర్గాన్ని పూర్తి చేయడం",
    "mm_label_formula": "వర్గ సూత్రం",
    "mm_label_fraction": "భిన్న పద్ధతి",
    "mm_label_unitary": "ఏకక పద్ధతి (Unitary)",
    "mm_label_bodmas_grouped": "దశలవారీ BODMAS",
}

STRINGS["en"].update(_EN_W13)
STRINGS["hi"].update(_HI_W13)
STRINGS["bn"].update(_BN_W13)
STRINGS["mr"].update(_MR_W13)
STRINGS["ta"].update(_TA_W13)
STRINGS["te"].update(_TE_W13)

# --- Explanations for the new types (all 6 languages) ---------
_EXPLAIN_W13 = {
    "en": {
        "junior": "Here is the junior maths answer: {answer} — "
                  "the steps above show the counting and working.",
        "applied": "Working it out step by step gives {answer} — "
                   "see the steps above.",
        "algebra:discriminant": "The discriminant of the quadratic "
                                "is {answer} — the steps above show "
                                "b^2 - 4ac being worked out.",
        "algebra:nature_of_roots": "Looking at the discriminant, "
                                   "the roots are: {answer} — see "
                                   "the steps above.",
    },
    "hi": {
        "junior": "छोटी कक्षाओं के गणित का उत्तर है: {answer} — "
                  "गिनती और काम ऊपर के चरणों में दिखाया गया है।",
        "applied": "चरण-दर-चरण हल करने पर मिलता है {answer} — "
                   "ऊपर के चरण देखें।",
        "algebra:discriminant": "द्विघात समीकरण का विविक्तकर "
                                "(discriminant) {answer} है — ऊपर "
                                "b^2 - 4ac का काम दिखाया गया है।",
        "algebra:nature_of_roots": "विविक्तकर को देखकर, मूल हैं: "
                                   "{answer} — ऊपर के चरण देखें।",
    },
    "bn": {
        "junior": "ছোটোদের গণিতের উত্তর হলো: {answer} — গণনা ও "
                  "কাজ উপরের ধাপগুলোতে দেখানো হয়েছে।",
        "applied": "ধাপে ধাপে করলে পাওয়া যায় {answer} — উপরের "
                   "ধাপগুলো দেখুন।",
        "algebra:discriminant": "দ্বিঘাত সমীকরণের নিশ্চায়ক "
                                "(discriminant) হলো {answer} — "
                                "উপরে b^2 - 4ac-এর কাজ দেখানো "
                                "হয়েছে।",
        "algebra:nature_of_roots": "নিশ্চায়ক দেখে, মূলগুলো হলো: "
                                   "{answer} — উপরের ধাপগুলো "
                                   "দেখুন।",
    },
    "mr": {
        "junior": "लहान वर्गांच्या गणिताचे उत्तर आहे: {answer} — "
                  "मोजणी आणि काम वरील पायऱ्यांमध्ये दाखवले आहे।",
        "applied": "पायरी-पायरीने केल्यावर मिळते {answer} — वरील "
                   "पायऱ्या पहा।",
        "algebra:discriminant": "वर्ग समीकरणाचा विवेचक "
                                "(discriminant) {answer} आहे — "
                                "वर b^2 - 4ac चे काम दाखवले आहे।",
        "algebra:nature_of_roots": "विवेचक पाहता, मुळे आहेत: "
                                   "{answer} — वरील पायऱ्या पहा।",
    },
    "ta": {
        "junior": "சிறுவர் கணித விடை: {answer} — எண்ணுதலும் "
                  "செயல்முறையும் மேலே உள்ள படிகளில் "
                  "காட்டப்பட்டுள்ளது.",
        "applied": "படிப்படியாகச் செய்தால் கிடைப்பது {answer} — "
                   "மேலே உள்ள படிகளைப் பாருங்கள்.",
        "algebra:discriminant": "இருபடிச் சமன்பாட்டின் பகுத்தறி "
                                "(discriminant) {answer} — மேலே "
                                "b^2 - 4ac கணக்கு "
                                "காட்டப்பட்டுள்ளது.",
        "algebra:nature_of_roots": "பகுத்தறியைப் பார்த்தால், "
                                   "மூலங்கள்: {answer} — மேலே "
                                   "உள்ள படிகளைப் பாருங்கள்.",
    },
    "te": {
        "junior": "చిన్న తరగతుల గణిత జవాబు: {answer} — లెక్కింపు "
                  "మరియు పని పై దశలలో చూపబడింది.",
        "applied": "దశలవారీగా చేస్తే వచ్చేది {answer} — పై "
                   "దశలను చూడండి.",
        "algebra:discriminant": "వర్గ సమీకరణం యొక్క వివక్షత "
                                "(discriminant) {answer} — పైన "
                                "b^2 - 4ac పని చూపబడింది.",
        "algebra:nature_of_roots": "వివక్షతను చూస్తే, మూలాలు: "
                                   "{answer} — పై దశలను చూడండి.",
    },
}
for _code, _extra in _EXPLAIN_W13.items():
    EXPLANATIONS[_code].update(_extra)

# --- Advice for the new types (all 6 languages) ---------------
_ADVICE_W13 = {
    "en": {
        "junior": "For little learners: count slowly, use your "
                  "fingers or draw the objects — a picture makes "
                  "every story sum easy.",
        "applied": "Write what is given and what is asked, pick "
                   "the formula that connects them, and keep the "
                   "units with every number till the end.",
        "applied:speed": "Speed = distance ÷ time. First make "
                         "the units match (km with hours, m with "
                         "seconds), then divide — and write the "
                         "unit (km/h or m/s) with the answer.",
        "applied:unitary_cost": "Unitary sums start from what "
                                "one unit is worth — find the "
                                "value of 1 first, then scale up.",
        "applied:hinglish_unitary": "Unitary sums start from "
                                    "what one unit is worth — "
                                    "find the value of 1 first, "
                                    "then scale up.",
        "word_problem": "Read the story twice: once for the "
                        "story, once to underline the numbers and "
                        "what is being asked.",
    },
    "hi": {
        "junior": "छोटे छात्रों के लिए: धीरे-धीरे गिनो, उंगलियों "
                  "का उपयोग करो या वस्तुएँ बनाकर देखो — तस्वीर से "
                  "हर कहानी वाला सवाल आसान हो जाता है।",
        "applied": "जो दिया है और जो पूछा है, दोनों लिखो, "
                   "उन्हें जोड़ने वाला सूत्र चुनो, और हर संख्या "
                   "के साथ इकाई अंत तक रखो।",
        "applied:speed": "चाल = दूरी ÷ समय। पहले इकाइयाँ "
                         "मिलाओ (km के साथ घंटे, m के साथ "
                         "सेकंड), फिर भाग दो — और उत्तर के "
                         "साथ इकाई (km/h या m/s) लिखो।",
        "applied:unitary_cost": "ऐकिक सवाल एक इकाई के मान से "
                                "शुरू होते हैं — पहले 1 का मान "
                                "निकालो, फिर बढ़ाओ।",
        "applied:hinglish_unitary": "ऐकिक सवाल एक इकाई के "
                                    "मान से शुरू होते हैं — "
                                    "पहले 1 का मान निकालो, "
                                    "फिर बढ़ाओ।",
        "word_problem": "कहानी को दो बार पढ़ो: एक बार कहानी के "
                        "लिए, दूसरी बार संख्याओं और पूछी गई बात "
                        "को रेखांकित करने के लिए।",
    },
    "bn": {
        "junior": "ছোটো শিক্ষার্থীদের জন্য: ধীরে ধীরে গুনো, "
                  "আঙুল ব্যবহার করো বা জিনিসগুলো এঁকে দেখো — "
                  "ছবি আঁকলে প্রতিটি গল্পের অঙ্ক সহজ হয়ে যায়।",
        "applied": "প্রথমে কী দেওয়া আছে এবং কী জানতে চাওয়া হয়েছে "
                   "লিখে নাও, তাদের যুক্ত করে এমন সূত্র বেছে নাও, "
                   "এবং প্রতিটি সংখ্যার সঙ্গে একক রাখো।",
        "applied:speed": "গতি = দূরত্ব ÷ সময়। আগে একক মিলিয়ে নাও "
                         "(কিমি হলে ঘণ্টা, মিটার হলে সেকেন্ড), "
                         "তারপর ভাগ করো — উত্তরের সঙ্গে একক "
                         "(কিমি/ঘণ্টা বা মি/সে) লিখো।",
        "applied:unitary_cost": "ঐকিক পদ্ধতির অঙ্কে প্রথমে এক "
                                "এককের মূল্য বের করো — আগে ১-এর "
                                "মান বের করে তারপর প্রয়োজনমতো "
                                "গুণ করো।",
        "applied:hinglish_unitary": "ঐকিক পদ্ধতির অঙ্কে প্রথমে "
                                    "এক এককের মূল্য বের করো — "
                                    "আগে ১-এর মান বের করে তারপর "
                                    "প্রয়োজনমতো গুণ করো।",
        "word_problem": "গল্পটি দুবার পড়ো: একবার গল্পের জন্য, "
                        "আরেকবার সংখ্যা ও যা জানতে চাওয়া হয়েছে "
                        "তা দাগ দেওয়ার জন্য।",
    },
    "mr": {
        "junior": "लहान विद्यार्थ्यांसाठी: हळूहळू मोजा, बोटे वापरा "
                  "किंवा वस्तू काढून पहा — चित्रामुळे प्रत्येक "
                  "गोष्टीचे गणित सोपे होते।",
        "applied": "असे गणित नेहमी एका एककाच्या मूल्यापासून "
                   "सुरू होते — आधी 1 चे मूल्य काढा, मग वाढवा।",
        "applied:speed": "वेग = अंतर ÷ वेळ. आधी एकके जुळवा "
                         "(km सोबत तास, m सोबत सेकंद), मग भागा — "
                         "उत्तरासोबत एकक (km/h किंवा m/s) लिहा.",
        "applied:unitary_cost": "एकक पद्धतीच्या उदाहरणात आधी "
                                "एका एककाची किंमत काढा, मग "
                                "आवश्यक संख्येपर्यंत गुणा करा.",
        "applied:hinglish_unitary": "एकक पद्धतीच्या उदाहरणात "
                                    "आधी एका एककाची किंमत काढा, "
                                    "मग आवश्यक संख्येपर्यंत गुणा करा.",
        "word_problem": "गोष्ट दोनदा वाचा: एकदा गोष्टीसाठी, "
                        "दुसऱ्यांदा संख्या आणि विचारलेली गोष्ट "
                        "अधोरेखित करण्यासाठी।",
    },
    "ta": {
        "junior": "சிறு மாணவர்களுக்கு: மெதுவாக எண்ணுங்கள், "
                  "விரல்களைப் பயன்படுத்துங்கள் அல்லது "
                  "பொருட்களை வரைந்து பாருங்கள் — படம் ஒவ்வொரு "
                  "கதைக் கணக்கையும் எளிதாக்கும்.",
        "applied": "இத்தகைய கணக்குகள் எப்போதும் ஒரு அலகின் "
                   "மதிப்பிலிருந்து தொடங்கும் — முதலில் 1-இன் "
                   "மதிப்பைக் கண்டுபிடியுங்கள், பின் பெருக்குங்கள்.",
        "applied:speed": "வேகம் = தூரம் ÷ நேரம். முதலில் அலகுகளை "
                         "ஒத்திசைக்கவும் (km-க்கு மணி, m-க்கு "
                         "விநாடி), பின்னர் வகுக்கவும் — விடையுடன் "
                         "அலகையும் (km/h அல்லது m/s) எழுதவும்.",
        "applied:unitary_cost": "ஒற்றை அலகு முறையில் முதலில் "
                                "ஒரு அலகின் மதிப்பைக் கண்டறிந்து, "
                                "பின்னர் தேவையான அளவுக்கு பெருக்கவும்.",
        "applied:hinglish_unitary": "ஒற்றை அலகு முறையில் முதலில் "
                                    "ஒரு அலகின் மதிப்பைக் கண்டறிந்து, "
                                    "பின்னர் தேவையான அளவுக்கு பெருக்கவும்.",
        "word_problem": "கதையை இருமுறை படியுங்கள்: ஒருமுறை "
                        "கதைக்காக, மறுமுறை எண்களையும் "
                        "கேட்கப்பட்டதையும் அடிக்கோடிடுவதற்காக.",
    },
    "te": {
        "junior": "చిన్న విద్యార్థుల కోసం: నెమ్మదిగా లెక్కించండి, "
                  "వేళ్లను ఉపయోగించండి లేదా వస్తువులను గీయండి — "
                  "చిత్రం ప్రతి కథా లెక్కను సులభం చేస్తుంది.",
        "applied": "ఇలాంటి లెక్కలు ఎల్లప్పుడూ ఒక యూనిట్ "
                   "విలువతో మొదలవుతాయి — ముందు 1 విలువను "
                   "కనుగొనండి, తర్వాత పెంచండి.",
        "applied:speed": "వేగం = దూరం ÷ సమయం. ముందుగా యూనిట్లను "
                         "సరిపోల్చండి (kmకు గంటలు, mకు సెకన్లు), "
                         "తర్వాత భాగించండి — సమాధానంతో పాటు "
                         "యూనిట్ (km/h లేదా m/s) రాయండి.",
        "applied:unitary_cost": "ఏకక పద్ధతి లెక్కల్లో ముందుగా "
                                "ఒక యూనిట్ విలువను కనుగొని, "
                                "తర్వాత అవసరమైన పరిమాణానికి గుణించండి.",
        "applied:hinglish_unitary": "ఏకక పద్ధతి లెక్కల్లో ముందుగా "
                                    "ఒక యూనిట్ విలువను కనుగొని, "
                                    "తర్వాత అవసరమైన పరిమాణానికి గుణించండి.",
        "word_problem": "కథను రెండుసార్లు చదవండి: ఒకసారి "
                        "కథ కోసం, మరోసారి సంఖ్యలను మరియు "
                        "అడిగినదానిని గుర్తించడానికి.",
    },
}
for _code, _extra in _ADVICE_W13.items():
    ADVICE[_code].update(_extra)

# --- Teach me for the biggest new types (en + hi) -------------
TEACH["en"].update({
    "junior": [
        "Junior maths is about real things: mangoes, pencils, "
        "rupees and clocks — always picture the objects.",
        "Adding means putting together, taking away means "
        "subtracting; the story tells you which to do.",
        "For groups ('5 boxes, 6 in each'), multiply; for "
        "sharing equally, divide.",
        "Practice: make up your own story for 12 - 5 and solve "
        "it.",
    ],
    "applied": [
        "Applied maths is one idea in many costumes: find what "
        "ONE unit is worth, then scale to what is asked.",
        "Ratio compares parts of a whole — divide both sides "
        "by the same number to simplify.",
        "Write the formula first (interest, profit, speed), "
        "then put the numbers in.",
        "Practice: if 4 notebooks cost Rs 80, what do 7 cost?",
    ],
    "applied:ratio": [
        "A ratio compares two amounts the way a recipe compares "
        "ingredients — 2:3 means 2 parts to 3 parts.",
        "Simplify a ratio by dividing both sides by their HCF, "
        "just like simplifying a fraction.",
        "To share in a ratio, add the parts, find one part's "
        "value, then multiply back.",
        "Practice: simplify the ratio 18:24.",
    ],
    "word_problem:simple_interest": [
        "Simple interest is the rent money paid for using "
        "someone else's money — it grows by the same amount "
        "every year.",
        "SI = P x R x T / 100: Principal (the money kept), "
        "Rate (% per year), Time (in years).",
        "Months must become years first: 6 months = 1/2 year.",
        "Practice: find the simple interest on Rs 2000 at 5% "
        "for 2 years.",
    ],
    "sequences": [
        "A sequence is a pattern of numbers — your job is to "
        "find the rule the pattern is following.",
        "In an AP the same number is added each time (the "
        "common difference d); in a GP the same number is "
        "multiplied each time (the ratio r).",
        "nth term: AP uses a + (n-1)d; GP uses a x r^(n-1) — "
        "count the jumps, not the terms.",
        "Practice: write the 6th term of 5, 9, 13, ...",
    ],
    "geometry:distance": [
        "The distance between two points is the straight line "
        "joining them — the hypotenuse of a right triangle.",
        "The legs of the triangle are the gaps in x and in y; "
        "Pythagoras does the rest.",
        "Distance = sqrt((x2-x1)^2 + (y2-y1)^2). Squaring makes "
        "the direction (plus or minus) not matter.",
        "Practice: find the distance between (0, 0) and "
        "(6, 8).",
    ],
    "number_theory": [
        "HCF is the biggest number that divides both numbers; "
        "LCM is the smallest number both numbers divide into.",
        "Prime factorisation is the master key: HCF takes the "
        "LOWEST powers of common primes, LCM the HIGHEST of "
        "all.",
        "Euclid's trick also works: keep dividing and taking "
        "remainders until the remainder is 0.",
        "Practice: find the HCF and LCM of 18 and 30.",
    ],
})
TEACH["hi"].update({
    "junior": [
        "छोटी कक्षाओं का गणित असली चीज़ों के बारे में है: आम, "
        "पेंसिल, रुपये और घड़ी — हमेशा वस्तुओं की कल्पना करो।",
        "जोड़ना मतलब एक साथ रखना, निकालना मतलब घटाना; कहानी "
        "बताती है कि क्या करना है।",
        "समूहों के लिए ('5 डिब्बे, हर एक में 6') गुणा करो; "
        "बराबर बाँटने के लिए भाग दो।",
        "अभ्यास: 12 - 5 के लिए अपनी कहानी बनाओ और हल करो।",
    ],
    "applied": [
        "व्यावहारिक गणित एक ही विचार है कई रूपों में: एक इकाई "
        "का मान निकालो, फिर जितना पूछा गया है उतना बढ़ाओ।",
        "अनुपात पूरे के हिस्सों की तुलना करता है — सरल करने के "
        "लिए दोनों पक्षों को एक ही संख्या से भाग दो।",
        "पहले सूत्र लिखो (ब्याज, लाभ, गति), फिर संख्याएँ रखो।",
        "अभ्यास: 4 कॉपियों की कीमत Rs 80 है, तो 7 की कितनी "
        "होगी?",
    ],
    "applied:ratio": [
        "अनुपात दो मात्राओं की तुलना करता है, जैसे किसी "
        "व्यंजन में सामग्री — 2:3 मतलब 2 हिस्से और 3 हिस्से।",
        "अनुपात को सरल करने के लिए दोनों पक्षों को उनके HCF "
        "से भाग दो, बिल्कुल भिन्न की तरह।",
        "अनुपात में बाँटने के लिए हिस्से जोड़ो, एक हिस्से का "
        "मान निकालो, फिर वापस गुणा करो।",
        "अभ्यास: अनुपात 18:24 को सरल करो।",
    ],
    "word_problem:simple_interest": [
        "साधारण ब्याज दूसरे के पैसे के उपयोग का किराया है — "
        "यह हर वर्ष एक ही मात्रा में बढ़ता है।",
        "SI = P x R x T / 100: मूलधन (रखी गई रकम), दर "
        "(% प्रति वर्ष), समय (वर्षों में)।",
        "महीने पहले वर्षों में बदलने होते हैं: 6 महीने = "
        "1/2 वर्ष।",
        "अभ्यास: Rs 2000 पर 5% की दर से 2 वर्ष का साधारण "
        "ब्याज निकालो।",
    ],
    "sequences": [
        "अनुक्रम संख्याओं का एक पैटर्न है — तुम्हारा काम वह "
        "नियम ढूँढना है जिसका पैटर्न पालन कर रहा है।",
        "AP में हर बार एक ही संख्या जुड़ती है (सार्व अंतर d); "
        "GP में हर बार एक ही संख्या से गुणा होता है (अनुपात "
        "r)।",
        "nवाँ पद: AP में a + (n-1)d; GP में a x r^(n-1) — "
        "छलाँगें गिनो, पद नहीं।",
        "अभ्यास: 5, 9, 13, ... का 6ठा पद लिखो।",
    ],
    "geometry:distance": [
        "दो बिंदुओं के बीच की दूरी उन्हें जोड़ने वाली सीधी "
        "रेखा है — एक समकोण त्रिभुज का कर्ण।",
        "त्रिभुज की भुजाएँ x और y के अंतर हैं; बाकी काम "
        "पाइथागोरस करता है।",
        "दूरी = sqrt((x2-x1)^2 + (y2-y1)^2)। वर्ग करने से "
        "दिशा (धन या ऋण) का फर्क नहीं पड़ता।",
        "अभ्यास: (0, 0) और (6, 8) के बीच की दूरी निकालो।",
    ],
    "number_theory": [
        "HCF वह सबसे बड़ी संख्या है जो दोनों संख्याओं को "
        "भाग देती है; LCM वह सबसे छोटी संख्या है जिसमें दोनों "
        "समाती हैं।",
        "अभाज्य गुणनखंड ही मास्टर चाबी है: HCF में उभयनिष्ठ "
        "अभाज्यों की सबसे छोटी घात, LCM में सभी की सबसे बड़ी "
        "घात लेते हैं।",
        "यूक्लिड की तरकीब भी चलती है: भाग देते रहो और शेषफल "
        "लेते रहो जब तक शेषफल 0 न हो जाए।",
        "अभ्यास: 18 और 30 का HCF और LCM निकालो।",
    ],
})


# --- Wave 16 additions: Previous Papers (Suraj, 10 Nov 2026) -------------
# Real previous years' papers + chapter-wise pattern analysis +
# "Apna Paper Banao" practice-paper generator. en + hi are complete;
# bn/mr/ta/te fall back to English via get_strings(), like the other
# partially translated features.
_EN_W16 = {
    "menu_papers": "📄 Previous Papers",
    "papers_heading": "Previous Papers 📄",
    "papers_intro": "Real board exam papers from previous years, "
                    "with the chapter of every question marked. "
                    "Read them, see the pattern, then make your own "
                    "practice paper.",
    "papers_analysis_btn": "📊 See the pattern (analysis)",
    "papers_generate_btn": "📝 Apna Paper Banao — make a practice paper",
    "papers_class_heading": "Class {n} papers",
    "papers_source_label": "Source",
    "papers_view_btn": "View paper →",
    "papers_attempt_btn": "Attempt full paper →",
    "papers_questions_word": "questions",
    "papers_marks_word": "marks",
    "papers_section_word": "Section",
    "papers_chapter_word": "Chapter",
    "papers_back": "← Previous Papers",
    "papers_analysis_heading": "Paper Pattern Analysis 📊",
    "papers_analysis_intro": "This analysis is counted only from "
                             "the papers actually collected below "
                             "— nothing is guessed.",
    "papers_coverage_line": "Counted from {papers} real paper(s) · "
                            "years: {years} · {questions} questions · "
                            "{marks} marks in total",
    "papers_weightage_heading": "Chapter-wise marks weightage",
    "papers_chapter_col": "Chapter",
    "papers_marks_col": "Marks",
    "papers_share_col": "Share",
    "papers_focus_heading": "Expected focus — practise these first",
    "papers_repeat_heading": "Most questions asked from",
    "papers_generate_heading": "Apna Paper Banao 📝",
    "papers_generate_intro": "Ganitra builds a fresh 80-mark "
                             "practice paper in the current CBSE "
                             "pattern (Sections A–E), using the "
                             "chapter weightage from the real papers "
                             "above. Real previous-paper questions "
                             "are reused where available; the rest "
                             "are new practice questions and are "
                             "always marked as such.",
    "papers_choose_class": "Choose your class",
    "papers_make_btn": "Make my practice paper →",
    "papers_gen_title": "Ganitra Practice Paper — Class {n} Maths",
    "papers_gen_sub": "80 marks · Sections A–E · built from the "
                      "pattern of {papers} real paper(s)",
    "papers_real_tag": "Real paper question · {origin}",
    "papers_practice_tag": "Practice question",
    "papers_answer_key_heading": "Answer Key",
    "papers_print_btn": "🖨 Print / Save as PDF",
    "papers_again_btn": "↻ Make another paper",
    "papers_answer_label": "Answer",
    "papers_from_source": "From the source paper above",
}

_HI_W16 = {
    "menu_papers": "📄 पिछले पेपर",
    "papers_heading": "पिछले पेपर 📄",
    "papers_intro": "पिछले वर्षों के असली बोर्ड परीक्षा पेपर, हर "
                    "प्रश्न के अध्याय के साथ। इन्हें पढ़िए, पैटर्न "
                    "देखिए, फिर अपना अभ्यास पेपर बनाइए।",
    "papers_analysis_btn": "📊 पैटर्न देखिए (विश्लेषण)",
    "papers_generate_btn": "📝 अपना पेपर बनाओ — अभ्यास पेपर बनाइए",
    "papers_class_heading": "कक्षा {n} के पेपर",
    "papers_source_label": "स्रोत",
    "papers_view_btn": "पेपर देखिए →",
    "papers_attempt_btn": "पूरा पेपर दीजिए →",
    "papers_questions_word": "प्रश्न",
    "papers_marks_word": "अंक",
    "papers_section_word": "खंड",
    "papers_chapter_word": "अध्याय",
    "papers_back": "← पिछले पेपर",
    "papers_analysis_heading": "पेपर पैटर्न विश्लेषण 📊",
    "papers_analysis_intro": "यह विश्लेषण केवल नीचे इकट्ठा किए गए "
                             "असली पेपरों से गिना गया है — कुछ भी "
                             "अनुमान नहीं है।",
    "papers_coverage_line": "{papers} असली पेपरों से गिना गया · "
                            "वर्ष: {years} · {questions} प्रश्न · "
                            "कुल {marks} अंक",
    "papers_weightage_heading": "अध्याय अनुसार अंक-वज़न",
    "papers_chapter_col": "अध्याय",
    "papers_marks_col": "अंक",
    "papers_share_col": "हिस्सा",
    "papers_focus_heading": "संभावित फोकस — पहले इनका अभ्यास कीजिए",
    "papers_repeat_heading": "सबसे ज़्यादा प्रश्न इनसे आए",
    "papers_generate_heading": "अपना पेपर बनाओ 📝",
    "papers_generate_intro": "Ganitra वर्तमान CBSE पैटर्न (खंड "
                             "A–E) में नया 80 अंकों का अभ्यास पेपर "
                             "बनाता है, ऊपर के असली पेपरों के "
                             "अध्याय-वज़न का उपयोग करके। जहाँ उपलब्ध "
                             "हैं वहाँ असली पिछले पेपर के प्रश्न लिए "
                             "जाते हैं; बाकी नए अभ्यास प्रश्न होते "
                             "हैं और हमेशा ऐसे ही चिह्नित रहते हैं।",
    "papers_choose_class": "अपनी कक्षा चुनिए",
    "papers_make_btn": "मेरा अभ्यास पेपर बनाइए →",
    "papers_gen_title": "Ganitra अभ्यास पेपर — कक्षा {n} गणित",
    "papers_gen_sub": "80 अंक · खंड A–E · {papers} असली पेपरों के "
                      "पैटर्न से बनाया गया",
    "papers_real_tag": "असली पेपर का प्रश्न · {origin}",
    "papers_practice_tag": "अभ्यास प्रश्न",
    "papers_answer_key_heading": "उत्तर कुंजी",
    "papers_print_btn": "🖨 प्रिंट / PDF सहेजिए",
    "papers_again_btn": "↻ दूसरा पेपर बनाइए",
    "papers_answer_label": "उत्तर",
    "papers_from_source": "ऊपर के स्रोत पेपर से",
}

STRINGS["en"].update(_EN_W16)
STRINGS["hi"].update(_HI_W16)

_BN_W16 = {
    "menu_papers": "📄 আগের বছরের পেপার",
    "papers_heading": "আগের বছরের পেপার 📄",
    "papers_intro": "আগের বছরের আসল বোর্ড পরীক্ষার পেপার, প্রতিটি "
                    "প্রশ্নের অধ্যায় চিহ্নিত করে। পড়ুন, প্যাটার্ন "
                    "দেখুন, তারপর নিজের অনুশীলন পেপার বানান।",
    "papers_analysis_btn": "📊 প্যাটার্ন দেখুন (বিশ্লেষণ)",
    "papers_generate_btn": "📝 নিজের পেপার বানান — অনুশীলন পেপার",
    "papers_class_heading": "শ্রেণি {n}-এর পেপার",
    "papers_source_label": "উৎস",
    "papers_view_btn": "পেপার দেখুন →",
    "papers_attempt_btn": "পুরো পেপার দিন →",
    "papers_questions_word": "প্রশ্ন",
    "papers_marks_word": "নম্বর",
    "papers_section_word": "বিভাগ",
    "papers_chapter_word": "অধ্যায়",
    "papers_back": "← আগের পেপার",
    "papers_analysis_heading": "পেপার প্যাটার্ন বিশ্লেষণ 📊",
    "papers_analysis_intro": "এই বিশ্লেষণ শুধু নিচে সংগ্রহ করা আসল "
                             "পেপারগুলো থেকেই গণনা করা — কিছুই "
                             "অনুমান করা হয়নি।",
    "papers_coverage_line": "{papers}টি আসল পেপার থেকে গণনা · বছর: "
                            "{years} · {questions}টি প্রশ্ন · মোট "
                            "{marks} নম্বর",
    "papers_weightage_heading": "অধ্যায় অনুযায়ী নম্বরের ওজন",
    "papers_chapter_col": "অধ্যায়",
    "papers_marks_col": "নম্বর",
    "papers_share_col": "অংশ",
    "papers_focus_heading": "সম্ভাব্য ফোকাস — আগে এগুলো অনুশীলন করুন",
    "papers_repeat_heading": "সবচেয়ে বেশি প্রশ্ন এসেছে",
    "papers_generate_heading": "নিজের পেপার বানান 📝",
    "papers_generate_intro": "Ganitra বর্তমান CBSE প্যাটার্নে "
                             "(বিভাগ A–E) নতুন 80 নম্বরের অনুশীলন "
                             "পেপার বানায়, উপরের আসল পেপারগুলোর "
                             "অধ্যায়-ওজন ব্যবহার করে। যেখানে পাওয়া "
                             "যায় সেখানে আসল আগের পেপারের প্রশ্ন "
                             "পুনরায় ব্যবহার করা হয়; বাকিগুলো নতুন "
                             "অনুশীলন প্রশ্ন এবং সবসময় সেভাবেই "
                             "চিহ্নিত থাকে।",
    "papers_choose_class": "আপনার শ্রেণি বেছে নিন",
    "papers_make_btn": "আমার অনুশীলন পেপার বানান →",
    "papers_gen_title": "Ganitra অনুশীলন পেপার — শ্রেণি {n} গণিত",
    "papers_gen_sub": "80 নম্বর · বিভাগ A–E · {papers}টি আসল "
                      "পেপারের প্যাটার্ন থেকে তৈরি",
    "papers_real_tag": "আসল পেপারের প্রশ্ন · {origin}",
    "papers_practice_tag": "অনুশীলন প্রশ্ন",
    "papers_answer_key_heading": "উত্তর সূচি",
    "papers_print_btn": "🖨 প্রিন্ট / PDF সংরক্ষণ করুন",
    "papers_again_btn": "↻ আরেকটি পেপার বানান",
    "papers_answer_label": "উত্তর",
    "papers_from_source": "উপরের উৎস পেপার থেকে",
}

_MR_W16 = {
    "menu_papers": "📄 मागील पेपर",
    "papers_heading": "मागील पेपर 📄",
    "papers_intro": "मागील वर्षांचे खरे बोर्ड पेपर, प्रत्येक "
                    "प्रश्नाचा प्रकरणासह. वाचा, पॅटर्न पहा, मग "
                    "स्वतःचा सराव पेपर बनवा.",
    "papers_analysis_btn": "📊 पॅटर्न पहा (विश्लेषण)",
    "papers_generate_btn": "📝 आपला पेपर बनवा — सराव पेपर",
    "papers_class_heading": "इयत्ता {n} चे पेपर",
    "papers_source_label": "स्रोत",
    "papers_view_btn": "पेपर पहा →",
    "papers_attempt_btn": "पूर्ण पेपर द्या →",
    "papers_questions_word": "प्रश्न",
    "papers_marks_word": "गुण",
    "papers_section_word": "विभाग",
    "papers_chapter_word": "प्रकरण",
    "papers_back": "← मागील पेपर",
    "papers_analysis_heading": "पेपर पॅटर्न विश्लेषण 📊",
    "papers_analysis_intro": "हे विश्लेषण फक्त खाली गोळा केलेल्या "
                             "खऱ्या पेपरवरूनच मोजले आहे — काहीही "
                             "अंदाजे नाही.",
    "papers_coverage_line": "{papers} खऱ्या पेपरवरून मोजले · वर्षे: "
                            "{years} · {questions} प्रश्न · एकूण "
                            "{marks} गुण",
    "papers_weightage_heading": "प्रकरणानुसार गुणांचे वजन",
    "papers_chapter_col": "प्रकरण",
    "papers_marks_col": "गुण",
    "papers_share_col": "वाटा",
    "papers_focus_heading": "संभाव्य लक्ष — आधी यांचा सराव करा",
    "papers_repeat_heading": "सर्वाधिक प्रश्न यांमधून आले",
    "papers_generate_heading": "आपला पेपर बनवा 📝",
    "papers_generate_intro": "Ganitra सध्याच्या CBSE पॅटर्नमध्ये "
                             "(विभाग A–E) नवीन 80 गुणांचा सराव पेपर "
                             "बनवते, वरील खऱ्या पेपरच्या "
                             "प्रकरण-वजनाचा वापर करून. जिथे उपलब्ध "
                             "आहेत तिथे खरे मागील पेपरचे प्रश्न "
                             "पुन्हा वापरले जातात; बाकी नवीन सराव "
                             "प्रश्न असतात आणि नेहमी तसेच चिन्हांकित "
                             "असतात.",
    "papers_choose_class": "तुमची इयत्ता निवडा",
    "papers_make_btn": "माझा सराव पेपर बनवा →",
    "papers_gen_title": "Ganitra सराव पेपर — इयत्ता {n} गणित",
    "papers_gen_sub": "80 गुण · विभाग A–E · {papers} खऱ्या पेपरच्या "
                      "पॅटर्नवरून बनवले",
    "papers_real_tag": "खऱ्या पेपरचा प्रश्न · {origin}",
    "papers_practice_tag": "सराव प्रश्न",
    "papers_answer_key_heading": "उत्तरतालिका",
    "papers_print_btn": "🖨 प्रिंट / PDF जतन करा",
    "papers_again_btn": "↻ दुसरा पेपर बनवा",
    "papers_answer_label": "उत्तर",
    "papers_from_source": "वरील स्रोत पेपरमधून",
}

_TA_W16 = {
    "menu_papers": "📄 முந்தைய தாள்கள்",
    "papers_heading": "முந்தைய தாள்கள் 📄",
    "papers_intro": "முந்தைய ஆண்டுகளின் உண்மையான போர்டு தேர்வுத் "
                    "தாள்கள், ஒவ்வொரு கேள்வியின் அத்தியாயமும் "
                    "குறிக்கப்பட்டு. படியுங்கள், முறையைப் பாருங்கள், "
                    "பிறகு உங்கள் பயிற்சித் தாளை உருவாக்குங்கள்.",
    "papers_analysis_btn": "📊 முறையைப் பாருங்கள் (பகுப்பாய்வு)",
    "papers_generate_btn": "📝 உங்கள் தாளை உருவாக்குங்கள் — பயிற்சித் தாள்",
    "papers_class_heading": "வகுப்பு {n} தாள்கள்",
    "papers_source_label": "மூலம்",
    "papers_view_btn": "தாளைப் பாருங்கள் →",
    "papers_attempt_btn": "முழுத் தாளையும் முயற்சிக்கவும் →",
    "papers_questions_word": "கேள்விகள்",
    "papers_marks_word": "மதிப்பெண்கள்",
    "papers_section_word": "பிரிவு",
    "papers_chapter_word": "அத்தியாயம்",
    "papers_back": "← முந்தைய தாள்கள்",
    "papers_analysis_heading": "தாள் முறை பகுப்பாய்வு 📊",
    "papers_analysis_intro": "இந்தப் பகுப்பாய்வு கீழே சேகரிக்கப்பட்ட "
                             "உண்மையான தாள்களிலிருந்து மட்டுமே "
                             "கணக்கிடப்பட்டது — எதுவும் ஊகிக்கப்படவில்லை.",
    "papers_coverage_line": "{papers} உண்மையான தாள்களிலிருந்து "
                            "கணக்கிடப்பட்டது · ஆண்டுகள்: {years} · "
                            "{questions} கேள்விகள் · மொத்தம் {marks} "
                            "மதிப்பெண்கள்",
    "papers_weightage_heading": "அத்தியாய வாரியான மதிப்பெண் எடை",
    "papers_chapter_col": "அத்தியாயம்",
    "papers_marks_col": "மதிப்பெண்கள்",
    "papers_share_col": "பங்கு",
    "papers_focus_heading": "எதிர்பார்க்கப்படும் கவனம் — முதலில் இவற்றைப் பயிற்சி செய்யுங்கள்",
    "papers_repeat_heading": "அதிக கேள்விகள் வந்தவை",
    "papers_generate_heading": "உங்கள் தாளை உருவாக்குங்கள் 📝",
    "papers_generate_intro": "Ganitra தற்போதைய CBSE முறையில் "
                             "(பிரிவுகள் A–E) புதிய 80 மதிப்பெண் "
                             "பயிற்சித் தாளை உருவாக்குகிறது, மேலே "
                             "உள்ள உண்மையான தாள்களின் அத்தியாய "
                             "எடையைப் பயன்படுத்தி. கிடைக்கும் இடங்களில் "
                             "உண்மையான முந்தைய தாள் கேள்விகள் மீண்டும் "
                             "பயன்படுத்தப்படும்; மற்றவை புதிய பயிற்சிக் "
                             "கேள்விகள், எப்போதும் அப்படியே "
                             "குறிக்கப்படும்.",
    "papers_choose_class": "உங்கள் வகுப்பைத் தேர்ந்தெடுங்கள்",
    "papers_make_btn": "என் பயிற்சித் தாளை உருவாக்குங்கள் →",
    "papers_gen_title": "Ganitra பயிற்சித் தாள் — வகுப்பு {n} கணிதம்",
    "papers_gen_sub": "80 மதிப்பெண்கள் · பிரிவுகள் A–E · {papers} "
                      "உண்மையான தாள்களின் முறையிலிருந்து உருவாக்கப்பட்டது",
    "papers_real_tag": "உண்மையான தாள் கேள்வி · {origin}",
    "papers_practice_tag": "பயிற்சிக் கேள்வி",
    "papers_answer_key_heading": "விடைக் குறிப்பு",
    "papers_print_btn": "🖨 அச்சிடு / PDF ஆகச் சேமி",
    "papers_again_btn": "↻ மற்றொரு தாளை உருவாக்குங்கள்",
    "papers_answer_label": "விடை",
    "papers_from_source": "மேலே உள்ள மூலத் தாளிலிருந்து",
}

_TE_W16 = {
    "menu_papers": "📄 గత పేపర్లు",
    "papers_heading": "గత పేపర్లు 📄",
    "papers_intro": "గత సంవత్సరాల నిజమైన బోర్డు పరీక్ష పేపర్లు, "
                    "ప్రతి ప్రశ్న యొక్క అధ్యాయం గుర్తించబడి. "
                    "చదవండి, నమూనా చూడండి, ఆపై మీ సాధన పేపర్‌ను "
                    "తయారు చేయండి.",
    "papers_analysis_btn": "📊 నమూనా చూడండి (విశ్లేషణ)",
    "papers_generate_btn": "📝 మీ పేపర్ తయారు చేయండి — సాధన పేపర్",
    "papers_class_heading": "తరగతి {n} పేపర్లు",
    "papers_source_label": "మూలం",
    "papers_view_btn": "పేపర్ చూడండి →",
    "papers_attempt_btn": "పూర్తి పేపర్ రాయండి →",
    "papers_questions_word": "ప్రశ్నలు",
    "papers_marks_word": "మార్కులు",
    "papers_section_word": "విభాగం",
    "papers_chapter_word": "అధ్యాయం",
    "papers_back": "← గత పేపర్లు",
    "papers_analysis_heading": "పేపర్ నమూనా విశ్లేషణ 📊",
    "papers_analysis_intro": "ఈ విశ్లేషణ క్రింద సేకరించిన నిజమైన "
                             "పేపర్ల నుండి మాత్రమే లెక్కించబడింది — "
                             "ఏదీ ఊహించబడలేదు.",
    "papers_coverage_line": "{papers} నిజమైన పేపర్ల నుండి "
                            "లెక్కించబడింది · సంవత్సరాలు: {years} · "
                            "{questions} ప్రశ్నలు · మొత్తం {marks} "
                            "మార్కులు",
    "papers_weightage_heading": "అధ్యాయాల వారీ మార్కుల బరువు",
    "papers_chapter_col": "అధ్యాయం",
    "papers_marks_col": "మార్కులు",
    "papers_share_col": "వాటా",
    "papers_focus_heading": "ఆశించిన దృష్టి — ముందు వీటిని సాధన చేయండి",
    "papers_repeat_heading": "అత్యధిక ప్రశ్నలు వచ్చినవి",
    "papers_generate_heading": "మీ పేపర్ తయారు చేయండి 📝",
    "papers_generate_intro": "Ganitra ప్రస్తుత CBSE నమూనాలో "
                             "(విభాగాలు A–E) కొత్త 80 మార్కుల సాధన "
                             "పేపర్‌ను తయారు చేస్తుంది, పైన ఉన్న "
                             "నిజమైన పేపర్ల అధ్యాయ బరువును "
                             "ఉపయోగించి. లభించే చోట నిజమైన గత పేపర్ "
                             "ప్రశ్నలు మళ్లీ ఉపయోగించబడతాయి; "
                             "మిగిలినవి కొత్త సాధన ప్రశ్నలు, "
                             "ఎల్లప్పుడూ అలాగే గుర్తించబడతాయి.",
    "papers_choose_class": "మీ తరగతిని ఎంచుకోండి",
    "papers_make_btn": "నా సాధన పేపర్ తయారు చేయండి →",
    "papers_gen_title": "Ganitra సాధన పేపర్ — తరగతి {n} గణితం",
    "papers_gen_sub": "80 మార్కులు · విభాగాలు A–E · {papers} "
                      "నిజమైన పేపర్ల నమూనా నుండి తయారు చేయబడింది",
    "papers_real_tag": "నిజమైన పేపర్ ప్రశ్న · {origin}",
    "papers_practice_tag": "సాధన ప్రశ్న",
    "papers_answer_key_heading": "జవాబు కీ",
    "papers_print_btn": "🖨 ప్రింట్ / PDF గా సేవ్ చేయండి",
    "papers_again_btn": "↻ మరో పేపర్ తయారు చేయండి",
    "papers_answer_label": "జవాబు",
    "papers_from_source": "పైన ఉన్న మూల పేపర్ నుండి",
}

STRINGS["bn"].update(_BN_W16)
STRINGS["mr"].update(_MR_W16)
STRINGS["ta"].update(_TA_W16)
STRINGS["te"].update(_TE_W16)

# --- Wave 18 additions: comfort buttons under each chat answer -----------
# The 📋 Copy and 🔁 "explain more simply" text buttons in the chat
# (Suraj, 10 Nov 2026: "Muse or ChatGPT ki tarah comfortable hona
# chahiye"). Every key exists in all 6 languages, like every wave
# before. mm_* keys already reach the chat JS via js_t in app.py.
_EN_W18 = {
    "mm_copy_btn": "Copy",
    "mm_copied": "Copied ✓",
    "mm_simple_btn": "Explain more simply",
}
_HI_W18 = {
    "mm_copy_btn": "कॉपी करो",
    "mm_copied": "कॉपी हो गया ✓",
    "mm_simple_btn": "दूसरी तरह समझाओ",
}
_BN_W18 = {
    "mm_copy_btn": "কপি করুন",
    "mm_copied": "কপি হয়েছে ✓",
    "mm_simple_btn": "অন্যভাবে বোঝাও",
}
_MR_W18 = {
    "mm_copy_btn": "कॉपी करा",
    "mm_copied": "कॉपी झाले ✓",
    "mm_simple_btn": "दुसऱ्या प्रकारे समजावा",
}
_TA_W18 = {
    "mm_copy_btn": "நகலெடு",
    "mm_copied": "நகலெடுக்கப்பட்டது ✓",
    "mm_simple_btn": "வேறு விதமாக விளக்கு",
}
_TE_W18 = {
    "mm_copy_btn": "కాపీ చేయండి",
    "mm_copied": "కాపీ అయింది ✓",
    "mm_simple_btn": "మరో విధంగా వివరించండి",
}

STRINGS["en"].update(_EN_W18)
STRINGS["hi"].update(_HI_W18)
STRINGS["bn"].update(_BN_W18)
STRINGS["mr"].update(_MR_W18)
STRINGS["ta"].update(_TA_W18)
STRINGS["te"].update(_TE_W18)

# --- Wave 40 additions: Practice Mode --------------------------------------
# One fresh generated question at a time (practice_gen.py, Wave
# 34) at /practice-mode: pick class + topic, type an answer,
# check it at once, see the worked answer. Every key exists in
# all 6 languages, like every wave before.
_EN_W40 = {
    "menu_practice_mode": "✏️ Practice Mode",
    "pm_heading": "Practice Mode ✏️",
    "pm_intro": "Pick your class and a topic, then try one fresh "
                "question at a time. Type your answer and check "
                "it right away — if it is wrong, the worked "
                "answer shows how it is done.",
    "pm_get_btn": "Get a question →",
    "pm_check_btn": "Check my answer",
    "pm_next_btn": "↻ One more question",
    "pm_correct": "Correct! Well done 🎉",
    "pm_wrong": "Not quite — here is the worked answer:",
    "pm_worked_heading": "Worked answer",
    "pm_topic_arithmetic": "Arithmetic",
    "pm_topic_algebra": "Algebra",
    "pm_topic_geometry": "Geometry",
    "pm_topic_mensuration": "Mensuration",
    "pm_topic_probability": "Probability",
}
_HI_W40 = {
    "menu_practice_mode": "✏️ अभ्यास मोड",
    "pm_heading": "अभ्यास मोड ✏️",
    "pm_intro": "अपनी कक्षा और एक विषय चुनिए, फिर एक-एक नया "
                "प्रश्न आज़माइए। अपना उत्तर लिखकर तुरंत जाँचिए "
                "— ग़लत हो तो हल किया हुआ उत्तर दिखाएगा कि यह "
                "कैसे होता है।",
    "pm_get_btn": "प्रश्न लाइए →",
    "pm_check_btn": "मेरा उत्तर जाँचिए",
    "pm_next_btn": "↻ एक और प्रश्न",
    "pm_correct": "सही! बहुत बढ़िया 🎉",
    "pm_wrong": "पूरी तरह सही नहीं — यहाँ हल किया हुआ उत्तर है:",
    "pm_worked_heading": "हल किया हुआ उत्तर",
    "pm_topic_arithmetic": "अंकगणित",
    "pm_topic_algebra": "बीजगणित",
    "pm_topic_geometry": "ज्यामिति",
    "pm_topic_mensuration": "क्षेत्रमिति",
    "pm_topic_probability": "प्रायिकता",
}
_BN_W40 = {
    "menu_practice_mode": "✏️ অনুশীলন মোড",
    "pm_heading": "অনুশীলন মোড ✏️",
    "pm_intro": "আপনার শ্রেণি ও একটি বিষয় বেছে নিন, তারপর "
                "একে একে নতুন প্রশ্ন চেষ্টা করুন। উত্তর লিখে "
                "সঙ্গে সঙ্গে যাচাই করুন — ভুল হলে সমাধান করা "
                "উত্তর দেখাবে কীভাবে করতে হয়।",
    "pm_get_btn": "প্রশ্ন আনুন →",
    "pm_check_btn": "আমার উত্তর যাচাই করুন",
    "pm_next_btn": "↻ আরেকটি প্রশ্ন",
    "pm_correct": "সঠিক! খুব ভালো 🎉",
    "pm_wrong": "ঠিক হয়নি — এখানে সমাধান করা উত্তর:",
    "pm_worked_heading": "সমাধান করা উত্তর",
    "pm_topic_arithmetic": "পাটিগণিত",
    "pm_topic_algebra": "বীজগণিত",
    "pm_topic_geometry": "জ্যামিতি",
    "pm_topic_mensuration": "ক্ষেত্রমিতি",
    "pm_topic_probability": "সম্ভাবনা",
}
_MR_W40 = {
    "menu_practice_mode": "✏️ सराव मोड",
    "pm_heading": "सराव मोड ✏️",
    "pm_intro": "तुमची इयत्ता आणि एक विषय निवडा, मग एकेक नवीन "
                "प्रश्न सोडवा. उत्तर लिहा आणि लगेच तपासा — "
                "चुकले तर सोडवलेले उत्तर कसे करायचे ते दाखवेल.",
    "pm_get_btn": "प्रश्न आणा →",
    "pm_check_btn": "माझे उत्तर तपासा",
    "pm_next_btn": "↻ आणखी एक प्रश्न",
    "pm_correct": "बरोबर! खूप छान 🎉",
    "pm_wrong": "बरोबर नाही — येथे सोडवलेले उत्तर आहे:",
    "pm_worked_heading": "सोडवलेले उत्तर",
    "pm_topic_arithmetic": "अंकगणित",
    "pm_topic_algebra": "बीजगणित",
    "pm_topic_geometry": "भूमिती",
    "pm_topic_mensuration": "क्षेत्रमिती",
    "pm_topic_probability": "संभाव्यता",
}
_TA_W40 = {
    "menu_practice_mode": "✏️ பயிற்சி முறை",
    "pm_heading": "பயிற்சி முறை ✏️",
    "pm_intro": "உங்கள் வகுப்பையும் ஒரு தலைப்பையும் "
                "தேர்ந்தெடுங்கள், பிறகு ஒவ்வொரு புதிய "
                "கேள்வியாக முயற்சி செய்யுங்கள். உங்கள் விடையை "
                "எழுதி உடனே சரிபாருங்கள் — தவறாக இருந்தால், "
                "வேலை செய்யப்பட்ட விடை எப்படி செய்வது என்று "
                "காட்டும்.",
    "pm_get_btn": "கேள்வி பெறுங்கள் →",
    "pm_check_btn": "என் விடையைச் சரிபார்",
    "pm_next_btn": "↻ இன்னொரு கேள்வி",
    "pm_correct": "சரி! மிகவும் நன்று 🎉",
    "pm_wrong": "சரியில்லை — இதோ வேலை செய்யப்பட்ட விடை:",
    "pm_worked_heading": "வேலை செய்யப்பட்ட விடை",
    "pm_topic_arithmetic": "எண்கணிதம்",
    "pm_topic_algebra": "இயற்கணிதம்",
    "pm_topic_geometry": "வடிவியல்",
    "pm_topic_mensuration": "அளவியல்",
    "pm_topic_probability": "நிகழ்தகவு",
}
_TE_W40 = {
    "menu_practice_mode": "✏️ అభ్యాస విధానం",
    "pm_heading": "అభ్యాస విధానం ✏️",
    "pm_intro": "మీ తరగతిని మరియు ఒక అంశాన్ని ఎంచుకోండి, "
                "ఆపై ఒక్కో కొత్త ప్రశ్నను ప్రయత్నించండి. మీ "
                "జవాబు రాసి వెంటనే తనిఖీ చేయండి — తప్పైతే, "
                "పని చేసిన జవాబు ఎలా చేయాలో చూపిస్తుంది.",
    "pm_get_btn": "ప్రశ్న తెండి →",
    "pm_check_btn": "నా జవాబు తనిఖీ చేయండి",
    "pm_next_btn": "↻ మరో ప్రశ్న",
    "pm_correct": "సరైనది! చాలా బాగుంది 🎉",
    "pm_wrong": "సరిగ్గా లేదు — ఇదిగో పని చేసిన జవాబు:",
    "pm_worked_heading": "పని చేసిన జవాబు",
    "pm_topic_arithmetic": "అంకగణితం",
    "pm_topic_algebra": "బీజగణితం",
    "pm_topic_geometry": "జ్యామితి",
    "pm_topic_mensuration": "క్షేత్రగణితం",
    "pm_topic_probability": "సంభావ్యత",
}

STRINGS["en"].update(_EN_W40)
STRINGS["hi"].update(_HI_W40)
STRINGS["bn"].update(_BN_W40)
STRINGS["mr"].update(_MR_W40)
STRINGS["ta"].update(_TA_W40)
STRINGS["te"].update(_TE_W40)

# ---------------------------------------------------------------------------
# Wave 53: method labels for the new Wave-53 alternate methods
# (systems, sequences sums, applied unitary/proportion family,
# probability complement, trig identity/triangles, mensuration
# decompositions) as STRINGS keys in all 6 languages, following
# the Wave-13 discipline — every mm_label_ key exists and is
# non-empty in every language.
# ---------------------------------------------------------------------------

_EN_W53 = {
    "mm_label_elimination": "Elimination method",
    "mm_label_substitution": "Substitution method",
    "mm_label_cross_multiplication": "Cross-multiplication method",
    "mm_label_pairing": "Pairing method",
    "mm_label_term_addition": "Adding the terms",
    "mm_label_complement": "Complement method",
    "mm_label_identity": "Identity method",
    "mm_label_standard_triangles": "From the standard triangles",
    "mm_label_position_formula": "Position formula method",
    "mm_label_division_method": "Division method",
    "mm_label_euclid_relation": "Using Euclid and the product relation",
    "mm_label_diameter": "Using the diameter",
    "mm_label_layers": "Layer method",
    "mm_label_base_area": "Base area × height method",
    "mm_label_cone_third": "One-third of the cylinder",
    "mm_label_grid_counting": "Counting unit squares",
    "mm_label_side_addition": "Adding all the sides",
    "mm_label_direct_percent": "Direct percentage method",
    "mm_label_fraction_of_whole": "Fraction of the whole method",
}

_HI_W53 = {
    "mm_label_elimination": "विलोपन विधि (Elimination)",
    "mm_label_substitution": "प्रतिस्थापन विधि (Substitution)",
    "mm_label_cross_multiplication": "वज्र-गुणन विधि (Cross-multiplication)",
    "mm_label_pairing": "जोड़ी विधि (Pairing)",
    "mm_label_term_addition": "पदों को जोड़कर",
    "mm_label_complement": "पूरक विधि (Complement)",
    "mm_label_identity": "सर्वसमिका विधि (Identity)",
    "mm_label_standard_triangles": "मानक त्रिभुजों से",
    "mm_label_position_formula": "स्थिति सूत्र विधि",
    "mm_label_division_method": "भाग विधि (Division)",
    "mm_label_euclid_relation": "यूक्लिड और गुणन-संबंध से",
    "mm_label_diameter": "व्यास से निकालना",
    "mm_label_layers": "परत विधि (Layer)",
    "mm_label_base_area": "आधार का क्षेत्रफल × ऊँचाई",
    "mm_label_cone_third": "बेलन का एक-तिहाई",
    "mm_label_grid_counting": "इकाई वर्ग गिनकर",
    "mm_label_side_addition": "सभी भुजाएँ जोड़कर",
    "mm_label_direct_percent": "सीधी प्रतिशत विधि",
    "mm_label_fraction_of_whole": "पूरे का भिन्न विधि",
}

_BN_W53 = {
    "mm_label_elimination": "অপনয়ন পদ্ধতি (Elimination)",
    "mm_label_substitution": "প্রতিস্থাপন পদ্ধতি (Substitution)",
    "mm_label_cross_multiplication": "বজ্র-গুণন পদ্ধতি (Cross-multiplication)",
    "mm_label_pairing": "জোড়া পদ্ধতি (Pairing)",
    "mm_label_term_addition": "পদগুলো যোগ করে",
    "mm_label_complement": "পরিপূরক পদ্ধতি (Complement)",
    "mm_label_identity": "অভেদ পদ্ধতি (Identity)",
    "mm_label_standard_triangles": "মানক ত্রিভুজ থেকে",
    "mm_label_position_formula": "অবস্থান সূত্র পদ্ধতি",
    "mm_label_division_method": "ভাগ পদ্ধতি (Division)",
    "mm_label_euclid_relation": "ইউক্লিড ও গুণফল সম্পর্ক ব্যবহার করে",
    "mm_label_diameter": "ব্যাস ব্যবহার করে",
    "mm_label_layers": "স্তর পদ্ধতি (Layer)",
    "mm_label_base_area": "ভূমির ক্ষেত্রফল × উচ্চতা",
    "mm_label_cone_third": "চোঙের এক-তৃতীয়াংশ",
    "mm_label_grid_counting": "একক বর্গ গুনে",
    "mm_label_side_addition": "সব বাহু যোগ করে",
    "mm_label_direct_percent": "সরাসরি শতকরা পদ্ধতি",
    "mm_label_fraction_of_whole": "সমগ্রের ভগ্নাংশ পদ্ধতি",
}

_MR_W53 = {
    "mm_label_elimination": "विलोपन पद्धत (Elimination)",
    "mm_label_substitution": "प्रतिस्थापन पद्धत (Substitution)",
    "mm_label_cross_multiplication": "वज्र-गुणाकार पद्धत (Cross-multiplication)",
    "mm_label_pairing": "जोडी पद्धत (Pairing)",
    "mm_label_term_addition": "पदे मिळवून",
    "mm_label_complement": "पूरक पद्धत (Complement)",
    "mm_label_identity": "सर्वसमिका पद्धत (Identity)",
    "mm_label_standard_triangles": "मानक त्रिकोणांवरून",
    "mm_label_position_formula": "स्थान सूत्र पद्धत",
    "mm_label_division_method": "भागाकार पद्धत (Division)",
    "mm_label_euclid_relation": "युक्लिड आणि गुणाकार संबंध वापरून",
    "mm_label_diameter": "व्यास वापरून",
    "mm_label_layers": "थर पद्धत (Layer)",
    "mm_label_base_area": "पायाचे क्षेत्रफळ × उंची",
    "mm_label_cone_third": "दंडगोलाचा एक-तृतीयांश",
    "mm_label_grid_counting": "एकक चौरस मोजून",
    "mm_label_side_addition": "सर्व बाजू मिळवून",
    "mm_label_direct_percent": "थेट टक्केवारी पद्धत",
    "mm_label_fraction_of_whole": "संपूर्णाचा अपूर्णांक पद्धत",
}

_TA_W53 = {
    "mm_label_elimination": "நீக்கல் முறை (Elimination)",
    "mm_label_substitution": "பதிலீட்டு முறை (Substitution)",
    "mm_label_cross_multiplication": "குறுக்குப் பெருக்கல் முறை (Cross-multiplication)",
    "mm_label_pairing": "இணை முறை (Pairing)",
    "mm_label_term_addition": "உறுப்புகளைக் கூட்டி",
    "mm_label_complement": "நிரப்பு முறை (Complement)",
    "mm_label_identity": "முற்றொருமை முறை (Identity)",
    "mm_label_standard_triangles": "நிலையான முக்கோணங்களிலிருந்து",
    "mm_label_position_formula": "நிலை சூத்திர முறை",
    "mm_label_division_method": "வகுத்தல் முறை (Division)",
    "mm_label_euclid_relation": "யூக்ளிட் மற்றும் பெருக்கல் தொடர்பைப் பயன்படுத்தி",
    "mm_label_diameter": "விட்டத்தைப் பயன்படுத்தி",
    "mm_label_layers": "அடுக்கு முறை (Layer)",
    "mm_label_base_area": "அடிப்பரப்பு × உயரம் முறை",
    "mm_label_cone_third": "உருளையின் மூன்றில் ஒன்று",
    "mm_label_grid_counting": "அலகு சதுரங்களை எண்ணி",
    "mm_label_side_addition": "எல்லா பக்கங்களையும் கூட்டி",
    "mm_label_direct_percent": "நேரடி சதவீத முறை",
    "mm_label_fraction_of_whole": "முழுமையின் பின்ன முறை",
}

_TE_W53 = {
    "mm_label_elimination": "తొలగింపు పద్ధతి (Elimination)",
    "mm_label_substitution": "ప్రతిక్షేపణ పద్ధతి (Substitution)",
    "mm_label_cross_multiplication": "అడ్డ గుణకార పద్ధతి (Cross-multiplication)",
    "mm_label_pairing": "జత పద్ధతి (Pairing)",
    "mm_label_term_addition": "పదాలను కూడి",
    "mm_label_complement": "పూరక పద్ధతి (Complement)",
    "mm_label_identity": "సర్వసమీకరణ పద్ధతి (Identity)",
    "mm_label_standard_triangles": "ప్రామాణిక త్రిభుజాల నుండి",
    "mm_label_position_formula": "స్థాన సూత్ర పద్ధతి",
    "mm_label_division_method": "భాగహార పద్ధతి (Division)",
    "mm_label_euclid_relation": "యూక్లిడ్ మరియు గుణకార సంబంధం ఉపయోగించి",
    "mm_label_diameter": "వ్యాసం ఉపయోగించి",
    "mm_label_layers": "పొర పద్ధతి (Layer)",
    "mm_label_base_area": "భూమి వైశాల్యం × ఎత్తు పద్ధతి",
    "mm_label_cone_third": "స్థూపంలో మూడింట ఒక వంతు",
    "mm_label_grid_counting": "ఏకాంక చతురస్రాలను లెక్కించి",
    "mm_label_side_addition": "అన్ని భుజాలను కూడి",
    "mm_label_direct_percent": "నేరుగా శాతం పద్ధతి",
    "mm_label_fraction_of_whole": "మొత్తంలో భిన్న పద్ధతి",
}

STRINGS["en"].update(_EN_W53)
STRINGS["hi"].update(_HI_W53)
STRINGS["bn"].update(_BN_W53)
STRINGS["mr"].update(_MR_W53)
STRINGS["ta"].update(_TA_W53)
STRINGS["te"].update(_TE_W53)

# Wave 53 (addendum): single-equivalent-discount label.
STRINGS["en"].update({
    "mm_label_equivalent_discount": "Single equivalent discount"})
STRINGS["hi"].update({
    "mm_label_equivalent_discount": "एकल समतुल्य छूट (Equivalent discount)"})
STRINGS["bn"].update({
    "mm_label_equivalent_discount": "একক সমতুল্য ছাড় (Equivalent discount)"})
STRINGS["mr"].update({
    "mm_label_equivalent_discount": "एकल समतुल्य सूट (Equivalent discount)"})
STRINGS["ta"].update({
    "mm_label_equivalent_discount": "ஒற்றை சமமான தள்ளுபடி (Equivalent discount)"})
STRINGS["te"].update({
    "mm_label_equivalent_discount": "ఒకే సమానమైన తగ్గింపు (Equivalent discount)"})

# Wave 87: "My Weak Topics" personal practice strings.
STRINGS["en"].update({
    "weak_heading": "My Weak Topics 🎯",
    "weak_intro": "A fresh practice set built from your own Mistake "
                  "Notebook — more questions from the topics you get "
                  "wrong most.",
    "weak_mistakes_word": "mistakes",
    "weak_start_btn": "Start my practice",
    "weak_empty": "No mistakes saved yet — nice work! Whatever you "
                  "get wrong in a quiz or test lands in your Mistake "
                  "Notebook, and your personal practice set is built "
                  "from it. Try a general practice below till then.",
    "weak_gen_failed": "We could not build a set just now — please "
                       "try again.",
    "weak_set_intro": "Your personal set — new questions from your "
                      "weakest topics. Take your time, there is no "
                      "timer.",
    "weak_summary_heading": "Topic by topic",
    "weak_improved_label": "Improved ✔",
    "weak_still_label": "Still weak — keep practising",
    "weak_kinds_label": "Question types:",
    "weak_again_btn": "Practise again",
})
STRINGS["hi"].update({
    "weak_heading": "मेरे कमज़ोर टॉपिक 🎯",
    "weak_intro": "आपकी अपनी गलती वाली नोटबुक से बना नया अभ्यास सेट — "
                  "जिन टॉपिक में सबसे ज़्यादा गलतियाँ होती हैं, उन्हीं "
                  "के ज़्यादा सवाल।",
    "weak_mistakes_word": "गलतियाँ",
    "weak_start_btn": "मेरा अभ्यास शुरू करें",
    "weak_empty": "अभी कोई गलती सेव नहीं है — बहुत बढ़िया! क्विज़ या "
                  "टेस्ट में जो सवाल गलत होगा, वह आपकी गलती वाली "
                  "नोटबुक में आएगा और उसी से आपका अपना अभ्यास सेट "
                  "बनेगा। तब तक नीचे से सामान्य अभ्यास करें।",
    "weak_gen_failed": "अभी सेट नहीं बन पाया — कृपया फिर से कोशिश करें।",
    "weak_set_intro": "आपका अपना सेट — आपके सबसे कमज़ोर टॉपिक के नए "
                      "सवाल। आराम से करें, कोई टाइमर नहीं है।",
    "weak_summary_heading": "टॉपिक के हिसाब से",
    "weak_improved_label": "सुधार हुआ ✔",
    "weak_still_label": "अभी भी कमज़ोर — अभ्यास जारी रखें",
    "weak_kinds_label": "सवालों के प्रकार:",
    "weak_again_btn": "फिर से अभ्यास करें",
})
STRINGS["bn"].update({
    "weak_heading": "আমার দুর্বল টপিক 🎯",
    "weak_intro": "আপনার নিজের ভুলের খাতা থেকে তৈরি নতুন অনুশীলনী "
                  "সেট — যে টপিকে সবচেয়ে বেশি ভুল হয়, সেই টপিকেরই "
                  "বেশি প্রশ্ন।",
    "weak_mistakes_word": "ভুল",
    "weak_start_btn": "আমার অনুশীলন শুরু করুন",
    "weak_empty": "এখনো কোনো ভুল সেভ হয়নি — দারুণ! কুইজ বা টেস্টে "
                  "যে প্রশ্ন ভুল হবে, তা আপনার ভুলের খাতায় আসবে এবং "
                  "সেখান থেকেই আপনার নিজের অনুশীলনী সেট তৈরি হবে। "
                  "ততক্ষণ নিচে থেকে সাধারণ অনুশীলন করুন।",
    "weak_gen_failed": "এখন সেট তৈরি করা যায়নি — আবার চেষ্টা করুন।",
    "weak_set_intro": "আপনার নিজের সেট — আপনার সবচেয়ে দুর্বল টপিকের "
                      "নতুন প্রশ্ন। ধীরে করুন, কোনো টাইমার নেই।",
    "weak_summary_heading": "টপিক অনুযায়ী",
    "weak_improved_label": "উন্নতি হয়েছে ✔",
    "weak_still_label": "এখনো দুর্বল — অনুশীলন চালিয়ে যান",
    "weak_kinds_label": "প্রশ্নের ধরন:",
    "weak_again_btn": "আবার অনুশীলন করুন",
})
STRINGS["mr"].update({
    "weak_heading": "माझे कमकुवत टॉपिक 🎯",
    "weak_intro": "तुमच्या स्वतःच्या चुकांच्या वहीवरून बनवलेला नवा "
                  "सराव सेट — ज्या टॉपिकमध्ये सर्वात जास्त चुका "
                  "होतात, त्याच टॉपिकचे जास्त प्रश्न।",
    "weak_mistakes_word": "चुका",
    "weak_start_btn": "माझा सराव सुरू करा",
    "weak_empty": "अजून एकही चूक सेव्ह झालेली नाही — छान! क्विझ किंवा "
                  "चाचणीत जो प्रश्न चुकल, तो तुमच्या चुकांच्या वहीत "
                  "येईल आणि त्यावरूनच तुमचा स्वतःचा सराव सेट बनेल. "
                  "तोपर्यंत खालून सामान्य सराव करा.",
    "weak_gen_failed": "आत्ता सेट बनवता आला नाही — पुन्हा प्रयत्न करा.",
    "weak_set_intro": "तुमचा स्वतःचा सेट — तुमच्या सर्वात कमकुवत "
                      "टॉपिकचे नवे प्रश्न. निवांत करा, टायमर नाही.",
    "weak_summary_heading": "टॉपिकनुसार",
    "weak_improved_label": "सुधारणा झाली ✔",
    "weak_still_label": "अजूनही कमकुवत — सराव सुरू ठेवा",
    "weak_kinds_label": "प्रश्नांचे प्रकार:",
    "weak_again_btn": "पुन्हा सराव करा",
})
STRINGS["ta"].update({
    "weak_heading": "என் பலவீனமான தலைப்புகள் 🎯",
    "weak_intro": "உங்கள் சொந்த தவறு குறிப்பேட்டிலிருந்து "
                  "உருவாக்கப்பட்ட புதிய பயிற்சித் தொகுப்பு — நீங்கள் "
                  "அதிகம் தவறு செய்யும் தலைப்புகளிலிருந்து அதிக "
                  "கேள்விகள்.",
    "weak_mistakes_word": "தவறுகள்",
    "weak_start_btn": "என் பயிற்சியைத் தொடங்கு",
    "weak_empty": "இன்னும் தவறுகள் சேமிக்கப்படவில்லை — அருமை! "
                  "வினாடி வினா அல்லது தேர்வில் நீங்கள் தவறு செய்யும் "
                  "கேள்வி உங்கள் தவறு குறிப்பேட்டில் சேரும், அதிலிருந்தே "
                  "உங்கள் தனிப்பட்ட பயிற்சித் தொகுப்பு உருவாகும். "
                  "அதுவரை கீழே பொதுப் பயிற்சியை முயற்சி செய்யுங்கள்.",
    "weak_gen_failed": "இப்போது தொகுப்பை உருவாக்க முடியவில்லை — "
                       "மீண்டும் முயற்சி செய்யுங்கள்.",
    "weak_set_intro": "உங்கள் தனிப்பட்ட தொகுப்பு — உங்கள் பலவீனமான "
                      "தலைப்புகளிலிருந்து புதிய கேள்விகள். நேரம் "
                      "எடுத்துக் கொள்ளுங்கள், டைமர் இல்லை.",
    "weak_summary_heading": "தலைப்பு வாரியாக",
    "weak_improved_label": "முன்னேற்றம் ✔",
    "weak_still_label": "இன்னும் பலவீனம் — பயிற்சியைத் தொடருங்கள்",
    "weak_kinds_label": "கேள்வி வகைகள்:",
    "weak_again_btn": "மீண்டும் பயிற்சி செய்",
})
STRINGS["te"].update({
    "weak_heading": "నా బలహీనమైన టాపిక్‌లు 🎯",
    "weak_intro": "మీ స్వంత తప్పుల నోట్‌బుక్ నుండి తయారైన కొత్త "
                  "ప్రాక్టీస్ సెట్ — మీరు ఎక్కువగా తప్పు చేసే "
                  "టాపిక్‌ల నుండే ఎక్కువ ప్రశ్నలు.",
    "weak_mistakes_word": "తప్పులు",
    "weak_start_btn": "నా ప్రాక్టీస్ ప్రారంభించండి",
    "weak_empty": "ఇంకా తప్పులు సేవ్ కాలేదు — చాలా బాగుంది! క్విజ్ "
                  "లేదా టెస్ట్‌లో మీరు తప్పు చేసిన ప్రశ్న మీ తప్పుల "
                  "నోట్‌బుక్‌లో చేరుతుంది, దాని నుండే మీ వ్యక్తిగత "
                  "ప్రాక్టీస్ సెట్ తయారవుతుంది. అప్పటివరకు కింద "
                  "సాధారణ ప్రాక్టీస్ చేయండి.",
    "weak_gen_failed": "ఇప్పుడు సెట్ తయారు చేయలేకపోయాము — మళ్లీ "
                       "ప్రయత్నించండి.",
    "weak_set_intro": "మీ వ్యక్తిగత సెట్ — మీ బలహీనమైన టాపిక్‌ల "
                      "నుండి కొత్త ప్రశ్నలు. నెమ్మదిగా చేయండి, "
                      "టైమర్ లేదు.",
    "weak_summary_heading": "టాపిక్ వారీగా",
    "weak_improved_label": "మెరుగుపడింది ✔",
    "weak_still_label": "ఇంకా బలహీనం — ప్రాక్టీస్ కొనసాగించండి",
    "weak_kinds_label": "ప్రశ్న రకాలు:",
    "weak_again_btn": "మళ్లీ ప్రాక్టీస్ చేయండి",
})

# --- Wave 98 additions: kam-net (offline) mode ------------------------------
# The one line the chat shows when the server cannot be reached AND the
# question is beyond the browser's built-in basic evaluator: honest, asks
# for a connection check and a retry — never a made-up answer. Basic sums
# are answered locally by static/offline.js and never see this line.
STRINGS["en"].update({
    "chat_offline_note": "Internet is not available right now — "
                         "please check your connection and try again."})
STRINGS["hi"].update({
    "chat_offline_note": "अभी इंटरनेट नहीं है — कृपया अपना कनेक्शन "
                         "जाँचकर फिर कोशिश कीजिए।"})
STRINGS["bn"].update({
    "chat_offline_note": "এখন ইন্টারনেট নেই — অনুগ্রহ করে সংযোগ "
                         "দেখে আবার চেষ্টা করুন।"})
STRINGS["mr"].update({
    "chat_offline_note": "आत्ता इंटरनेट नाही — कृपया कनेक्शन "
                         "तपासून पुन्हा प्रयत्न करा।"})
STRINGS["ta"].update({
    "chat_offline_note": "இப்போது இணையம் இல்லை — இணைப்பைச் "
                         "சரிபார்த்து மீண்டும் முயற்சிக்கவும்."})
STRINGS["te"].update({
    "chat_offline_note": "ప్రస్తుతం ఇంటర్నెట్ లేదు — దయచేసి "
                         "కనెక్షన్ చూసి మళ్లీ ప్రయత్నించండి."})

# Wave 89: My Progress page strings (en + hi; the other
# languages fall back to English through get_strings, as
# with other first-wave entries).
STRINGS["en"].update({
    "nav_progress": "My Progress",
    "progress_heading": "📈 My Progress",
    "progress_intro": "Your learning record on Ganitra — show "
                      "this page to your parents or teacher.",
    "progress_student_line": "Class {n} Student",
    "progress_since": "Learning with Ganitra since {date}",
    "progress_asked_label": "Questions asked",
    "progress_answered_label": "Questions answered",
    "progress_rate_text": "{pct}% of your questions got an answer",
    "progress_chats_label": "Chats",
    "progress_weekly_heading": "Questions per week",
    "progress_weekly_caption": "Questions you asked in each of "
                               "the last 8 weeks",
    "progress_weak_heading": "Topics to practise more",
    "progress_weak_empty": "No weak topics yet — great going!",
    "progress_notebook_line": "{n} questions are waiting in your "
                              "Mistake Notebook",
    "progress_notebook_btn": "See my Mistake Notebook",
    "progress_print_btn": "🖨 Print this report",
    "progress_empty_heading": "Your progress story starts here",
    "progress_empty": "Ask your first question, practise, take a "
                      "chapter test — and your record will appear "
                      "on this page.",
    "progress_ask_btn": "Ask a question",
})
STRINGS["hi"].update({
    "nav_progress": "मेरी प्रगति",
    "progress_heading": "📈 मेरी प्रगति",
    "progress_intro": "Ganitra पर आपकी पढ़ाई का रिकॉर्ड — यह पेज "
                      "अपने माता-पिता या शिक्षक को दिखाइए।",
    "progress_student_line": "कक्षा {n} के छात्र",
    "progress_since": "{date} से Ganitra के साथ पढ़ रहे हैं",
    "progress_asked_label": "पूछे गए सवाल",
    "progress_answered_label": "जवाब मिले सवाल",
    "progress_rate_text": "आपके {pct}% सवालों का जवाब मिला",
    "progress_chats_label": "चैट",
    "progress_weekly_heading": "हर हफ़्ते के सवाल",
    "progress_weekly_caption": "पिछले 8 हफ़्तों में हर हफ़्ते पूछे "
                               "गए सवाल",
    "progress_weak_heading": "इन विषयों का अभ्यास और करें",
    "progress_weak_empty": "अभी कोई कमज़ोर विषय नहीं — बहुत बढ़िया!",
    "progress_notebook_line": "आपकी गलती वाली कॉपी (Mistake "
                              "Notebook) में {n} सवाल इंतज़ार कर रहे हैं",
    "progress_notebook_btn": "मेरी Mistake Notebook देखें",
    "progress_print_btn": "🖨 यह रिपोर्ट प्रिंट करें",
    "progress_empty_heading": "आपकी प्रगति की कहानी यहाँ से शुरू होती है",
    "progress_empty": "अपना पहला सवाल पूछिए, अभ्यास कीजिए, अध्याय "
                      "परीक्षा दीजिए — और आपका रिकॉर्ड इस पेज पर "
                      "दिखने लगेगा।",
    "progress_ask_btn": "सवाल पूछिए",
})
STRINGS["bn"].update({
    "nav_progress": "আমার অগ্রগতি",
    "progress_heading": "📈 আমার অগ্রগতি",
    "progress_intro": "Ganitra-তে তোমার পড়াশোনার রেকর্ড — এই "
                      "পেজটি তোমার বাবা-মা বা শিক্ষককে দেখাও।",
    "progress_student_line": "ক্লাস {n}-এর শিক্ষার্থী",
    "progress_since": "{date} থেকে Ganitra-র সঙ্গে পড়াশোনা চলছে",
    "progress_asked_label": "জিজ্ঞাসা করা প্রশ্ন",
    "progress_answered_label": "উত্তর পাওয়া প্রশ্ন",
    "progress_rate_text": "তোমার {pct}% প্রশ্নের উত্তর মিলেছে",
    "progress_chats_label": "চ্যাট",
    "progress_weekly_heading": "প্রতি সপ্তাহের প্রশ্ন",
    "progress_weekly_caption": "গত 8 সপ্তাহের প্রতি সপ্তাহে তোমার "
                               "জিজ্ঞাসা করা প্রশ্ন",
    "progress_weak_heading": "এই বিষয়গুলো আরও অনুশীলন করো",
    "progress_weak_empty": "এখনও কোনো দুর্বল বিষয় নেই — খুব ভালো!",
    "progress_notebook_line": "তোমার ভুলের খাতায় (Mistake "
                              "Notebook) {n}টি প্রশ্ন অপেক্ষা করছে",
    "progress_notebook_btn": "আমার Mistake Notebook দেখো",
    "progress_print_btn": "🖨 এই রিপোর্ট প্রিন্ট করো",
    "progress_empty_heading": "তোমার অগ্রগতির গল্প এখান থেকে শুরু",
    "progress_empty": "তোমার প্রথম প্রশ্ন জিজ্ঞাসা করো, অনুশীলন "
                      "করো, অধ্যায় পরীক্ষা দাও — আর তোমার রেকর্ড "
                      "এই পেজে দেখা যাবে।",
    "progress_ask_btn": "প্রশ্ন জিজ্ঞাসা করো",
})
STRINGS["mr"].update({
    "nav_progress": "माझी प्रगती",
    "progress_heading": "📈 माझी प्रगती",
    "progress_intro": "Ganitra वरील तुमच्या अभ्यासाची नोंद — हे "
                      "पान तुमच्या पालकांना किंवा शिक्षकांना दाखवा.",
    "progress_student_line": "इयत्ता {n} चा विद्यार्थी",
    "progress_since": "{date} पासून Ganitra सोबत अभ्यास सुरू आहे",
    "progress_asked_label": "विचारलेले प्रश्न",
    "progress_answered_label": "उत्तर मिळालेले प्रश्न",
    "progress_rate_text": "तुमच्या {pct}% प्रश्नांची उत्तरे मिळाली",
    "progress_chats_label": "चॅट",
    "progress_weekly_heading": "प्रत्येक आठवड्याचे प्रश्न",
    "progress_weekly_caption": "गेल्या 8 आठवड्यांत प्रत्येक आठवड्यात "
                               "तुम्ही विचारलेले प्रश्न",
    "progress_weak_heading": "या विषयांचा आणखी सराव करा",
    "progress_weak_empty": "अजून कोणताही कमकुवत विषय नाही — खूप छान!",
    "progress_notebook_line": "तुमच्या चुकांच्या वहीत (Mistake "
                              "Notebook) {n} प्रश्न वाट पाहत आहेत",
    "progress_notebook_btn": "माझी Mistake Notebook पहा",
    "progress_print_btn": "🖨 हा अहवाल छापा",
    "progress_empty_heading": "तुमच्या प्रगतीची गोष्ट इथून सुरू होते",
    "progress_empty": "तुमचा पहिला प्रश्न विचारा, सराव करा, प्रकरण "
                      "चाचणी द्या — आणि तुमची नोंद या पानावर दिसेल.",
    "progress_ask_btn": "प्रश्न विचारा",
})
STRINGS["ta"].update({
    "nav_progress": "என் முன்னேற்றம்",
    "progress_heading": "📈 என் முன்னேற்றம்",
    "progress_intro": "Ganitra-இல் உங்கள் கற்றல் பதிவு — இந்தப் "
                      "பக்கத்தை உங்கள் பெற்றோர் அல்லது "
                      "ஆசிரியரிடம் காட்டுங்கள்.",
    "progress_student_line": "வகுப்பு {n} மாணவர்",
    "progress_since": "{date} முதல் Ganitra உடன் கற்று வருகிறீர்கள்",
    "progress_asked_label": "கேட்ட கேள்விகள்",
    "progress_answered_label": "பதில் கிடைத்த கேள்விகள்",
    "progress_rate_text": "உங்கள் கேள்விகளில் {pct}% "
                          "கேள்விகளுக்குப் பதில் கிடைத்தது",
    "progress_chats_label": "அரட்டைகள்",
    "progress_weekly_heading": "ஒவ்வொரு வாரமும் கேள்விகள்",
    "progress_weekly_caption": "கடந்த 8 வாரங்களில் ஒவ்வொரு "
                               "வாரமும் நீங்கள் கேட்ட கேள்விகள்",
    "progress_weak_heading": "இந்தத் தலைப்புகளை மேலும் பயிற்சி "
                             "செய்யுங்கள்",
    "progress_weak_empty": "இன்னும் பலவீனமான தலைப்புகள் இல்லை — "
                           "மிக நன்று.",
    "progress_notebook_line": "உங்கள் தவறுகள் நோட்டில் (Mistake "
                              "Notebook) {n} கேள்விகள் "
                              "காத்திருக்கின்றன",
    "progress_notebook_btn": "என் Mistake Notebook ஐப் பாருங்கள்",
    "progress_print_btn": "🖨 இந்த அறிக்கையை அச்சிடுங்கள்",
    "progress_empty_heading": "உங்கள் முன்னேற்றக் கதை இங்கிருந்து "
                              "தொடங்குகிறது",
    "progress_empty": "உங்கள் முதல் கேள்வியைக் கேளுங்கள், பயிற்சி "
                      "செய்யுங்கள், அத்தியாயத் தேர்வு எழுதுங்கள் — "
                      "உங்கள் பதிவு இந்தப் பக்கத்தில் தோன்றும்.",
    "progress_ask_btn": "கேள்வி கேளுங்கள்",
})
STRINGS["te"].update({
    "nav_progress": "నా పురోగతి",
    "progress_heading": "📈 నా పురోగతి",
    "progress_intro": "Ganitra లో మీ అభ్యాస రికార్డు — ఈ పేజీని "
                      "మీ తల్లిదండ్రులకు లేదా ఉపాధ్యాయుడికి "
                      "చూపించండి.",
    "progress_student_line": "{n} తరగతి విద్యార్థి",
    "progress_since": "{date} నుండి Ganitra తో నేర్చుకుంటున్నారు",
    "progress_asked_label": "అడిగిన ప్రశ్నలు",
    "progress_answered_label": "సమాధానం దొరికిన ప్రశ్నలు",
    "progress_rate_text": "మీ ప్రశ్నల్లో {pct}% ప్రశ్నలకు "
                          "సమాధానం దొరికింది",
    "progress_chats_label": "చాట్‌లు",
    "progress_weekly_heading": "ప్రతి వారం ప్రశ్నలు",
    "progress_weekly_caption": "గత 8 వారాల్లో ప్రతి వారం మీరు "
                               "అడిగిన ప్రశ్నలు",
    "progress_weak_heading": "ఈ అంశాలను మరింత సాధన చేయండి",
    "progress_weak_empty": "ఇంకా బలహీనమైన అంశాలు లేవు — చాలా "
                           "బాగుంది.",
    "progress_notebook_line": "మీ తప్పుల నోట్‌బుక్ (Mistake "
                              "Notebook) లో {n} ప్రశ్నలు వేచి "
                              "ఉన్నాయి",
    "progress_notebook_btn": "నా Mistake Notebook చూడండి",
    "progress_print_btn": "🖨 ఈ నివేదికను ప్రింట్ చేయండి",
    "progress_empty_heading": "మీ పురోగతి కథ ఇక్కడి నుండి "
                              "మొదలవుతుంది",
    "progress_empty": "మీ మొదటి ప్రశ్న అడగండి, సాధన చేయండి, "
                      "అధ్యాయ పరీక్ష రాయండి — మీ రికార్డు ఈ "
                      "పేజీలో కనిపిస్తుంది.",
    "progress_ask_btn": "ప్రశ్న అడగండి",
})


# --- Wave 139 (end-of-file pin): system messages in STRINGS itself ---------
# Companion to the get_strings pin above: rewrite every language's
# SYSTEM_MESSAGE_KEYS values to the English canonical text, so the
# Devanagari (and Bengali/Tamil/Telugu) versions are gone from the
# shipped string tables themselves, not just from one call path.
# Key sets are untouched — i18n completeness is preserved.
for _code in list(STRINGS):
    for _key in SYSTEM_MESSAGE_KEYS:
        if _key in STRINGS[_code] and _key in STRINGS["en"]:
            STRINGS[_code][_key] = STRINGS["en"][_key]
del _code, _key


# ---------------------------------------------------------------------------
# Wave 233 (polish sweep): the group empty-chat hint, the group
# route notices/errors that app.py used to hard-code, the chat
# rate-limit line api.py used to hard-code, the CSRF 403 texts
# security.py used to hard-code, and the localised 404/500
# error-page lines. Every key exists in all 6 languages (the
# house completeness rule). NONE of these keys joins
# SYSTEM_MESSAGE_KEYS — that Wave-139 pin exists to keep
# system notices in English/Hinglish, and these strings are
# precisely the ones that must follow the student's language.
# The group keys' "en" values keep the group's established
# Hinglish-Roman house voice (the group pages are Hinglish by
# design); the other languages carry real translations.
# ---------------------------------------------------------------------------

STRINGS["en"].update({
    "group_empty_hint": "Abhi koi message nahi. Pehla message "
                        "likho — Ganitra yahan chup rehta hai, "
                        "lekin maths ka sawal puchega to khud "
                        "jawab de dega. Naam lekar bulao — "
                        "“Ganitra, …” — to kisi bhi topic par "
                        "jawab milega.",
    "group_err_not_member": "Group nahi mila, ya tum iske "
                            "member nahi ho.",
    "group_notice_member_added": "Member add ho gaya.",
    "group_notice_member_removed": "Member hata diya gaya.",
    "group_notice_closed": "Group band kar diya gaya.",
    "group_notice_reported": "Report bhej di gayi. Dhanyavaad!",
    "api_rate_limited": "Too many questions at once — please "
                        "wait a minute and try again.",
    "csrf_not_verified": "This request could not be verified. "
                         "Please reload the page and try again.",
    "csrf_page_text": "This request could not be verified, so "
                      "it was not carried out. Please go back, "
                      "reload the page and try again.",
    "csrf_back_home": "Back to Ganitra",
    "error_page_not_found": "This page could not be found. "
                            "The link may be old or mistyped.",
    "error_page_server": "Something went wrong on our side. "
                         "Please wait a moment and try again.",
    "error_page_home": "Back to Ganitra",
})
STRINGS["hi"].update({
    "group_empty_hint": "अभी कोई संदेश नहीं है। पहला संदेश "
                        "लिखो — Ganitra यहाँ चुप रहता है, "
                        "लेकिन गणित का सवाल पूछते ही खुद जवाब "
                        "दे देता है। नाम लेकर बुलाओ — "
                        "“Ganitra, …” — तो किसी भी विषय पर "
                        "जवाब मिलेगा।",
    "group_err_not_member": "ग्रुप नहीं मिला, या तुम इसके "
                            "सदस्य नहीं हो।",
    "group_notice_member_added": "सदस्य जोड़ दिया गया।",
    "group_notice_member_removed": "सदस्य हटा दिया गया।",
    "group_notice_closed": "ग्रुप बंद कर दिया गया।",
    "group_notice_reported": "रिपोर्ट भेज दी गई। धन्यवाद!",
    "api_rate_limited": "एक साथ बहुत सारे सवाल — कृपया एक "
                        "मिनट रुककर फिर प्रयास कीजिए।",
    "csrf_not_verified": "यह अनुरोध सत्यापित नहीं हो सका। "
                         "कृपया पेज फिर से लोड करके दोबारा "
                         "प्रयास कीजिए।",
    "csrf_page_text": "यह अनुरोध सत्यापित नहीं हो सका, इसलिए "
                      "यह पूरा नहीं किया गया। कृपया वापस "
                      "जाकर पेज फिर से लोड करके दोबारा "
                      "प्रयास कीजिए।",
    "csrf_back_home": "Ganitra पर वापस",
    "error_page_not_found": "यह पेज नहीं मिला। लिंक पुराना हो "
                            "सकता है या ग़लत लिखा गया होगा।",
    "error_page_server": "हमारी तरफ़ से कुछ गड़बड़ हो गई। "
                         "कृपया थोड़ी देर रुककर फिर प्रयास "
                         "कीजिए।",
    "error_page_home": "Ganitra पर वापस",
})
STRINGS["bn"].update({
    "group_empty_hint": "এখনো কোনো বার্তা নেই। প্রথম বার্তাটি "
                        "লেখো — Ganitra এখানে চুপ থাকে, "
                        "কিন্তু গণিতের প্রশ্ন করলেই নিজে "
                        "উত্তর দিয়ে দেয়। নাম ধরে ডাকো — "
                        "“Ganitra, …” — তাহলে যেকোনো বিষয়ে "
                        "উত্তর মিলবে।",
    "group_err_not_member": "গ্রুপ পাওয়া যায়নি, অথবা তুমি "
                            "এর সদস্য নও।",
    "group_notice_member_added": "সদস্য যোগ করা হয়েছে।",
    "group_notice_member_removed": "সদস্যকে সরিয়ে দেওয়া "
                                   "হয়েছে।",
    "group_notice_closed": "গ্রুপ বন্ধ করে দেওয়া হয়েছে।",
    "group_notice_reported": "রিপোর্ট পাঠানো হয়েছে। ধন্যবাদ!",
    "api_rate_limited": "একসাথে অনেক প্রশ্ন — অনুগ্রহ করে এক "
                        "মিনিট অপেক্ষা করে আবার চেষ্টা করুন।",
    "csrf_not_verified": "এই অনুরোধটি যাচাই করা যায়নি। "
                         "অনুগ্রহ করে পেজটি আবার লোড করে "
                         "চেষ্টা করুন।",
    "csrf_page_text": "এই অনুরোধটি যাচাই করা যায়নি, তাই এটি "
                      "সম্পন্ন করা হয়নি। অনুগ্রহ করে ফিরে "
                      "গিয়ে পেজটি আবার লোড করে চেষ্টা করুন।",
    "csrf_back_home": "Ganitra-তে ফিরে যান",
    "error_page_not_found": "এই পেজটি পাওয়া যায়নি। লিংকটি "
                            "পুরনো হতে পারে বা ভুল লেখা "
                            "হয়েছে।",
    "error_page_server": "আমাদের দিকে কিছু সমস্যা হয়েছে। "
                         "অনুগ্রহ করে কিছুক্ষণ অপেক্ষা করে "
                         "আবার চেষ্টা করুন।",
    "error_page_home": "Ganitra-তে ফিরে যান",
})
STRINGS["mr"].update({
    "group_empty_hint": "अजून एकही संदेश नाही. पहिला संदेश "
                        "लिहा — Ganitra इथे शांत राहतो, पण "
                        "गणिताचा प्रश्न विचारताच स्वतः उत्तर "
                        "देतो. नाव घेऊन बोलवा — “Ganitra, …” "
                        "— तर कोणत्याही विषयावर उत्तर मिळेल.",
    "group_err_not_member": "गट सापडला नाही, किंवा तुम्ही "
                            "याचे सदस्य नाही.",
    "group_notice_member_added": "सदस्य जोडला गेला.",
    "group_notice_member_removed": "सदस्य काढून टाकला गेला.",
    "group_notice_closed": "गट बंद केला गेला.",
    "group_notice_reported": "अहवाल पाठवला गेला. धन्यवाद!",
    "api_rate_limited": "एकाच वेळी खूप प्रश्न — कृपया एक "
                        "मिनिट थांबून पुन्हा प्रयत्न करा.",
    "csrf_not_verified": "ही विनंती पडताळता आली नाही. कृपया "
                         "पेज पुन्हा लोड करून प्रयत्न करा.",
    "csrf_page_text": "ही विनंती पडताळता आली नाही, त्यामुळे "
                      "ती पूर्ण केली गेली नाही. कृपया मागे "
                      "जाऊन पेज पुन्हा लोड करून प्रयत्न करा.",
    "csrf_back_home": "Ganitra वर परत",
    "error_page_not_found": "हे पेज सापडले नाही. लिंक जुनी "
                            "असू शकते किंवा चुकीची लिहिली "
                            "गेली असेल.",
    "error_page_server": "आमच्या बाजूने काहीतरी चुकले. कृपया "
                         "थोडा वेळ थांबून पुन्हा प्रयत्न करा.",
    "error_page_home": "Ganitra वर परत",
})
STRINGS["ta"].update({
    "group_empty_hint": "இன்னும் செய்திகள் இல்லை. முதல் "
                        "செய்தியை எழுதுங்கள் — Ganitra "
                        "இங்கே அமைதியாக இருக்கும், ஆனால் "
                        "கணிதக் கேள்வி கேட்டால் தானே பதில் "
                        "தரும். பெயர் சொல்லி அழைத்தால் — "
                        "“Ganitra, …” — எந்தத் தலைப்பிலும் "
                        "பதில் கிடைக்கும்.",
    "group_err_not_member": "குழு கிடைக்கவில்லை, அல்லது "
                            "நீங்கள் இதன் உறுப்பினர் இல்லை.",
    "group_notice_member_added": "உறுப்பினர் "
                                 "சேர்க்கப்பட்டார்.",
    "group_notice_member_removed": "உறுப்பினர் "
                                   "நீக்கப்பட்டார்.",
    "group_notice_closed": "குழு மூடப்பட்டது.",
    "group_notice_reported": "புகார் அனுப்பப்பட்டது. நன்றி!",
    "api_rate_limited": "ஒரே நேரத்தில் பல கேள்விகள் — ஒரு "
                        "நிமிடம் காத்திருந்து மீண்டும் "
                        "முயற்சிக்கவும்.",
    "csrf_not_verified": "இந்தக் கோரிக்கையைச் சரிபார்க்க "
                         "முடியவில்லை. பக்கத்தை மீண்டும் "
                         "ஏற்றி முயற்சிக்கவும்.",
    "csrf_page_text": "இந்தக் கோரிக்கையைச் சரிபார்க்க "
                      "முடியவில்லை, எனவே அது "
                      "நிறைவேற்றப்படவில்லை. திரும்பிச் "
                      "சென்று பக்கத்தை மீண்டும் ஏற்றி "
                      "முயற்சிக்கவும்.",
    "csrf_back_home": "Ganitra-க்குத் திரும்பு",
    "error_page_not_found": "இந்தப் பக்கம் கிடைக்கவில்லை. "
                            "இணைப்பு பழையதாகவோ தவறாகத் "
                            "தட்டச்சு செய்யப்பட்டதாகவோ "
                            "இருக்கலாம்.",
    "error_page_server": "எங்கள் பக்கம் ஏதோ தவறு "
                         "நடந்துவிட்டது. சிறிது நேரம் "
                         "காத்திருந்து மீண்டும் "
                         "முயற்சிக்கவும்.",
    "error_page_home": "Ganitra-க்குத் திரும்பு",
})
STRINGS["te"].update({
    "group_empty_hint": "ఇంకా సందేశాలు లేవు. మొదటి సందేశం "
                        "రాయండి — Ganitra ఇక్కడ మౌనంగా "
                        "ఉంటుంది, కానీ గణిత ప్రశ్న అడిగితే "
                        "తానే సమాధానం ఇస్తుంది. పేరు పెట్టి "
                        "పిలిస్తే — “Ganitra, …” — ఏ "
                        "అంశంపైనైనా సమాధానం లభిస్తుంది.",
    "group_err_not_member": "గ్రూప్ దొరకలేదు, లేదా మీరు "
                            "దీని సభ్యులు కాదు.",
    "group_notice_member_added": "సభ్యుడు చేర్చబడ్డాడు.",
    "group_notice_member_removed": "సభ్యుడు "
                                   "తీసివేయబడ్డాడు.",
    "group_notice_closed": "గ్రూప్ మూసివేయబడింది.",
    "group_notice_reported": "నివేదిక పంపబడింది. "
                             "ధన్యవాదాలు!",
    "api_rate_limited": "ఒకేసారి చాలా ప్రశ్నలు — దయచేసి ఒక "
                        "నిమిషం వేచి మళ్లీ ప్రయత్నించండి.",
    "csrf_not_verified": "ఈ అభ్యర్థనను ధృవీకరించలేకపోయాము. "
                         "దయచేసి పేజీని మళ్లీ లోడ్ చేసి "
                         "ప్రయత్నించండి.",
    "csrf_page_text": "ఈ అభ్యర్థనను ధృవీకరించలేకపోయాము, "
                      "కాబట్టి అది అమలు కాలేదు. దయచేసి "
                      "వెనక్కి వెళ్లి పేజీని మళ్లీ లోడ్ "
                      "చేసి ప్రయత్నించండి.",
    "csrf_back_home": "Ganitra కు తిరిగి వెళ్లండి",
    "error_page_not_found": "ఈ పేజీ కనబడలేదు. లింక్ పాతది "
                            "కావచ్చు లేదా తప్పుగా టైప్ చేసి "
                            "ఉండవచ్చు.",
    "error_page_server": "మా వైపు ఏదో తప్పు జరిగింది. "
                         "దయచేసి కొంచెం సేపు వేచి మళ్లీ "
                         "ప్రయత్నించండి.",
    "error_page_home": "Ganitra కు తిరిగి వెళ్లండి",
})

# Wave 386: complete Bengali labels for the newer quiz and
# parent-account summaries (keep every supported language key-aligned).
STRINGS["bn"].update({
    "quiz_topic_circles": "বৃত্ত",
    "parent_account_note": (
        "মনে রাখুন: এই গণনাগুলি শিক্ষার্থীর Ganitra অ্যাকাউন্ট থেকে নেওয়া — "
        "My Progress-এ দেখানো প্রশ্ন করা ও প্রশ্নের উত্তর দেওয়ার একই গণনা।"
    ),
    "parent_account_stars_rule": (
        "তারকা গণনার নিয়ম: প্রতি ৫টি উত্তর দেওয়া প্রশ্নের জন্য ১টি তারকা, "
        "এবং ৮০% বা তার বেশি নম্বর পাওয়া প্রতিটি পরীক্ষার জন্য আরও ১টি তারকা।"
    ),
})

# Wave 386: keep Marathi aligned with the newer quiz and
# parent-account summary keys as well.
STRINGS["mr"].update({
    "quiz_topic_circles": "वर्तुळे",
    "parent_account_note": (
        "लक्षात ठेवा: ही मोजणी विद्यार्थ्याच्या Ganitra खात्यातून घेतली आहे — "
        "My Progress मध्ये दाखवलेली प्रश्न विचारण्याची आणि उत्तर देण्याची तीच मोजणी."
    ),
    "parent_account_stars_rule": (
        "ताऱ्यांची मोजणी: प्रत्येक ५ उत्तर दिलेल्या प्रश्नांसाठी १ तारा, "
        "आणि ८०% किंवा अधिक गुण मिळवलेल्या प्रत्येक चाचणीसाठी आणखी १ तारा."
    ),
})

# Wave 386: complete Tamil and Telugu progress/quiz labels.
STRINGS["ta"].update({
    "quiz_topic_circles": "வட்டங்கள்",
    "parent_account_note": (
        "கவனிக்கவும்: இந்த எண்ணிக்கைகள் மாணவரின் Ganitra கணக்கிலிருந்து "
        "எடுக்கப்பட்டவை — My Progress-இல் காட்டப்படும் கேள்விகள் கேட்டதும் "
        "பதிலளித்ததும் ஆகிய அதே எண்ணிக்கைகள்."
    ),
    "parent_account_stars_rule": (
        "நட்சத்திரங்கள் கணக்கிடும் முறை: பதிலளிக்கப்பட்ட ஒவ்வொரு 5 கேள்விகளுக்கும் "
        "1 நட்சத்திரம், மேலும் 80% அல்லது அதற்கு மேல் மதிப்பெண் பெறும் ஒவ்வொரு "
        "தேர்வுக்கும் கூடுதலாக 1 நட்சத்திரம்."
    ),
})
STRINGS["te"].update({
    "quiz_topic_circles": "వృత్తాలు",
    "parent_account_note": (
        "దయచేసి గమనించండి: ఈ లెక్కలు విద్యార్థి Ganitra ఖాతా నుండి తీసుకున్నవి — "
        "My Progress‌లో చూపించే ప్రశ్నలు అడిగినవి మరియు సమాధానాలు ఇచ్చినవి "
        "అనే అదే లెక్కలు."
    ),
    "parent_account_stars_rule": (
        "నక్షత్రాల లెక్కింపు: సమాధానం ఇచ్చిన ప్రతి 5 ప్రశ్నలకు 1 నక్షత్రం, "
        "అలాగే 80% లేదా అంతకంటే ఎక్కువ మార్కులు పొందిన ప్రతి పరీక్షకు "
        "మరో 1 నక్షత్రం."
    ),
})

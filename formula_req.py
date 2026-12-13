"""Formula-list + named-formula intent (Waves 374 + 383).

Suraj, 12 Dec 2026: "diff ke formula list chahiye" must
not fall through the solver/AI chain into "Server is
slow" — then: "ek diff formula hi nhi all topics ke
formula hone chahiye", and "jo bhi formula mange wo
milna chahiye — ek formula bhi, kisi bhi topic/class
ka, naam se mange toh wahi formula turant sahi mile."

A formula is verified static content: every topic's
formula list, and every single named formula, is served
locally and instantly in the student's own language
flavour (English / Hinglish-Roman / Hindi-Devanagari),
never depending on an AI leg.  Concrete problems
("differentiate x^2", "sin x ka derivative batao",
"2x + 3 = 7 solve karo") are never captured: the vetoes
run first, exactly like notes_req / practice_req.
"""

import re

_FORMULA_WORDS = (
    "formula", "formulas", "formulae", "sutra", "sutras",
    "सूत्र", "सूत्रों", "फॉर्मूला", "फार्मूला", "फॉर्मूले",
)
_STRONG_LIST_WORDS = (
    "list", "sare", "saare", "sab", "all", "table",
    "chart", "suchi", "सूची", "सारे", "सब", "सभी",
    "formulas", "formulae", "सूत्रों",
)
_ASK_WORDS = (
    "chahiye", "batao", "bata", "do", "dijiye", "kya hai",
    "चाहिए", "बताओ", "दो", "क्या है", "ke formula",
    "ka formula", "के सूत्र", "का सूत्र",
)

# ------------------------------------------------------------------
# Differentiation (Wave 374 content, kept verbatim)
# ------------------------------------------------------------------
_DIFF_HEADS = {
    "en": "Differentiation — Formula List",
    "roman": "Differentiation — Formula List",
    "dev": "अवकलन (Differentiation) — सूत्र सूची",
}
_DIFF_TAILS = {
    "en": "Send any differentiation question and I will "
          "solve it step by step with these formulas.",
    "roman": "Ab koi bhi differentiation ka sawal bhejo, "
             "inhi formulas se step by step solve karke "
             "dunga.",
    "dev": "अब कोई भी अवकलन का सवाल भेजो, इन्हीं सूत्रों "
           "से step by step हल करके दूँगा।",
}
_DIFF_GROUP_HEADS = {
    "en": ("Basic formulas", "Trigonometric formulas",
           "Inverse trigonometric formulas",
           "Exponential and logarithmic formulas",
           "Rules of differentiation"),
    "roman": ("Basic formulas", "Trigonometry ke formulas",
              "Inverse trigonometry ke formulas",
              "Exponential aur logarithmic formulas",
              "Differentiation ke rules"),
    "dev": ("मूल सूत्र", "त्रिकोणमितीय सूत्र",
            "प्रतिलोम त्रिकोणमितीय सूत्र",
            "घातांकीय और लघुगणकीय सूत्र",
            "अवकलन के नियम"),
}
_DIFF_GROUPS = (
    (
        "d/dx (c) = 0   (c = constant)",
        "d/dx (x) = 1",
        "d/dx (xⁿ) = n·xⁿ⁻¹",
        "d/dx (√x) = 1/(2√x)",
        "d/dx (1/x) = −1/x²",
        "d/dx (1/xⁿ) = −n/xⁿ⁺¹",
    ),
    (
        "d/dx (sin x) = cos x",
        "d/dx (cos x) = −sin x",
        "d/dx (tan x) = sec²x",
        "d/dx (cot x) = −cosec²x",
        "d/dx (sec x) = sec x · tan x",
        "d/dx (cosec x) = −cosec x · cot x",
    ),
    (
        "d/dx (sin⁻¹x) = 1/√(1−x²)",
        "d/dx (cos⁻¹x) = −1/√(1−x²)",
        "d/dx (tan⁻¹x) = 1/(1+x²)",
        "d/dx (cot⁻¹x) = −1/(1+x²)",
        "d/dx (sec⁻¹x) = 1/(|x|√(x²−1))",
        "d/dx (cosec⁻¹x) = −1/(|x|√(x²−1))",
    ),
    (
        "d/dx (eˣ) = eˣ",
        "d/dx (aˣ) = aˣ · log a",
        "d/dx (log x) = 1/x",
        "d/dx (logₐx) = 1/(x · log a)",
    ),
    (
        "Sum/Difference: d/dx (u ± v) = du/dx ± dv/dx",
        "Product: d/dx (u·v) = u·(dv/dx) + v·(du/dx)",
        "Quotient: d/dx (u/v) = "
        "[v·(du/dx) − u·(dv/dx)] / v²",
        "Chain: d/dx f(g(x)) = f′(g(x)) · g′(x)",
        "Constant multiple: d/dx (c·u) = c·(du/dx)",
    ),
)


def _diff_groups(flavour):
    return [(head, head, head, list(group))
            for head, group in
            zip(_DIFF_GROUP_HEADS[flavour], _DIFF_GROUPS)]


# ------------------------------------------------------------------
# Topic registry.  Order matters: longer / more specific
# topics first (differential equations before
# differentiation, 3D geometry before geometry, inverse
# trig inside trigonometry, mensuration before geometry
# for area/volume asks, ...).  Each group is
# (head_en, head_roman, head_dev, [formula lines]).
# Notation is plain unicode so chat / copy / voice all
# show the same thing.
# ------------------------------------------------------------------
def _g(en, roman, dev, lines):
    return (en, roman, dev, list(lines))


_TOPICS = {}


def _topic(key, aliases, name_en, name_dev, groups):
    _TOPICS[key] = {
        "aliases": aliases, "name_en": name_en,
        "name_dev": name_dev, "groups": groups,
    }


_topic(
    "differential_equations",
    ("differential equation", "differential equations",
     "avakal samikaran", "अवकल समीकरण"),
    "Differential Equations", "अवकल समीकरण",
    [
        _g("Basics", "Basics", "मूल बातें", [
            "Order = sabse bada derivative; "
            "Degree = us derivative ki power",
            "General solution me arbitrary constants = order",
            "Particular solution: constants ki value "
            "condition se milti hai",
        ]),
        _g("Variable separable", "Variable separable",
           "चर पृथक्करण", [
            "dy/dx = f(x)·g(y)  ⇒  ∫dy/g(y) = ∫f(x)dx + C",
        ]),
        _g("Homogeneous", "Homogeneous", "समघात", [
            "dy/dx = F(y/x):  y = vx rakho, "
            "dy/dx = v + x·dv/dx",
        ]),
        _g("Linear equation", "Linear equation",
           "रैखिक समीकरण", [
            "dy/dx + P(x)·y = Q(x)",
            "Integrating Factor: IF = e^(∫P dx)",
            "Solution: y·(IF) = ∫Q·(IF) dx + C",
            "dx/dy + P(y)·x = Q(y):  IF = e^(∫P dy), "
            "x·(IF) = ∫Q·(IF) dy + C",
        ]),
    ])

_topic(
    "differentiation",
    ("differentiation", "derivative", "derivatives",
     "diff", "avkalan", "avakalan", "अवकलन",
     "डिफरेंशिएशन", "डेरिवेटिव"),
    "Differentiation", "अवकलन (Differentiation)", None)

_topic(
    "integration",
    ("integration", "integral", "integrals", "samakalan",
     "समाकलन", "इंटीग्रेशन"),
    "Integration", "समाकलन",
    [
        _g("Basic formulas", "Basic formulas", "मूल सूत्र", [
            "∫xⁿ dx = xⁿ⁺¹/(n+1) + C   (n ≠ −1)",
            "∫1/x dx = log|x| + C",
            "∫eˣ dx = eˣ + C",
            "∫aˣ dx = aˣ/log a + C",
            "∫1 dx = x + C",
            "∫1/√x dx = 2√x + C",
        ]),
        _g("Trigonometric formulas",
           "Trigonometry ke formulas", "त्रिकोणमितीय सूत्र", [
            "∫sin x dx = −cos x + C",
            "∫cos x dx = sin x + C",
            "∫tan x dx = log|sec x| + C",
            "∫cot x dx = log|sin x| + C",
            "∫sec x dx = log|sec x + tan x| + C",
            "∫cosec x dx = log|cosec x − cot x| + C",
            "∫sec²x dx = tan x + C",
            "∫cosec²x dx = −cot x + C",
            "∫sec x·tan x dx = sec x + C",
            "∫cosec x·cot x dx = −cosec x + C",
        ]),
        _g("Standard forms", "Standard forms",
           "मानक रूप", [
            "∫dx/(x²+a²) = (1/a)·tan⁻¹(x/a) + C",
            "∫dx/(x²−a²) = (1/2a)·log|(x−a)/(x+a)| + C",
            "∫dx/(a²−x²) = (1/2a)·log|(a+x)/(a−x)| + C",
            "∫dx/√(a²−x²) = sin⁻¹(x/a) + C",
            "∫dx/√(x²+a²) = log|x + √(x²+a²)| + C",
            "∫dx/√(x²−a²) = log|x + √(x²−a²)| + C",
            "∫√(a²−x²) dx = (x/2)√(a²−x²) "
            "+ (a²/2)·sin⁻¹(x/a) + C",
            "∫√(x²+a²) dx = (x/2)√(x²+a²) "
            "+ (a²/2)·log|x + √(x²+a²)| + C",
            "∫√(x²−a²) dx = (x/2)√(x²−a²) "
            "− (a²/2)·log|x + √(x²−a²)| + C",
        ]),
        _g("Rules and definite integral",
           "Rules aur definite integral",
           "नियम और निश्चित समाकलन", [
            "∫[f(x) ± g(x)] dx = ∫f(x) dx ± ∫g(x) dx",
            "∫k·f(x) dx = k·∫f(x) dx",
            "By parts: ∫u·v dx = u·∫v dx "
            "− ∫[(du/dx)·∫v dx] dx",
            "ILATE order: Inverse, Log, Algebraic, "
            "Trigonometric, Exponential",
            "∫ₐᵇ f(x) dx = F(b) − F(a),  jahan F′ = f",
            "∫ₐᵇ f(x) dx = ∫ₐᵇ f(a+b−x) dx",
            "∫₀ᵃ f(x) dx = ∫₀ᵃ f(a−x) dx",
            "∫₋ₐᵃ f(x) dx = 2∫₀ᵃ f(x) dx (f even), "
            "= 0 (f odd)",
            "∫ₐᵇ f(x) dx = −∫ᵇₐ f(x) dx;  ∫ₐᵃ f(x) dx = 0",
        ]),
    ])

_topic(
    "limits",
    ("limit", "limits", "continuity", "differentiability",
     "seema", "सीमा", "सांतत्य", "अवकलनीयता"),
    "Limits, Continuity and Differentiability",
    "सीमा, सांतत्य और अवकलनीयता",
    [
        _g("Standard limits", "Standard limits",
           "मानक सीमाएँ", [
            "lim(x→0) sin x/x = 1",
            "lim(x→0) tan x/x = 1",
            "lim(x→0) (1−cos x)/x² = 1/2",
            "lim(x→0) (eˣ−1)/x = 1",
            "lim(x→0) log(1+x)/x = 1",
            "lim(x→0) (aˣ−1)/x = log a",
            "lim(x→∞) (1+1/x)ˣ = e",
            "lim(x→a) (xⁿ−aⁿ)/(x−a) = n·aⁿ⁻¹",
            "lim(x→0) (1+x)^(1/x) = e",
        ]),
        _g("Algebra of limits", "Limits ke rules",
           "सीमा के नियम", [
            "lim[f ± g] = lim f ± lim g",
            "lim[f·g] = lim f · lim g",
            "lim[f/g] = lim f / lim g   (lim g ≠ 0)",
            "0/0 ya ∞/∞ form: factor / rationalise / "
            "L'Hôpital (numerator aur denominator ka "
            "alag-alag derivative)",
        ]),
        _g("Continuity and differentiability",
           "Continuity aur differentiability",
           "सांतत्य और अवकलनीयता", [
            "f, x = a par continuous ⟺ "
            "lim(x→a⁻) f = lim(x→a⁺) f = f(a)",
            "Differentiable ⟹ continuous hamesha; "
            "continuous ⟹ differentiable zaroori nahi",
            "f′(a) = lim(h→0) [f(a+h) − f(a)]/h",
            "Left derivative = right derivative ho "
            "tabhi differentiable",
        ]),
    ])

_topic(
    "trigonometry",
    ("trigonometry", "trigonometric", "trig",
     "trikonmiti", "त्रिकोणमिति", "inverse trig",
     "inverse trigonometric", "height and distance",
     "heights and distances"),
    "Trigonometry", "त्रिकोणमिति",
    [
        _g("Basic ratios and identities",
           "Basic ratios aur identities",
           "मूल अनुपात और सर्वसमिकाएँ", [
            "sin θ = Lamb/Karn, cos θ = Aadhar/Karn, "
            "tan θ = Lamb/Aadhar",
            "cosec θ = 1/sin θ, sec θ = 1/cos θ, "
            "cot θ = 1/tan θ",
            "sin²θ + cos²θ = 1",
            "1 + tan²θ = sec²θ",
            "1 + cot²θ = cosec²θ",
            "tan θ = sin θ/cos θ,  cot θ = cos θ/sin θ",
        ]),
        _g("Complementary angles", "Complementary angles",
           "पूरक कोण", [
            "sin(90°−θ) = cos θ,  cos(90°−θ) = sin θ",
            "tan(90°−θ) = cot θ,  cot(90°−θ) = tan θ",
            "sec(90°−θ) = cosec θ,  cosec(90°−θ) = sec θ",
        ]),
        _g("Compound angles", "Compound angles (A ± B)",
           "संयुक्त कोण (A ± B)", [
            "sin(A+B) = sin A cos B + cos A sin B",
            "sin(A−B) = sin A cos B − cos A sin B",
            "cos(A+B) = cos A cos B − sin A sin B",
            "cos(A−B) = cos A cos B + sin A sin B",
            "tan(A+B) = (tan A + tan B)/(1 − tan A tan B)",
            "tan(A−B) = (tan A − tan B)/(1 + tan A tan B)",
        ]),
        _g("Double and triple angles",
           "Double aur triple angle",
           "द्विकोण और त्रिकोण", [
            "sin 2A = 2 sin A cos A = 2 tan A/(1+tan²A)",
            "cos 2A = cos²A − sin²A = 2cos²A − 1 "
            "= 1 − 2sin²A = (1−tan²A)/(1+tan²A)",
            "tan 2A = 2 tan A/(1 − tan²A)",
            "sin 3A = 3 sin A − 4 sin³A",
            "cos 3A = 4 cos³A − 3 cos A",
            "tan 3A = (3 tan A − tan³A)/(1 − 3 tan²A)",
            "sin(A/2) = ±√[(1−cos A)/2],  "
            "cos(A/2) = ±√[(1+cos A)/2]",
            "tan(A/2) = sin A/(1+cos A) = (1−cos A)/sin A",
        ]),
        _g("Product and sum formulas",
           "Product aur sum formulas",
           "गुणन और योग सूत्र", [
            "2 sin A cos B = sin(A+B) + sin(A−B)",
            "2 cos A sin B = sin(A+B) − sin(A−B)",
            "2 cos A cos B = cos(A+B) + cos(A−B)",
            "2 sin A sin B = cos(A−B) − cos(A+B)",
            "sin C + sin D = 2 sin[(C+D)/2] cos[(C−D)/2]",
            "sin C − sin D = 2 cos[(C+D)/2] sin[(C−D)/2]",
            "cos C + cos D = 2 cos[(C+D)/2] cos[(C−D)/2]",
            "cos C − cos D = −2 sin[(C+D)/2] sin[(C−D)/2]",
        ]),
        _g("Triangle rules", "Triangle ke rules",
           "त्रिभुज के नियम", [
            "Sine rule: a/sin A = b/sin B = c/sin C = 2R",
            "Cosine rule: cos A = (b²+c²−a²)/(2bc)",
            "Projection: a = b cos C + c cos B",
            "Area = (1/2)·a·b·sin C",
        ]),
        _g("Inverse trigonometric",
           "Inverse trigonometry",
           "प्रतिलोम त्रिकोणमिति", [
            "sin⁻¹x + cos⁻¹x = π/2",
            "tan⁻¹x + cot⁻¹x = π/2",
            "sec⁻¹x + cosec⁻¹x = π/2",
            "tan⁻¹x + tan⁻¹y = tan⁻¹[(x+y)/(1−xy)]",
            "tan⁻¹x − tan⁻¹y = tan⁻¹[(x−y)/(1+xy)]",
            "2 tan⁻¹x = sin⁻¹[2x/(1+x²)] "
            "= cos⁻¹[(1−x²)/(1+x²)] = tan⁻¹[2x/(1−x²)]",
        ]),
    ])

_topic(
    "algebra",
    ("algebra", "beejganit", "बीजगणित", "identities",
     "quadratic", "logarithm", "log", "exponents",
     "sarvasamika", "सर्वसमिका"),
    "Algebra", "बीजगणित",
    [
        _g("Identities", "Identities", "सर्वसमिकाएँ", [
            "(a+b)² = a² + 2ab + b²",
            "(a−b)² = a² − 2ab + b²",
            "a² − b² = (a+b)(a−b)",
            "(a+b)³ = a³ + 3a²b + 3ab² + b³",
            "(a−b)³ = a³ − 3a²b + 3ab² − b³",
            "a³ + b³ = (a+b)(a² − ab + b²)",
            "a³ − b³ = (a−b)(a² + ab + b²)",
            "(a+b+c)² = a²+b²+c² + 2ab+2bc+2ca",
            "a³+b³+c³ − 3abc = (a+b+c)"
            "(a²+b²+c² − ab−bc−ca)",
            "(x+a)(x+b) = x² + (a+b)x + ab",
        ]),
        _g("Exponents", "Ghaat (exponents)", "घातांक", [
            "aᵐ · aⁿ = aᵐ⁺ⁿ",
            "aᵐ / aⁿ = aᵐ⁻ⁿ",
            "(aᵐ)ⁿ = aᵐⁿ",
            "a⁰ = 1   (a ≠ 0)",
            "a⁻ⁿ = 1/aⁿ",
            "a^(m/n) = ⁿ√(aᵐ)",
            "(ab)ⁿ = aⁿbⁿ",
        ]),
        _g("Quadratic equation", "Quadratic equation",
           "द्विघात समीकरण", [
            "ax² + bx + c = 0  ⇒  "
            "x = [−b ± √(b²−4ac)]/(2a)",
            "Discriminant D = b² − 4ac",
            "D > 0: do alag real roots; D = 0: barabar "
            "roots; D < 0: real root nahi",
            "Roots ka sum α+β = −b/a",
            "Roots ka product αβ = c/a",
            "Equation: x² − (sum)x + product = 0",
        ]),
        _g("Logarithms", "Logarithm", "लघुगणक", [
            "logₐ(mn) = logₐm + logₐn",
            "logₐ(m/n) = logₐm − logₐn",
            "logₐ(mⁿ) = n·logₐm",
            "logₐ1 = 0,  logₐa = 1",
            "Change of base: logₐb = log b / log a",
            "a^(logₐx) = x",
        ]),
    ])

_topic(
    "mensuration",
    ("mensuration", "kshetrafal", "aayatan", "क्षेत्रफल",
     "आयतन", "surface area", "area and volume",
     "area volume", "circle", "vritt", "वृत्त"),
    "Mensuration (Area and Volume)",
    "क्षेत्रमिति (क्षेत्रफल और आयतन)",
    [
        _g("2D area and perimeter",
           "2D area aur perimeter", "2D क्षेत्रफल और परिमाप", [
            "Square: Area = side², Perimeter = 4·side, "
            "Diagonal = side√2",
            "Rectangle: Area = l×b, Perimeter = 2(l+b), "
            "Diagonal = √(l²+b²)",
            "Triangle: Area = (1/2)·base·height",
            "Heron: Area = √[s(s−a)(s−b)(s−c)], "
            "s = (a+b+c)/2",
            "Equilateral triangle: Area = (√3/4)·side², "
            "Height = (√3/2)·side",
            "Parallelogram: Area = base × height",
            "Rhombus: Area = (1/2)·d₁·d₂",
            "Trapezium: Area = (1/2)·(a+b)·height",
            "Circle: Area = πr², Circumference = 2πr",
            "Sector: Area = (θ/360°)·πr², "
            "Arc length = (θ/360°)·2πr",
            "Segment area = sector area − triangle area",
        ]),
        _g("3D volume", "3D volume (aayatan)", "3D आयतन", [
            "Cube: Volume = side³",
            "Cuboid: Volume = l × b × h",
            "Cylinder: Volume = πr²h",
            "Cone: Volume = (1/3)πr²h,  l = √(r²+h²)",
            "Sphere: Volume = (4/3)πr³",
            "Hemisphere: Volume = (2/3)πr³",
            "Frustum: Volume = (1/3)πh(R² + r² + Rr)",
        ]),
        _g("Surface area", "Surface area",
           "पृष्ठीय क्षेत्रफल", [
            "Cube: TSA = 6·side², LSA = 4·side²",
            "Cuboid: TSA = 2(lb+bh+hl), LSA = 2h(l+b)",
            "Cylinder: CSA = 2πrh, TSA = 2πr(r+h)",
            "Cone: CSA = πrl, TSA = πr(r+l)",
            "Sphere: Surface area = 4πr²",
            "Hemisphere: CSA = 2πr², TSA = 3πr²",
            "Frustum: CSA = πl(R+r), "
            "l = √[h²+(R−r)²]",
        ]),
    ])

_topic(
    "geometry",
    ("geometry", "jyamiti", "ज्यामिति", "triangle",
     "triangles", "tribhuj", "त्रिभुज", "circle theorem",
     "circles"),
    "Geometry", "ज्यामिति",
    [
        _g("Triangles", "Triangle", "त्रिभुज", [
            "Teeno kono ka yog = 180°",
            "Bahya kon = dono vipreet aantarik kono ka yog",
            "Pythagoras: Karn² = Lamb² + Aadhar²",
            "Area = (1/2)·base·height",
            "Heron: Area = √[s(s−a)(s−b)(s−c)]",
            "Similar triangles: areas ka ratio = "
            "(sides ke ratio)²",
            "Mid-point theorem: do bhujayo ke madhya "
            "bindu jodne wali rekha teesri ke parallel "
            "aur aadhi",
            "Basic proportionality (Thales): "
            "AD/DB = AE/EC",
        ]),
        _g("Quadrilaterals and polygons",
           "Quadrilateral aur polygon",
           "चतुर्भुज और बहुभुज", [
            "Chaturbhuj ke kono ka yog = 360°",
            "n-bhuj ke aantarik kono ka yog = (n−2)×180°",
            "Regular polygon ka ek aantarik kon = "
            "(n−2)×180°/n",
            "Bahya kono ka yog = 360°",
            "Diagonals ki sankhya = n(n−3)/2",
        ]),
        _g("Circles", "Circle (vritt)", "वृत्त", [
            "Ek hi chaap par bane kon barabar hote hain",
            "Ardhvritt ka kon = 90°",
            "Kendra par kon = paridhi par kon ka duguna",
            "Sparsh rekha (tangent) trijya par lamb hoti hai",
            "Bahya bindu se do tangents barabar hoti hain",
            "Chord ki lamb bisector kendra se jaati hai",
        ]),
    ])

_topic(
    "matrices",
    ("matrix", "matrices", "determinant", "determinants",
     "aavuh", "saranik", "आव्यूह", "सारणिक"),
    "Matrices and Determinants", "आव्यूह और सारणिक",
    [
        _g("Matrix operations", "Matrix operations",
           "आव्यूह संक्रियाएँ", [
            "(A+B)ᵢⱼ = aᵢⱼ + bᵢⱼ  (same order)",
            "(kA)ᵢⱼ = k·aᵢⱼ",
            "AB ka (i,j) element = A ki i-row · "
            "B ke j-column ka yog",
            "(AB)′ = B′A′   (transpose)",
            "(AB)⁻¹ = B⁻¹A⁻¹",
            "A·A⁻¹ = A⁻¹·A = I",
            "Symmetric: A′ = A;  Skew-symmetric: A′ = −A",
        ]),
        _g("Determinants", "Determinant", "सारणिक", [
            "|a b; c d| = ad − bc",
            "3×3: |A| = a₁(ei−fh) − b₁(di−fg) "
            "+ c₁(dh−eg)",
            "|AB| = |A|·|B|",
            "|A′| = |A|,  |kA| = kⁿ|A|  (n = order)",
            "|A⁻¹| = 1/|A|",
            "Do rows/columns barabar ya proportional "
            "⇒ |A| = 0",
            "Rows ↔ columns badalne se sign badalta hai",
        ]),
        _g("Inverse and system of equations",
           "Inverse aur equations",
           "व्युत्क्रम और समीकरण", [
            "A⁻¹ = adj(A)/|A|   (|A| ≠ 0)",
            "adj(A) = cofactor matrix ka transpose",
            "Cofactor Cᵢⱼ = (−1)^(i+j)·Mᵢⱼ",
            "AX = B  ⇒  X = A⁻¹B",
            "Cramer: x = Dₓ/D, y = D_y/D, z = D_z/D",
            "Area of triangle = (1/2)|x₁(y₂−y₃) "
            "+ x₂(y₃−y₁) + x₃(y₁−y₂)|",
        ]),
    ])

_topic(
    "vectors",
    ("vector", "vectors", "sadish", "सदिश"),
    "Vectors", "सदिश",
    [
        _g("Basics", "Basics", "मूल बातें", [
            "a⃗ = xî + yĵ + zk̂",
            "|a⃗| = √(x²+y²+z²)",
            "Unit vector: â = a⃗/|a⃗|",
            "Position vector of P(x,y,z) = xî+yĵ+zk̂",
            "AB⃗ = position(B) − position(A)",
            "Section (internal): "
            "(m·b⃗ + n·a⃗)/(m+n)",
            "Mid-point: (a⃗+b⃗)/2",
            "Centroid: (a⃗+b⃗+c⃗)/3",
        ]),
        _g("Dot and cross product",
           "Dot aur cross product",
           "अदिश और सदिश गुणन", [
            "a⃗·b⃗ = |a⃗||b⃗|cos θ "
            "= x₁x₂ + y₁y₂ + z₁z₂",
            "a⃗ ⊥ b⃗ ⟺ a⃗·b⃗ = 0",
            "cos θ = (a⃗·b⃗)/(|a⃗||b⃗|)",
            "a⃗×b⃗ = |a⃗||b⃗|sin θ·n̂",
            "|a⃗×b⃗| = |a⃗||b⃗|sin θ",
            "a⃗ ∥ b⃗ ⟺ a⃗×b⃗ = 0",
            "Parallelogram area = |a⃗×b⃗|; "
            "Triangle area = (1/2)|a⃗×b⃗|",
            "Projection of a⃗ on b⃗ = (a⃗·b⃗)/|b⃗|",
        ]),
        _g("Direction cosines", "Direction cosines",
           "दिक् कोज्याएँ", [
            "l = cos α, m = cos β, n = cos γ",
            "l² + m² + n² = 1",
            "Direction ratios a,b,c ⇒ "
            "l = a/√(a²+b²+c²) (isi prakar m, n)",
        ]),
    ])

_topic(
    "probability",
    ("probability", "prayikta", "प्रायिकता"),
    "Probability", "प्रायिकता",
    [
        _g("Basics", "Basics", "मूल बातें", [
            "P(E) = anukool parinaam / kul parinaam",
            "0 ≤ P(E) ≤ 1",
            "P(E) + P(E nahi) = 1",
            "P(A ∪ B) = P(A) + P(B) − P(A ∩ B)",
            "Mutually exclusive: P(A ∪ B) = P(A) + P(B)",
        ]),
        _g("Conditional and Bayes",
           "Conditional aur Bayes",
           "सप्रतिबंध और बेज़", [
            "P(A|B) = P(A ∩ B)/P(B)",
            "P(A ∩ B) = P(A)·P(B|A) = P(B)·P(A|B)",
            "Independent: P(A ∩ B) = P(A)·P(B)",
            "Bayes: P(Eᵢ|A) = P(Eᵢ)P(A|Eᵢ) / "
            "Σ P(Eⱼ)P(A|Eⱼ)",
            "Total probability: P(A) = Σ P(Eᵢ)P(A|Eᵢ)",
        ]),
        _g("Random variable and binomial",
           "Random variable aur binomial",
           "यादृच्छिक चर और द्विपद", [
            "Mean E(X) = Σ xᵢ·pᵢ",
            "Var(X) = E(X²) − [E(X)]²",
            "Binomial: P(X=r) = ⁿCᵣ pʳ qⁿ⁻ʳ,  q = 1−p",
            "Binomial mean = np, variance = npq",
        ]),
    ])

_topic(
    "statistics",
    ("statistics", "sankhyiki", "सांख्यिकी", "mean median",
     "standard deviation"),
    "Statistics", "सांख्यिकी",
    [
        _g("Mean, median, mode", "Mean, median, mode",
           "माध्य, माध्यक, बहुलक", [
            "Mean x̄ = Σxᵢ/n",
            "Grouped mean = Σfᵢxᵢ/Σfᵢ",
            "Median (odd n) = [(n+1)/2]th pad; "
            "(even n) = beech ke do ka average",
            "Grouped median = l + [(n/2 − cf)/f]×h",
            "Mode (grouped) = l + [(f₁−f₀)/"
            "(2f₁−f₀−f₂)]×h",
            "Mode = 3·Median − 2·Mean (empirical)",
        ]),
        _g("Dispersion", "Dispersion (prasaran)",
           "प्रसरण", [
            "Range = sabse bada − sabse chhota",
            "Mean deviation = Σ|xᵢ − x̄|/n",
            "Variance σ² = Σ(xᵢ − x̄)²/n "
            "= Σxᵢ²/n − x̄²",
            "Standard deviation σ = √variance",
            "Grouped variance = Σfᵢ(xᵢ−x̄)²/Σfᵢ",
            "Coefficient of variation = "
            "(σ/x̄)×100",
        ]),
    ])

_topic(
    "sequences",
    ("ap gp", "ap", "gp", "arithmetic progression",
     "geometric progression", "samantar shreni",
     "gunottar shreni", "समांतर श्रेणी",
     "गुणोत्तर श्रेणी", "sequence", "series", "shreni",
     "श्रेणी"),
    "AP, GP and Series", "AP, GP और श्रेणी",
    [
        _g("Arithmetic progression (AP)",
           "AP (samantar shreni)", "समांतर श्रेणी (AP)", [
            "aₙ = a + (n−1)d",
            "Sₙ = n/2 · [2a + (n−1)d] = n/2 · (a + l)",
            "d = a₂ − a₁;  aₙ = Sₙ − Sₙ₋₁",
            "AM of a,b = (a+b)/2",
            "1+2+...+n = n(n+1)/2",
            "1²+2²+...+n² = n(n+1)(2n+1)/6",
            "1³+2³+...+n³ = [n(n+1)/2]²",
        ]),
        _g("Geometric progression (GP)",
           "GP (gunottar shreni)", "गुणोत्तर श्रेणी (GP)", [
            "aₙ = a·rⁿ⁻¹",
            "Sₙ = a(rⁿ−1)/(r−1)  (r≠1);  "
            "= a(1−rⁿ)/(1−r)",
            "Infinite GP (|r|<1): S∞ = a/(1−r)",
            "GM of a,b = √(ab)",
            "AM ≥ GM ≥ HM",
        ]),
        _g("Harmonic progression (HP)",
           "HP", "हरात्मक श्रेणी (HP)", [
            "HP ke pads ke vyutkram AP me hote hain",
            "HM of a,b = 2ab/(a+b)",
        ]),
    ])

_topic(
    "coordinate",
    ("coordinate geometry", "coordinate", "nirdeshank",
     "निर्देशांक", "straight line", "conic", "parabola",
     "ellipse", "hyperbola"),
    "Coordinate Geometry", "निर्देशांक ज्यामिति",
    [
        _g("Points and lines", "Bindu aur rekha",
           "बिंदु और रेखा", [
            "Distance = √[(x₂−x₁)² + (y₂−y₁)²]",
            "Mid-point = [(x₁+x₂)/2, (y₁+y₂)/2]",
            "Section (internal m:n) = "
            "[(mx₂+nx₁)/(m+n), (my₂+ny₁)/(m+n)]",
            "Centroid = [(x₁+x₂+x₃)/3, (y₁+y₂+y₃)/3]",
            "Slope m = (y₂−y₁)/(x₂−x₁) = tan θ",
            "Line: y − y₁ = m(x − x₁);  y = mx + c",
            "Do binduon se line: "
            "(y−y₁)/(y₂−y₁) = (x−x₁)/(x₂−x₁)",
            "Parallel: m₁ = m₂;  "
            "Perpendicular: m₁·m₂ = −1",
            "Angle: tan θ = |(m₁−m₂)/(1+m₁m₂)|",
            "Point (x₁,y₁) se line ax+by+c=0 ki doori "
            "= |ax₁+by₁+c|/√(a²+b²)",
            "Triangle area = (1/2)|x₁(y₂−y₃) "
            "+ x₂(y₃−y₁) + x₃(y₁−y₂)|",
        ]),
        _g("Circle and conics", "Circle aur conics",
           "वृत्त और शांकव", [
            "Circle: (x−h)² + (y−k)² = r²",
            "x²+y²+2gx+2fy+c=0: kendra (−g,−f), "
            "r = √(g²+f²−c)",
            "Parabola y² = 4ax: focus (a,0), "
            "directrix x = −a, latus rectum = 4a",
            "Ellipse x²/a² + y²/b² = 1: "
            "e = √(1−b²/a²) (a>b)",
            "Hyperbola x²/a² − y²/b² = 1: "
            "e = √(1+b²/a²)",
            "Ellipse/Hyperbola me c² = |a² ∓ b²|, "
            "foci (±c, 0)",
        ]),
    ])

_topic(
    "sets",
    ("sets", "set", "set theory", "samuchay", "समुच्चय",
     "relations and functions", "sambandh"),
    "Sets, Relations and Functions",
    "समुच्चय, संबंध और फलन",
    [
        _g("Sets", "Sets (samuchay)", "समुच्चय", [
            "n(A ∪ B) = n(A) + n(B) − n(A ∩ B)",
            "n(A ∪ B ∪ C) = n(A)+n(B)+n(C) − n(A∩B) "
            "− n(B∩C) − n(C∩A) + n(A∩B∩C)",
            "n(A′) = n(U) − n(A)",
            "Power set ke elements = 2^n(A)",
            "(A ∪ B)′ = A′ ∩ B′;  (A ∩ B)′ = A′ ∪ B′",
            "A − B = A ∩ B′",
            "n(A × B) = n(A)·n(B)",
        ]),
        _g("Relations and functions",
           "Relations aur functions", "संबंध और फलन", [
            "Reflexive: (a,a) ∈ R har a ke liye",
            "Symmetric: (a,b) ∈ R ⇒ (b,a) ∈ R",
            "Transitive: (a,b),(b,c) ∈ R ⇒ (a,c) ∈ R",
            "Equivalence = reflexive + symmetric "
            "+ transitive",
            "One-one: f(a)=f(b) ⇒ a=b",
            "Onto: range = codomain",
            "(g∘f)(x) = g(f(x));  (f⁻¹∘f)(x) = x",
        ]),
    ])

_topic(
    "complex",
    ("complex number", "complex numbers", "sammishra",
     "सम्मिश्र"),
    "Complex Numbers", "सम्मिश्र संख्याएँ",
    [
        _g("Basics", "Basics", "मूल बातें", [
            "z = x + iy,  i² = −1",
            "Conjugate: z̄ = x − iy",
            "Modulus |z| = √(x²+y²)",
            "Argument: tan θ = y/x (quadrant dekho)",
            "Polar form: z = r(cos θ + i sin θ)",
            "z·z̄ = |z|²",
            "1/z = z̄/|z|²",
        ]),
        _g("Properties", "Properties", "गुण", [
            "|z₁z₂| = |z₁||z₂|;  "
            "|z₁/z₂| = |z₁|/|z₂|",
            "arg(z₁z₂) = arg z₁ + arg z₂",
            "i, −1, −i, 1 ka cycle: i⁴ⁿ=1, i⁴ⁿ⁺¹=i, "
            "i⁴ⁿ⁺²=−1, i⁴ⁿ⁺³=−i",
            "De Moivre: (cos θ + i sin θ)ⁿ "
            "= cos nθ + i sin nθ",
            "√a · √b = √(ab) sirf a,b ≥ 0 ke liye; "
            "√(−a) = i√a",
        ]),
    ])

_topic(
    "arithmetic",
    ("arithmetic", "percent", "percentage", "pratishat",
     "प्रतिशत", "profit and loss", "labh hani",
     "लाभ हानि", "interest", "byaj", "ब्याज",
     "ratio and proportion", "anupat", "speed time",
     "time and work", "average", "ausat", "औसत"),
    "Arithmetic (Percent, Profit-Loss, Interest)",
    "अंकगणित (प्रतिशत, लाभ-हानि, ब्याज)",
    [
        _g("Percentage", "Percentage (pratishat)",
           "प्रतिशत", [
            "Percent = (value/kul value) × 100",
            "x ka y% = x·y/100",
            "Vriddhi % = (vriddhi/mool) × 100; "
            "Kami % = (kami/mool) × 100",
            "Successive change: net % = a + b + ab/100",
        ]),
        _g("Profit, loss and discount",
           "Labh, hani aur chhoot", "लाभ, हानि और छूट", [
            "Labh = SP − CP;  Hani = CP − SP",
            "Labh% = (Labh/CP)×100;  "
            "Hani% = (Hani/CP)×100",
            "SP = CP·(100+Labh%)/100;  "
            "SP = CP·(100−Hani%)/100",
            "CP = SP·100/(100+Labh%)",
            "Discount = MP − SP;  "
            "Discount% = (Discount/MP)×100",
            "SP = MP·(100−Discount%)/100",
        ]),
        _g("Simple and compound interest",
           "Sadharan aur chakravriddhi byaj",
           "साधारण और चक्रवृद्धि ब्याज", [
            "SI = P·R·T/100",
            "Amount (SI) = P + SI",
            "CI Amount A = P(1 + R/100)^T;  CI = A − P",
            "Half-yearly: A = P(1 + R/200)^(2T)",
            "Quarterly: A = P(1 + R/400)^(4T)",
            "2 saal me CI − SI = P(R/100)²",
        ]),
        _g("Ratio, average, speed, work",
           "Anupat, ausat, chaal, kaam",
           "अनुपात, औसत, चाल, कार्य", [
            "Average = kul yog / sankhya",
            "Speed = doori/samay;  "
            "Doori = speed × samay",
            "km/h ko m/s: ×5/18;  m/s ko km/h: ×18/5",
            "Relative speed: ek disha me antar, "
            "vipreet disha me yog",
            "Average speed (barabar doori) = "
            "2xy/(x+y)",
            "Kaam: A x din me kare to 1 din ka kaam "
            "= 1/x; dono milkar = 1/x + 1/y",
            "Ratio a:b me hissa = kul × a/(a+b)",
            "HCF × LCM = dono sankhyaon ka gunanfal",
        ]),
    ])

_topic(
    "binomial",
    ("binomial theorem", "binomial", "dwipad",
     "द्विपद"),
    "Binomial Theorem", "द्विपद प्रमेय",
    [
        _g("Expansion", "Expansion (vistaar)", "विस्तार", [
            "(x+y)ⁿ = Σ ⁿCᵣ xⁿ⁻ʳ yʳ",
            "General term Tᵣ₊₁ = ⁿCᵣ xⁿ⁻ʳ yʳ",
            "Kul pad = n+1",
            "Middle term: n even ⇒ (n/2+1)th; "
            "n odd ⇒ (n+1)/2 aur (n+3)/2 th",
            "ⁿCᵣ = ⁿCₙ₋ᵣ;  ⁿCᵣ + ⁿCᵣ₋₁ = ⁿ⁺¹Cᵣ",
        ]),
    ])

_topic(
    "permutation_combination",
    ("permutation", "permutations", "combination",
     "combinations", "kramchay", "sanchay", "क्रमचय",
     "संचय"),
    "Permutations and Combinations",
    "क्रमचय और संचय",
    [
        _g("Formulas", "Formulas", "सूत्र", [
            "n! = n(n−1)(n−2)...×1;  0! = 1",
            "ⁿPᵣ = n!/(n−r)!",
            "ⁿCᵣ = n!/[r!(n−r)!]",
            "ⁿPᵣ = r! · ⁿCᵣ",
            "ⁿCᵣ = ⁿCₙ₋ᵣ;  ⁿC₀ = ⁿCₙ = 1",
            "Circular arrangement = (n−1)!",
            "Ek jaise vastuon ke saath: "
            "n!/(p!q!r!)",
            "n vastuon se kam se kam ek chunav = 2ⁿ−1",
        ]),
    ])

_topic(
    "three_d_geometry",
    ("3d geometry", "three dimensional geometry",
     "trivimiya", "त्रिविमीय"),
    "3D Geometry", "त्रिविमीय ज्यामिति",
    [
        _g("Lines and planes", "Rekha aur samtal",
           "रेखा और समतल", [
            "Doori = √[(x₂−x₁)²+(y₂−y₁)²+(z₂−z₁)²]",
            "Line: (x−x₁)/a = (y−y₁)/b = (z−z₁)/c",
            "Do rekhaon ke beech kon: "
            "cos θ = |a₁a₂+b₁b₂+c₁c₂| / "
            "[√(a₁²+b₁²+c₁²)·√(a₂²+b₂²+c₂²)]",
            "Plane: ax+by+cz+d = 0",
            "Bindu se plane ki doori = "
            "|ax₁+by₁+cz₁+d|/√(a²+b²+c²)",
            "Section formula 3D me bhi wahi: "
            "[(mx₂+nx₁)/(m+n), ...]",
        ]),
    ])

_topic(
    "number_theory",
    ("number system", "sankhya paddhati", "संख्या पद्धति",
     "hcf lcm", "divisibility"),
    "Number System", "संख्या पद्धति",
    [
        _g("Basics", "Basics", "मूल बातें", [
            "HCF × LCM = dono sankhyaon ka gunanfal",
            "Euclid: a = bq + r,  0 ≤ r < b",
            "Odd sankhya = 2n−1; Even = 2n",
            "Pehli n odd sankhyaon ka yog = n²",
            "Pehli n even sankhyaon ka yog = n(n+1)",
            "Unit digit cycle: 2,3,7,8 ka cycle 4; "
            "4,9 ka cycle 2; 0,1,5,6 sthir",
        ]),
    ])


# ------------------------------------------------------------------
# Single named formulas: (aliases, title, lines, proper)
# proper=True means the name alone ("product rule batao",
# "heron batao") is itself a formula ask; otherwise the
# word formula/sutra must be present, so a concrete
# problem ("sin x ka derivative batao") is never captured.
# ------------------------------------------------------------------
def _n(aliases, title, lines, proper=False):
    return (aliases, title, list(lines), proper)


_NAMED = [
    _n(("area of circle", "circle ka area",
        "circle ka kshetrafal", "vritt ka kshetrafal",
        "वृत्त का क्षेत्रफल"), "Area of Circle",
       ["Area of circle = πr²  (r = trijya/radius)"]),
    _n(("circumference of circle", "circle ki paridhi",
        "paridhi", "वृत्त की परिधि"),
       "Circumference of Circle",
       ["Circumference = 2πr  (r = trijya/radius)"]),
    _n(("area of triangle", "triangle ka area",
        "tribhuj ka kshetrafal", "त्रिभुज का क्षेत्रफल"),
       "Area of Triangle",
       ["Area = (1/2)·base·height",
        "Heron: Area = √[s(s−a)(s−b)(s−c)], "
        "s = (a+b+c)/2",
        "Area = (1/2)·a·b·sin C"]),
    _n(("heron", "heron's", "हीरोन"), "Heron's Formula",
       ["Area = √[s(s−a)(s−b)(s−c)],  "
        "s = (a+b+c)/2"], proper=True),
    _n(("pythagoras", "pythagorean", "पाइथागोरस"),
       "Pythagoras Theorem",
       ["Karn² = Lamb² + Aadhar²  "
        "(Hypotenuse² = Perpendicular² + Base²)"],
       proper=True),
    _n(("distance formula", "doori ka formula",
        "दूरी सूत्र"), "Distance Formula",
       ["Distance = √[(x₂−x₁)² + (y₂−y₁)²]"],
       proper=True),
    _n(("midpoint", "mid point", "madhya bindu",
        "मध्य बिंदु"), "Mid-point Formula",
       ["Mid-point = [(x₁+x₂)/2, (y₁+y₂)/2]"]),
    _n(("section formula", "vibhajan formula",
        "विभाजन सूत्र"), "Section Formula",
       ["Internal (m:n): [(mx₂+nx₁)/(m+n), "
        "(my₂+ny₁)/(m+n)]",
        "External (m:n): [(mx₂−nx₁)/(m−n), "
        "(my₂−ny₁)/(m−n)]"], proper=True),
    _n(("slope formula", "slope ka formula",
        "pravanta"), "Slope Formula",
       ["Slope m = (y₂−y₁)/(x₂−x₁) = tan θ"],
       proper=True),
    _n(("quadratic formula", "shridharacharya",
        "द्विघात सूत्र"), "Quadratic Formula",
       ["ax² + bx + c = 0  ⇒  "
        "x = [−b ± √(b²−4ac)]/(2a)",
        "D = b²−4ac;  α+β = −b/a;  αβ = c/a"],
       proper=True),
    _n(("discriminant", "vivechak", "विवेचक"),
       "Discriminant",
       ["D = b² − 4ac",
        "D>0: do alag real roots; D=0: barabar; "
        "D<0: real root nahi"]),
    _n(("sin2a", "sin 2a", "sin2θ", "sin 2θ"),
       "sin 2A", ["sin 2A = 2 sin A cos A "
                  "= 2 tan A/(1+tan²A)"]),
    _n(("cos2a", "cos 2a", "cos2θ", "cos 2θ"),
       "cos 2A", ["cos 2A = cos²A − sin²A "
                  "= 2cos²A − 1 = 1 − 2sin²A "
                  "= (1−tan²A)/(1+tan²A)"]),
    _n(("tan2a", "tan 2a", "tan2θ", "tan 2θ"),
       "tan 2A", ["tan 2A = 2 tan A/(1 − tan²A)"]),
    _n(("sin3a", "sin 3a"), "sin 3A",
       ["sin 3A = 3 sin A − 4 sin³A"]),
    _n(("cos3a", "cos 3a"), "cos 3A",
       ["cos 3A = 4 cos³A − 3 cos A"]),
    _n(("sin(a+b)", "sin (a+b)", "sin a+b"),
       "sin(A+B)",
       ["sin(A+B) = sin A cos B + cos A sin B"]),
    _n(("sin(a-b)", "sin (a-b)", "sin a-b"),
       "sin(A−B)",
       ["sin(A−B) = sin A cos B − cos A sin B"]),
    _n(("cos(a+b)", "cos (a+b)", "cos a+b"),
       "cos(A+B)",
       ["cos(A+B) = cos A cos B − sin A sin B"]),
    _n(("cos(a-b)", "cos (a-b)", "cos a-b"),
       "cos(A−B)",
       ["cos(A−B) = cos A cos B + sin A sin B"]),
    _n(("tan(a+b)", "tan (a+b)", "tan a+b"),
       "tan(A+B)",
       ["tan(A+B) = (tan A + tan B)/(1 − tan A tan B)"]),
    _n(("tan(a-b)", "tan (a-b)", "tan a-b"),
       "tan(A−B)",
       ["tan(A−B) = (tan A − tan B)/(1 + tan A tan B)"]),
    _n(("sine rule", "sine law", "ज्या नियम"),
       "Sine Rule",
       ["a/sin A = b/sin B = c/sin C = 2R"],
       proper=True),
    _n(("cosine rule", "cosine law", "कोज्या नियम"),
       "Cosine Rule",
       ["cos A = (b²+c²−a²)/(2bc)",
        "a² = b² + c² − 2bc·cos A"], proper=True),
    _n(("product rule", "gunan niyam", "गुणन नियम"),
       "Product Rule",
       ["d/dx (u·v) = u·(dv/dx) + v·(du/dx)"],
       proper=True),
    _n(("quotient rule", "bhag niyam", "भाग नियम"),
       "Quotient Rule",
       ["d/dx (u/v) = [v·(du/dx) − u·(dv/dx)]/v²"],
       proper=True),
    _n(("chain rule", "shrinkhala niyam",
        "शृंखला नियम"), "Chain Rule",
       ["d/dx f(g(x)) = f′(g(x)) · g′(x)"],
       proper=True),
    _n(("integration by parts", "by parts",
        "khandashah samakalan"), "Integration by Parts",
       ["∫u·v dx = u·∫v dx − ∫[(du/dx)·∫v dx] dx",
        "ILATE: Inverse, Log, Algebraic, "
        "Trigonometric, Exponential"], proper=True),
    _n(("derivative of sin", "sin x ka derivative", "sin x ke derivative",
        "sin ka derivative", "d/dx sin"),
       "Derivative of sin x",
       ["d/dx (sin x) = cos x"]),
    _n(("derivative of cos", "cos x ka derivative", "cos x ke derivative",
        "cos ka derivative", "d/dx cos"),
       "Derivative of cos x",
       ["d/dx (cos x) = −sin x"]),
    _n(("derivative of tan", "tan x ka derivative", "tan x ke derivative",
        "d/dx tan"), "Derivative of tan x",
       ["d/dx (tan x) = sec²x"]),
    _n(("derivative of e^x", "derivative of eˣ",
        "e^x ka derivative", "d/dx e"),
       "Derivative of eˣ", ["d/dx (eˣ) = eˣ"]),
    _n(("derivative of log", "log x ka derivative",
        "d/dx log"), "Derivative of log x",
       ["d/dx (log x) = 1/x"]),
    _n(("derivative of x^n", "x^n ka derivative",
        "power rule"), "Power Rule",
       ["d/dx (xⁿ) = n·xⁿ⁻¹"], proper=True),
    _n(("integral of sin", "sin x ka integral", "sin x ke integral",
        "sin ka integration", "∫sin", "∫ sin"),
       "Integral of sin x",
       ["∫sin x dx = −cos x + C"]),
    _n(("integral of cos", "cos x ka integral", "cos x ke integral",
        "cos ka integration", "∫cos", "∫ cos"),
       "Integral of cos x", ["∫cos x dx = sin x + C"]),
    _n(("integral of e^x", "e^x ka integral",
        "∫e^x", "∫ e"), "Integral of eˣ",
       ["∫eˣ dx = eˣ + C"]),
    _n(("integral of 1/x", "1/x ka integral",
        "∫1/x", "∫ 1/x"), "Integral of 1/x",
       ["∫1/x dx = log|x| + C"]),
    _n(("integral of x^n", "x^n ka integral",
        "∫x^n"), "Integral of xⁿ",
       ["∫xⁿ dx = xⁿ⁺¹/(n+1) + C   (n ≠ −1)"]),
    _n(("nth term of ap", "ap ka nth term",
        "ap ka nva pad", "samantar shreni ka nva"),
       "AP — nth Term", ["aₙ = a + (n−1)d"]),
    _n(("sum of ap", "ap ka sum", "ap ka yog",
        "samantar shreni ka yog"), "AP — Sum",
       ["Sₙ = n/2 · [2a + (n−1)d] = n/2 · (a + l)"]),
    _n(("nth term of gp", "gp ka nth term",
        "gp ka nva pad"), "GP — nth Term",
       ["aₙ = a·rⁿ⁻¹"]),
    _n(("sum of gp", "gp ka sum", "gp ka yog"),
       "GP — Sum",
       ["Sₙ = a(rⁿ−1)/(r−1)  (r≠1)",
        "Infinite GP (|r|<1): S∞ = a/(1−r)"]),
    _n(("sum of first n natural", "1 se n tak ka yog",
        "natural numbers ka sum"),
       "Sum of First n Natural Numbers",
       ["1+2+...+n = n(n+1)/2",
        "1²+2²+...+n² = n(n+1)(2n+1)/6",
        "1³+2³+...+n³ = [n(n+1)/2]²"]),
    _n(("permutation formula", "npr", "क्रमचय सूत्र"),
       "Permutation", ["ⁿPᵣ = n!/(n−r)!"],
       proper=True),
    _n(("combination formula", "ncr", "संचय सूत्र"),
       "Combination", ["ⁿCᵣ = n!/[r!(n−r)!]"],
       proper=True),
    _n(("bayes", "बेज़"), "Bayes Theorem",
       ["P(Eᵢ|A) = P(Eᵢ)P(A|Eᵢ) / Σ P(Eⱼ)P(A|Eⱼ)"],
       proper=True),
    _n(("conditional probability",
        "sapratibandh prayikta", "सप्रतिबंध प्रायिकता"),
       "Conditional Probability",
       ["P(A|B) = P(A ∩ B)/P(B)"]),
    _n(("probability formula", "prayikta ka formula",
        "प्रायिकता सूत्र"), "Probability",
       ["P(E) = anukool parinaam / kul parinaam",
        "P(E) + P(E nahi) = 1"], proper=True),
    _n(("variance", "prasaran", "प्रसरण"), "Variance",
       ["σ² = Σ(xᵢ − x̄)²/n = Σxᵢ²/n − x̄²"]),
    _n(("standard deviation", "manak vichalan",
        "मानक विचलन"), "Standard Deviation",
       ["σ = √[Σ(xᵢ − x̄)²/n]"]),
    _n(("mean formula", "ausat ka formula",
        "माध्य सूत्र"), "Mean",
       ["Mean x̄ = Σxᵢ/n;  Grouped: Σfᵢxᵢ/Σfᵢ"],
       proper=True),
    _n(("median formula", "madhika", "माध्यक"),
       "Median",
       ["Odd n: [(n+1)/2]th pad; Even n: beech ke "
        "do ka average",
        "Grouped: l + [(n/2 − cf)/f]×h"],
       proper=True),
    _n(("mode formula", "bahulak", "बहुलक"), "Mode",
       ["Grouped mode = l + [(f₁−f₀)/"
        "(2f₁−f₀−f₂)]×h",
        "Mode = 3·Median − 2·Mean"], proper=True),
    _n(("percentage formula", "percent ka formula",
        "pratishat ka formula", "प्रतिशत सूत्र"),
       "Percentage",
       ["Percent = (value/kul value) × 100",
        "x ka y% = x·y/100"], proper=True),
    _n(("profit formula", "labh ka formula",
        "लाभ सूत्र"), "Profit",
       ["Labh = SP − CP;  Labh% = (Labh/CP)×100",
        "SP = CP·(100+Labh%)/100"], proper=True),
    _n(("loss formula", "hani ka formula",
        "हानि सूत्र"), "Loss",
       ["Hani = CP − SP;  Hani% = (Hani/CP)×100",
        "SP = CP·(100−Hani%)/100"], proper=True),
    _n(("discount formula", "chhoot ka formula",
        "छूट सूत्र"), "Discount",
       ["Discount = MP − SP;  "
        "Discount% = (Discount/MP)×100",
        "SP = MP·(100−Discount%)/100"], proper=True),
    _n(("simple interest", "sadharan byaj",
        "साधारण ब्याज"), "Simple Interest",
       ["SI = P·R·T/100", "Amount = P + SI"],
       proper=True),
    _n(("compound interest", "chakravriddhi byaj",
        "चक्रवृद्धि ब्याज"), "Compound Interest",
       ["A = P(1 + R/100)^T;  CI = A − P",
        "Half-yearly: A = P(1 + R/200)^(2T)"],
       proper=True),
    _n(("speed formula", "chaal ka formula",
        "गति सूत्र"), "Speed, Distance, Time",
       ["Speed = doori/samay",
        "Doori = speed × samay",
        "km/h → m/s: ×5/18"], proper=True),
    _n(("average formula", "average ka formula"),
       "Average", ["Average = kul yog / sankhya"],
       proper=True),
    _n(("volume of cone", "shanku ka aayatan",
        "शंकु का आयतन"), "Volume of Cone",
       ["Volume = (1/3)πr²h,  l = √(r²+h²)"]),
    _n(("volume of sphere", "gole ka aayatan",
        "गोले का आयतन"), "Volume of Sphere",
       ["Volume = (4/3)πr³"]),
    _n(("volume of cylinder", "belan ka aayatan",
        "बेलन का आयतन"), "Volume of Cylinder",
       ["Volume = πr²h"]),
    _n(("volume of cuboid", "ghanabh ka aayatan",
        "घनाभ का आयतन"), "Volume of Cuboid",
       ["Volume = l × b × h"]),
    _n(("volume of cube", "ghan ka aayatan",
        "घन का आयतन"), "Volume of Cube",
       ["Volume = side³"]),
    _n(("surface area of sphere", "gole ka pristh",
        "गोले का पृष्ठीय क्षेत्रफल"),
       "Surface Area of Sphere",
       ["Surface area = 4πr²"]),
    _n(("surface area of cylinder",
        "belan ka pristh"), "Surface Area of Cylinder",
       ["CSA = 2πrh;  TSA = 2πr(r+h)"]),
    _n(("surface area of cone", "shanku ka pristh"),
       "Surface Area of Cone",
       ["CSA = πrl;  TSA = πr(r+l),  l = √(r²+h²)"]),
    _n(("surface area of cuboid", "ghanabh ka pristh"),
       "Surface Area of Cuboid",
       ["TSA = 2(lb+bh+hl);  LSA = 2h(l+b)"]),
    _n(("surface area of cube", "ghan ka pristh"),
       "Surface Area of Cube",
       ["TSA = 6·side²;  LSA = 4·side²"]),
    _n(("area of square", "varg ka kshetrafal",
        "वर्ग का क्षेत्रफल"), "Area of Square",
       ["Area = side²;  Perimeter = 4·side;  "
        "Diagonal = side√2"]),
    _n(("area of rectangle", "aayat ka kshetrafal",
        "आयत का क्षेत्रफल"), "Area of Rectangle",
       ["Area = l×b;  Perimeter = 2(l+b);  "
        "Diagonal = √(l²+b²)"]),
    _n(("area of parallelogram",
        "samantar chaturbhuj ka kshetrafal"),
       "Area of Parallelogram",
       ["Area = base × height"]),
    _n(("area of trapezium", "samlamb ka kshetrafal",
        "समलंब का क्षेत्रफल"), "Area of Trapezium",
       ["Area = (1/2)·(a+b)·height"]),
    _n(("area of rhombus", "samchaturbhuj ka kshetrafal"),
       "Area of Rhombus", ["Area = (1/2)·d₁·d₂"]),
    _n(("area of sector", "trijyakhand ka kshetrafal"),
       "Area of Sector",
       ["Area = (θ/360°)·πr²;  "
        "Arc length = (θ/360°)·2πr"]),
    _n(("determinant formula", "determinant ka formula", "determinant ke formula", "saranik ka formula",
        "सारणिक सूत्र"), "Determinant",
       ["|a b; c d| = ad − bc",
        "3×3: a₁(ei−fh) − b₁(di−fg) + c₁(dh−eg)"],
       proper=True),
    _n(("inverse of matrix", "matrix ka inverse",
        "aavuh ka vyutkram"), "Inverse of Matrix",
       ["A⁻¹ = adj(A)/|A|   (|A| ≠ 0)"]),
    _n(("dot product", "adish gunan", "अदिश गुणन"),
       "Dot Product",
       ["a⃗·b⃗ = |a⃗||b⃗|cos θ = x₁x₂+y₁y₂+z₁z₂"],
       proper=True),
    _n(("cross product", "sadish gunan",
        "सदिश गुणन"), "Cross Product",
       ["|a⃗×b⃗| = |a⃗||b⃗|sin θ",
        "Parallelogram area = |a⃗×b⃗|"],
       proper=True),
    _n(("modulus of complex", "sammishra ka mapank",
        "मापांक"), "Modulus of Complex Number",
       ["z = x+iy  ⇒  |z| = √(x²+y²)"]),
    _n(("de moivre", "de-moivre", "डी मोइवर"),
       "De Moivre's Theorem",
       ["(cos θ + i sin θ)ⁿ = cos nθ + i sin nθ"],
       proper=True),
    _n(("log formula", "logarithm formula",
        "laghuganak ke niyam", "लघुगणक सूत्र"),
       "Logarithm Rules",
       ["logₐ(mn) = logₐm + logₐn",
        "logₐ(m/n) = logₐm − logₐn",
        "logₐ(mⁿ) = n·logₐm",
        "logₐb = log b / log a"], proper=True),
    _n(("binomial term", "general term binomial",
        "dwipad ka samanya pad"),
       "Binomial General Term",
       ["Tᵣ₊₁ = ⁿCᵣ xⁿ⁻ʳ yʳ"]),
    _n(("limit sin x by x", "sinx/x limit",
        "sin x/x ki limit"), "Standard Limit",
       ["lim(x→0) sin x/x = 1"]),
    _n(("integrating factor", "if formula",
        "समाकलन गुणक"), "Integrating Factor",
       ["dy/dx + P·y = Q  ⇒  IF = e^(∫P dx)",
        "y·(IF) = ∫Q·(IF) dx + C"], proper=True),
    _n(("equation of circle", "vritt ka samikaran",
        "वृत्त का समीकरण"), "Equation of Circle",
       ["(x−h)² + (y−k)² = r²",
        "x²+y²+2gx+2fy+c=0: kendra (−g,−f), "
        "r = √(g²+f²−c)"]),
    _n(("hcf lcm formula", "hcf aur lcm"),
       "HCF and LCM",
       ["HCF × LCM = dono sankhyaon ka gunanfal"]),
]



_topic(
    "application_derivatives",
    ("application of derivatives",
     "applications of derivatives", "tangent and normal",
     "maxima and minima", "maxima minima"),
    "Application of Derivatives", "अवकलज के अनुप्रयोग",
    [
        _g("Tangent, normal and rate",
           "Tangent, normal aur rate",
           "स्पर्श रेखा, अभिलंब और दर", [
            "Tangent ki slope = dy/dx (us bindu par)",
            "Tangent: y − y₁ = (dy/dx)(x − x₁)",
            "Normal ki slope = −1/(dy/dx)",
            "Rate of change: dy/dt = (dy/dx)·(dx/dt)",
            "Increasing: f′(x) > 0;  "
            "Decreasing: f′(x) < 0",
        ]),
        _g("Maxima and minima", "Maxima aur minima",
           "उच्चतम और निम्नतम", [
            "Critical point: f′(x) = 0",
            "f′′(x) < 0 ⇒ local maximum;  "
            "f′′(x) > 0 ⇒ local minimum",
            "Absolute max/min: critical points aur "
            "end points sab par f ki value dekho",
        ]),
    ])

_topic(
    "linear_programming",
    ("linear programming", "lpp", "रैखिक प्रोग्रामन"),
    "Linear Programming", "रैखिक प्रोग्रामन",
    [
        _g("Method", "Method", "विधि", [
            "Objective function Z = ax + by "
            "(maximise/minimise)",
            "Constraints ko graph par feasible region "
            "banao",
            "Optimum hamesha feasible region ke corner "
            "point par milta hai",
            "Har corner point par Z ki value nikaal "
            "kar sabse badi/chhoti chuno",
        ]),
    ])


_TAILS = {
    "en": "Send any {topic} question and I will solve "
          "it step by step with these formulas.",
    "roman": "Ab koi bhi {topic} ka sawal bhejo, inhi "
             "formulas se step by step solve karke dunga.",
    "dev": "अब कोई भी {topic} का सवाल भेजो, इन्हीं "
           "सूत्रों से step by step हल करके दूँगा।",
}
_SINGLE_TAILS = {
    "en": "Send a question on this and I will solve "
          "it step by step.",
    "roman": "Is par koi sawal bhejo, step by step "
             "solve karke dunga.",
    "dev": "इस पर कोई सवाल भेजो, step by step हल "
           "करके दूँगा।",
}
_INDEX_HEADS = {
    "en": "Formula Lists — All Topics",
    "roman": "Formula Lists — All Topics",
    "dev": "सूत्र सूची — सभी विषय",
}
_INDEX_TAILS = {
    "en": "Tell me the topic name (for example: "
          "integration ke formula list chahiye) and I "
          "will give that topic's full formula list. "
          "A single formula by name also works.",
    "roman": "Topic ka naam batao (jaise: integration "
             "ke formula list chahiye), usi topic ki "
             "puri formula list dunga. Ek formula naam "
             "se bhi mang sakte ho.",
    "dev": "विषय का नाम बताओ (जैसे: समाकलन के सूत्रों "
           "की सूची चाहिए), उसी विषय की पूरी सूत्र "
           "सूची दूँगा। एक सूत्र नाम से भी माँग सकते हो।",
}


def _has_word(text, words):
    for w in words:
        if w.isascii():
            if re.search(r"\b" + re.escape(w) + r"\b",
                         text):
                return True
        elif w in text:
            return True
    return False


def _alias_hit(text, alias):
    if alias.isascii():
        return re.search(
            r"(?<![a-z0-9])" + re.escape(alias) +
            r"(?![a-z0-9])", text) is not None
    return alias in text


def _topic_of(t):
    """Longest-alias topic match (registry order breaks
    ties, specific topics are registered first)."""
    best = None
    for key, topic in _TOPICS.items():
        for alias in topic["aliases"]:
            if _alias_hit(t, alias):
                if best is None or len(alias) > best[1]:
                    best = (key, len(alias))
                break
    return best[0] if best else None


def _named_of(t, has_formula_word):
    best = None
    for aliases, title, lines, proper in _NAMED:
        if not (has_formula_word or proper):
            continue
        for alias in aliases:
            if _alias_hit(t, alias):
                if best is None or len(alias) > best[1]:
                    best = ((title, lines), len(alias))
                break
    return best[0] if best else None


def parse_formula_request(text):
    """{"topic": key} for a topic formula-list ask,
    {"named": (title, lines)} for one named formula,
    {"topic": "index"} for an all-topics ask, else None."""
    raw = str(text or "")
    t = raw.lower()
    has_formula = _has_word(t, _FORMULA_WORDS)
    wants_list = _has_word(t, _STRONG_LIST_WORDS)
    asks = _has_word(t, _ASK_WORDS)
    # An options-bearing multiple-choice question is not a
    # formula request even when its stem mentions a named
    # formula ("Which of the following is the quadratic
    # formula used for? (A) ..."). Let the MCQ solver own it;
    # otherwise this layer can answer the keyword, not the ask.
    if re.search(r"\bwhich\s+of\s+the\s+following\b|"
                 r"\bchoose\s+the\s+correct\b", t, re.I) and \
            re.search(r"\(\s*[a-d]\s*\)", t, re.I):
        return None
    # Vetoes: a concrete problem is never a formula ask.
    # "Find the area ... using Heron's formula" is a calculation,
    # not a request to display the formula. Numeric givens plus a
    # calculation verb always stay with the deterministic solver.
    if any(ch.isdigit() for ch in t) and re.search(
            r'\b(?:find|calculate|compute|work\s+out|determine|'
            r'evaluate|solve|nikalo|nikal|kitna|nikaalo)\b',
            t, re.I):
        return None
    if "=" in t and any(ch.isdigit() for ch in t):
        return None
    if _has_word(t, ("solve", "hal karo", "solve karo",
                     "value nikalo", "maan nikalo",
                     "हल करो")) and \
            any(ch.isdigit() for ch in t):
        return None
    if any(ch.isdigit() for ch in raw) and any(
            ch in t for ch in "+-*/^") and not has_formula:
        return None
    # A strong list ask goes to the topic list even when
    # it also names one formula inside it.
    topic = _topic_of(t)
    if wants_list and has_formula and topic:
        return {"topic": topic}
    # One named formula, by name.
    named = _named_of(t, has_formula)
    # Some names are self-identifying formula requests when the
    # student asks for them by name ("product rule batao", "heron
    # batao"). A theorem/concept ask such as "Pythagoras theorem
    # kya hai?" must remain with the concept teacher.
    theorem_concept_ask = bool(
        re.search(r"\btheorem\b.{0,20}\b(?:kya\s+hai|what\s+is|meaning)\b|"
                  r"\b(?:what\s+is|kya\s+hai|meaning)\b.{0,20}\btheorem\b",
                  t, re.I)
        or re.search(r"प्रमेय.{0,20}(?:क्या\s+है|क्या\s+होता|अर्थ)|"
                     r"(?:क्या\s+है|क्या\s+होता|अर्थ).{0,20}प्रमेय", t)
    )
    proper_named_ask = any(
        proper and not theorem_concept_ask
        and any(_alias_hit(t, alias) for alias in aliases)
        for aliases, _title, _lines, proper in _NAMED
    ) and asks
    if named and (has_formula or proper_named_ask):
        return {"named": named}
    if topic and has_formula:
        return {"topic": topic}
    # "formula list chahiye" / "sab formula do" with no
    # topic named: give the all-topics index.  A named
    # non-maths subject ("physics ke formula") is not
    # claimed here.
    if has_formula and (wants_list or asks) and \
            not _has_word(t, ("physics", "chemistry",
                              "biology", "english",
                              "hindi vyakaran")):
        if topic is None and _has_word(
                t, ("ke formula", "ka formula",
                    "के सूत्र", "का सूत्र")) and \
                not wants_list:
            return None
        return {"topic": "index"}
    return None


def _flavour_of(text, lang_request=None):
    if lang_request == "hi":
        return "dev"
    if lang_request == "hinglish":
        return "roman"
    if lang_request == "en":
        return "en"
    # Local flavour only: importing the fallback chain
    # here would eat the "instant" budget on a slow
    # server.  Devanagari -> Hindi, Hinglish markers ->
    # Roman, everything else -> English.
    raw = str(text or "")
    if any("\u0900" <= ch <= "\u097f" for ch in raw):
        return "dev"
    if _has_word(raw.lower(),
                 ("chahiye", "batao", "ke formula",
                  "ka formula", "sare", "saare", "do",
                  "kya hai", "nikalo")):
        return "roman"
    return "en"


def _result(answer, steps):
    return {"type": "Formula list", "op": "formula_req",
            "answer": answer, "steps": steps,
            "fallback_kind": "formula_req"}


def differentiation_result(flavour="en"):
    if flavour not in _DIFF_HEADS:
        flavour = "en"
    steps = []
    for head, group in zip(_DIFF_GROUP_HEADS[flavour],
                           _DIFF_GROUPS):
        steps.append(head + ":")
        steps.extend(group)
    steps.append(_DIFF_TAILS[flavour])
    return _result(_DIFF_HEADS[flavour], steps)


def topic_result(key, flavour="en"):
    if flavour not in ("en", "roman", "dev"):
        flavour = "en"
    if key == "differentiation":
        return differentiation_result(flavour)
    topic = _TOPICS[key]
    if flavour == "dev":
        answer = topic["name_dev"] + " — सूत्र सूची"
    else:
        answer = topic["name_en"] + " — Formula List"
    head_i = {"en": 0, "roman": 1, "dev": 2}[flavour]
    steps = []
    for group in topic["groups"]:
        steps.append(group[head_i] + ":")
        steps.extend(group[3])
    name = topic["name_dev"] if flavour == "dev" \
        else topic["name_en"]
    steps.append(_TAILS[flavour].format(topic=name))
    return _result(answer, steps)


def named_result(named, flavour="en"):
    if flavour not in ("en", "roman", "dev"):
        flavour = "en"
    title, lines = named
    if flavour == "dev":
        answer = title + " — सूत्र"
    else:
        answer = title + " — Formula"
    return _result(answer, list(lines) +
                   [_SINGLE_TAILS[flavour]])


def index_result(flavour="en"):
    if flavour not in ("en", "roman", "dev"):
        flavour = "en"
    steps = []
    for topic in _TOPICS.values():
        name = topic["name_dev"] if flavour == "dev" \
            else topic["name_en"]
        steps.append("• " + name)
    steps.append(_INDEX_TAILS[flavour])
    return _result(_INDEX_HEADS[flavour], steps)


def handle_message(session, user_id, chat_id, text,
                   lang="en", lang_request=None,
                   student_class=None):
    """One chat message through the formula flow.
    Returns the api payload, or None when the message
    is not a formula request.  Purely local — no
    solver, no AI leg, no network."""
    parsed = parse_formula_request(text)
    if parsed is None:
        return None
    flavour = _flavour_of(text, lang_request)
    if "named" in parsed:
        result = named_result(parsed["named"], flavour)
    elif parsed["topic"] == "index":
        result = index_result(flavour)
    else:
        result = topic_result(parsed["topic"], flavour)
    return {"ok": True, "result": result,
            "intro": None, "followup_note": None}


__all__ = ["parse_formula_request", "handle_message",
           "differentiation_result", "topic_result",
           "named_result", "index_result"]

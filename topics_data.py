"""Wave 55: the per-class topic directory for the /topics page.

Suraj's ask ("Topics bada do 100+ or add karo", then "100 se
jyada topic or add karo" and "Topic solve karne kaa tarika
daalo"): every NCERT maths chapter for Classes 6-12 broken
down to its natural teachable sub-topics — 230 topics, each
with (a) a method section (the core idea/formula plus the
solving steps in plain lines, NCERT treatment), and (b) ONE
worked example whose answer was produced by the app's own
solve path (api._solve_friendly) and verified EXACT at build
time — test/test_wave55_topics.py re-verifies every example
on each test run, so a topic can never silently go stale.

Wave 81 added 37 definition topics (267 in total) so the
Wave 75 concept layer can answer the asks it used to fall
through on: theorem, derivative/limit definitions, ratio,
proportion, sample space, radius, pi, logarithms, ogive,
and the difference pairs (ratio/proportion, congruent/
similar, surface area/volume, sequence/series, line/
segment, square/rectangle). Every new starter was verified
through the same solve path.

Each topic links to its parent chapter in board_data.py
(chapter page + practice + test all live there today).
Topic names follow the Board Mode pattern: English only,
like the chapter titles they sit under.

Fields per topic: slug, name, chapter (parent chapter slug),
starter (the worked example question), answer (the verified
final answer), idea (method, 1-2 lines), steps (plain lines).
"""


def _t(slug, name, chapter, starter, answer, idea, steps):
    return {"slug": slug, "name": name, "chapter": chapter,
            "starter": starter, "answer": answer,
            "idea": idea, "steps": steps}


TOPICS_BY_CLASS = {
    6: [
        _t(
            'number-sequences', 'Number Sequences', 'patterns-in-mathematics',
            'Find the next term of the sequence 3, 6, 9, 12',
            '15',
            'A sequence follows a fixed rule — here each term grows by the same amount (the common difference).',
            ['Look at how much each term grows by', 'Add the same amount to the last term', 'That gives the next term']),
        _t(
            'square-numbers', 'Square Numbers', 'patterns-in-mathematics',
            'Find the sum of the first 10 natural numbers',
            '55',
            'The sum of the first n natural numbers is n(n + 1)/2.',
            ['Write n, the count of numbers', 'Use sum = n(n + 1)/2', 'Put the value of n and multiply']),
        _t(
            'growing-patterns', 'Growing Patterns', 'patterns-in-mathematics',
            'Find the 8th term of the pattern 4, 8, 12, 16',
            '32',
            'In a growing pattern, find the rule once — then any term can be found directly: nth term = first term + (n − 1) × step.',
            ['Find the step between two terms', 'Write the rule for the nth term', 'Put n and calculate']),
        _t(
            'large-numbers-and-place-value', 'Large Numbers and Place Value', 'number-play',
            'What is 4567 + 2893?',
            '7460',
            'Add column by column from the units place, carrying over whenever a column passes 9.',
            ['Line up the numbers by place value', 'Add each column from the right', 'Carry over to the next column when needed']),
        _t(
            'subtraction-of-large-numbers', 'Subtraction of Large Numbers', 'number-play',
            'What is 9005 - 4678?',
            '4327',
            'Subtract column by column from the units place, borrowing from the next column when the top digit is smaller.',
            ['Line up the numbers by place value', 'Subtract each column from the right', 'Borrow from the next column when needed']),
        _t(
            'multiplication-of-large-numbers', 'Multiplication of Large Numbers', 'number-play',
            'What is 234 x 56?',
            '13104',
            'Multiply by splitting the second number into tens and ones, then add the two parts.',
            ['Multiply by the ones digit', 'Multiply by the tens digit (add a zero)', 'Add both results']),
        _t(
            'bodmas', 'BODMAS', 'number-play',
            'What is 8 + 6 * 2?',
            '20',
            'BODMAS fixes the order: Brackets, Of, Division, Multiplication, Addition, Subtraction.',
            ['Do brackets first', 'Then divide and multiply, left to right', 'Then add and subtract, left to right']),
        _t(
            'mean-of-data', 'Mean of Data', 'data-handling-and-presentation',
            'Find the mean of 4, 6, 8, 10, 12',
            '8',
            'Mean = sum of all values ÷ number of values. It is the fair-share value of the data.',
            ['Add all the values', 'Count how many values there are', 'Divide the sum by the count']),
        _t(
            'mode-of-data', 'Mode of Data', 'data-handling-and-presentation',
            'Find the mode of 2, 3, 2, 5, 2, 7',
            '2',
            'The mode is the value that appears most often in the data.',
            ['Count how many times each value appears', 'Pick the value with the highest count']),
        _t(
            'prime-and-composite-numbers', 'Prime and Composite Numbers', 'prime-time',
            'Is 29 a prime number?',
            '29 is prime',
            'A prime number has exactly two factors: 1 and itself. A composite number has more than two.',
            ['Try dividing the number by primes 2, 3, 5, 7, …', 'If any divides it exactly, it is composite', 'If none does up to its square root, it is prime']),
        _t(
            'hcf-and-lcm', 'HCF and LCM', 'prime-time',
            'Find the HCF of 12 and 18',
            '6',
            'HCF is the largest number dividing both; LCM is the smallest number divisible by both. Prime factorisation gives both.',
            ['Write the prime factorisation of each number', 'HCF: multiply the common prime factors', 'LCM: multiply every prime factor the greatest number of times it appears']),
        _t(
            'factors-and-multiples', 'Factors and Multiples', 'prime-time',
            'How many factors does 36 have?',
            '9',
            'The number of factors of n comes from its prime factorisation: if n = p^a × q^b, the factor count is (a + 1)(b + 1).',
            ['Write the prime factorisation', 'Note the power of each prime', 'Add 1 to each power and multiply']),
        _t(
            'lcm-of-numbers', 'LCM of Numbers', 'prime-time',
            'Find the LCM of 8 and 12',
            '24',
            'The LCM is the smallest number that both numbers divide exactly.',
            ['Write the prime factorisation of each number', 'Take each prime with its highest power', 'Multiply them together']),
        _t(
            'perimeter-of-rectangles-and-squares', 'Perimeter of Rectangles and Squares', 'perimeter-and-area',
            'Find the perimeter of a rectangle with length 8 cm and breadth 5 cm',
            '26 cm',
            'Perimeter is the total length of the boundary. Rectangle: 2 × (length + breadth). Square: 4 × side.',
            ['Note the side lengths', 'Use the perimeter formula for the shape', 'Add up the boundary']),
        _t(
            'perimeter-of-a-triangle', 'Perimeter of a Triangle', 'perimeter-and-area',
            'Find the perimeter of a triangle with sides 5 cm, 7 cm and 9 cm',
            '21 cm',
            'The perimeter of a triangle is the sum of its three sides.',
            ['Note all three sides', 'Add them together']),
        _t(
            'perimeter-of-a-square', 'Perimeter of a Square', 'perimeter-and-area',
            'Find the perimeter of a square with side 11 cm',
            '44 cm',
            'All four sides of a square are equal, so perimeter = 4 × side.',
            ['Note the side', 'Multiply by 4']),
        _t(
            'area-of-rectangles-and-squares', 'Area of Rectangles and Squares', 'perimeter-and-area',
            'Find the area of a square with side 9 cm',
            '81 cm²',
            'Area measures the surface covered. Rectangle: length × breadth. Square: side × side.',
            ['Note the side lengths', 'Use the area formula for the shape', 'Multiply and write square units']),
        _t(
            'area-of-a-rectangle', 'Area of a Rectangle', 'perimeter-and-area',
            'Find the area of a rectangle with length 12 cm and breadth 7 cm',
            '84 cm²',
            'Area of a rectangle = length × breadth.',
            ['Note the length and breadth', 'Multiply them', 'Write the answer in square units']),
        _t(
            'addition-and-subtraction-of-fractions', 'Addition and Subtraction of Fractions', 'fractions',
            'What is 1/2 + 1/3?',
            '5/6',
            'Fractions can be added or subtracted only when the denominators are equal — make them equal using the LCM.',
            ['Make the denominators equal (LCM)', 'Add or subtract the numerators', 'Simplify the result']),
        _t(
            'subtraction-of-fractions', 'Subtraction of Fractions', 'fractions',
            'What is 5/6 - 1/4?',
            '7/12',
            'Make the denominators equal first, then subtract the numerators.',
            ['Find the LCM of the denominators', 'Convert both fractions', 'Subtract the numerators and simplify']),
        _t(
            'integers-on-the-number-line', 'Integers on the Number Line', 'the-other-side-of-zero',
            'What is -5 + 3?',
            '-2',
            'Adding a positive integer moves right on the number line; adding a negative moves left.',
            ['Start at the first number', 'Move right for +, left for −', 'Read the number you land on']),
        _t(
            'addition-and-subtraction-of-integers', 'Addition and Subtraction of Integers', 'the-other-side-of-zero',
            'What is -7 - 4?',
            '-11',
            'Same signs: add and keep the sign. Different signs: subtract and keep the sign of the bigger number.',
            ['Look at the signs of both numbers', 'Add or subtract as the signs say', 'Give the answer the correct sign']),
    ],
    7: [
        _t(
            'multiplication-of-integers', 'Multiplication of Integers', 'integers',
            'What is (-6) * 4?',
            '-24',
            'Sign rule: same signs give +, different signs give −. Multiply the numbers, then fix the sign.',
            ['Multiply the numbers ignoring signs', 'Decide the sign: same signs +, different signs −']),
        _t(
            'division-of-integers', 'Division of Integers', 'integers',
            'What is -48 / 6?',
            '-8',
            'Division follows the same sign rule as multiplication: same signs +, different signs −.',
            ['Divide the numbers ignoring signs', 'Fix the sign by the sign rule']),
        _t(
            'addition-and-subtraction-of-integers', 'Addition and Subtraction of Integers', 'integers',
            'What is -12 + 7?',
            '-5',
            'Same signs: add and keep the sign. Different signs: subtract and keep the sign of the bigger number.',
            ['Look at the signs of both numbers', 'Add or subtract as the signs say', 'Give the answer the correct sign']),
        _t(
            'multiplication-of-two-negative-integers', 'Multiplication of Two Negative Integers', 'integers',
            'What is (-5) * (-3)?',
            '15',
            'A negative × a negative is always positive: (−a) × (−b) = a × b.',
            ['Multiply the numbers ignoring signs', 'Two minus signs make a plus']),
        _t(
            'multiplication-of-fractions', 'Multiplication of Fractions', 'fractions-and-decimals',
            'What is 2/3 of 18?',
            '12',
            "'Of' means multiply. To multiply fractions: numerator × numerator, denominator × denominator.",
            ['Multiply the numerators', 'Multiply the denominators', 'Simplify the result']),
        _t(
            'division-of-fractions', 'Division of Fractions', 'fractions-and-decimals',
            'What is (3/4) / (1/2)?',
            '3/2',
            'Dividing by a fraction is the same as multiplying by its reciprocal.',
            ['Flip the second fraction (reciprocal)', 'Multiply the two fractions', 'Simplify the result']),
        _t(
            'decimals-and-their-operations', 'Decimals and Their Operations', 'fractions-and-decimals',
            'What is 2.5 * 4?',
            '10',
            'Multiply decimals like whole numbers, then place the decimal point by counting total decimal places.',
            ['Multiply ignoring the decimal points', 'Count the total decimal places in the question', 'Place the decimal point in the answer']),
        _t(
            'multiplying-decimals-by-powers-of-10', 'Multiplying Decimals by Powers of 10', 'fractions-and-decimals',
            'Multiply 3.47 by 100',
            '347',
            'Multiplying by 10, 100, 1000 shifts the decimal point right by 1, 2, 3 places.',
            ['Count the zeros in the power of 10', 'Shift the decimal point that many places right']),
        _t(
            'mean-median-and-mode', 'Mean, Median and Mode', 'data-handling',
            'Find the median of 5, 3, 8, 7, 2',
            '5',
            'Mean = sum ÷ count. Median = middle value after sorting. Mode = most frequent value.',
            ['Sort the data for the median', 'Pick the middle value as the median', 'For the mean, add all values and divide by the count']),
        _t(
            'chance-and-probability', 'Chance and Probability', 'data-handling',
            'A coin is tossed once. What is the probability of getting a tail?',
            '1/2 ≈ 0.5000',
            'Probability = favourable outcomes ÷ total outcomes, when all outcomes are equally likely.',
            ['Count the total possible outcomes', 'Count the favourable outcomes', 'Divide favourable by total']),
        _t(
            'solving-simple-equations', 'Solving Simple Equations', 'simple-equations',
            'Solve x + 7 = 15',
            'x = 8',
            'An equation is a balance — do the same operation to both sides until the variable stands alone.',
            ['See what is done to the variable', 'Undo it on both sides', 'Write the value of the variable']),
        _t(
            'transposition-method', 'Transposition Method', 'simple-equations',
            'Solve 5x - 3 = 12',
            'x = 3',
            'Transposition moves a term across the = sign and changes its sign: + becomes −, × becomes ÷.',
            ['Move the constant term to the other side, changing its sign', 'Move any coefficient by dividing both sides', 'Write the value of the variable']),
        _t(
            'word-problems-on-simple-equations', 'Word Problems on Simple Equations', 'simple-equations',
            'The sum of a number and 9 is 21. Find the number',
            'x = 12',
            'Turn the words into an equation first: give the unknown a letter, then solve.',
            ['Let the unknown number be x', 'Write the equation the words describe', 'Solve the equation']),
        _t(
            'angle-sum-property-of-a-triangle', 'Angle Sum Property of a Triangle', 'the-triangle-and-its-properties',
            'Two angles of a triangle are 45 degrees and 55 degrees. Find the third angle',
            '80°',
            'The three angles of any triangle always add up to 180°.',
            ['Add the two known angles', 'Subtract from 180°', 'That is the third angle']),
        _t(
            'pythagoras-property', 'Pythagoras Property', 'the-triangle-and-its-properties',
            'A right triangle has legs 6 cm and 8 cm. Find the hypotenuse',
            '10',
            'In a right-angled triangle: hypotenuse² = base² + perpendicular².',
            ['Square the two legs', 'Add the squares', 'Take the square root — that is the hypotenuse']),
        _t(
            'percentage', 'Percentage', 'comparing-quantities',
            'What is 20% of 150?',
            '30',
            'Percent means out of 100. x% of a quantity = (x/100) × quantity.',
            ['Write the percent as a fraction over 100', 'Multiply by the quantity', 'Simplify']),
        _t(
            'profit-and-loss', 'Profit and Loss', 'comparing-quantities',
            'Find the profit percent if cost price is 500 and selling price is 600',
            '20%',
            'Profit = SP − CP. Profit % = (profit ÷ CP) × 100 — always calculated on the cost price.',
            ['Find the profit (SP − CP)', 'Divide the profit by the cost price', 'Multiply by 100 for the percent']),
        _t(
            'loss-percent', 'Loss Percent', 'comparing-quantities',
            'Find the loss percent if cost price is 800 and selling price is 720',
            '10%',
            'Loss = CP − SP. Loss % = (loss ÷ CP) × 100 — always on the cost price.',
            ['Find the loss (CP − SP)', 'Divide the loss by the cost price', 'Multiply by 100 for the percent']),
        _t(
            'simple-interest', 'Simple Interest', 'comparing-quantities',
            'Find the simple interest on Rs 1000 at 5% per annum for 2 years',
            '100',
            'Simple Interest = (P × R × T) / 100, where P is the principal, R the rate % per year, T the time in years.',
            ['Note P, R and T from the question', 'Multiply P × R × T', 'Divide by 100']),
        _t(
            'operations-on-rational-numbers', 'Operations on Rational Numbers', 'rational-numbers',
            'What is -3/4 + 1/2?',
            '-1/4',
            'Rational numbers are added like fractions: equal denominators first, and watch the signs.',
            ['Make the denominators equal', 'Add the numerators, keeping the signs', 'Simplify the result']),
        _t(
            'area-of-a-triangle', 'Area of a Triangle', 'perimeter-and-area',
            'Find the area of a triangle with base 10 cm and height 6 cm',
            '30 cm²',
            'Area of a triangle = ½ × base × height.',
            ['Note the base and the height', 'Multiply base × height', 'Take half of the product']),
        _t(
            'circumference-and-area-of-a-circle', 'Circumference and Area of a Circle', 'perimeter-and-area',
            'Find the area of a circle with radius 7 cm',
            '154 cm²',
            'Circumference = 2πr and Area = πr², where r is the radius.',
            ['Note the radius', 'Use C = 2πr for circumference or A = πr² for area', 'Put π ≈ 22/7 or 3.1416 and calculate']),
        _t(
            'circumference-of-a-circle', 'Circumference of a Circle', 'perimeter-and-area',
            'Find the circumference of a circle with radius 21 cm',
            '132 cm',
            'Circumference = 2πr — the distance once around the circle.',
            ['Note the radius', 'Multiply 2 × π × r']),
        _t(
            'combining-like-terms', 'Combining Like Terms', 'algebraic-expressions',
            'Simplify 7x - 3x',
            '4·x',
            'Only like terms (same variable, same power) can be added or subtracted — combine their coefficients.',
            ['Group the like terms', 'Add or subtract their coefficients', 'Write the simplified expression']),
        _t(
            'laws-of-exponents', 'Laws of Exponents', 'exponents-and-powers',
            'Simplify 2^3 * 2^2',
            '32',
            'When multiplying powers of the same base, add the exponents: a^m × a^n = a^(m + n).',
            ['Check the bases are the same', 'Add the exponents', 'Calculate the power']),
        _t(
            'product-of-powers', 'Product of Powers', 'exponents-and-powers',
            'Simplify 5^2 * 5^3',
            '3125',
            'a^m × a^n = a^(m + n) — add the powers when the base is the same.',
            ['Add the exponents', 'Raise the base to the new power']),
        _t(
            'laws-of-exponents-power-of-a-power', 'Laws of Exponents: Power of a Power', 'exponents-and-powers',
            'Simplify (2^3)^2',
            '64',
            'A power of a power multiplies the exponents: (a^m)^n = a^(m × n).',
            ['Multiply the two exponents', 'Raise the base to that power']),
        _t(
            'rational-numbers', 'Rational Numbers', 'rational-numbers',
            'Write the rational number 3/4 as a decimal',
            '0.75',
            'A rational number is a number that can be written as p/q, where p and q are integers and q is not zero. Integers, fractions and terminating or repeating decimals are all rational.',
            ['Check the number can be written as a fraction of integers', 'The denominator must not be zero', 'If it can, it is a rational number']),
        _t(
            'equilateral-triangle', 'Equilateral Triangle', 'the-triangle-and-its-properties',
            'Find the perimeter of an equilateral triangle with side 6 cm',
            '18',
            'An equilateral triangle has all three sides equal and each angle equal to 60 degrees. Its perimeter is 3 times the side.',
            ['Check that all three sides are equal', 'Each angle is 60 degrees', 'Perimeter = 3 x one side']),
        _t(
            'discount', 'Discount', 'comparing-quantities',
            'A jacket is marked at Rs 800 and is sold at a discount of 10%. Find the selling price',
            'Rs 720',
            'Discount is the reduction given on the marked price of an article. Selling price = marked price - discount, so a discount of d% means you pay (100 - d)% of the marked price.',
            ['Note the marked price', 'Find the discount amount: d% of the marked price', 'Subtract it from the marked price to get the selling price']),
        _t(
            'pi', 'Pi (π)', 'perimeter-and-area',
            'Find the circumference of a circle with radius 7 cm',
            '44 cm',
            'Pi (π) is the ratio of a circle\'s circumference to its diameter - the same for every circle. Its value is about 3.14159, and 22/7 is a handy approximation.',
            ['Take the circumference and the diameter of any circle', 'Divide the circumference by the diameter', 'The answer is always π ≈ 3.14159 (about 22/7)']),
        _t(
            'ratio', 'Ratio', 'comparing-quantities',
            'Find the ratio of 20 to 30 in its simplest form',
            '2 : 3',
            'A ratio compares two quantities of the same kind, written a : b. It has no unit and is usually written in the simplest form.',
            ['Write the two quantities in the same unit', 'Write them as the fraction a/b', 'Divide both by their HCF to get the simplest form']),
    ],
    8: [
        _t(
            'properties-of-rational-numbers', 'Properties of Rational Numbers', 'rational-numbers',
            'What is 5/6 - 1/3?',
            '1/2',
            'Rational numbers follow the same rules as fractions — equal denominators for + and −, and every non-zero rational has a reciprocal.',
            ['Make the denominators equal', 'Add or subtract the numerators with signs', 'Simplify the result']),
        _t(
            'multiplication-of-rational-numbers', 'Multiplication of Rational Numbers', 'rational-numbers',
            'What is (3/5) * (10/9)?',
            '2/3',
            'Multiply numerators together and denominators together, watching the signs.',
            ['Multiply the numerators', 'Multiply the denominators', 'Simplify and fix the sign']),
        _t(
            'equations-with-variables-on-both-sides', 'Equations with Variables on Both Sides', 'linear-equations-in-one-variable',
            'Solve 2x + 3 = x + 8',
            'x = 5',
            'Collect the variable terms on one side and the constants on the other, then solve.',
            ['Move all x-terms to one side', 'Move all constants to the other side', 'Divide by the coefficient of x']),
        _t(
            'reducing-equations-to-simpler-form', 'Reducing Equations to Simpler Form', 'linear-equations-in-one-variable',
            'Solve 3(x + 2) = 12',
            'x = 2',
            'Open brackets and clear fractions first — the equation becomes a simple one-variable equation.',
            ['Open the brackets', 'Simplify both sides', 'Collect x on one side and solve']),
        _t(
            'probability-from-data-handling', 'Probability from Data Handling', 'data-handling',
            'A bag contains 4 red and 6 blue balls. What is the probability of drawing a blue ball?',
            '3/5 ≈ 0.6000',
            'Probability = favourable outcomes ÷ total outcomes.',
            ['Count all the balls (total outcomes)', 'Count the favourable colour', 'Divide favourable by total']),
        _t(
            'square-roots', 'Square Roots', 'squares-and-square-roots',
            'What is sqrt(144)?',
            '12',
            'The square root of a number is the value that multiplies by itself to give it: √144 = 12 because 12 × 12 = 144.',
            ['Factorise the number into primes', 'Pair equal prime factors', 'Take one factor from each pair and multiply']),
        _t(
            'squares-of-numbers', 'Squares of Numbers', 'squares-and-square-roots',
            'What is 15^2?',
            '225',
            'Squaring a number means multiplying it by itself: n² = n × n.',
            ['Write the number twice', 'Multiply']),
        _t(
            'square-roots-of-perfect-squares', 'Square Roots of Perfect Squares', 'squares-and-square-roots',
            'What is sqrt(625)?',
            '25',
            '√(a²) = a. Prime factorisation pairs reveal the root directly.',
            ['Factorise into primes', 'Pair the equal factors', 'Multiply one from each pair']),
        _t(
            'compound-interest', 'Compound Interest', 'comparing-quantities',
            'Find the compound interest on Rs 10000 at 10% per annum for 2 years',
            '2100',
            "In compound interest, each year's interest earns interest too. Amount = P(1 + R/100)^T and CI = Amount − P.",
            ['Find the amount with A = P(1 + R/100)^T', 'Subtract the principal', 'That difference is the compound interest']),
        _t(
            'gst-and-sales-tax', 'GST and Sales Tax', 'comparing-quantities',
            'What is 18% GST on an item costing Rs 500?',
            'GST Rs 90, total Rs 590',
            'GST is a percentage of the price: GST amount = rate % of the price, added on top.',
            ['Find the GST percent of the price', 'Add it to the price for the total']),
        _t(
            'standard-identities', 'Standard Identities', 'algebraic-expressions-and-identities',
            'Expand (x + 3)^2',
            'x^2 + 6·x + 9',
            '(a + b)² = a² + 2ab + b² — the square of a sum has three terms.',
            ['Square the first term', 'Write twice the product of the two terms', 'Square the second term and add all three']),
        _t(
            'multiplication-of-algebraic-expressions', 'Multiplication of Algebraic Expressions', 'algebraic-expressions-and-identities',
            'Simplify 2x * 3x',
            '6·x^2',
            'Multiply coefficients with coefficients and variables with variables, adding exponents of the same base.',
            ['Multiply the coefficients', 'Multiply the variable parts', 'Combine into one term']),
        _t(
            'identity-a-b-2', 'Identity (a - b)^2', 'algebraic-expressions-and-identities',
            'Expand (x - 4)^2',
            'x^2 - 8·x + 16',
            '(a − b)² = a² − 2ab + b².',
            ['Square the first term', 'Subtract twice the product of the terms', 'Add the square of the second term']),
        _t(
            'identity-a-b-a-b', 'Identity (a + b)(a - b)', 'algebraic-expressions-and-identities',
            'Expand (x + 5)(x - 5)',
            'x^2 - 25',
            '(a + b)(a − b) = a² − b² — the middle terms cancel.',
            ['Square the first term', 'Subtract the square of the second term']),
        _t(
            'volume-of-a-cylinder', 'Volume of a Cylinder', 'mensuration',
            'Find the volume of a cylinder with radius 7 cm and height 10 cm',
            '1540 cm³',
            'Volume of a cylinder = πr²h — base circle area × height.',
            ['Find the base area πr²', 'Multiply by the height']),
        _t(
            'surface-area-of-a-cube', 'Surface Area of a Cube', 'mensuration',
            'Find the total surface area of a cube with side 5 cm',
            '150 cm²',
            'A cube has 6 equal square faces: total surface area = 6 × side².',
            ['Square the side (one face)', 'Multiply by 6 faces']),
        _t(
            'surface-area-of-a-cuboid', 'Surface Area of a Cuboid', 'mensuration',
            'Find the total surface area of a cuboid with length 6 cm, breadth 4 cm and height 3 cm',
            '108 cm²',
            'Total surface area of a cuboid = 2(lb + bh + hl) — three pairs of equal faces.',
            ['Find lb, bh and hl', 'Add them', 'Multiply by 2']),
        _t(
            'volume-of-a-cuboid', 'Volume of a Cuboid', 'mensuration',
            'Find the volume of a cuboid with length 5 cm, breadth 3 cm and height 4 cm',
            '60 cm³',
            'Volume of a cuboid = length × breadth × height.',
            ['Note l, b and h', 'Multiply all three', 'Write cubic units']),
        _t(
            'volume-of-a-cube', 'Volume of a Cube', 'mensuration',
            'Find the volume of a cube with side 7 cm',
            '343 cm³',
            'Volume of a cube = side³.',
            ['Note the side', 'Multiply it by itself three times']),
        _t(
            'surface-area-of-a-cylinder', 'Surface Area of a Cylinder', 'mensuration',
            'Find the total surface area of a cylinder with radius 7 cm and height 10 cm',
            '748 cm²',
            'Total surface area of a cylinder = 2πr(r + h) — two circles plus the curved surface.',
            ['Find r + h', 'Multiply 2πr × (r + h)']),
        _t(
            'negative-exponents', 'Negative Exponents', 'exponents-and-powers',
            'What is 2^-3?',
            '1/8',
            'A negative exponent means the reciprocal: a^(−n) = 1/a^n.',
            ['Flip the power to make the exponent positive', 'Calculate the power', 'Write it as a fraction']),
        _t(
            'direct-proportion', 'Direct Proportion', 'direct-and-inverse-proportions',
            'If 5 pens cost Rs 100, what is the cost of 8 pens?',
            'Rs 160',
            'In direct proportion, quantities grow together — cost ÷ items stays constant (unitary method).',
            ['Find the value for one unit', 'Multiply by the number of units asked']),
        _t(
            'inverse-proportion', 'Inverse Proportion', 'direct-and-inverse-proportions',
            'If 6 workers can complete a work in 10 days, in how many days can 3 workers complete the same work?',
            '20 days',
            'In inverse proportion, more workers means fewer days — total work (workers × days) stays constant.',
            ['Find the total work: workers × days', 'Divide by the new number of workers']),
        _t(
            'speed-distance-and-time', 'Speed, Distance and Time', 'direct-and-inverse-proportions',
            'A car travels 150 km in 3 hours. Find its speed',
            '50 km/h',
            'Speed = distance ÷ time. Distance = speed × time and time = distance ÷ speed.',
            ['Note the distance and time', 'Divide distance by time for speed']),
        _t(
            'factorisation-of-expressions', 'Factorisation of Expressions', 'factorisation',
            'Factorise x^2 + 5x + 6',
            '(x + 2)·(x + 3)',
            'A quadratic x² + bx + c factorises into (x + p)(x + q) where p + q = b and pq = c.',
            ['Find two numbers with sum b and product c', 'Write the two brackets', 'Check by expanding']),
        _t(
            'factorisation-by-splitting-the-middle-term', 'Factorisation by Splitting the Middle Term', 'factorisation',
            'Factorise x^2 - x - 6',
            '(x - 3)·(x + 2)',
            'Split the middle term into two parts whose sum is the middle coefficient and product equals the constant × x² coefficient.',
            ['Find the two split numbers', 'Rewrite the middle term as two terms', 'Group and take out common factors']),
        _t(
            'factorisation-using-common-factors', 'Factorisation Using Common Factors', 'factorisation',
            'Factorise 6x + 9',
            '3·(2·x + 3)',
            'Take out the highest common factor of all terms — what remains goes in brackets.',
            ['Find the HCF of all terms', 'Write it outside the bracket', 'Divide each term by it for the inside']),
        _t(
            'equation-of-a-line-from-two-points', 'Equation of a Line from Two Points', 'introduction-to-graphs',
            'Find the equation of the line passing through (1, 1) and (3, 5)',
            'y = 2x - 1',
            "A line's equation is y = mx + c, where m is the slope and c the y-intercept.",
            ['Find the slope m = (y2 − y1)/(x2 − x1)', 'Put one point in y = mx + c to find c', 'Write the equation']),
        _t(
            'proportion', 'Proportion', 'direct-and-inverse-proportions',
            'If 5 books cost Rs 125, find the cost of 8 books',
            'Rs 200',
            'A proportion is a statement that two ratios are equal, a : b = c : d. In a proportion, product of extremes = product of means.',
            ['Write the two equal ratios', 'Cross-multiply: extremes x means', 'Solve for the unknown term']),
        _t(
            'surface-area', 'Surface Area', 'mensuration',
            'Find the total surface area of a cube with side 4 cm',
            '96 cm²',
            'Surface area is the total area of all the faces of a solid - the amount of material needed to cover it. It is measured in square units.',
            ['List all the faces of the solid', 'Find the area of each face', 'Add them up to get the total surface area']),
        _t(
            'volume', 'Volume', 'mensuration',
            'Find the volume of a cube with side 5 cm',
            '125 cm³',
            'Volume is the space occupied by a solid - how much it holds. It is measured in cubic units: for a cube it is side x side x side.',
            ['Identify the solid', 'Use its volume formula (for a cube, side cubed)', 'The answer comes in cubic units']),
        _t(
            'square', 'Square', 'understanding-quadrilaterals',
            'Find the area of a square with side 9 cm',
            '81 cm²',
            'A square is a quadrilateral with all four sides equal and all four angles 90 degrees. Its diagonals are equal and bisect each other at 90 degrees.',
            ['Check: four equal sides', 'Check: four right angles', 'Area = side x side, perimeter = 4 x side']),
        _t(
            'rectangle', 'Rectangle', 'understanding-quadrilaterals',
            'Find the area of a rectangle with length 12 cm and breadth 7 cm',
            '84 cm²',
            'A rectangle is a quadrilateral with opposite sides equal and all four angles 90 degrees. Unlike a square, its adjacent sides are generally different.',
            ['Check: opposite sides equal', 'Check: four right angles', 'Area = length x breadth']),
    ],
    9: [
        _t(
            'exponents-for-real-numbers', 'Exponents for Real Numbers', 'number-systems',
            'Simplify 16^(3/4)',
            '8',
            'Fractional exponents mean roots: a^(p/q) = the q-th root of a^p.',
            ['Take the root given by the denominator', 'Raise to the numerator power (or the other way round)']),
        _t(
            'irrational-numbers-and-surds', 'Irrational Numbers and Surds', 'number-systems',
            'Simplify (3 + sqrt(2))(3 - sqrt(2))',
            '7',
            '(a + √b)(a − √b) = a² − b — a surd and its conjugate multiply to a rational number.',
            ['Square the rational part', 'Square the surd part (the root disappears)', 'Subtract']),
        _t(
            'factorisation-of-polynomials', 'Factorisation of Polynomials', 'polynomials',
            'Factorise x^2 - 9',
            '(x - 3)·(x + 3)',
            'x² − a² = (x − a)(x + a) — the difference of two squares.',
            ['Recognise both terms as squares', 'Write one bracket with − and one with +']),
        _t(
            'algebraic-identities', 'Algebraic Identities', 'polynomials',
            'Expand (x + 2)^3',
            'x^3 + 6·x^2 + 12·x + 8',
            '(a + b)³ = a³ + 3a²b + 3ab² + b³.',
            ['Cube the first term', 'Write 3a²b and 3ab²', 'Cube the second term and add all four']),
        _t(
            'remainder-theorem', 'Remainder Theorem', 'polynomials',
            'Find the remainder when x^2 + 3x + 2 is divided by (x + 1)',
            '0',
            'The remainder when p(x) is divided by (x − a) is simply p(a) — no long division needed.',
            ['Set the divisor to zero and find x', 'Put that value into the polynomial', 'The result is the remainder']),
        _t(
            'distance-between-two-points', 'Distance Between Two Points', 'coordinate-geometry',
            'Find the distance between the points (1, 2) and (4, 6)',
            '5',
            'Distance between (x1, y1) and (x2, y2) = √((x2 − x1)² + (y2 − y1)²) — Pythagoras on the coordinate grid.',
            ['Find the differences in x and in y', 'Square both and add', 'Take the square root']),
        _t(
            'distance-of-a-point-from-the-origin', 'Distance of a Point from the Origin', 'coordinate-geometry',
            'Find the distance of the point (3, 4) from the origin',
            '5',
            'Distance of (x, y) from the origin = √(x² + y²).',
            ['Square both coordinates', 'Add and take the square root']),
        _t(
            'angles-of-a-triangle', 'Angles of a Triangle', 'triangles',
            'Two angles of a triangle are 70 degrees and 60 degrees. Find the third angle',
            '50°',
            'The three angles of a triangle add up to 180°.',
            ['Add the two known angles', 'Subtract from 180°']),
        _t(
            'circumference-of-a-circle', 'Circumference of a Circle', 'circles',
            'Find the circumference of a circle with radius 14 cm',
            '88 cm',
            'Circumference = 2πr.',
            ['Note the radius', 'Multiply 2 × π × r']),
        _t(
            'area-of-a-circle-using-diameter', 'Area of a Circle Using Diameter', 'circles',
            'Find the area of a circle with diameter 14 cm',
            '154 cm²',
            'Radius = diameter ÷ 2, then Area = πr².',
            ['Halve the diameter to get the radius', 'Use A = πr²']),
        _t(
            'heron-s-formula', "Heron's Formula", 'herons-formula',
            "Find the area of a triangle with sides 5 cm, 12 cm and 13 cm using Heron's formula",
            '30 cm²',
            'For sides a, b, c: s = (a + b + c)/2 and Area = √(s(s − a)(s − b)(s − c)) — works for any triangle.',
            ['Find the semi-perimeter s', 'Work out s − a, s − b, s − c', 'Multiply all four and take the square root']),
        _t(
            'surface-area-of-a-sphere', 'Surface Area of a Sphere', 'surface-areas-and-volumes',
            'Find the surface area of a sphere with radius 7 cm',
            '616 cm²',
            'Surface area of a sphere = 4πr².',
            ['Square the radius', 'Multiply by 4π']),
        _t(
            'volume-of-a-cone', 'Volume of a Cone', 'surface-areas-and-volumes',
            'Find the volume of a cone with radius 3 cm and height 4 cm',
            '12·pi ≈ 37.6991 cm³',
            'Volume of a cone = (1/3)πr²h — one-third of the cylinder with the same base and height.',
            ['Find πr²h', 'Take one-third of it']),
        _t(
            'surface-area-of-a-cube', 'Surface Area of a Cube', 'surface-areas-and-volumes',
            'Find the total surface area of a cube with side 6 cm',
            '216 cm²',
            'Total surface area of a cube = 6 × side².',
            ['Square the side', 'Multiply by 6']),
        _t(
            'volume-of-a-sphere', 'Volume of a Sphere', 'surface-areas-and-volumes',
            'Find the volume of a sphere with radius 3 cm',
            '36·pi ≈ 113.0973 cm³',
            'Volume of a sphere = (4/3)πr³.',
            ['Cube the radius', 'Multiply by (4/3)π']),
        _t(
            'curved-surface-area-of-a-cone', 'Curved Surface Area of a Cone', 'surface-areas-and-volumes',
            'Find the curved surface area of a cone with radius 7 cm and slant height 10 cm',
            '220 cm²',
            'Curved surface area of a cone = πrl, where l is the slant height.',
            ['Note r and the slant height l', 'Multiply π × r × l']),
        _t(
            'total-surface-area-of-a-cone', 'Total Surface Area of a Cone', 'surface-areas-and-volumes',
            'Find the total surface area of a cone with radius 7 cm and slant height 10 cm',
            '374 cm²',
            'Total surface area of a cone = πr(l + r) — curved surface plus the base circle.',
            ['Add l + r', 'Multiply by πr']),
        _t(
            'volume-of-a-cylinder', 'Volume of a Cylinder', 'surface-areas-and-volumes',
            'Find the volume of a cylinder with radius 3.5 cm and height 8 cm',
            '308 cm³',
            'Volume of a cylinder = πr²h.',
            ['Find πr²', 'Multiply by the height']),
        _t(
            'mean-of-ungrouped-data', 'Mean of Ungrouped Data', 'statistics',
            'Find the mean of 12, 15, 11, 20, 17',
            '15',
            'Mean = sum of observations ÷ number of observations.',
            ['Add all the values', 'Divide by how many there are']),
        _t(
            'median-and-mode', 'Median and Mode', 'statistics',
            'Find the mode of 4, 6, 4, 9, 4, 7, 6',
            '4',
            'Mode = most frequent value. Median = middle value of sorted data.',
            ['Count the frequency of each value', 'The most frequent is the mode', 'For the median, sort and pick the middle']),
        _t(
            'median-of-ungrouped-data', 'Median of Ungrouped Data', 'statistics',
            'Find the median of 10, 20, 30, 40, 50',
            '30',
            'The median is the middle value when the data is arranged in order.',
            ['Arrange the data in ascending order', 'Pick the middle value']),
        _t(
            'mean-of-grouped-data', 'Mean of Grouped Data', 'statistics',
            'Find the mean of the data with class intervals 0-10, 10-20, 20-30 and frequencies 5, 7, 8',
            '16.5',
            'For grouped data: mean = Σ(f × x) / Σf, where x is the class mark (midpoint) of each class.',
            ['Find the midpoint x of each class', 'Multiply each midpoint by its frequency', 'Add all fx and divide by total frequency']),
        _t(
            'theorem', 'Theorem', 'introduction-to-euclids-geometry',
            'Two angles of a triangle are 55 degrees and 65 degrees. Find the third angle.',
            '60°',
            'A theorem is a statement that is proved to be true using definitions, axioms and statements already proved. Unlike an axiom, a theorem is never just assumed.',
            ['Start from definitions and axioms (accepted truths)', 'Use logical reasoning step by step', 'When the statement is proved, it becomes a theorem']),
        _t(
            'line', 'Line', 'introduction-to-euclids-geometry',
            'Find the slope of the line joining (1, 2) and (3, 6)',
            '2',
            'A line is a straight path that extends endlessly in both directions. It has no endpoints and is fixed by any two points on it.',
            ['Mark any two points on it', 'The line through them continues forever both ways', 'It is named by its two points, like line AB']),
        _t(
            'line-segment', 'Line Segment', 'introduction-to-euclids-geometry',
            'Find the midpoint of the line segment joining (2, 4) and (6, 8)',
            '(4, 6)',
            'A line segment is the part of a line between two points, endpoints included. Unlike a line, it has a fixed, measurable length.',
            ['Mark the two endpoints A and B', 'The segment AB is the straight path between them', 'Its length is the distance between A and B']),
        _t(
            'radius-of-a-circle', 'Radius of a Circle', 'circles',
            'The diameter of a circle is 20 cm. Find its radius',
            '10 cm',
            'The radius is the distance from the centre of a circle to any point on the circle. The diameter is twice the radius: d = 2r.',
            ['Find the centre of the circle', 'Join it to any point on the circle - that length is the radius', 'Diameter = 2 x radius']),
        _t(
            'coordinate-geometry', 'Coordinate Geometry', 'coordinate-geometry',
            'Find the distance between (1, 2) and (4, 6)',
            '5',
            'Coordinate geometry locates points on a plane with a pair of numbers (x, y), their distances from the two axes, and studies shapes using algebra.',
            ['Give every point an (x, y) address from the origin', 'Use formulas for distance and midpoint between points', 'Read the geometry from the numbers']),
        _t(
            'data-in-statistics', 'Data in Statistics', 'statistics',
            'Find the mean of the data 5, 10, 15',
            '10',
            'Data is a collection of facts or numbers gathered for a purpose - marks, heights, runs scored. Statistics is the study of collecting, organising and making sense of data.',
            ['Collect the observations (the data)', 'Organise them in tables and graphs', 'Summarise with mean, median and mode']),
        _t(
            'class-intervals', 'Class Intervals', 'statistics',
            'Find the mean of the data with class intervals 0-10, 10-20, 20-30 and frequencies 4, 6, 10',
            '18',
            'A class interval is a range of values, like 10-20, into which data is grouped. The class size is the difference of its limits, and the midpoint of the class is its class mark.',
            ['Group the data into equal ranges (classes)', 'Class size = upper limit - lower limit', 'Class mark = (lower limit + upper limit) / 2']),
        _t(
            'frequency', 'Frequency', 'statistics',
            'Find the mode of the data 3, 5, 3, 7, 3',
            '3',
            'The frequency of a value is the number of times it occurs in the data. Listing every value with its frequency gives a frequency table; the value with the highest frequency is the mode.',
            ['Read the data value by value', 'Count how many times each value repeats (tally marks help)', 'That count is the frequency of the value']),
        _t(
            'quadrants-in-the-coordinate-plane', 'Quadrants in the Coordinate Plane', 'coordinate-geometry',
            'Find the distance of the point (5, 12) from the origin',
            '13',
            'The two axes divide the coordinate plane into four parts called quadrants. They are numbered I to IV anti-clockwise, and the signs of (x, y) fix the quadrant: (+, +), (-, +), (-, -), (+, -).',
            ['Draw the x-axis and y-axis crossing at the origin', 'The four parts formed are the quadrants', 'Read the signs of x and y to name the quadrant of a point']),
    ],
    10: [
        _t(
            'hcf-by-euclid-s-division-algorithm', "HCF by Euclid's Division Algorithm", 'real-numbers',
            "Find the HCF of 135 and 225 using Euclid's division algorithm",
            '45',
            'Keep dividing the bigger number by the smaller and replacing: the last non-zero remainder is the HCF.',
            ['Divide the larger number by the smaller', 'Divide the divisor by the remainder', 'Repeat until the remainder is 0 — the last divisor is the HCF']),
        _t(
            'lcm-and-hcf-of-numbers', 'LCM and HCF of Numbers', 'real-numbers',
            'Find the LCM of 12 and 18',
            '36',
            'From prime factorisations: HCF takes common primes with the smaller power; LCM takes every prime with the larger power.',
            ['Factorise both numbers into primes', 'HCF: common primes, smaller powers', 'LCM: all primes, larger powers']),
        _t(
            'prime-factorisation', 'Prime Factorisation', 'real-numbers',
            'Factorise 140',
            '2^2 × 5 × 7',
            'Break the number down by dividing by primes 2, 3, 5, 7, … until only primes remain, then write with powers.',
            ['Divide by the smallest prime that fits', 'Keep dividing the result', 'Write the product using powers']),
        _t(
            'decimal-expansion-of-rational-numbers', 'Decimal Expansion of Rational Numbers', 'real-numbers',
            'Express 7/8 in decimal form',
            '0.875',
            "A fraction's decimal is found by long division; it terminates when the denominator (in lowest form) has only 2s and 5s.",
            ['Divide the numerator by the denominator', 'Continue until the remainder is 0 or repeats']),
        _t(
            'zeroes-of-a-polynomial', 'Zeroes of a Polynomial', 'polynomials',
            'Find the zeroes of x^2 - 5x + 6',
            'x = 2, x = 3',
            'The zeroes are the x-values where the polynomial equals zero — factorise and set each factor to zero.',
            ['Factorise the polynomial', 'Set each factor equal to zero', 'Solve for x — those are the zeroes']),
        _t(
            'sum-and-product-of-zeroes', 'Sum and Product of Zeroes', 'polynomials',
            'Find the sum and product of the zeroes of x^2 - 3x + 2',
            'Sum = 3, Product = 2',
            'For ax² + bx + c: sum of zeroes = −b/a and product = c/a — no need to find the zeroes first.',
            ['Read a, b and c from the equation', 'Sum = −b/a', 'Product = c/a']),
        _t(
            'substitution-method', 'Substitution Method', 'pair-of-linear-equations',
            'Solve x + y = 10 and x - y = 4',
            'x = 7, y = 3',
            'Express one variable from the simpler equation and substitute it into the other.',
            ['Make x (or y) the subject of one equation', 'Substitute into the second equation', 'Solve, then find the other variable']),
        _t(
            'elimination-method', 'Elimination Method', 'pair-of-linear-equations',
            'Solve 2x + 3y = 13 and x + y = 5',
            'x = 2, y = 3',
            "Multiply equations so one variable's coefficients match, then add or subtract to eliminate it.",
            ['Match the coefficients of one variable', 'Add or subtract the equations', 'Solve for one variable, then the other']),
        _t(
            'graphical-method', 'Graphical Method', 'pair-of-linear-equations',
            'Solve 2x + y = 6 and x + y = 4',
            'x = 2, y = 2',
            'Each equation is a straight line; the point where the two lines cross is the solution.',
            ['Draw both lines from their equations', 'Read the crossing point (x, y)', 'That point solves both equations']),
        _t(
            'quadratic-equations-by-factorisation', 'Quadratic Equations by Factorisation', 'quadratic-equations',
            'Solve x^2 - 7x + 12 = 0',
            'x = 3, x = 4',
            'Split the middle term so the quadratic factorises; each factor equal to zero gives a root.',
            ['Split the middle term into two parts', 'Factorise into two brackets', 'Set each bracket to zero and solve']),
        _t(
            'quadratic-formula', 'Quadratic Formula', 'quadratic-equations',
            'Solve 2x^2 - 7x + 3 = 0 using the quadratic formula',
            'x = 1/2, x = 3',
            'For ax² + bx + c = 0: x = (−b ± √(b² − 4ac)) / 2a — works for every quadratic.',
            ['Read a, b and c', 'Find the discriminant b² − 4ac', 'Put everything in the formula and simplify']),
        _t(
            'completing-the-square', 'Completing the Square', 'quadratic-equations',
            'Solve x^2 + 6x + 5 = 0',
            'x = -5, x = -1',
            'Make the left side a perfect square: x² + bx becomes (x + b/2)², then take square roots.',
            ['Move the constant to the right side', 'Add (half of b)² to both sides', 'Write as a square and take the square root of both sides']),
        _t(
            'discriminant-and-nature-of-roots', 'Discriminant and Nature of Roots', 'quadratic-equations',
            'Find the discriminant of x^2 - 4x + 4 = 0',
            '0',
            'The discriminant D = b² − 4ac decides the roots: D > 0 two distinct roots, D = 0 two equal roots, D < 0 no real roots.',
            ['Read a, b and c', 'Calculate b² − 4ac', 'Compare with zero to state the nature of roots']),
        _t(
            'word-problems-on-quadratic-equations', 'Word Problems on Quadratic Equations', 'quadratic-equations',
            'The product of two consecutive integers is 72. Find the integers',
            '8 and 9',
            'Give the unknown a letter, build the quadratic from the story, solve, and keep only the sensible answer.',
            ['Let the smaller number be x', 'Write the equation the story gives', 'Solve and choose the answer that fits the story']),
        _t(
            'nth-term-of-an-ap', 'nth Term of an AP', 'arithmetic-progressions',
            'Find the 10th term of the AP 2, 5, 8, 11',
            '29',
            'In an AP with first term a and difference d: nth term = a + (n − 1)d.',
            ['Note a and d', 'Put n in a + (n − 1)d', 'Calculate']),
        _t(
            'sum-of-first-n-terms-of-an-ap', 'Sum of First n Terms of an AP', 'arithmetic-progressions',
            'Find the sum of the first 20 terms of the AP 2, 5, 8',
            '610',
            'Sum of n terms = (n/2) × (first term + last term), or (n/2)(2a + (n − 1)d).',
            ['Note a, d and n', 'Put them in the sum formula', 'Calculate']),
        _t(
            'pythagoras-theorem', 'Pythagoras Theorem', 'triangles',
            'A right triangle has legs 9 cm and 12 cm. Find the hypotenuse',
            '15',
            'In a right-angled triangle: hypotenuse² = base² + perpendicular².',
            ['Square the two legs', 'Add the squares', 'Take the square root']),
        _t(
            'distance-formula', 'Distance Formula', 'coordinate-geometry',
            'Find the distance between the points (2, 3) and (5, 7)',
            '5',
            'Distance between (x1, y1) and (x2, y2) = √((x2 − x1)² + (y2 − y1)²).',
            ['Find the x-difference and y-difference', 'Square, add', 'Take the square root']),
        _t(
            'section-formula-and-midpoint', 'Section Formula and Midpoint', 'coordinate-geometry',
            'Find the midpoint of the line segment joining (2, 4) and (6, 8)',
            '(4, 6)',
            'The midpoint of (x1, y1) and (x2, y2) is ((x1 + x2)/2, (y1 + y2)/2) — the average of the coordinates.',
            ['Average the x-coordinates', 'Average the y-coordinates']),
        _t(
            'section-formula', 'Section Formula', 'coordinate-geometry',
            'Find the coordinates of the point which divides the line segment joining (2, 3) and (6, 7) internally in the ratio 3:1',
            '(5, 6)',
            'A point dividing (x1, y1)–(x2, y2) internally in ratio m:n is ((mx2 + nx1)/(m + n), (my2 + ny1)/(m + n)).',
            ['Note the ratio m:n', 'Apply the formula to x', 'Apply the formula to y']),
        _t(
            'area-of-a-triangle-from-coordinates', 'Area of a Triangle from Coordinates', 'coordinate-geometry',
            'Find the area of the triangle with vertices (0, 0), (4, 0) and (0, 3)',
            '6',
            'Area = ½ |x1(y2 − y3) + x2(y3 − y1) + x3(y1 − y2)| — the coordinate (shoelace) formula.',
            ['Write the vertices in order', 'Apply the formula term by term', 'Take half of the absolute value']),
        _t(
            'collinearity-of-points', 'Collinearity of Points', 'coordinate-geometry',
            'Check whether the points (1, 2), (3, 4) and (5, 6) are collinear',
            'Yes, the points are collinear',
            'Three points are collinear if the area of the triangle they form is zero.',
            ['Put the points in the area formula', 'If the result is 0, the points are collinear']),
        _t(
            'trigonometric-ratios', 'Trigonometric Ratios', 'introduction-to-trigonometry',
            'Find the value of sin 30 + cos 60',
            '1',
            'In a right triangle: sin = opposite/hypotenuse, cos = adjacent/hypotenuse, tan = opposite/adjacent. Standard angles 0°, 30°, 45°, 60°, 90° have fixed values.',
            ['Recall the ratio values for the standard angle', 'Put the values in', 'Simplify']),
        _t(
            'trigonometric-identities', 'Trigonometric Identities', 'introduction-to-trigonometry',
            'Find the value of sin^2 30 + cos^2 30',
            '1',
            'The master identity: sin²A + cos²A = 1 — it holds for every angle A.',
            ['Recognise the sin² + cos² pattern', 'Replace it by 1']),
        _t(
            'trigonometric-ratios-of-complementary-angles', 'Trigonometric Ratios of Complementary Angles', 'introduction-to-trigonometry',
            'Find the value of sin 65 / cos 25',
            '1',
            'sin(90° − A) = cos A, cos(90° − A) = sin A, tan(90° − A) = cot A — pairs swap at 90°.',
            ['Pair each ratio with its complement', 'The pair becomes equal ratios', 'Divide or simplify']),
        _t(
            'standard-angle-values', 'Standard Angle Values', 'introduction-to-trigonometry',
            'Find the value of tan 30 + cot 30',
            '4·sqrt(3)/3',
            'Keep the standard table in mind: sin 30° = 1/2, cos 30° = √3/2, tan 30° = 1/√3, tan 60° = √3, and so on.',
            ['Recall each value from the table', 'Put the values in', 'Rationalise and simplify']),
        _t(
            'finding-a-ratio-from-another-ratio', 'Finding a Ratio from Another Ratio', 'introduction-to-trigonometry',
            'If sin A = 3/5, find cos A',
            'cos A = 4/5',
            'Build a right triangle from the given ratio, find the third side with Pythagoras, then read any ratio.',
            ['Take the sides from the given ratio (e.g. 3 and 5)', 'Find the third side by Pythagoras', 'Write the ratio asked for']),
        _t(
            'heights-and-distances', 'Heights and Distances', 'some-applications-of-trigonometry',
            'From a point on the ground 30 m away from the foot of a tower, the angle of elevation of the top of the tower is 30 degrees. Find the height of the tower',
            '10·sqrt(3) m ≈ 17.32 m',
            'The angle of elevation and the height–distance pair form a right triangle: tan(angle) = height ÷ distance.',
            ['Draw the right triangle from the story', 'Choose the ratio that links height and distance (tan)', 'Solve for the unknown']),
        _t(
            'angle-of-depression', 'Angle of Depression', 'some-applications-of-trigonometry',
            'From the top of a 45 m high lighthouse, the angle of depression of a ship is 45 degrees. Find the distance of the ship from the lighthouse',
            '45 m ≈ 45.00 m',
            'The angle of depression from the top equals the angle of elevation from below (alternate angles) — the same right triangle works.',
            ['Draw the triangle: height vertical, distance horizontal', 'Use tan of the angle = height ÷ distance (or its inverse)', 'Solve for the unknown']),
        _t(
            'length-of-a-tangent', 'Length of a Tangent', 'circles',
            'Find the length of the tangent from the point (5, 12) to the circle x^2 + y^2 = 25',
            '12',
            'The radius to the point of contact is perpendicular to the tangent, so tangent length = √(d² − r²) where d is the distance of the point from the centre.',
            ['Find d (distance from centre) and r', 'Use Pythagoras: tangent² = d² − r²', 'Take the square root']),
        _t(
            'area-of-a-sector', 'Area of a Sector', 'areas-related-to-circles',
            'Find the area of a sector of a circle with radius 21 cm and angle 60 degrees',
            '231 cm²',
            'A sector is a fraction of the circle: Area = (θ/360°) × πr².',
            ['Take the fraction θ/360 of the full circle', 'Multiply by πr²']),
        _t(
            'area-of-a-ring', 'Area of a Ring', 'areas-related-to-circles',
            'Find the area between two concentric circles of radii 7 cm and 14 cm',
            '462 cm²',
            'Area of a ring (annulus) = π(R² − r²), the outer circle minus the inner circle.',
            ['Square both radii', 'Subtract the squares', 'Multiply by π']),
        _t(
            'length-of-an-arc', 'Length of an Arc', 'areas-related-to-circles',
            'Find the length of an arc of a circle with radius 21 cm and angle 60 degrees',
            '22 cm',
            'Arc length = (θ/360°) × 2πr — the same fraction of the circumference.',
            ['Take the fraction θ/360', 'Multiply by the circumference 2πr']),
        _t(
            'area-of-a-segment', 'Area of a Segment', 'areas-related-to-circles',
            'Find the area of a segment of a circle with radius 21 cm and angle 60 degrees',
            '40.0414 cm²',
            'Segment area = sector area − triangle area (the triangle formed by the two radii and the chord).',
            ['Find the sector area', 'Find the triangle area ½ r² sin θ', 'Subtract']),
        _t(
            'volume-of-a-cylinder', 'Volume of a Cylinder', 'surface-areas-and-volumes',
            'Find the volume of a cylinder with radius 5 cm and height 12 cm',
            '300·pi ≈ 942.4778 cm³',
            'Volume = πr²h.',
            ['Find πr²', 'Multiply by the height']),
        _t(
            'frustum-of-a-cone', 'Frustum of a Cone', 'surface-areas-and-volumes',
            'Find the volume of a frustum of a cone with radii 4 cm and 2 cm and height 6 cm',
            '56·pi ≈ 175.9292 cm³',
            'Volume of a frustum = (1/3)πh(R² + Rr + r²) — a big cone minus the small cut-off cone, combined into one formula.',
            ['Note R, r and h', 'Put them in the frustum formula', 'Calculate']),
        _t(
            'surface-area-of-a-hemisphere', 'Surface Area of a Hemisphere', 'surface-areas-and-volumes',
            'Find the total surface area of a hemisphere of radius 7 cm',
            '462 cm²',
            'Total surface area of a hemisphere = 3πr² — curved part 2πr² plus the flat base πr².',
            ['Square the radius', 'Multiply by 3π']),
        _t(
            'curved-surface-area-of-a-cylinder', 'Curved Surface Area of a Cylinder', 'surface-areas-and-volumes',
            'Find the curved surface area of a cylinder with radius 7 cm and height 10 cm',
            '440 cm²',
            'Curved surface area = 2πrh — the rectangle you get when the curved surface is unrolled.',
            ['Note the radius and the height', 'Multiply 2 × π × r × h']),
        _t(
            'volume-of-a-hemisphere', 'Volume of a Hemisphere', 'surface-areas-and-volumes',
            'Find the volume of a hemisphere of radius 7 cm',
            '718.667 cm³',
            'Volume of a hemisphere = (2/3)πr³ — half of the sphere.',
            ['Cube the radius', 'Multiply by (2/3)π']),
        _t(
            'surface-area-of-a-sphere', 'Surface Area of a Sphere', 'surface-areas-and-volumes',
            'Find the surface area of a sphere of radius 10.5 cm',
            '1386 cm²',
            'Surface area of a sphere = 4πr².',
            ['Square the radius', 'Multiply by 4π']),
        _t(
            'mean-of-grouped-data', 'Mean of Grouped Data', 'statistics',
            'Find the mean of the data with class intervals 10-20, 20-30, 30-40 and frequencies 4, 9, 7',
            '26.5',
            'Mean = Σfx / Σf using class marks x. The assumed-mean and step-deviation methods are shortcuts to the same value.',
            ['Find the class marks', 'Multiply by frequencies and add (Σfx)', 'Divide by the total frequency Σf']),
        _t(
            'median-of-grouped-data', 'Median of Grouped Data', 'statistics',
            'Find the median of the data with class intervals 0-10, 10-20, 20-30, 30-40, 40-50 and frequencies 6, 10, 14, 8, 2',
            '22.8571',
            'Median = l + ((n/2 − cf) / f) × h, taken in the median class — the class where the cumulative frequency crosses n/2.',
            ['Build cumulative frequencies', 'Find the median class (just past n/2)', 'Apply the formula with l, cf, f, h']),
        _t(
            'mode-of-grouped-data', 'Mode of Grouped Data', 'statistics',
            'Find the mode of the data with class intervals 0-10, 10-20, 20-30, 30-40, 40-50 and frequencies 6, 10, 14, 8, 2',
            '24',
            'Mode = l + ((f1 − f0) / (2f1 − f0 − f2)) × h, taken in the modal class — the class with the highest frequency.',
            ['Find the modal class', 'Note f1, and the frequencies f0, f2 of the neighbouring classes', 'Apply the formula']),
        _t(
            'mean-by-assumed-mean-method', 'Mean by Assumed Mean Method', 'statistics',
            'Find the mean of the data with class intervals 0-10, 10-20, 20-30, 30-40, 40-50 and frequencies 6, 10, 14, 8, 2',
            '22.5',
            'Pick an assumed mean a near the middle; mean = a + Σfd / Σf where d = x − a. Smaller numbers, same answer.',
            ['Choose the assumed mean a', 'Find deviations d = x − a and fd', 'Mean = a + (Σfd / Σf)']),
        _t(
            'classical-probability', 'Classical Probability', 'probability',
            'A die is thrown once. What is the probability of getting a prime number?',
            '1/2 ≈ 0.5000',
            'P(E) = number of favourable outcomes ÷ total number of equally likely outcomes.',
            ['Count all possible outcomes', 'Count the favourable ones', 'Divide and simplify']),
        _t(
            'probability-with-cards', 'Probability with Cards', 'probability',
            'A card is drawn from a well shuffled deck of 52 cards. What is the probability of getting a king?',
            '1/13 ≈ 0.0769',
            'A deck has 52 cards: 4 suits of 13, 12 face cards, 26 red and 26 black. P = favourable ÷ 52.',
            ['Count the cards asked for', 'Divide by 52', 'Simplify the fraction']),
        _t(
            'probability-with-two-coins', 'Probability with Two Coins', 'probability',
            'Two coins are tossed simultaneously. What is the probability of getting at most one head?',
            '3/4 ≈ 0.7500',
            'Two coins give 4 outcomes: HH, HT, TH, TT. Count the favourable ones and divide by 4.',
            ['List all 4 outcomes', 'Count those matching the event', 'Divide by 4']),
        _t(
            'probability-of-a-dice-sum', 'Probability of a Dice Sum', 'probability',
            'Two dice are thrown. What is the probability of getting a sum of 7?',
            '1/6 ≈ 0.1667',
            'Two dice give 36 outcomes. A sum of 7 has the most pairs: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1).',
            ['Count the pairs giving the sum', 'Divide by 36', 'Simplify']),
        _t(
            'degree-of-a-polynomial', 'Degree of a Polynomial', 'polynomials',
            'Find the degree of 9x^5',
            '5',
            'The degree of a polynomial is the highest power of the variable in it. A degree 1 polynomial is linear, degree 2 is quadratic and degree 3 is cubic.',
            ['Write the polynomial in standard form', 'Find the power of the variable in each term', 'The highest power is the degree']),
        _t(
            'congruent-triangles', 'Congruent Triangles', 'triangles',
            'Two triangles are congruent. The sides of one triangle are 5 cm, 6 cm and 7 cm. Find the perimeter of the other triangle',
            '18',
            'Two triangles are congruent when one fits exactly over the other - same size and same shape, so all sides and angles match. Congruence is proved by SSS, SAS, ASA or RHS.',
            ['Match the vertices in order', 'Check a congruence rule (SSS, SAS, ASA, RHS)', 'Corresponding parts of congruent triangles are equal (CPCT)']),
        _t(
            'similar-triangles', 'Similar Triangles', 'triangles',
            'In similar triangles ABC and DEF, angle A is 55 degrees and angle B is 65 degrees. Find angle C',
            '60°',
            'Two triangles are similar when their shapes match - corresponding angles equal and corresponding sides in the same ratio. The size may differ; similarity is proved by AA, SSS or SAS.',
            ['Match corresponding angles - they must be equal', 'Check corresponding sides are in one fixed ratio', 'Use that ratio to find unknown sides']),
        _t(
            'sample-space', 'Sample Space', 'probability',
            'A coin is tossed once. What is the probability of getting a head?',
            '1/2 ≈ 0.5000',
            'The sample space is the set of all possible outcomes of an experiment - for a coin {H, T}, for a die {1, 2, 3, 4, 5, 6}. Probability counts the favourable outcomes inside it.',
            ['List every outcome that can happen', 'That full list is the sample space', 'Probability = favourable outcomes / total outcomes']),
        _t(
            'impossible-and-certain-events', 'Impossible and Certain Events', 'probability',
            'What is the probability of getting a number greater than 6 on a die?',
            '0 ≈ 0.0000',
            'An impossible event can never happen, so its probability is 0. A certain event is sure to happen, so its probability is 1. Every probability lies between 0 and 1.',
            ['Ask: can this event happen at all?', 'Never happens: probability 0, an impossible event', 'Always happens: probability 1, a certain event']),
        _t(
            'ogive', 'Ogive', 'statistics',
            'Find the median of the data 12, 15, 18, 20, 25',
            '18',
            'An ogive is a curve drawn from cumulative frequencies. The less-than ogive and the more-than ogive cross exactly above the median of the data.',
            ['Change the frequencies into cumulative frequencies', 'Plot them against the class limits and join with a smooth curve', 'Where the two ogives meet, drop down to the axis to read the median']),
    ],
    11: [
        _t(
            'operations-on-sets', 'Operations on Sets', 'sets',
            'If A = {1, 2, 3} and B = {3, 4, 5}, find A union B',
            '{1, 2, 3, 4, 5}',
            'Union A ∪ B has every element of both sets (no repeats); intersection A ∩ B has only the common elements.',
            ['List the elements of both sets', 'For union: combine and drop repeats', 'For intersection: keep only the common ones']),
        _t(
            'values-of-trigonometric-functions', 'Values of Trigonometric Functions', 'trigonometric-functions',
            'Find the value of sin 150 degrees',
            '1/2',
            'Use the standard table and the quadrant signs (ASTC: All, Sin, Tan, Cos positive). 150° = 180° − 30°, so sin 150° = sin 30°.',
            ['Rewrite the angle using a standard angle', 'Check the quadrant for the sign', 'Use the table value']),
        _t(
            'values-in-different-quadrants', 'Values in Different Quadrants', 'trigonometric-functions',
            'Find the value of cos 120 degrees',
            '-1/2',
            'In Q2, sin is positive but cos and tan are negative. Reduce to the first-quadrant angle first.',
            ['Find the reference angle (180° − angle in Q2)', 'Take the table value', 'Fix the sign by the quadrant']),
        _t(
            'sum-and-difference-of-angles', 'Sum and Difference of Angles', 'trigonometric-functions',
            'Find the value of sin 75 degrees',
            'sqrt(2)/4 + sqrt(6)/4',
            'sin(A + B) = sin A cos B + cos A sin B. Split the angle into two standard angles (75° = 45° + 30°).',
            ['Split the angle into standard angles', 'Apply the sum formula', 'Put the table values and simplify']),
        _t(
            'values-using-trig-identities', 'Values Using Trig Identities', 'trigonometric-functions',
            'Find the value of tan^2 60 + 1',
            '4',
            'Use 1 + tan²A = sec²A, 1 + cot²A = cosec²A and sin²A + cos²A = 1 to replace and simplify.',
            ['Spot the identity pattern', 'Replace with the identity', 'Put the standard values']),
        _t(
            'complex-number-arithmetic', 'Complex Number Arithmetic', 'complex-numbers-and-quadratic-equations',
            'Simplify (2 + 3i) + (4 - 5i)',
            '6 - 2·I',
            'Add or subtract real parts and imaginary parts separately: (a + bi) ± (c + di) = (a ± c) + (b ± d)i.',
            ['Group the real parts', 'Group the imaginary parts', 'Write as one complex number']),
        _t(
            'modulus-and-conjugate', 'Modulus and Conjugate', 'complex-numbers-and-quadratic-equations',
            'Find the modulus of 3 + 4i',
            '5',
            'For z = a + bi: modulus |z| = √(a² + b²) and the conjugate flips the sign of the imaginary part.',
            ['Square the real and imaginary parts', 'Add and take the square root for the modulus', 'Flip the sign of the imaginary part for the conjugate']),
        _t(
            'multiplication-of-complex-numbers', 'Multiplication of Complex Numbers', 'complex-numbers-and-quadratic-equations',
            'Simplify (1 + i)(1 - i)',
            '2',
            'Multiply like brackets and use i² = −1 to clean up.',
            ['Expand the brackets', 'Replace every i² with −1', 'Collect real and imaginary parts']),
        _t(
            'conjugate-of-a-complex-number', 'Conjugate of a Complex Number', 'complex-numbers-and-quadratic-equations',
            'Find the conjugate of 5 - 3i',
            '5 + 3·I',
            'The conjugate of a + bi is a − bi — only the imaginary sign changes.',
            ['Keep the real part', 'Flip the sign of the imaginary part']),
        _t(
            'argument-of-a-complex-number', 'Argument of a Complex Number', 'complex-numbers-and-quadratic-equations',
            'Find the argument of 1 + i',
            'pi/4 rad ≈ 0.7854',
            'The argument is the angle the number makes with the positive x-axis: θ = tan⁻¹(b/a), adjusted for the quadrant.',
            ['Find tan θ = b/a', 'Take the reference angle', 'Adjust for the quadrant the point lies in']),
        _t(
            'quadratic-equations-with-complex-roots', 'Quadratic Equations with Complex Roots', 'complex-numbers-and-quadratic-equations',
            'Solve x^2 + 1 = 0',
            'x = -I, x = I',
            'When the discriminant is negative, the roots are complex: use √(−1) = i and the quadratic formula as usual.',
            ['Find the discriminant', 'Write the negative root part with i', 'Give both roots']),
        _t(
            'solving-linear-inequalities', 'Solving Linear Inequalities', 'linear-inequalities',
            'Solve 3x - 5 < 7',
            'Interval.open(-oo, 4)',
            'Solve like an equation — but multiplying or dividing by a negative flips the inequality sign.',
            ['Collect x on one side', 'Divide by the coefficient (flip the sign if it is negative)', 'Write the solution set']),
        _t(
            'inequalities-with-negative-coefficients', 'Inequalities with Negative Coefficients', 'linear-inequalities',
            'Solve -2x > 6',
            'Interval.open(-oo, -3)',
            'Dividing or multiplying an inequality by a negative number reverses the inequality.',
            ['Isolate the x-term', 'Divide by the negative coefficient and flip the sign', 'Write the interval']),
        _t(
            'inequalities-with-variables-on-both-sides', 'Inequalities with Variables on Both Sides', 'linear-inequalities',
            'Solve 5x - 3 < 3x + 1',
            'Interval.open(-oo, 2)',
            'Collect the variable terms on one side and constants on the other, then finish like a simple inequality.',
            ['Move x-terms to one side', 'Move constants to the other', 'Divide (flip if negative) and write the solution']),
        _t(
            'permutations', 'Permutations', 'permutations-and-combinations',
            'Find the value of 6P2',
            '30',
            'Permutations count arrangements where order matters: nPr = n! / (n − r)!.',
            ['Note n and r', 'Expand the factorials', 'Divide and calculate']),
        _t(
            'combinations', 'Combinations', 'permutations-and-combinations',
            'Find the value of 10C2',
            '45',
            'Combinations count selections where order does not matter: nCr = n! / (r! (n − r)!).',
            ['Note n and r', 'Expand the factorials', 'Divide and calculate']),
        _t(
            'permutation-values', 'Permutation Values', 'permutations-and-combinations',
            'Find the value of 7P3',
            '210',
            'nPr = n × (n − 1) × … for r factors — multiply r numbers down from n.',
            ['Start from n', 'Multiply r numbers going down', 'That product is nPr']),
        _t(
            'binomial-expansion', 'Binomial Expansion', 'binomial-theorem',
            'Expand (x + 2)^3',
            'x^3 + 6·x^2 + 12·x + 8',
            "(a + b)^n expands with binomial coefficients from Pascal's triangle; powers of a fall and powers of b rise.",
            ["Write the coefficients (row n of Pascal's triangle)", 'Write terms with falling powers of a and rising powers of b', 'Multiply each term out']),
        _t(
            'geometric-progressions', 'Geometric Progressions', 'sequences-and-series',
            'Find the 5th term of the GP 2, 6, 18',
            '162',
            'In a GP each term multiplies by the common ratio r: nth term = a × r^(n − 1).',
            ['Note the first term a and ratio r', 'Put n in a × r^(n − 1)', 'Calculate']),
        _t(
            'sum-of-a-gp', 'Sum of a GP', 'sequences-and-series',
            'Find the sum of the first 4 terms of the GP 3, 6, 12',
            '45',
            'Sum of n terms of a GP = a(r^n − 1)/(r − 1) when r > 1.',
            ['Note a, r and n', 'Put them in the formula', 'Calculate']),
        _t(
            'arithmetic-mean', 'Arithmetic Mean', 'sequences-and-series',
            'Find the arithmetic mean of 4 and 16',
            '10',
            'The arithmetic mean of two numbers is their average: (a + b)/2.',
            ['Add the two numbers', 'Divide by 2']),
        _t(
            'sum-of-an-ap', 'Sum of an AP', 'sequences-and-series',
            'Find the sum of the first 10 terms of the AP 1, 4, 7',
            '145',
            'Sum = (n/2)(2a + (n − 1)d), or (n/2)(first + last) when the last term is known.',
            ['Note a, d and n', 'Apply the sum formula', 'Calculate']),
        _t(
            'sum-to-infinity-of-a-gp', 'Sum to Infinity of a GP', 'sequences-and-series',
            'Find the sum to infinity of the GP 8, 4, 2',
            '16',
            'When |r| < 1, a GP settles down: sum to infinity = a / (1 − r).',
            ['Note a and r', 'Divide a by (1 − r)']),
        _t(
            'sum-of-a-natural-number-series', 'Sum of a Natural Number Series', 'sequences-and-series',
            'Find the sum of the first 50 natural numbers',
            '1275',
            '1 + 2 + … + n = n(n + 1)/2.',
            ['Note n', 'Use n(n + 1)/2']),
        _t(
            'slope-of-a-line', 'Slope of a Line', 'straight-lines',
            'Find the slope of the line through the points (1, 2) and (4, 8)',
            '2',
            'Slope m = (y2 − y1)/(x2 − x1) — rise over run between the two points.',
            ['Subtract the y-coordinates', 'Subtract the x-coordinates', 'Divide rise by run']),
        _t(
            'equation-of-a-line', 'Equation of a Line', 'straight-lines',
            'Find the equation of the line passing through (0, 0) with slope 2',
            'y = 2x',
            'Point-slope form: y − y1 = m(x − x1). With the origin it is simply y = mx.',
            ['Note the slope and a point on the line', 'Put them in point-slope form', 'Simplify to y = mx + c form']),
        _t(
            'equation-of-a-line-from-two-points', 'Equation of a Line from Two Points', 'straight-lines',
            'Find the equation of the line passing through (1, 1) and (3, 5)',
            'y = 2x - 1',
            'Find the slope from the two points first, then use point-slope form with either point.',
            ['Slope m = (y2 − y1)/(x2 − x1)', 'Use y − y1 = m(x − x1) with one point', 'Simplify']),
        _t(
            'midpoint-formula', 'Midpoint Formula', 'straight-lines',
            'Find the midpoint of the segment joining (3, 5) and (7, 9)',
            '(5, 7)',
            'Midpoint = ((x1 + x2)/2, (y1 + y2)/2) — average the coordinates.',
            ['Average the x-coordinates', 'Average the y-coordinates']),
        _t(
            'equation-of-a-circle', 'Equation of a Circle', 'conic-sections',
            'Find the equation of the circle with centre (2, 3) and radius 5',
            '(x - 2)^2 + (y - 3)^2 = 25',
            'A circle with centre (h, k) and radius r: (x − h)² + (y − k)² = r².',
            ['Note the centre and radius', 'Put them in the standard form', 'Square the radius on the right side']),
        _t(
            'midpoint-in-3d', 'Midpoint in 3D', 'introduction-to-three-dimensional-geometry',
            'Find the midpoint of the points (1, 2, 3) and (3, 4, 5)',
            '(2, 3, 4)',
            'In 3D, average all three coordinates: ((x1 + x2)/2, (y1 + y2)/2, (z1 + z2)/2).',
            ['Average the x-coordinates', 'Average the y-coordinates', 'Average the z-coordinates']),
        _t(
            'section-formula-in-3d', 'Section Formula in 3D', 'introduction-to-three-dimensional-geometry',
            'Find the point which divides the join of (1, 2, 3) and (3, 4, 5) internally in the ratio 2:1',
            '(2.33333, 3.33333, 4.33333)',
            'Internal division in ratio m:n in 3D: ((mx2 + nx1)/(m + n), (my2 + ny1)/(m + n), (mz2 + nz1)/(m + n)).',
            ['Note the ratio', 'Apply the formula to x, then y, then z']),
        _t(
            'limits', 'Limits', 'limits-and-derivatives',
            'Find the limit of (x^2 - 4)/(x - 2) as x tends to 2',
            '4',
            'If direct substitution gives 0/0, factorise and cancel the common factor, then substitute.',
            ['Try putting the value directly', 'If 0/0, factorise numerator and denominator', 'Cancel the common factor and substitute again']),
        _t(
            'standard-limits', 'Standard Limits', 'limits-and-derivatives',
            'Find the limit of sin x / x as x tends to 0',
            '1',
            'Two limits to remember: sin x / x → 1 and tan x / x → 1 as x → 0 (x in radians).',
            ['Match the expression to a standard limit', 'Adjust the denominator to match', 'Write the value']),
        _t(
            'limits-of-rational-functions', 'Limits of Rational Functions', 'limits-and-derivatives',
            'Find the limit of (x^2 - 9)/(x - 3) as x tends to 3',
            '6',
            'For 0/0 forms of polynomials, factorise, cancel, and then substitute.',
            ['Factorise top and bottom', 'Cancel the common factor', 'Substitute the value']),
        _t(
            'derivative-by-the-power-rule', 'Derivative by the Power Rule', 'limits-and-derivatives',
            'Find the derivative of x^5',
            '5·x^4',
            'd/dx (x^n) = n x^(n − 1) — bring the power down and reduce it by one.',
            ['Bring the power to the front', 'Reduce the power by 1']),
        _t(
            'derivatives-of-polynomials', 'Derivatives of Polynomials', 'limits-and-derivatives',
            'Differentiate 3x^2 + 2x',
            '6·x + 2',
            'Differentiate term by term with the power rule; constants differentiate to zero.',
            ['Apply the power rule to each x-term', 'Drop the constant term', 'Collect the result']),
        _t(
            'derivative-of-trigonometric-functions', 'Derivative of Trigonometric Functions', 'limits-and-derivatives',
            'Differentiate sin x',
            'cos(x)',
            'd/dx (sin x) = cos x and d/dx (cos x) = −sin x — the two basic trig derivatives.',
            ['Identify the trig function', 'Write its derivative from the table']),
        _t(
            'variance-and-standard-deviation', 'Variance and Standard Deviation', 'statistics',
            'Find the standard deviation of 2, 4, 6, 8, 10',
            '2.82843',
            'Variance = mean of the squares − square of the mean; standard deviation is its square root.',
            ['Find the mean of the data', 'Find the mean of the squares', 'Variance = mean of squares − mean²; SD = √variance']),
        _t(
            'variance-of-data', 'Variance of Data', 'statistics',
            'Find the variance of 5, 10, 15, 20, 25',
            '50',
            'Variance measures spread: σ² = Σx²/n − (Σx/n)².',
            ['Find Σx and Σx²', 'Put them in the formula', 'Calculate']),
        _t(
            'median-of-data', 'Median of Data', 'statistics',
            'Find the median of 8, 3, 5, 12, 7, 9, 4',
            '7',
            'Arrange the data in order; the median is the middle value (or the average of the two middle values).',
            ['Sort the data', 'Count the values', 'Pick the middle one']),
        _t(
            'geometric-mean', 'Geometric Mean', 'statistics',
            'Find the geometric mean of 4 and 9.',
            '6',
            'The geometric mean of n numbers is the nth root of their product — for two numbers a and b it is √(a × b).',
            ['Multiply all the numbers together', 'Take the nth root (square root for two numbers, cube root for three)', 'That root is the geometric mean']),
        _t(
            'at-least-one-event', 'At Least One Event', 'probability',
            'Two coins are tossed. What is the probability of getting at least one head?',
            '3/4 ≈ 0.7500',
            'P(at least one) = 1 − P(none) — the complement trick avoids listing cases.',
            ['Find the probability of the event NOT happening at all', 'Subtract from 1']),
        _t(
            'mutually-exclusive-events', 'Mutually Exclusive Events', 'probability',
            'Two events A and B are mutually exclusive. If P(A) = 0.3 and P(B) = 0.4, find P(A or B).',
            '7/10 ≈ 0.7000',
            'Two events are mutually exclusive if they cannot happen together — they share no outcome, so P(A and B) = 0 and the addition rule becomes a plain sum.',
            ['Check the events cannot happen at the same time', 'Add the two probabilities: P(A or B) = P(A) + P(B)', 'Write the total as the answer']),
        _t(
            'probability-of-a-union-of-events', 'Probability of a Union of Events', 'probability',
            'If P(A) = 0.5, P(B) = 0.4 and P(A and B) = 0.2, find P(A or B).',
            '7/10 ≈ 0.7000',
            'For any two events, P(A or B) = P(A) + P(B) − P(A and B) — the overlap is counted twice in the sum, so it is subtracted once.',
            ['Write down P(A), P(B) and P(A and B)', 'Add P(A) and P(B)', 'Subtract the overlap P(A and B) once']),
        _t(
            'subsets', 'Subsets', 'sets',
            'Find the number of subsets of a set having 4 elements',
            '16',
            'B is a subset of A, written B subset A, when every element of B is also in A. A set with n elements has 2^n subsets in all, including the empty set and the set itself.',
            ['Take any set B formed from elements of A', 'If every element of B lies in A, then B is a subset of A', 'Count all the subsets with 2^n']),
        _t(
            'cardinal-number-of-a-set', 'Cardinal Number of a Set', 'sets',
            'A set has 5 elements. How many subsets does it have?',
            '32',
            'The cardinal number of a finite set A, written n(A), is the number of elements in it. It is found by simply counting the distinct elements.',
            ['List the elements of the set', 'Count them, each only once', 'That count is n(A), the cardinal number']),
        _t(
            'empty-set-and-universal-set', 'Empty Set and Universal Set', 'sets',
            'A set has 0 elements. How many subsets does it have?',
            '1',
            'The empty set, written as {} or the null set, has no elements at all. The universal set U contains every element under discussion, so every other set is a subset of it.',
            ['A set with no elements is the empty set', 'The universal set U is the big set chosen for the problem', 'Every set in the problem is a subset of U']),
        _t(
            'limit-of-a-function', 'Limit of a Function', 'limits-and-derivatives',
            'Find the limit of (x^2 - 9)/(x - 3) as x tends to 3',
            '6',
            'The limit of a function f(x) as x approaches a is the value that f(x) gets closer and closer to - even if f(x) never actually reaches it, or is not defined there.',
            ['See what f(x) approaches as x nears a from both sides', 'If both sides meet at one value, that value is the limit', 'Try direct substitution first; factorise if it gives 0/0']),
        _t(
            'derivative-of-a-function', 'Derivative of a Function', 'limits-and-derivatives',
            'Find the derivative of x^3',
            '3·x^2',
            'The derivative of a function is its rate of change at a point - the slope of the tangent to its graph there. It is defined as a limit of the average rate of change.',
            ['Take the change in the function for a small change h in x', 'Divide by h to get the average rate of change', 'Let h shrink to 0 - that limit is the derivative']),
        _t(
            'function', 'Function', 'relations-and-functions',
            'If f(x) = 3x + 1, find f(2)',
            'f(2) = 7',
            'A function is a rule that gives exactly one output for every input. Writing y = f(x) means the output y is decided by the input x.',
            ['Give the rule an input x', 'Apply the rule to get one output f(x)', 'No input may give two different outputs']),
        _t(
            'domain-and-range-of-a-function', 'Domain and Range of a Function', 'relations-and-functions',
            'Given f(x) = x^2, find f(5)',
            'f(5) = 25',
            'The domain of a function is the set of all inputs it accepts; the range is the set of all outputs it actually gives.',
            ['Domain: collect every allowed input value', 'Apply the function to each input', 'Range: collect the outputs you get']),
        _t(
            'sequence', 'Sequence', 'sequences-and-series',
            'Find the next term of the sequence 5, 10, 15, 20',
            '25',
            'A sequence is an ordered list of numbers following a rule. Each number is a term, and the rule lets you find any term you want.',
            ['Look at how each term follows the previous one', 'Write the rule for the nth term', 'Use the rule to find any term']),
        _t(
            'series', 'Series', 'sequences-and-series',
            'Find the sum of the series 2 + 4 + 6 + 8',
            '20',
            'A series is what you get by adding the terms of a sequence. The sum of the first n terms of a series is written S_n.',
            ['Write out the terms of the sequence', 'Add them in order', 'The total is the sum of the series']),
        _t(
            'degrees-and-radians', 'Degrees and Radians', 'trigonometric-functions',
            'Find the length of an arc of a circle with radius 7 cm which subtends an angle of 60 degrees at the centre',
            '7.33038',
            'Angles are measured in degrees, where a full turn is 360 degrees, or in radians, where a full turn is 2π. Since π radians = 180 degrees, one degree is π/180 radian.',
            ['To change degrees into radians, multiply by π/180', 'To change radians into degrees, multiply by 180/π', 'Remember: π radians = 180 degrees']),
        _t(
            'iota-the-imaginary-unit', 'Iota, the Imaginary Unit', 'complex-numbers-and-quadratic-equations',
            'What is the value of i^2?',
            '-1',
            'Iota, written i, is the imaginary unit, created so that negative numbers also have square roots: i is the square root of -1, so i squared is -1.',
            ['Remember: i squared = -1', 'Powers of i repeat every 4: i, -1, -i, 1', 'Use i to write square roots of negative numbers']),
    ],
    12: [
        _t(
            'composition-of-functions', 'Composition of Functions', 'relations-and-functions',
            'If f(x) = x^2 + 1 and g(x) = 2x + 3, find f(g(x)).',
            'f(g(x)) = 4·x^2 + 12·x + 10',
            'The composition f(g(x)) means: work out the inner function g(x) first, then put that whole result into f wherever x appears.',
            ['Write down the inner function g(x)', 'Substitute g(x) in place of x in f', 'Expand and simplify']),
        _t(
            'principal-values-of-inverse-trig-functions', 'Principal Values of Inverse Trig Functions', 'inverse-trigonometric-functions',
            'Find the principal value of sin^-1(1/2)',
            'pi/6 (30 degrees)',
            'Principal values live in fixed ranges: sin⁻¹ in [−90°, 90°], cos⁻¹ in [0°, 180°], tan⁻¹ in (−90°, 90°).',
            ['Recall which standard angle gives the value', 'Check it lies in the principal range', 'Write it in radians (and degrees if asked)']),
        _t(
            'principal-value-of-tan-inverse', 'Principal Value of tan Inverse', 'inverse-trigonometric-functions',
            'Find the principal value of tan^-1(1)',
            'pi/4 (45 degrees)',
            'tan⁻¹ x is the angle in (−90°, 90°) whose tan is x.',
            ['Recall the standard angle with that tan value', 'Check the range', 'Write the value']),
        _t(
            'complementary-inverse-trig-values', 'Complementary Inverse Trig Values', 'inverse-trigonometric-functions',
            'Evaluate sin^-1(1/2) + cos^-1(1/2)',
            'pi/2 (90 degrees)',
            'sin⁻¹x + cos⁻¹x = 90° (π/2) for every x — the pair always adds to a right angle.',
            ['Recognise the complementary pair', 'Write π/2 directly']),
        _t(
            'inverse-trig-of-trig-functions', 'Inverse Trig of Trig Functions', 'inverse-trigonometric-functions',
            'Evaluate sin^-1(sin 210 degrees)',
            '-30 degrees',
            'sin⁻¹(sin θ) = θ only when θ is in the principal range; otherwise fold the angle into the range first.',
            ['Check if the angle is in [−90°, 90°]', 'If not, use sin(180° − θ) = sin θ to fold it in', 'Write the folded angle']),
        _t(
            'matrix-operations', 'Matrix Operations', 'matrices',
            'Add the matrices [[1, 2], [3, 4]] and [[5, 6], [7, 8]]',
            '[[6, 8], [10, 12]]',
            'Matrices of the same order add or subtract entry by entry — matching positions only.',
            ['Check the orders match', 'Add or subtract corresponding entries', 'Write the result matrix']),
        _t(
            'inverse-of-a-matrix', 'Inverse of a Matrix', 'matrices',
            'Find the inverse of the matrix [[2, 1], [1, 1]]',
            '[[1, -1], [-1, 2]]',
            'For a 2×2 matrix [[a, b], [c, d]]: inverse = (1/(ad − bc)) × [[d, −b], [−c, a]] — swap a and d, flip the signs of b and c, divide by the determinant.',
            ['Find the determinant ad − bc', 'Swap a and d; change the signs of b and c', 'Divide every entry by the determinant']),
        _t(
            'scalar-multiplication-of-matrices', 'Scalar Multiplication of Matrices', 'matrices',
            'If A = [[2, 3], [1, 4]], find 2A',
            '[[4, 6], [2, 8]]',
            'Multiplying a matrix by a scalar multiplies every single entry by it.',
            ['Take each entry one by one', 'Multiply by the scalar', 'Write the new matrix']),
        _t(
            'transpose-of-a-matrix', 'Transpose of a Matrix', 'matrices',
            'Find the transpose of the matrix [[1, 2, 3], [4, 5, 6]]',
            '[[1, 4], [2, 5], [3, 6]]',
            'The transpose turns rows into columns: the (i, j) entry moves to (j, i).',
            ['Write the first row as the first column', 'Write the second row as the second column', 'Continue for all rows']),
        _t(
            'subtraction-of-matrices', 'Subtraction of Matrices', 'matrices',
            'Subtract the matrix [[5, 6], [7, 8]] from the matrix [[9, 10], [11, 12]]',
            '[[4, 4], [4, 4]]',
            'Subtract entry by entry — the order matters: A − B is not B − A.',
            ['Match the positions', "Subtract the second matrix's entry from the first's", 'Write the result']),
        _t(
            'multiplication-of-matrices', 'Multiplication of Matrices', 'matrices',
            'Find the product of the matrices [[1, 2], [3, 4]] and [[2, 0], [1, 2]]',
            '[[4, 4], [10, 8]]',
            'Row × column: each entry of the product is a row of the first matrix dotted with a column of the second. The inner orders must match.',
            ['Take a row of the first matrix and a column of the second', 'Multiply matching entries and add', 'Repeat for every position']),
        _t(
            'determinants', 'Determinants', 'determinants',
            'Find the determinant of the matrix [[3, 4], [1, 2]]',
            '2',
            'For [[a, b], [c, d]] the determinant is ad − bc — cross-multiply and subtract.',
            ['Multiply the main diagonal (a × d)', 'Multiply the other diagonal (b × c)', 'Subtract the second from the first']),
        _t(
            'determinant-of-a-3x3-matrix', 'Determinant of a 3x3 Matrix', 'determinants',
            'Find the determinant of the matrix [[1, 2, 3], [4, 5, 6], [7, 8, 10]]',
            '-3',
            'Expand along any row or column using cofactors with the + − + sign pattern.',
            ['Pick the first row', 'For each entry, multiply by its minor with the checkerboard sign', 'Add the three parts']),
        _t(
            'area-of-a-triangle-using-determinants', 'Area of a Triangle Using Determinants', 'determinants',
            'Find the area of the triangle with vertices (1, 1), (2, 3) and (4, 2) using determinants',
            '2.5',
            'Area = ½ |determinant of the 3×3 matrix of the vertices with a column of 1s|.',
            ['Write the vertices as rows with 1 appended', 'Expand the determinant', 'Take half of the absolute value']),
        _t(
            'chain-rule', 'Chain Rule', 'continuity-and-differentiability',
            'Find the derivative of sin(x^2)',
            '2·x·cos(x^2)',
            'Differentiate the outside function, then multiply by the derivative of the inside: d/dx f(g(x)) = f′(g(x)) × g′(x).',
            ['Identify the outer and inner functions', 'Differentiate the outer, keeping the inner as it is', 'Multiply by the derivative of the inner']),
        _t(
            'derivatives-of-exponential-functions', 'Derivatives of Exponential Functions', 'continuity-and-differentiability',
            'Find the derivative of e^(2x)',
            '2·exp(2·x)',
            'd/dx (e^x) = e^x; with a chain inside, multiply by the inner derivative: d/dx e^(2x) = 2e^(2x).',
            ['Keep the exponential as it is', 'Multiply by the derivative of the exponent']),
        _t(
            'derivatives-of-logarithmic-functions', 'Derivatives of Logarithmic Functions', 'continuity-and-differentiability',
            'Find the derivative of log x',
            '1/x',
            'd/dx (log x) = 1/x; d/dx log(f(x)) = f′(x)/f(x).',
            ['Write 1 over the inside function', 'Multiply by the derivative of the inside if there is one']),
        _t(
            'rate-of-change', 'Rate of Change', 'application-of-derivatives',
            'Find the rate of change of the area of a circle with respect to its radius when r = 5 cm',
            '10·pi ≈ 31.4159',
            "The rate of change of y with respect to x is dy/dx — for a circle's area, dA/dr = 2πr.",
            ['Write the quantity as a formula', 'Differentiate with respect to the given variable', 'Put the value asked for']),
        _t(
            'tangents-and-normals', 'Tangents and Normals', 'application-of-derivatives',
            'Find the slope of the tangent to the curve y = x^2 at x = 2',
            '4',
            "The slope of the tangent at a point is dy/dx at that point; the normal's slope is its negative reciprocal.",
            ["Differentiate the curve's equation", "Put the x-value in for the tangent's slope", 'For the normal, take −1/slope']),
        _t(
            'equation-of-the-normal', 'Equation of the Normal', 'application-of-derivatives',
            'Find the slope of the normal to the curve y = x^2 at x = 2',
            '-1/4',
            'The normal is perpendicular to the tangent: slope of normal = −1 / (slope of tangent).',
            ['Find dy/dx at the point (tangent slope)', 'Take the negative reciprocal', "That is the normal's slope"]),
        _t(
            'maxima-and-minima', 'Maxima and Minima', 'application-of-derivatives',
            'Find the maximum value of the function f(x) = -x^2 + 6x + 5',
            '14',
            'At a maximum or minimum, f′(x) = 0; the second derivative test decides: f′′ < 0 maximum, f′′ > 0 minimum.',
            ['Differentiate and set f′(x) = 0', 'Find the critical points', 'Test with f′′ and calculate the value']),
        _t(
            'minima-of-a-function', 'Minima of a Function', 'application-of-derivatives',
            'Find the minimum value of the function f(x) = x^2 - 6x + 13',
            '4',
            'Find where f′(x) = 0, confirm a minimum with f′′(x) > 0, then evaluate f there.',
            ['Differentiate and solve f′(x) = 0', 'Check the second derivative is positive', 'Put the point back into f']),
        _t(
            'indefinite-integrals', 'Indefinite Integrals', 'integrals',
            'Integrate x^3',
            'x^4/4 + C',
            'Integration reverses differentiation: ∫x^n dx = x^(n + 1)/(n + 1) + C. Never forget the constant C.',
            ['Increase the power by 1', 'Divide by the new power', 'Add + C']),
        _t(
            'definite-integrals', 'Definite Integrals', 'integrals',
            'Integrate x from 0 to 2',
            '2',
            '∫ from a to b = F(b) − F(a), where F is the antiderivative — the constant C cancels.',
            ['Integrate the function', 'Put the upper limit in', 'Subtract the value at the lower limit']),
        _t(
            'integrals-of-trigonometric-functions', 'Integrals of Trigonometric Functions', 'integrals',
            'Integrate sin x',
            '-cos(x) + C',
            '∫ sin x dx = −cos x + C and ∫ cos x dx = sin x + C — the basic pair.',
            ['Match the function to the table', 'Write its integral', 'Add + C']),
        _t(
            'definite-integrals-of-polynomials', 'Definite Integrals of Polynomials', 'integrals',
            'Integrate x^2 from 1 to 3',
            '26/3',
            'Integrate with the power rule, then apply the limits: F(b) − F(a).',
            ['Integrate term by term', 'Substitute the upper limit', 'Subtract the lower limit value']),
        _t(
            'definite-integrals-of-trig-functions', 'Definite Integrals of Trig Functions', 'integrals',
            'Integrate sin x from 0 to pi',
            '2',
            'Integrate the trig function first, then put the limits in — watch the signs of cos at the limits.',
            ['Write the antiderivative', 'Put the upper limit', 'Subtract the lower limit value']),
        _t(
            'integration-of-1-x', 'Integration of 1/x', 'integrals',
            'Integrate 1/x',
            'log(x) + C',
            '∫ (1/x) dx = log |x| + C — the one case where the power rule does not apply.',
            ['Recognise the 1/x form', 'Write log |x| + C']),
        _t(
            'differential-equations', 'Differential Equations', 'differential-equations',
            'Solve dy/dx = 3x^2',
            'y = C1 + x^3',
            'A separable equation dy/dx = f(x) is solved by integrating both sides: y = ∫ f(x) dx + C.',
            ['Keep dy/dx as it is when only x is on the right', 'Integrate the right side', 'Add the constant C']),
        _t(
            'direction-cosines-and-direction-ratios', 'Direction Cosines and Direction Ratios', 'three-dimensional-geometry',
            'Find the direction cosines of the line joining the points (1, 2, 3) and (4, 6, 8)',
            '(0.4243, 0.5657, 0.7071)',
            'Direction ratios are proportional numbers (a, b, c) along the line; direction cosines are the same numbers divided by √(a² + b² + c²).',
            ['Subtract the coordinates of the two points', 'Those differences are the direction ratios', 'Divide each by the length for the cosines']),
        _t(
            'direction-ratios-of-a-line', 'Direction Ratios of a Line', 'three-dimensional-geometry',
            'Find the direction ratios of the line joining the points (1, 2, 3) and (4, 6, 8)',
            '(3, 4, 5)',
            'The direction ratios of the line joining two points are simply the differences of their coordinates.',
            ['Subtract x-coordinates', 'Subtract y-coordinates', 'Subtract z-coordinates']),
        _t(
            'angle-between-two-lines', 'Angle Between Two Lines', 'three-dimensional-geometry',
            'Find the angle between two lines whose direction ratios are 1, 2, 2 and 2, 1, 2',
            '27.27 degrees',
            'cos θ = (a1a2 + b1b2 + c1c2) / (√(a1² + b1² + c1²) × √(a2² + b2² + c2²)) using the direction ratios of both lines.',
            ['Dot the two direction ratios', 'Divide by the product of their lengths', 'Take cos⁻¹ for the angle']),
        _t(
            'distance-of-a-point-from-a-plane', 'Distance of a Point from a Plane', 'three-dimensional-geometry',
            'Find the distance of the point (1, 2, 3) from the plane 2x + 3y + 4z = 10',
            '1.85695',
            'Distance from (x1, y1, z1) to the plane ax + by + cz + d = 0 is |ax1 + by1 + cz1 + d| / √(a² + b² + c²).',
            ["Put the point into the plane's left side", 'Divide by √(a² + b² + c²)', 'Take the positive value']),
        _t(
            'midpoint-formula-in-3d', 'Midpoint Formula in 3D', 'three-dimensional-geometry',
            'Find the midpoint of the points (2, 3, 4) and (4, 5, 6)',
            '(3, 4, 5)',
            'Average the three coordinates of the two points.',
            ['Average the x-coordinates', 'Average the y-coordinates', 'Average the z-coordinates']),
        _t(
            'linear-programming', 'Linear Programming', 'linear-programming',
            'Maximise Z = 3x + 4y subject to x + y <= 4, x >= 0, y >= 0',
            'Maximum Z = 16 at (0, 4)',
            'The maximum or minimum of Z always occurs at a corner point of the feasible region — check them all.',
            ['Draw the constraint lines and shade the feasible region', 'List the corner points', 'Evaluate Z at each corner and pick the largest']),
        _t(
            'minimisation-in-linear-programming', 'Minimisation in Linear Programming', 'linear-programming',
            'Minimise Z = 3x + 4y subject to x + y >= 4, x >= 0, y >= 0',
            'Minimum Z = 12 at (4, 0)',
            'Same corner-point method as maximisation — the smallest Z among the corners is the minimum.',
            ['Find the feasible region from the constraints', 'List the corner points', 'Evaluate Z at each and pick the smallest']),
        _t(
            'binomial-distribution', 'Binomial Distribution', 'probability',
            'A coin is tossed 5 times. What is the probability of getting exactly 3 heads?',
            '5/16 ≈ 0.3125',
            'For n trials with success probability p: P(exactly r successes) = nCr × p^r × (1 − p)^(n − r).',
            ['Note n, r and p', 'Find nCr', 'Multiply by p^r and (1 − p)^(n − r)']),
        _t(
            'probability-of-independent-events', 'Probability of Independent Events', 'probability',
            'Two coins are tossed. Find the probability of getting two heads',
            '1/4 ≈ 0.2500',
            'Independent events both happening: multiply their probabilities. Two heads = ½ × ½.',
            ["Find each event's probability", 'Multiply them together']),
        _t(
            'mean-and-variance-of-a-binomial-distribution', 'Mean and Variance of a Binomial Distribution', 'probability',
            'Find the mean and variance of a binomial distribution with n = 100 and p = 0.2',
            'Mean = 20, variance = 16',
            'For a binomial distribution: mean = np and variance = npq, where q = 1 − p.',
            ['Find q = 1 − p', 'Mean = n × p', 'Variance = n × p × q']),
        _t(
            'logarithms', 'Logarithms', 'continuity-and-differentiability',
            'What is the value of log base 2 of 32?',
            '5',
            'The logarithm of a number is the power to which the base must be raised to get that number: log base 2 of 8 is 3 because 2 cubed is 8. It is the inverse of the exponential.',
            ['Ask: the base raised to what power gives the number?', 'That power is the logarithm', 'Check by raising the base to your answer']),
    ],
}


# --- Band B topics expansion (Classes 9-10) -------------------------------
# Merged in from the standalone topics_bandb module so the three
# band waves combine mechanically. Runs before CLASS_NUMBERS /
# TOPIC_COUNT are computed, so every count stays automatic.
from topics_bandb import TOPICS_BY_CLASS_BANDB as _BANDB

for _band_cls, _band_topics in _BANDB.items():
    TOPICS_BY_CLASS.setdefault(_band_cls, []).extend(_band_topics)
# --- end Band B wiring -----------------------------------------------------

# Topics Scale-Up, Band C (Classes 11-12 + applied maths):
# entries live in topics_bandc.py so the three band waves can
# be combined mechanically; they join the same aggregation.
from topics_bandc import TOPICS_BANDC

for _cls, _ts in TOPICS_BANDC.items():
    TOPICS_BY_CLASS.setdefault(_cls, []).extend(_ts)


CLASS_NUMBERS = tuple(sorted(TOPICS_BY_CLASS))


def topics_for_class(class_num):
    return TOPICS_BY_CLASS.get(class_num, [])


def all_topics():
    """Every (class_num, topic) pair, in class order."""
    return [(c, t) for c in CLASS_NUMBERS
            for t in TOPICS_BY_CLASS[c]]


TOPIC_COUNT = sum(len(v) for v in TOPICS_BY_CLASS.values())

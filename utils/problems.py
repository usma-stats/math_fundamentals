"""Problem generation engine for 4 topics x 5 difficulty tiers."""
import random
import math


# ---------------------------------------------------------------------------
# Improper Fractions  (convert improper → mixed number)
# ---------------------------------------------------------------------------

def _fraction_problem(difficulty: int) -> dict:
    """Generate an improper fraction → mixed number conversion problem."""
    if difficulty == 1:
        denom = random.choice([2, 3, 4])
        whole = random.randint(1, 3)
        numer_part = random.randint(1, denom - 1)
        numerator = whole * denom + numer_part
    elif difficulty == 2:
        denom = random.choice([2, 3, 4, 5, 6])
        whole = random.randint(1, 5)
        numer_part = random.randint(1, denom - 1)
        numerator = whole * denom + numer_part
    elif difficulty == 3:
        denom = random.choice([3, 4, 5, 6, 7, 8])
        whole = random.randint(2, 8)
        numer_part = random.randint(1, denom - 1)
        numerator = whole * denom + numer_part
    elif difficulty == 4:
        # Requires simplification after conversion
        denom = random.choice([4, 6, 8, 9, 10, 12])
        whole = random.randint(2, 10)
        numer_part = random.randint(1, denom - 1)
        numerator = whole * denom + numer_part
        # Multiply both by a factor to make simplification needed
        factor = random.choice([2, 3])
        numerator *= factor
        denom *= factor
    else:  # difficulty 5 - word problem
        denom = random.choice([3, 4, 5, 6, 8])
        whole = random.randint(2, 6)
        numer_part = random.randint(1, denom - 1)
        numerator = whole * denom + numer_part
        items = random.choice([
            ("pizza", "slices"),
            ("pie", "pieces"),
            ("chocolate bar", "squares"),
        ])
        question_text = (
            f"You have {numerator} {items[1]} of {items[0]}. "
            f"Each whole {items[0]} has {denom} {items[1]}. "
            f"How many whole {items[0]}s and extra {items[1]} do you have?"
        )
        answer_whole = numerator // denom
        answer_remainder = numerator % denom
        g = math.gcd(answer_remainder, denom)
        simp_num = answer_remainder // g
        simp_den = denom // g
        steps = [
            f"We need to figure out how many whole {items[0]}s we can make from {numerator} {items[1]}.",
            f"Each {items[0]} has {denom} {items[1]}, so we divide: {numerator} / {denom}.",
            f"{numerator} / {denom} = {answer_whole} remainder {answer_remainder}.",
            f"That means {answer_whole} whole {items[0]}(s) and {answer_remainder}/{denom} left over.",
        ]
        if g > 1:
            steps.append(f"Simplify {answer_remainder}/{denom} = {simp_num}/{simp_den}.")
            steps.append(f"Answer: {answer_whole} and {simp_num}/{simp_den}.")
        else:
            steps.append(f"Answer: {answer_whole} and {answer_remainder}/{denom}.")
        return {
            "topic": "fractions",
            "difficulty": difficulty,
            "question": question_text,
            "numerator": numerator,
            "denominator": denom,
            "answer_whole": answer_whole,
            "answer_numerator": simp_num if g > 1 else answer_remainder,
            "answer_denominator": simp_den if g > 1 else denom,
            "hint": f"Divide {numerator} by {denom}. The quotient is the whole number, the remainder goes on top.",
            "steps": steps,
            "is_word_problem": True,
        }

    # Standard (non-word) problem
    answer_whole = numerator // denom
    answer_remainder = numerator % denom
    g = math.gcd(answer_remainder, denom) if answer_remainder > 0 else 1
    simp_num = answer_remainder // g if answer_remainder > 0 else 0
    simp_den = denom // g if answer_remainder > 0 else denom

    steps = [
        f"Divide the numerator by the denominator: {numerator} / {denom}.",
        f"{numerator} / {denom} = {answer_whole} with a remainder of {answer_remainder}.",
        f"The whole number part is {answer_whole}.",
        f"The fraction part is {answer_remainder}/{denom}.",
    ]
    if g > 1 and answer_remainder > 0:
        steps.append(f"Simplify: {answer_remainder}/{denom} = {simp_num}/{simp_den} (divide both by {g}).")
    steps.append(f"Answer: {answer_whole} and {simp_num}/{simp_den}" if simp_num > 0 else f"Answer: {answer_whole}")

    return {
        "topic": "fractions",
        "difficulty": difficulty,
        "question": f"Convert {numerator}/{denom} to a mixed number.",
        "numerator": numerator,
        "denominator": denom,
        "answer_whole": answer_whole,
        "answer_numerator": simp_num,
        "answer_denominator": simp_den,
        "hint": f"How many times does {denom} go into {numerator}? What's left over?",
        "steps": steps,
        "is_word_problem": False,
    }


# ---------------------------------------------------------------------------
# LCM (Least Common Multiple)
# ---------------------------------------------------------------------------

def _lcm(a, b):
    return abs(a * b) // math.gcd(a, b)


def _lcm_problem(difficulty: int) -> dict:
    if difficulty == 1:
        a, b = sorted(random.sample(range(2, 7), 2))
    elif difficulty == 2:
        a, b = sorted(random.sample(range(2, 11), 2))
    elif difficulty == 3:
        a, b = sorted(random.sample(range(4, 16), 2))
    elif difficulty == 4:
        # Three numbers
        nums = sorted(random.sample(range(2, 13), 3))
        answer = _lcm(_lcm(nums[0], nums[1]), nums[2])
        steps = [
            f"Find the LCM of {nums[0]}, {nums[1]}, and {nums[2]}.",
            f"First, LCM({nums[0]}, {nums[1]}): list multiples of each.",
        ]
        lcm_ab = _lcm(nums[0], nums[1])
        mults_a = [nums[0] * i for i in range(1, max(13, answer // nums[0] + 2))]
        mults_b = [nums[1] * i for i in range(1, max(13, answer // nums[1] + 2))]
        steps.append(f"  Multiples of {nums[0]}: {', '.join(str(x) for x in mults_a[:8])}...")
        steps.append(f"  Multiples of {nums[1]}: {', '.join(str(x) for x in mults_b[:8])}...")
        steps.append(f"  LCM({nums[0]}, {nums[1]}) = {lcm_ab}.")
        steps.append(f"Now find LCM({lcm_ab}, {nums[2]}).")
        steps.append(f"Answer: {answer}.")
        return {
            "topic": "lcm",
            "difficulty": difficulty,
            "question": f"Find the LCM of {nums[0]}, {nums[1]}, and {nums[2]}.",
            "numbers": nums,
            "answer": answer,
            "hint": f"Find the LCM of {nums[0]} and {nums[1]} first, then find the LCM of that result with {nums[2]}.",
            "steps": steps,
            "is_word_problem": False,
        }
    else:  # difficulty 5 - word problem
        a = random.choice([3, 4, 5, 6, 8])
        b = random.choice([x for x in [4, 5, 6, 7, 8, 10] if x != a])
        answer = _lcm(a, b)
        scenarios = [
            (f"Bus A comes every {a} minutes. Bus B comes every {b} minutes. "
             f"If both buses just arrived, in how many minutes will they arrive together again?"),
            (f"Maria waters her plants every {a} days. She feeds them every {b} days. "
             f"If she did both today, in how many days will she do both again?"),
            (f"Hot dogs come in packs of {a}. Buns come in packs of {b}. "
             f"What's the smallest number of each you need so you have no extras?"),
        ]
        question = random.choice(scenarios)
        steps = [
            f"We need to find the Least Common Multiple of {a} and {b}.",
            f"Multiples of {a}: {', '.join(str(a*i) for i in range(1, answer//a + 2))}",
            f"Multiples of {b}: {', '.join(str(b*i) for i in range(1, answer//b + 2))}",
            f"The smallest number in both lists is {answer}.",
            f"Answer: {answer}.",
        ]
        return {
            "topic": "lcm",
            "difficulty": difficulty,
            "question": question,
            "numbers": [a, b],
            "answer": answer,
            "hint": f"List the multiples of {a} and {b} until you find one they share.",
            "steps": steps,
            "is_word_problem": True,
        }

    answer = _lcm(a, b)
    mults_a = [a * i for i in range(1, answer // a + 2)]
    mults_b = [b * i for i in range(1, answer // b + 2)]
    steps = [
        f"List multiples of {a}: {', '.join(str(x) for x in mults_a[:10])}",
        f"List multiples of {b}: {', '.join(str(x) for x in mults_b[:10])}",
        f"Find the smallest number that appears in both lists.",
        f"Answer: {answer}.",
    ]
    return {
        "topic": "lcm",
        "difficulty": difficulty,
        "question": f"Find the LCM of {a} and {b}.",
        "numbers": [a, b],
        "answer": answer,
        "hint": f"Start listing multiples of {a} and {b}. Which is the first number they share?",
        "steps": steps,
        "is_word_problem": False,
    }


# ---------------------------------------------------------------------------
# GCF (Greatest Common Factor)
# ---------------------------------------------------------------------------

def _gcf_problem(difficulty: int) -> dict:
    if difficulty == 1:
        gcf = random.choice([2, 3, 4, 5])
        a = gcf * random.randint(1, 3)
        b = gcf * random.randint(1, 3)
        while a == b:
            b = gcf * random.randint(1, 3)
        a, b = sorted([a, b])
    elif difficulty == 2:
        gcf = random.choice([2, 3, 4, 5, 6])
        a = gcf * random.randint(1, 5)
        b = gcf * random.randint(1, 5)
        while a == b:
            b = gcf * random.randint(1, 5)
        a, b = sorted([a, b])
    elif difficulty == 3:
        gcf = random.choice([3, 4, 5, 6, 7, 8])
        a = gcf * random.randint(2, 7)
        b = gcf * random.randint(2, 7)
        while a == b:
            b = gcf * random.randint(2, 7)
        a, b = sorted([a, b])
    elif difficulty == 4:
        # Three numbers
        gcf = random.choice([2, 3, 4, 5, 6])
        nums = sorted(set([gcf * random.randint(2, 8) for _ in range(3)]))
        while len(nums) < 3:
            nums.append(gcf * random.randint(2, 8))
            nums = sorted(set(nums))
        nums = nums[:3]
        answer = math.gcd(math.gcd(nums[0], nums[1]), nums[2])
        factors_list = []
        for n in nums:
            facts = [i for i in range(1, n + 1) if n % i == 0]
            factors_list.append(facts)
        steps = [f"Find all factors of each number:"]
        for i, n in enumerate(nums):
            steps.append(f"  Factors of {n}: {', '.join(str(x) for x in factors_list[i])}")
        common = set(factors_list[0])
        for fl in factors_list[1:]:
            common &= set(fl)
        steps.append(f"Common factors: {', '.join(str(x) for x in sorted(common))}")
        steps.append(f"The greatest common factor is {answer}.")
        return {
            "topic": "gcf",
            "difficulty": difficulty,
            "question": f"Find the GCF of {nums[0]}, {nums[1]}, and {nums[2]}.",
            "numbers": nums,
            "answer": answer,
            "hint": f"List all the factors of each number, then find the biggest one they all share.",
            "steps": steps,
            "is_word_problem": False,
        }
    else:  # difficulty 5 - word problem
        gcf = random.choice([3, 4, 5, 6, 8])
        a = gcf * random.randint(2, 6)
        b = gcf * random.randint(2, 6)
        while a == b:
            b = gcf * random.randint(2, 6)
        a, b = sorted([a, b])
        answer = math.gcd(a, b)
        scenarios = [
            (f"You have {a} red marbles and {b} blue marbles. "
             f"You want to divide them into groups with equal numbers of each color. "
             f"What's the greatest number of groups you can make?"),
            (f"A florist has {a} roses and {b} daisies. "
             f"She wants to make identical bouquets using all the flowers. "
             f"What's the greatest number of bouquets she can make?"),
            (f"There are {a} boys and {b} girls signing up for teams. "
             f"Each team must have the same number of boys and the same number of girls. "
             f"What's the greatest number of teams you can make?"),
        ]
        question = random.choice(scenarios)
        factors_a = [i for i in range(1, a + 1) if a % i == 0]
        factors_b = [i for i in range(1, b + 1) if b % i == 0]
        steps = [
            f"We need the Greatest Common Factor of {a} and {b}.",
            f"Factors of {a}: {', '.join(str(x) for x in factors_a)}",
            f"Factors of {b}: {', '.join(str(x) for x in factors_b)}",
            f"Common factors: {', '.join(str(x) for x in sorted(set(factors_a) & set(factors_b)))}",
            f"The greatest one is {answer}.",
        ]
        return {
            "topic": "gcf",
            "difficulty": difficulty,
            "question": question,
            "numbers": [a, b],
            "answer": answer,
            "hint": f"List all factors of {a} and {b}. What's the biggest number that divides both?",
            "steps": steps,
            "is_word_problem": True,
        }

    answer = math.gcd(a, b)
    factors_a = [i for i in range(1, a + 1) if a % i == 0]
    factors_b = [i for i in range(1, b + 1) if b % i == 0]
    steps = [
        f"List all factors of {a}: {', '.join(str(x) for x in factors_a)}",
        f"List all factors of {b}: {', '.join(str(x) for x in factors_b)}",
        f"Common factors: {', '.join(str(x) for x in sorted(set(factors_a) & set(factors_b)))}",
        f"The greatest common factor is {answer}.",
    ]
    return {
        "topic": "gcf",
        "difficulty": difficulty,
        "question": f"Find the GCF of {a} and {b}.",
        "numbers": [a, b],
        "answer": answer,
        "hint": f"What numbers divide evenly into both {a} and {b}?",
        "steps": steps,
        "is_word_problem": False,
    }


# ---------------------------------------------------------------------------
# Long Division
# ---------------------------------------------------------------------------

def _division_problem(difficulty: int) -> dict:
    if difficulty == 1:
        divisor = random.randint(2, 5)
        quotient = random.randint(2, 9)
        remainder = 0
        dividend = divisor * quotient
    elif difficulty == 2:
        divisor = random.randint(2, 9)
        quotient = random.randint(5, 20)
        remainder = random.randint(0, divisor - 1)
        dividend = divisor * quotient + remainder
    elif difficulty == 3:
        divisor = random.randint(3, 12)
        quotient = random.randint(10, 50)
        remainder = random.randint(0, divisor - 1)
        dividend = divisor * quotient + remainder
    elif difficulty == 4:
        divisor = random.randint(6, 25)
        quotient = random.randint(20, 99)
        remainder = random.randint(0, divisor - 1)
        dividend = divisor * quotient + remainder
    else:  # difficulty 5 - word problem
        divisor = random.randint(3, 12)
        quotient = random.randint(5, 30)
        remainder = random.randint(1, divisor - 1)
        dividend = divisor * quotient + remainder
        scenarios = [
            (f"You have {dividend} stickers to share equally among {divisor} friends. "
             f"How many stickers does each friend get, and how many are left over?"),
            (f"A farmer has {dividend} apples to pack into boxes of {divisor}. "
             f"How many full boxes can he fill, and how many apples are left?"),
            (f"There are {dividend} students going on a field trip. "
             f"Each van holds {divisor} students. "
             f"How many full vans are needed, and how many students are in the last van?"),
        ]
        question = random.choice(scenarios)
        steps = _division_steps(dividend, divisor, quotient, remainder)
        return {
            "topic": "division",
            "difficulty": difficulty,
            "question": question,
            "dividend": dividend,
            "divisor": divisor,
            "answer_quotient": quotient,
            "answer_remainder": remainder,
            "hint": f"Divide {dividend} by {divisor}. Think: how many times does {divisor} go into {dividend}?",
            "steps": steps,
            "is_word_problem": True,
        }

    steps = _division_steps(dividend, divisor, quotient, remainder)
    q_text = f"Divide {dividend} / {divisor}. Give the quotient and remainder."
    return {
        "topic": "division",
        "difficulty": difficulty,
        "question": q_text,
        "dividend": dividend,
        "divisor": divisor,
        "answer_quotient": quotient,
        "answer_remainder": remainder,
        "hint": f"How many times does {divisor} fit into {dividend}? Multiply back and subtract to find the remainder.",
        "steps": steps,
        "is_word_problem": False,
    }


def _division_steps(dividend, divisor, quotient, remainder):
    """Build step-by-step long division explanation."""
    steps = [f"We need to divide {dividend} by {divisor}."]
    s = str(dividend)
    partial = 0
    q_digits = []
    for i, ch in enumerate(s):
        partial = partial * 10 + int(ch)
        d = partial // divisor
        q_digits.append(str(d))
        r = partial - d * divisor
        steps.append(
            f"Bring down {ch} -> working number is {partial}. "
            f"{divisor} goes into {partial} exactly {d} time(s) with remainder {r}."
        )
        partial = r
    steps.append(f"Quotient = {quotient}, Remainder = {remainder}.")
    if remainder == 0:
        steps.append(f"{dividend} / {divisor} = {quotient} exactly!")
    else:
        steps.append(f"{dividend} / {divisor} = {quotient} R {remainder}.")
    return steps


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

GENERATORS = {
    "fractions": _fraction_problem,
    "lcm": _lcm_problem,
    "gcf": _gcf_problem,
    "division": _division_problem,
}


def generate_problem(topic: str, difficulty: int) -> dict:
    """Generate a single problem for the given topic and difficulty (1-5)."""
    difficulty = max(1, min(5, difficulty))
    return GENERATORS[topic](difficulty)


def generate_problem_set(topic: str, difficulty: int, count: int = 5) -> list:
    """Generate a set of problems for challenge mode."""
    return [generate_problem(topic, difficulty) for _ in range(count)]

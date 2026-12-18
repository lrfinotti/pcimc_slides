---
jupytext:
  formats: ipynb,md:myst
  text_representation:
    extension: .md
    format_name: myst
    format_version: 0.13
    jupytext_version: 1.19.7
kernelspec:
  name: sagemath
  display_name: passagemath 10.8.15
  language: sage
---

# What is Cryptography?

+++

## What is Cryptography?

> [Cryptography](https://en.wikipedia.org/wiki/Cryptography) is the practice and study of techniques for secure communication in the presence of adversarial behavior. ([Wikipedia](https://en.wikipedia.org/))

- From Greek *kryptos* (hidden) + *graphein* (to write).
- **Cryptology** = cryptography + **cryptanalysis** (the study of how to *break* ciphers).
- Core concepts: data confidentiality, integrity, authentication, non-repudiation.
- Applications: e-commerce, payment cards, digital currencies, passwords, military communications.

**Standard scenario:**

- **Alice** and **Bob** want to exchange a secret message.
- **Eve** (the "enemy") may intercept it, but should not learn its contents.

+++

(subs_cipher)=
## The Substitution Ciphers

+++

### The Caesar Cipher

- A **cipher**: a secret method of writing/recording data.
- [Caesar Cipher](https://en.wikipedia.org/wiki/Caesar_cipher) (Julius Caesar): **shift** the alphabet, wrapping around at the end.

**Terminology:**

- **plaintext**: the original message (we use *lowercase*);
- **ciphertext**: the encrypted message (we use *UPPERCASE*);
- **key**: the information needed to encrypt/decrypt (here, the substitution table).

```{table} Example of Caesar Cipher
:name: tb-cc
:align: center

| **Original** | **Encrypted** |   | **Original** | **Encrypted** |
|-------------:|:--------------|---|-------------:|:--------------|
|            a | M             |   |            n | Z             |
|            b | N             |   |            o | A             |
|            c | O             |   |            p | B             |
|            d | P             |   |            q | C             |
|            e | Q             |   |            r | D             |
|            f | R             |   |            s | E             |
|            g | S             |   |            t | F             |
|            h | T             |   |            u | G             |
|            i | U             |   |            v | H             |
|            j | V             |   |            w | I             |
|            k | W             |   |            x | J             |
|            l | X             |   |            y | K             |
|            m | Y             |   |            z | L             |
```

- Only $26$ possible shifts $\Rightarrow$ **easy to break**: just try them all!

+++

### Substitution Cipher

- Idea: instead of shifting, **scramble** the letters (any permutation, no pattern).
- This is a [substitution cipher](https://en.wikipedia.org/wiki/Substitution_cipher).

```{table} Example of Substitution Cipher
:name: tb-ss
:align: center

| **Original** | **Encrypted** |   | **Original** | **Encrypted** |
|-------------:|:--------------|---|-------------:|:--------------|
|            a | D             |   |            n | R             |
|            b | H             |   |            o | Z             |
|            c | U             |   |            p | N             |
|            d | E             |   |            q | O             |
|            e | F             |   |            r | X             |
|            f | C             |   |            s | L             |
|            g | S             |   |            t | Y             |
|            h | A             |   |            u | W             |
|            i | B             |   |            v | V             |
|            j | M             |   |            w | T             |
|            k | J             |   |            x | K             |
|            l | G             |   |            y | I             |
|            m | P             |   |            z | Q             |
```

+++

### Example: Encrypting

Encrypt: *"Luis is a great teacher!"*

**Steps:**

1. Remove all non-letter characters (spaces, punctuation).
2. Make the text lowercase.
3. Replace each letter by the corresponding one.

```
L u i s   i s   a   g r e a t   t e a c h e r !
G W B L   B L   D   S X F D Y   Y F D U A F X
```

Ciphertext: `GWBLBLDSXFDYYFDUAFX`.

```{note}
In practice there are extra difficulties, e.g., accented characters (Luís) must be replaced by plain ones.
```

+++

### Example: Decrypting

To decrypt `HFLWXFYZEXBRJIZWXZVDGYBRF`, use the table **backwards**:

```
H F L W X F Y Z E X B R J I Z W X Z V D G Y B R F
b e s u r e t o d r i n k y o u r o v a l t i n e
```

["Be sure to drink your Ovaltine"](https://www.youtube.com/watch?v=6_XSShVAnkY).

+++

###  Security Considerations

- How hard is it to decode *without the key*?
- **Brute force** (try every permutation of the alphabet) is hopeless:

```{code-cell} ipython3
print(f"There are {factorial(26):,} possible permutations of the alphabet!")
```

+++

**But:** the substitution cipher is vulnerable to **statistical analysis**!

- Look for encrypted versions of common words among the most frequent letter sequences.
- E.g., if `XKU` is the most frequent triple in a *reasonably long* text, likely `X`$\to$t, `K`$\to$h, `U`$\to$e.

Some [most common words in English](https://en.wikipedia.org/wiki/Most_common_words_in_English) (top $25$ of $100$; full list in the code below):

```{table} Most Common Words in English (Top 25)
:align: center
:name: tb-common_words

| Rank | Word |   | Rank | Word |   | Rank | Word |   | Rank | Word |   | Rank | Word |
|-----:|:-----|---|-----:|:-----|---|-----:|:-----|---|-----:|:-----|---|-----:|:-----|
|    1 | the  |   |    6 | a    |   |   11 | it   |   |   16 | he   |   |   21 | this |
|    2 | be   |   |    7 | in   |   |   12 | for  |   |   17 | as   |   |   22 | but  |
|    3 | to   |   |    8 | that |   |   13 | not  |   |   18 | you  |   |   23 | his  |
|    4 | of   |   |    9 | have |   |   14 | on   |   |   19 | do   |   |   24 | by   |
|    5 | and  |   |   10 | I    |   |   15 | with |   |   20 | at   |   |   25 | from |
```

+++

### Letter and Bigram Frequencies

[Frequency of letters in English text](https://en.wikipedia.org/wiki/Letter_frequency), sorted by frequency:

```{table} Frequency of Letters (by Frequency)
:align: center
:name: tb-freq_letters_f

| Letter | Frequency |   | Letter | Frequency |
|-------:|:----------|---|-------:|:----------|
|      E | 12.7%     |   |      M | 2.4%      |
|      T | 9.1%      |   |      W | 2.4%      |
|      A | 8.2%      |   |      F | 2.2%      |
|      O | 7.5%      |   |      G | 2.0%      |
|      I | 7.0%      |   |      Y | 2.0%      |
|      N | 6.7%      |   |      P | 1.9%      |
|      S | 6.3%      |   |      B | 1.5%      |
|      H | 6.1%      |   |      V | 0.98%     |
|      R | 6.0%      |   |      K | 0.77%     |
|      D | 4.3%      |   |      J | 0.15%     |
|      L | 4.0%      |   |      X | 0.15%     |
|      C | 2.8%      |   |      Q | 0.095%    |
|      U | 2.8%      |   |      Z | 0.074%    |
```

+++

[Most frequent *bigrams*](https://en.wikipedia.org/wiki/Bigram) (pairs of letters) tell us which letters tend to appear together:

```{table} Most Frequent Bigrams
:align: center
:name: tb-bigrams

| Bigram | Frequency |   | Bigram | Frequency |   | Bigram | Frequency |
|-------:|:----------|---|-------:|:----------|---|-------:|:----------|
|     TH | 3.56%     |   |     OF | 1.17%     |   |     IO | 0.83%     |
|     HE | 3.07%     |   |     ED | 1.17%     |   |     LE | 0.83%     |
|     IN | 2.43%     |   |     IS | 1.13%     |   |     VE | 0.83%     |
|     ER | 2.05%     |   |     IT | 1.12%     |   |     CO | 0.79%     |
|     AN | 1.99%     |   |     AL | 1.09%     |   |     ME | 0.79%     |
|     RE | 1.85%     |   |     AR | 1.07%     |   |     DE | 0.76%     |
|     ON | 1.76%     |   |     ST | 1.05%     |   |     HI | 0.76%     |
|     AT | 1.49%     |   |     TO | 1.05%     |   |     RI | 0.73%     |
|     EN | 1.45%     |   |     NT | 1.04%     |   |     RO | 0.73%     |
|     ND | 1.35%     |   |     NG | 0.95%     |   |     IC | 0.70%     |
|     TI | 1.34%     |   |     SE | 0.93%     |   |     NE | 0.69%     |
|     ES | 1.34%     |   |     HA | 0.93%     |   |     EA | 0.69%     |
|     OR | 1.28%     |   |     AS | 0.87%     |   |     RA | 0.69%     |
|     TE | 1.20%     |   |     OU | 0.87%     |   |     CE | 0.65%     |
```

+++

### Encoding and Decoding Functions

- Let's implement the substitution cipher! (Just an illustration: we will learn Sage/Python later.)
- Character functions:
  - `ord`: character $\to$ numerical value ([Unicode](https://en.wikipedia.org/wiki/Unicode) code point; = [ASCII](https://en.wikipedia.org/wiki/ASCII) value for basic characters);
  - `chr`: numerical value $\to$ character.

ASCII values to remember:

| Characters | Values |
|:-----------|:-------|
| `0`--`9`   | $48$--$57$ |
| `A`--`Z`   | $65$--$90$ |
| `a`--`z`   | $97$--$122$ |
| space      | $32$ |

```{code-cell} ipython3
ord('A')
```

```{code-cell} ipython3
chr(65)
```

+++

Alphabet, a fixed permutation, and the encryption/decryption dictionaries:

```{code-cell} ipython3
alphabet = [chr(x) for x in range(97, 97 + 26)]  # ["a", "b", "c", ....]

# produce a *random* scrambling with
# [x.upper() for x in sample(alphabet, 26)]

# one particular fixed permutation of the alphabet
scrambled = ['D', 'H', 'U', 'E', 'F', 'C', 'S', 'A', 'B', 'M', 'J', 'G', 'P', 'R', 'Z', 'N', 'O', 'X', 'L', 'Y', 'W', 'V', 'T', 'K', 'I', 'Q']

# dictionary for encryption: key real, value encrypted
encrypt_dict = {x: X for x, X in zip(alphabet, scrambled)}

# dictionary for decryption: key encrypted, value real
decrypt_dict = {X: x for x, X in zip(alphabet, scrambled)}
```

+++

Encryption:

```{code-cell} ipython3
def encrypt(text: str, encrypt_dict: dict) -> str:
    """
    Given some text and substitution dictionary, encrypts the text using
    the substitution cipher.

    INPUT:
      * text: the text to be encoded (str).
      * encrypt_dict: a dictionary with the substitution.  The keys are lower
                      case letters, the values upper case letters.

    OUTPUT: the encoded text (str).
    """
    fixed_text = text.lower()  # make all lower case
    fixed_text = "".join(filter(str.isalpha, fixed_text))  # remove non-letter characters
    return "".join([encrypt_dict[letter] for letter in fixed_text])
```

```{code-cell} ipython3
text = "Luis is a great teacher!"
enc_t = encrypt(text, encrypt_dict)  # encoded text!

enc_t
```

+++

Decryption:

```{code-cell} ipython3
def decrypt(enc_text: str, decrypt_dict: dict) -> str:
    """
    Given some substitution cipher encrypted text and substitution dictionary,
    decrypts the text.

    INPUT:
      * enc_text: the encrypted text, all caps (str).
      * decrypt_dict: a dictionary with the reverse substitution.  The keys are upper
                      case letters, the values lower case letters.

    OUTPUT: the decoded text (str).
    """
    return "".join([decrypt_dict[letter] for letter in enc_text])
```

```{code-cell} ipython3
decrypt("GWBLBLDSXFDYYFDUAFX", decrypt_dict)
```

```{code-cell} ipython3
decrypt("HFLWXFYZEXBRJIZWXZVDGYBRF", decrypt_dict)
```

+++

### Statistical Analysis

Let's **break** the cipher! First, data with the most common words, letters, and bigrams:

```{code-cell} ipython3
common_words = [
    "the", "be", "to", "of", "and", "a", "in", "that", "have", "I",
    "it", "for", "not", "on", "with", "he", "as", "you", "do", "at",
    "this", "but", "his", "by", "from", "they", "we", "say", "her", "she",
    "or", "an", "will", "my", "one", "all", "would", "there", "their", "what",
    "so", "up", "out", "if", "about", "who", "get", "which", "go", "me",
    "when", "make", "can", "like", "time", "no", "just", "him", "know", "take",
    "people", "into", "year", "your", "good", "some", "could", "them", "see", "other",
    "than", "then", "now", "look", "only", "come", "its", "over", "think", "also",
    "back", "after", "use", "two", "how", "our", "work", "first", "well", "way",
    "even", "new", "want", "because", "any", "these", "give", "day", "most", "us",
]

letter_freq = {
    "E": 0.127, "T": 0.091, "A": 0.082, "O": 0.075, "I": 0.07, "N": 0.067,
    "S": 0.063, "H": 0.061, "R": 0.06, "D": 0.043, "L": 0.04, "C": 0.028,
    "U": 0.028, "M": 0.024, "W": 0.024, "F": 0.022, "G": 0.02, "Y": 0.02,
    "P": 0.019, "B": 0.015, "V": 0.0098, "K": 0.0077, "J": 0.0015, "X": 0.0015,
    "Q": 0.00095, "Z": 0.00074,
}

bigram_freq = {
    "TH": 0.0356, "HE": 0.0307, "IN": 0.0243, "ER": 0.0205, "AN": 0.0199,
    "RE": 0.0185, "ON": 0.0176, "AT": 0.0149, "EN": 0.0145, "ND": 0.0135,
    "TI": 0.0134, "ES": 0.0134, "OR": 0.0128, "TE": 0.0120, "OF": 0.0117,
    "ED": 0.0117, "IS": 0.0113, "IT": 0.0112, "AL": 0.0109, "AR": 0.0107,
    "ST": 0.0105, "TO": 0.0105, "NT": 0.0104, "NG": 0.0095, "SE": 0.0093,
    "HA": 0.0093, "AS": 0.0087, "OU": 0.0087, "IO": 0.0083, "LE": 0.0083,
    "VE": 0.0083, "CO": 0.0079, "ME": 0.0079, "DE": 0.0076, "HI": 0.0076,
    "RI": 0.0073, "RO": 0.0073, "IC": 0.0070, "NE": 0.0069, "EA": 0.0069,
    "RA": 0.0069, "CE": 0.0065,
}
```

+++

A longer text: the first chapter of [A Tale of Two Cities](https://www.gutenberg.org/files/98/98-h/98-h.htm):

```{code-cell} ipython3
:tags: [hide-input]

tale_text = """It was the best of times, it was the worst of times, it was the age of wisdom, it was the age of foolishness, it was the epoch of belief, it was the epoch of incredulity, it was the season of Light, it was the season of Darkness, it was the spring of hope, it was the winter of despair, we had everything before us, we had nothing before us, we were all going direct to Heaven, we were all going direct the other way—in short, the period was so far like the present period, that some of its noisiest authorities insisted on its being received, for good or for evil, in the superlative degree of comparison only.

There were a king with a large jaw and a queen with a plain face, on the throne of England; there were a king with a large jaw and a queen with a fair face, on the throne of France. In both countries it was clearer than crystal to the lords of the State preserves of loaves and fishes, that things in general were settled for ever.

It was the year of Our Lord one thousand seven hundred and seventy-five. Spiritual revelations were conceded to England at that favoured period, as at this. Mrs. Southcott had recently attained her five-and-twentieth blessed birthday, of whom a prophetic private in the Life Guards had heralded the sublime appearance by announcing that arrangements were made for the swallowing up of London and Westminster. Even the Cock-lane ghost had been laid only a round dozen of years, after rapping out its messages, as the spirits of this very year last past (supernaturally deficient in originality) rapped out theirs. Mere messages in the earthly order of events had lately come to the English Crown and People, from a congress of British subjects in America: which, strange to relate, have proved more important to the human race than any communications yet received through any of the chickens of the Cock-lane brood.

France, less favoured on the whole as to matters spiritual than her sister of the shield and trident, rolled with exceeding smoothness down hill, making paper money and spending it. Under the guidance of her Christian pastors, she entertained herself, besides, with such humane achievements as sentencing a youth to have his hands cut off, his tongue torn out with pincers, and his body burned alive, because he had not kneeled down in the rain to do honour to a dirty procession of monks which passed within his view, at a distance of some fifty or sixty yards. It is likely enough that, rooted in the woods of France and Norway, there were growing trees, when that sufferer was put to death, already marked by the Woodman, Fate, to come down and be sawn into boards, to make a certain movable framework with a sack and a knife in it, terrible in history. It is likely enough that in the rough outhouses of some tillers of the heavy lands adjacent to Paris, there were sheltered from the weather that very day, rude carts, bespattered with rustic mire, snuffed about by pigs, and roosted in by poultry, which the Farmer, Death, had already set apart to be his tumbrils of the Revolution. But that Woodman and that Farmer, though they work unceasingly, work silently, and no one heard them as they went about with muffled tread: the rather, forasmuch as to entertain any suspicion that they were awake, was to be atheistical and traitorous.

In England, there was scarcely an amount of order and protection to justify much national boasting. Daring burglaries by armed men, and highway robberies, took place in the capital itself every night; families were publicly cautioned not to go out of town without removing their furniture to upholsterers’ warehouses for security; the highwayman in the dark was a City tradesman in the light, and, being recognised and challenged by his fellow-tradesman whom he stopped in his character of “the Captain,” gallantly shot him through the head and rode away; the mail was waylaid by seven robbers, and the guard shot three dead, and then got shot dead himself by the other four, “in consequence of the failure of his ammunition:” after which the mail was robbed in peace; that magnificent potentate, the Lord Mayor of London, was made to stand and deliver on Turnham Green, by one highwayman, who despoiled the illustrious creature in sight of all his retinue; prisoners in London gaols fought battles with their turnkeys, and the majesty of the law fired blunderbusses in among them, loaded with rounds of shot and ball; thieves snipped off diamond crosses from the necks of noble lords at Court drawing-rooms; musketeers went into St. Giles’s, to search for contraband goods, and the mob fired on the musketeers, and the musketeers fired on the mob, and nobody thought any of these occurrences much out of the common way. In the midst of them, the hangman, ever busy and ever worse than useless, was in constant requisition; now, stringing up long rows of miscellaneous criminals; now, hanging a housebreaker on Saturday who had been taken on Tuesday; now, burning people in the hand at Newgate by the dozen, and now burning pamphlets at the door of Westminster Hall; to-day, taking the life of an atrocious murderer, and to-morrow of a wretched pilferer who had robbed a farmer’s boy of sixpence.

All these things, and a thousand like them, came to pass in and close upon the dear old year one thousand seven hundred and seventy-five. Environed by them, while the Woodman and the Farmer worked unheeded, those two of the large jaws, and those other two of the plain and the fair faces, trod with stir enough, and carried their divine rights with a high hand. Thus did the year one thousand seven hundred and seventy-five conduct their Greatnesses, and myriads of small creatures—the creatures of this chronicle among the rest—along the roads that lay before them."""
```

```{code-cell} ipython3
print(f"The text has {len(tale_text.split())} words.")
```

```{code-cell} ipython3
tale_text_enc = encrypt(tale_text, encrypt_dict)
tale_text_enc
```

```{code-cell} ipython3
print(f"The text has {len(tale_text_enc)} characters (not counting spaces and punctuation).")
```

+++

### Tools for the Analysis

Count occurrences of substrings of a given length:

```{code-cell} ipython3
from collections import Counter


def analyze_text(text: str, length: int):
    """
    Given a text and some length, returns a counter with the most frequent occurrences
    of substrings in text of the given length.

    INPUT:
    text: a string containing some text;
    length: length of substring to check for frequency.

    OUTPUT:
    A counter with the most frequent substring of the text with the given length.
    """
    res = []
    for i in range(len(text) - length + 1):
        res.append(text[i : i + length])
    return Counter(res)
```

+++

Compare letter counts with the expected counts:

```{code-cell} ipython3
def analyze_letter(text: str) -> None:
    """
    Given a text, prints the number of occurrences of each letter, together with
    the expected number of occurrences for each letter in a text of that size.

    INPUT:
    text: a string containing some text.

    OUTPUT:
    No real output.  It just prints a table with the frequency of each letter in
    the text and the expected frequencies.
    """
    counter = dict(analyze_text(text, 1))
    letters = list(counter.keys())
    letters.sort(reverse=True, key=lambda letter: counter[letter])
    counter_sorted = {letter: counter[letter] for letter in letters}
    total = len(text)
    for letter, guess in zip(counter_sorted.keys(), letter_freq.keys()):
        print(f"{letter}: {counter_sorted[letter]:>6}  --  {guess.lower()}: {round(letter_freq[guess] * total):>6}")
```

```{code-cell} ipython3
analyze_letter(tale_text_enc)
```

- Guesses: `F`$\to$e, `Y`$\to$t, `D`$\to$a.

+++

Compare bigram counts with the expected counts:

```{code-cell} ipython3
def analyze_bigram(text: str, num: int = 20) -> None:
    """
    Given a text and a number of bigrams, prints the number of occurrences of
    the first num bigrams (by number of occurrences), together with the
    expected number of occurrences for each bigram in a text of that size.

    INPUT:
    text: a string containing some text;
    num: number of bigrams to analyze (a positive integer).

    OUTPUT:
    No real output.  It just prints a table with the frequency of the first
    num bigram in the text and the expected frequencies.
    """
    counter = dict(analyze_text(text, 2).most_common(num))
    bigrams = list(counter.keys())
    bigrams.sort(reverse=True, key=lambda bigram: counter[bigram])
    counter_sorted = {bigram: counter[bigram] for bigram in bigrams}

    f_bigrams = list(bigram_freq.keys())[:num]
    total = len(text)
    for bigram, guess in zip(bigrams, f_bigrams):
        print(f"{bigram}: {counter_sorted[bigram]:>7}  --  {guess.lower()}: {round(bigram_freq[guess] * total):>7}")
```

```{code-cell} ipython3
analyze_bigram(tale_text_enc)
```

- Reinforces `F`$\to$e ("he"), `Y`$\to$t ("th"), `D`$\to$a ("an").
- Also hints `A`$\to$h and `R`$\to$n.

+++

### Breaking It: First Guesses

```{code-cell} ipython3
# possible decryption dictionary -- start with no translation
test_dec_dict = {chr(x): chr(x) for x in range(65, 91)}

# try the corresponding letters above
test_dec_dict["Y"] = "t"
test_dec_dict["D"] = "a"
test_dec_dict["F"] = "e"
test_dec_dict["A"] = "h"
test_dec_dict["R"] = "n"

# partial decryption
part_dec = decrypt(tale_text_enc, test_dec_dict)
```

Three-letter sequences (not necessarily words, since spaces were removed):

```{code-cell} ipython3
analyze_text(part_dec, 3).most_common(20)
```

```{code-cell} ipython3
[word for word in common_words if len(word) == 3]
```

- Suggests `DRE` is "and", so `E`$\to$d. Check frequencies:

```{code-cell} ipython3
analyze_letter(part_dec)
```

```{code-cell} ipython3
# add new translation to decrypting dictionary
test_dec_dict["E"] = "d"

part_dec = decrypt(tale_text_enc, test_dec_dict)
```

```{code-cell} ipython3
analyze_text(part_dec, 4)["that"]
```

+++

### Breaking It: More Letters

```{code-cell} ipython3
analyze_bigram(part_dec)
```

- "er", "re" suggest `X`$\to$r; "in", "it" suggest `B`$\to$i.

```{code-cell} ipython3
analyze_letter(part_dec)
```

- Frequencies are not as convincing, but let's try:

```{code-cell} ipython3
test_dec_dict["X"] = "r"
test_dec_dict["B"] = "i"

part_dec = decrypt(tale_text_enc, test_dec_dict)
```

+++

### Looking for Common Words

```{code-cell} ipython3
[word for word in common_words if len(word) == 4]
```

Find candidates for a word, given the partial decryption:

```{code-cell} ipython3
def find_possible_word(text: str, word: str, dec_dict: dict[str, str]):
    """
    Given a text, a word, and a decrypting dictionary, returns a counter
    for words in the text that could be the given word.  The returned words
    must match the already decrypted letters and not have decrypted letters
    for letters still unknown.

    INPUT:
    text: the encrypted text;
    word: the word (str) we are trying to find;
    dec_dict: the (incomplete) decryption dictionary.

    OUTPUT:
    A counter with possible matches, i.e., words that could be word after
    decryption.
    """
    def use_word(new_word):
        for i, letter in enumerate(word):
            if letter in dec_dict.values() and new_word[i] != letter:
                return False
            if letter not in dec_dict.values() and new_word[i].islower():
                return False
        return True

    length = len(word)
    count_words = analyze_text(text, length)
    return {key: value for key, value in sorted(count_words.items(), key=lambda item: -item[1]) if use_word(key)}
```

+++

"v" from "have":

```{code-cell} ipython3
find_possible_word(part_dec, "have", test_dec_dict)
```

```{code-cell} ipython3
analyze_letter(part_dec)
```

```{code-cell} ipython3
test_dec_dict["V"] = "v"

part_dec = decrypt(tale_text_enc, test_dec_dict)
```

"w" from "with":

```{code-cell} ipython3
find_possible_word(part_dec, "with", test_dec_dict)
```

```{code-cell} ipython3
test_dec_dict["T"] = "w"

part_dec = decrypt(tale_text_enc, test_dec_dict)
```

+++

"s" from "this":

```{code-cell} ipython3
find_possible_word(part_dec, "this", test_dec_dict)
```

```{code-cell} ipython3
analyze_letter(part_dec)
```

```{code-cell} ipython3
analyze_bigram(part_dec)
```

- `L`$\to$s: good letter frequency ("es" appears, though "st" does not).
- `Z`$\to$o: frequency and the bigram "on".
- Then `ZC` is probably "of" ("on" and "of" are the most common bigrams starting with "o"), so `C`$\to$f.

```{code-cell} ipython3
test_dec_dict["L"] = "s"
test_dec_dict["Z"] = "o"
test_dec_dict["C"] = "f"

part_dec = decrypt(tale_text_enc, test_dec_dict)
```

+++

### Longer Words

```{code-cell} ipython3
sorted(common_words, key=len, reverse=True)[:20]
```

```{code-cell} ipython3
find_possible_word(part_dec, "because", test_dec_dict)
```

Not much to go by... Try other words with "b":

```{code-cell} ipython3
find_possible_word(part_dec, "but", test_dec_dict)
```

```{code-cell} ipython3
find_possible_word(part_dec, "be", test_dec_dict)
```

- If `H`$\to$b and `W`$\to$u: "but" once, "be" $19$ times.
- Agrees with "HeUaWse" for "because", so `U`$\to$c.

```{code-cell} ipython3
test_dec_dict["H"] = "b"
test_dec_dict["U"] = "c"
test_dec_dict["W"] = "u"
part_dec = decrypt(tale_text_enc, test_dec_dict)
```

+++

### Finishing Up

```{code-cell} ipython3
part_dec
```

> itwasthebestoftiPesitwastheworstoftiPesitwastheaSeofwisdoPitwastheaSeoffooGishness

- Guess: `P`$\to$m, `S`$\to$g, `G`$\to$l.

```{code-cell} ipython3
test_dec_dict["P"] = "m"
test_dec_dict["S"] = "g"
test_dec_dict["G"] = "l"
part_dec = decrypt(tale_text_enc, test_dec_dict)

part_dec
```

- Now: `N`$\to$p, `I`$\to$y, `J`$\to$k.

```{code-cell} ipython3
test_dec_dict["N"] = "p"
test_dec_dict["I"] = "y"
test_dec_dict["J"] = "k"
part_dec = decrypt(tale_text_enc, test_dec_dict)

part_dec
```

+++

- Now: `O`$\to$q, `K`$\to$x, `M`$\to$j.

```{code-cell} ipython3
test_dec_dict["O"] = "q"
test_dec_dict["K"] = "x"
test_dec_dict["M"] = "j"
part_dec = decrypt(tale_text_enc, test_dec_dict)

part_dec
```

Any letter not translated yet?

```{code-cell} ipython3
[key for key, value in test_dec_dict.items() if value.isupper()]
```

```{code-cell} ipython3
sorted(value for value in test_dec_dict.values() if value.islower())
```

- "z" is missing, so `Q`$\to$z:

```{code-cell} ipython3
test_dec_dict["Q"] = "z"

part_dec = decrypt(tale_text_enc, test_dec_dict)

part_dec
```

```{code-cell} ipython3
part_dec.islower()
```

```{code-cell} ipython3
test_dec_dict == decrypt_dict
```

We've done it!

+++

### Strengthening the Substitution Cipher

Ways to make it harder:

- **Short texts**, avoiding articles ("the", "a") and prepositions ("of", "to", ...): statistical analysis gives little.
- **Insert random letters** around the text (message still readable).
- *But*: if the subject is known (e.g., war), one can look for expected words ("attack", "defend", ...). Still not advisable!

**Permute bigrams** instead of letters:

| Original | Encrypted |
|----------|-----------|
| aa       | HJ        |
| ab       | YT        |
| ac       | GG        |
| ...      | ...       |

- $26^2 = 676$ pairs $\Rightarrow$ $676!$ permutations (a number with $1{,}622$ *digits*):

```{code-cell} ipython3
factorial(676)
```

+++

- (The [number of atoms in the observable universe](https://www.livescience.com/how-many-atoms-in-universe.html) has about $82$ digits.)
- Brute force is "even more unfeasible", and statistical analysis much harder (common pairs can be split between two bigrams).
- Slower and uses more memory (dictionaries with $676$ entries), but usable.
- Odd number of letters? Append a random letter.

+++

### Substitution Cipher for Numbers

- Permute the **digits** of large numbers: only $10! = 3{,}628{,}800$ permutations, and weak if we expect some digits (e.g., credit cards).
- If the number is "random enough", there is no statistical attack.
- Better: permute **pairs** of digits ($00$ to $99$): $100!$ permutations.
- Or use [hexadecimal](https://en.wikipedia.org/wiki/Hexadecimal): $16! = 20{,}922{,}789{,}888{,}000$ permutations of single digits.
- Text can be converted into a (large) number (see Chapter 6), so this can also encrypt text.

+++

### Symmetric Key

Substitution ciphers are [symmetric-key ciphers](https://en.wikipedia.org/wiki/Symmetric-key_algorithm):

- Whoever can **encrypt** can also **decrypt**.
- Not a flaw in itself: AES (Chapter 17), the most used cipher today, is symmetric.
- The problem is **key distribution**: how do Alice and Bob agree on a key without Eve learning it?
  - If Eve intercepts the key (or the [decoder ring](https://en.wikipedia.org/wiki/Secret_decoder_ring)), she can copy it and read every message.
  - Online payments: can you trust that the key sent by the vendor was not intercepted?

**Need:** a [public-key cryptosystem](https://en.wikipedia.org/wiki/Public-key_cryptography):

- the encryption method is known by **all**;
- knowing how to encrypt does **not** imply knowing how to decrypt.

In practice: public-key methods (e.g., Diffie-Hellman key exchange, Chapter 6) are used to agree on a key for a symmetric cipher (e.g., AES), which then encrypts the actual messages.

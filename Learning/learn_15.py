act = input("Enter Word: ").lower()

synonyms = {
    "happy": "joyful, cheerful, content",
    "sad": "unhappy, sorrowful, gloomy",
    "fast": "quick, speedy, rapid",
    "slow": "leisurely, sluggish, unhurried",
    "strong": "powerful, sturdy, resilient",
    "weak": "frail, fragile, feeble",
    "smart": "intelligent, clever, bright",
    "dumb": "unintelligent, clueless, dim-witted",
    "big": "large, huge, massive",
    "small": "tiny, little, minuscule",
}

print("Synonyms: ", synonyms.get(act, "No synonyms found."))
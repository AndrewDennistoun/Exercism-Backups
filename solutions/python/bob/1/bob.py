def response(hey_bob):
    stripped_bob = hey_bob.strip()
    
    if stripped_bob == '':
        return "Fine. Be that way!"
    if stripped_bob[-1] == '?':
        if stripped_bob == stripped_bob.upper() and any(char.isalpha() for char in stripped_bob):
            return "Calm down, I know what I'm doing!"
        return "Sure."
    if stripped_bob == stripped_bob.upper() and any(char.isalpha() for char in stripped_bob):
        return "Whoa, chill out!"
    return "Whatever."
    
    
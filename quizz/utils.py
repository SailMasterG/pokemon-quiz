def get_rank(score_porcentage):
    ranks = [
        [100, "Pokémon Master", "Wow! You are a true Pokémon expert. Your knowledge is unparalleled!"],
        [75, "Gym Leader", "Almost perfect! You definitely have what it takes to be a Gym Leader."],
        [50, "Pokémon Trainer", "Not bad, but your Magikarp still needs a little more training."],
        [25, "Beginner", "Ouch! Well, at least you didn't faint on the first turn."],
        [0, "Rookie", "It seems you confused a Pokéball with a rock. Keep trying!"]
    ]

    for rank in ranks:
        if rank[0] <= score_porcentage:
            return {'title': rank[1], 'description': rank[2]}

    raise ValueError("Invalid score %s" % score_porcentage)
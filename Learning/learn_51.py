class Player:
    def __init__(self, user, score, level):
        self.user = user
        self.score = score
        self.level = level
    def __lt__(self, other):
        return self.score < other.score
    def __gt__(self, other):
        return self.score > other.score
    def __eq__(self, other):
        return self.score == other.score
    def __str__(self):
        return f"Player: {self.user}\nScore: {self.score}\nLevel: {self.level}"
    def level_up(self):
        self.level += 1
    def score_points(self, amount):
        self.score += amount
    def battle(self, opp):
        if self.level > opp.level:
            return self.user
        else:
            return opp.user
    def gain_exp(self):
        self.score += 10
    @staticmethod
    def sort_players(player, feild):
        return sorted(player, key=lambda p:getattr(p,feild))


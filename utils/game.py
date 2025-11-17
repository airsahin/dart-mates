class DartGame:
    def __init__(self):
        self.players = []
        self.scores = []
        self.current_player = 0
        self.winner = None
        self.starting_score = None

    def setup_game(self, players, start_score):
        self.players = players
        self.scores = [start_score] * len(players)
        self.current_player = 0
        self.winner = None
        self.starting_score = start_score

    def submit_throw(self, score):
        current_score = self.scores[self.current_player]
        new_score = current_score - score

        if new_score == 0:
            self.scores[self.current_player] = 0
            self.winner = self.players[self.current_player]
            return "win"
        elif new_score < 0:
            self.current_player = (self.current_player + 1) % len(self.players)
            return "bust"
        else:
            self.scores[self.current_player] = new_score
            self.current_player = (self.current_player + 1) % len(self.players)
            return "ok"

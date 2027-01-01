class Score_data:
    def __init__(self, player_name, player_score, time):
        self.player_name = player_name
        self.player_score = player_score
        self.time = time

    def to_dict(self):
        return {
            "player": self.player_name,
            "score": self.player_score,
            "time": self.time
        }

    def 
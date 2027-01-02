class player():
    def __init__(self):
        self.name = ""
        self.score = 0
        self.lives = 3
    def get_info(self):
        return {
            "name" : self.name,
            "score" : self.score
        }

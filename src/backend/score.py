import json


class Score_data:
    FILE = "score.json"

    def to_dict(self, each_score):
        return {
            "player": each_score["player_name"],
            "score": each_score["player_score"]
        }

    def load_score_file(self):
        try:
            with open(self.FILE, "r") as file:
                j_file = json.load(file)
        except Exception:
            return []
        return j_file

    def save_data(self, players):
        score_list = self.load_score_file()

        for player in players:
            each_score = {
                "player_name": player["name"],
                "player_score": player["score"]
            }

            score_list.append(self.to_dict(each_score))
            score_list = score_list[:10]
            score_list.sort(key=lambda x: x["score"], reverse=True)
        with open(self.FILE, "w") as file:
            json.dump(score_list, file, indent=4)

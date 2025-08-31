class BankAccount:
    def __init__(self, name, balance=0, acc_type = "Checking"):
        if acc_type in ["Checking", "Savings"]:
            self.name = name
            self.balance = balance
            self.__acc_type = acc_type
            history = []
            self._history = history
            self.__acc_num = BankAccount.generate_account_number(name)
        else:
            pass
    def __str__(self):
        return f"Account Number: {self.mask_account()}\nAccount Type: {self.__acc_type}\nBalance: {self.balance}"
    def deposit(self, amt):
        self.balance += amt
        self.log_trasaction(f"Deposited ${amt}")
    def withdraw(self, amt):
        if amt > self.balance:
            print("Broke")
        else:
            self.balance -= amt
            self.log_trasaction(f"Withdrew ${amt}")
    def transfer_to(self, other, amt):
        if amt < self.balance:
            self.balance -= amt
            other.balance += amt
            self.log_trasaction(f"Transfered ${amt} to {other.__acc_num}") 
        else:
            print("Insefient Funds")
    def __eq__(self, other):
        return self.balance == other.balance
    def __lt__(self, other):
        return self.balance < other.balance
    def is_overdrawn(self):
        return self.balance < 0
    def mask_account(self):
        return f"*****{self.__acc_num[-4:]}"
    def log_trasaction(self, mess):
        self._history.append(mess)
    def show_history(self):
        print("Transaction History:")
        if self.history:
            for entry in self.history:
                print("-", entry)
        else:
            print("- N/A")
    @staticmethod
    def generate_account_number(user):
        base = 0
        for char in user:
            base += ord(char)
            base *= 3  # amplify variation
        return str(base)[-10:].zfill(10)
    
class Player:
    def __init__(self, user, bankacc, score=0, level=0):
        self.user = user
        self.score = score
        self.level = level
        self.bankacc = bankacc
    def earn_points(self, amt):
        self.score += amt
    def level_up(self):
        self.level += 1
        print("Level Up!")
    def battle(self, opp):
        player_power = (self.score + self.level)*10
        opp_power = (opp.score + opp.level)*10
        if player_power > opp_power:
            return self.user
        elif player_power < opp_power:
            return opp.user
        else:
            return "No winner" 
    def deposit_reward(self, amt):
        self.bankacc.deposit(amt)
    def __str__(self):
        return f"User: {self.user}\nScore: {self.score}\nLevel: {self.level} \n{self.bankacc}"

class GameManager:
    def __init__(self):
        self.all_players = []
    def add_player(self, user,acc_num):
        self.all_players.append(user, acc_num)
    def get_player(self, user):
        return self.all_players[user]
    def transfer_between_players(self, from_u, to_u, amt):
        self.all_players[from_u].transfer_to(to_u, amt)
    def simulate_battle(self, user, opp):
        winner = self.battle(opp)
        if winner == self.all_players[user]:
            self.all_players[user].deposit_reward(100)
        elif winner == self.all_players[opp]:
            self.all_players[opp].deposit_reward(100)
        else:
              print(winner)         
    def show_leaderboard(self):
        sorted_player = sorted(self.all_players, key=lambda p: (p.user, p.acc_num), reverse=False)
        for i, player in enumerate(sorted_player, 1):
            print(f"{i}. {player.user} - Score: {player.score}, Level: {player.level}")

def run_sample_game():
    gm = GameManager()

    # Add sample players
    gm.add_player("Tyler",  BankAccount("Tyler"))
    gm.add_player("Jordan", BankAccount("Jordan"))
    gm.add_player("Sam",  BankAccount("Sam"))

    # Earn points and level up
    gm.get_player("Tyler").earn_points(120)
    gm.get_player("Tyler").level_up()

    gm.get_player("Jordan").earn_points(100)
    gm.get_player("Jordan").level_up()
    gm.get_player("Jordan").level_up()

    gm.get_player("Sam").earn_points(50)

    # Simulate battles
    gm.simulate_battle("Tyler", "Jordan")
    gm.simulate_battle("Sam", "Tyler")

    # Show leaderboard
    print("\n🏆 Final Leaderboard:")
    gm.show_leaderboard()

    # Show bank history for each player
    for player in gm.all_players:
        print(f"\n{player.user}'s Account History:")
        player.bankacc.show_history()

if __name__ == "__main__":
    run_sample_game()
"""
DICE ROLLING GAME WITH LEADERBOARD
Mini Project - Custom Sorting Algorithm A1
"""

import random
import time
import os
from datetime import datetime

class DiceRollingGame:
    def __init__(self):
        self.players = []
        self.scores = []
        self.match_history = []
        self.current_match_id = 1
        
    def clear_screen(self):
        """Clear console for better UI"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self, title):
        """Print game header with design"""
        print("=" * 60)
        print(f"🎲 {title} 🎲".center(58))
        print("=" * 60)
        print()
    
    def print_loading_animation(self, text, duration=1):
        """Simple loading animation"""
        for _ in range(3):
            print(f"{text}" + "." * (_ + 1), end="\r")
            time.sleep(0.3)
        print(" " * 30, end="\r")
    
    def dice_roll_animation(self):
        """Animated dice rolling"""
        dice_faces = ["⚀", "⚁", "⚂", "⚃", "⚄", "⚅"]
        for _ in range(3):
            print(f" Rolling... {random.choice(dice_faces)} ", end="\r")
            time.sleep(0.2)
    
    # ⚠️ EXACT ALGORITHM A1 - DO NOT MODIFY ⚠️
    def algorithm_A1(self, lst):
        """
        Pre: list ≠ ∅
        Custom sorting algorithm - O(n²) complexity
        """
        # Create a copy to avoid modifying original
        list_copy = lst.copy()
        
        for i in range(len(list_copy)):
            for j in range(len(list_copy)):
                if list_copy[i] < list_copy[j]:
                    # Swap elements
                    list_copy[i], list_copy[j] = list_copy[j], list_copy[i]
        return list_copy
    
    def save_scores(self):
        """Save player scores to file"""
        try:
            with open("players.txt", "w") as file:
                file.write("DICE GAME LEADERBOARD\n")
                file.write("=" * 40 + "\n")
                file.write(f"Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                file.write("=" * 40 + "\n\n")
                
                # Sort scores before saving
                sorted_data = self.get_sorted_leaderboard()
                
                for rank, (player, score) in enumerate(sorted_data, 1):
                    file.write(f"Rank {rank}: {player} - Score: {score}\n")
                    
                    # Add trophy emoji for top 3
                    if rank == 1:
                        file.write(f"  🏆 CHAMPION!\n")
                    elif rank == 2:
                        file.write(f"  🥈 Runner Up\n")
                    elif rank == 3:
                        file.write(f"  🥉 Second Runner Up\n")
                    
            print("\n✅ Scores saved successfully to players.txt!")
        except Exception as e:
            print(f"\n❌ Error saving scores: {e}")
    
    def save_match_history(self):
        """Save match history to file"""
        try:
            with open("match_history.txt", "w") as file:
                file.write("MATCH HISTORY\n")
                file.write("=" * 50 + "\n")
                
                for match in self.match_history:
                    file.write(f"\nMatch ID: {match['match_id']}\n")
                    file.write(f"Date: {match['date']}\n")
                    file.write(f"Time: {match['time']}\n")
                    file.write("Participants:\n")
                    
                    for i, (player, score) in enumerate(zip(match['players'], match['scores']), 1):
                        file.write(f"  {i}. {player}: {score}\n")
                    
                    # Find winner
                    max_score = max(match['scores'])
                    winner_index = match['scores'].index(max_score)
                    file.write(f"🏆 Winner: {match['players'][winner_index]} with {max_score} points!\n")
                    file.write("-" * 40 + "\n")
                    
            print("✅ Match history saved to match_history.txt!")
        except Exception as e:
            print(f"\n❌ Error saving match history: {e}")
    
    def load_previous_scores(self):
        """Load previous scores from file"""
        try:
            if os.path.exists("players.txt"):
                print("\n📂 Previous leaderboard found!")
                choice = input("Do you want to load previous scores? (y/n): ").lower()
                
                if choice == 'y':
                    with open("players.txt", "r") as file:
                        content = file.read()
                        print("\n" + content)
                    return True
            return False
        except Exception as e:
            print(f"❌ Error loading file: {e}")
            return False
    
    def add_player(self, name):
        """Add a new player"""
        self.players.append(name)
    
    def play_round(self):
        """Play a round of dice game for all players"""
        if not self.players:
            print("❌ No players added!")
            return False
        
        self.clear_screen()
        self.print_header("🎲 GAME ON! 🎲")
        
        print(f"Total Players: {len(self.players)}")
        print(f"Match #{self.current_match_id}")
        print("-" * 40)
        
        self.scores = []
        
        for player in self.players:
            print(f"\n🎮 {player.upper()}'s TURN 🎮")
            print("-" * 30)
            
            player_score = 0
            rolls = []
            
            for roll_num in range(1, 6):
                input(f"   Press Enter to roll dice #{roll_num}...")
                self.dice_roll_animation()
                roll_value = random.randint(1, 6)
                rolls.append(roll_value)
                player_score += roll_value
                
                # Show dice result
                dice_symbol = {1: "⚀", 2: "⚁", 3: "⚂", 4: "⚃", 5: "⚄", 6: "⚅"}[roll_value]
                print(f"   Rolled: {dice_symbol} {roll_value}")
                time.sleep(0.5)
            
            # Show player's total
            print(f"\n   📊 {player}'s Rolls: {rolls}")
            print(f"   🎯 TOTAL SCORE: {player_score}")
            
            self.scores.append(player_score)
            
            if player != self.players[-1]:
                input("\n   Press Enter for next player...")
        
        # Record match history
        match_record = {
            'match_id': self.current_match_id,
            'date': datetime.now().strftime('%Y-%m-%d'),
            'time': datetime.now().strftime('%H:%M:%S'),
            'players': self.players.copy(),
            'scores': self.scores.copy()
        }
        self.match_history.append(match_record)
        self.current_match_id += 1
        
        return True
    
    def get_sorted_leaderboard(self):
        """Get sorted leaderboard using Algorithm A1"""
        if not self.players or not self.scores:
            return []
        
        # Pair players with scores
        player_score_pairs = list(zip(self.players, self.scores))
        
        # Extract just scores for sorting
        scores_only = self.scores.copy()
        
        # Apply Algorithm A1 to sort scores in descending order
        sorted_scores = self.algorithm_A1(scores_only)
        sorted_scores.reverse()  # Reverse for descending order
        
        # Re-pair sorted scores with players
        sorted_pairs = []
        used_indices = []
        
        for score in sorted_scores:
            # Find original player for this score
            for i, (player, orig_score) in enumerate(player_score_pairs):
                if orig_score == score and i not in used_indices:
                    sorted_pairs.append((player, score))
                    used_indices.append(i)
                    break
        
        return sorted_pairs
    
    def display_leaderboard(self):
        """Display the leaderboard"""
        if not self.players or not self.scores:
            print("\n❌ No data to display!")
            return
        
        self.clear_screen()
        self.print_header("🏆 LEADERBOARD 🏆")
        
        sorted_data = self.get_sorted_leaderboard()
        
        print("\nRANK | PLAYER NAME          | SCORE")
        print("-" * 45)
        
        for rank, (player, score) in enumerate(sorted_data, 1):
            # Add medals for top 3
            medal = ""
            if rank == 1:
                medal = " 🏆"
            elif rank == 2:
                medal = " 🥈"
            elif rank == 3:
                medal = " 🥉"
            
            print(f"{rank:<4} | {player:<20} | {score:<5}{medal}")
        
        print("\n" + "=" * 60)
    
    def search_player(self):
        """Search for a player's rank"""
        if not self.players:
            print("\n❌ No players to search!")
            return
        
        search_name = input("\nEnter player name to search: ").lower()
        sorted_data = self.get_sorted_leaderboard()
        
        found = False
        for rank, (player, score) in enumerate(sorted_data, 1):
            if player.lower() == search_name:
                print(f"\n✅ Player Found!")
                print(f"   Name: {player}")
                print(f"   Rank: #{rank}")
                print(f"   Score: {score}")
                if rank == 1:
                    print("   🏆 CHAMPION!")
                found = True
                break
        
        if not found:
            print(f"\n❌ Player '{search_name}' not found!")
    
    def display_top_three(self):
        """Display top 3 players"""
        if not self.players:
            print("\n❌ No data to display!")
            return
        
        self.clear_screen()
        self.print_header("🏆 TOP 3 PLAYERS 🏆")
        
        sorted_data = self.get_sorted_leaderboard()
        
        podium = ["🥇 GOLD", "🥈 SILVER", "🥉 BRONZE"]
        
        for i in range(min(3, len(sorted_data))):
            player, score = sorted_data[i]
            print(f"\n{podium[i]}")
            print(f"   {player}")
            print(f"   Score: {score}")
            print()
    
    def main_menu(self):
        """Main game menu"""
        while True:
            self.clear_screen()
            self.print_header("🎲 DICE ROLLING GAME 🎲")
            
            print("1️⃣  Add Players")
            print("2️⃣  Play Game")
            print("3️⃣  Show Leaderboard")
            print("4️⃣  Top 3 Players")
            print("5️⃣  Search Player")
            print("6️⃣  View Match History")
            print("7️⃣  Save Data")
            print("8️⃣  Load Previous Scores")
            print("9️⃣  Exit")
            print("-" * 40)
            
            # Show current players
            if self.players:
                print(f"👥 Current Players: {', '.join(self.players)}")
            else:
                print("👥 No players added yet")
            
            choice = input("\n🎯 Enter your choice (1-9): ")
            
            if choice == '1':
                self.clear_screen()
                self.print_header("ADD PLAYERS")
                
                num_players = int(input("How many players? (1-6): "))
                num_players = min(max(num_players, 1), 6)
                
                self.players = []
                for i in range(num_players):
                    name = input(f"Enter Player {i+1} name: ").strip()
                    if name:
                        self.players.append(name)
                
                print(f"\n✅ Added {len(self.players)} players!")
                input("\nPress Enter to continue...")
            
            elif choice == '2':
                if self.play_round():
                    self.display_leaderboard()
                    input("\nPress Enter to continue...")
                else:
                    input("\nPress Enter to continue...")
            
            elif choice == '3':
                self.display_leaderboard()
                input("\nPress Enter to continue...")
            
            elif choice == '4':
                self.display_top_three()
                input("\nPress Enter to continue...")
            
            elif choice == '5':
                self.search_player()
                input("\nPress Enter to continue...")
            
            elif choice == '6':
                self.clear_screen()
                self.print_header("MATCH HISTORY")
                
                if self.match_history:
                    for match in self.match_history:
                        print(f"\nMatch #{match['match_id']} - {match['date']} {match['time']}")
                        for p, s in zip(match['players'], match['scores']):
                            print(f"  • {p}: {s}")
                else:
                    print("\n📭 No match history yet!")
                
                input("\nPress Enter to continue...")
            
            elif choice == '7':
                self.save_scores()
                self.save_match_history()
                input("\nPress Enter to continue...")
            
            elif choice == '8':
                self.load_previous_scores()
                input("\nPress Enter to continue...")
            
            elif choice == '9':
                print("\n👋 Thanks for playing! Goodbye!")
                # Auto-save on exit
                if self.players:
                    self.save_scores()
                    self.save_match_history()
                break
            
            else:
                print("\n❌ Invalid choice! Try again.")
                input("\nPress Enter to continue...")

def main():
    """Main function to run the game"""
    game = DiceRollingGame()
    
    # Welcome message
    game.clear_screen()
    print("🎲" * 30)
    print()
    print("   WELCOME TO DICE ROLLING GAME".center(50))
    print("   with Custom Sorting Algorithm".center(50))
    print()
    print("🎲" * 30)
    print("\nDeveloped for Mini Project")
    print("Using Algorithm A1 (O(n²) sorting)")
    print("\nPress Enter to start...")
    input()
    
    # Start the game
    game.main_menu()

if __name__ == "__main__":
    main()
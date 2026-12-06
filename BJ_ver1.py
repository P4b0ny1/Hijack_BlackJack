# %%
#1 block 
#imported functions/operators needed

import random
import os
import time
import winsound
import sys
import textwrap


# ANSI Color Codes -needed for the cards and characteristics
RED = "\033[91m"
GREEN = "\033[92m"
GOLD = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"

# store values
CARD_VALUES = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9,
    "10": 10, "J": 10, "Q": 10, "K": 10, "A": 11
}
SUITS = ["♥", "♦", "♠", "♣"]

#defining the deck with the 52 cards it has  
deck = [(rank, suit) for rank in CARD_VALUES.keys() for suit in SUITS]

game_state = {
    "player_name": "",
    "player_hand": [],
    "dealer_hand": [],
    "player_score": 0,
    "dealer_score": 0,
    "player_wins": 0,
    "dealer_wins": 0,
    "double_or_nothing_active": False,
    "sudden_death": False,
    "game_over": False
}
#needed a quit option, because otherwise the kernel timed out, when I wanted to stop the game, 
# and it restarted itself plus it!s kinda froze. This gives the option to quit at almost everz decision
#the player can make or has the option to execute a command.
def get_input(prompt):
    user_input = input(prompt).strip()
    if user_input.lower() in ["q", "quit", "exit", "esc"]:
        print(f"\n{GOLD}You slipped out the back door of the Hijack Tavern. Farewell, wanderer! Tank You for playing Hijack Blackjack{RESET}")
        sys.exit()
    return user_input



# %%
#2.block /texts for quotes
DEALER_WINS_QUOTES = [
    "Fun Fact: In 1601, Cervantes wrote about 'Veintiuna' in Novelas Ejemplares. Too bad you play like Sancho Panza after three jugs of cheap wine!",
    "Fun Fact: Early Spanish decks had 40 cards and no Queens. Just like your life—zero Queens for you tonight, wanderer.",
    "Fun Fact: The name 'Blackjack' comes from a 10-to-1 bonus for the Ace of Spades and a Black Jack. Your only bonus tonight is walking home alone.",
    "Fun Fact: In 17th-century Spain, the game was called 'Veintiuna'. Too bad you can't even count to twenty-one without taking your shoes off.",
    "Fun Fact: In Cervantes' 'Rinconete y Cortadillo', characters cheated at cards in Seville. Looking at your score, you couldn't even cheat properly.",
    "Fun Fact: French 'Vingt-et-Un' was played in the royal court of Louis XV. You wouldn't even be allowed to clean the royal stables.",
    "Fun Fact: Standard Blackjack uses up to 8 decks in casinos to stop card counters. Against you, one single deck is already overkill.",
    "Fun Fact: An Ace and a 10-value card is called a 'Natural'. Your failure tonight, however, is completely unnatural.",
    "Fun Fact: In Spanish decks, the four suits are Coins, Cups, Swords, and Clubs. I have the Swords, and you just got sliced!",
    "Fun Fact: Basic strategy reduces the house edge to less than 1%. Too bad your strategy is pure panic and bad decisions.",
    "Fun Fact: The first book on card counting, 'Beat the Dealer', came out in 1962. You clearly haven't read a book since kindergarten.",
    "Fun Fact: In early American gambling halls, players could only double down on 11. You couldn't even double down on your own shoe size.",
    "Fun Fact: Splitting Aces is a classic pro move. Splitting Dulcinea from me, however, is impossible!",
    "Fun Fact: Insurance bets in Blackjack are mathematically a sucker's bet. Just like betting on yourself tonight!",
    "Fun Fact: Spanish playing cards are called 'Naipes'. Even a blindfolded donkey could play Naipes better than you.",
    "Fun Fact: Cervantes lost the use of his left hand at the Battle of Lepanto. I could beat you with both hands tied behind my armor!",
    "Fun Fact: A 'Push' happens when both hands tie. The only push you're getting tonight is out the tavern door!",
    "Fun Fact: In 19th-century saloons, dealers used a 'shoe' to hold cards. That's the same shoe I'm going to kick you out with!",
    "Fun Fact: The mathematical probability of busting on 16 is 62%. The probability of you winning Dulcinea is 0%.",
    "Fun Fact: Card sharps used to mark cards with their thumbnails. You don't need marked cards to lose this badly.",
    "Fun Fact: Napoleon loved playing Twenty-One on Saint Helena. At least he conquered Europe before losing; what have you conquered?",
    "Fun Fact: In Spanish, 'caballo' means Knight and replaces the Queen in traditional decks. A true knight always wins!",
    "Fun Fact: The house always has an edge because the player must act first. Even if I went first, your luck is tragic.",
    "Fun Fact: Early rules allowed only the dealer to double down. Today, I'm doubling down on humiliating you!",
    "Fun Fact: Don Quixote was published in two parts, in 1605 and 1615. Both parts are shorter than the list of your mistakes.",
    "Fun Fact: A 'Stiff' hand is any total between 12 and 16. Your brain goes completely stiff every time you have to hit!",
    "Fun Fact: Professional teams like the MIT Blackjack Team won millions. You couldn't even win a free cup of tap water.",
    "Fun Fact: In old Spain, gambling was sometimes banned by royal decree. Watching you play should also be illegal.",
    "Fun Fact: The Joker was invented in America for Euchre, not Blackjack. Yet somehow, the biggest joker is sitting right across from me!",
    "Fun Fact: Dulcinea del Toboso inspires my chivalry. Looking at your face inspires me to deal another winning hand!"
]


PLAYER_WINS_QUOTES = [
    "Fun Fact: In 'Rinconete y Cortadillo', Seville's thieves were masters of sleight of hand. I am watching your sleeves, you sneaky wanderer!",
    "Fun Fact: Mathematician Edward Thorp invented card counting in 1962. You clearly can't count past ten, so this was pure luck!",
    "Fun Fact: Even a broken clock is right twice a day. Don't let one lucky hand inflate that peasant ego of yours!",
    "Fun Fact: In 17th-century Spain, cheating at 'Veintiuna' could land you in the royal galleys. Watch yourself!",
    "Fun Fact: Spanish decks had no Queens, only Knights. Enjoy your tiny victory, because Dulcinea still prefers real royalty!",
    "Fun Fact: The odds of getting a natural Blackjack are roughly 4.8%. Enjoy your statistical anomaly, amateur!",
    "Fun Fact: Cervantes wrote Don Quixote while imprisoned. I'd rather go back to prison than watch you get lucky again!",
    "Fun Fact: Early Blackjack tables offered a 10-to-1 payout for specific black Jacks. You get zero coins from me, only my wrath!",
    "Fun Fact: Variance in card games allows even fools to win occasionally. Enjoy the variance while it lasts!",
    "Fun Fact: In France, 'Vingt-et-Un' means Twenty-One. In my tavern, your luck means pure witchcraft!",
    "Fun Fact: Some 19th-century gamblers hid aces up their boots. Take off your boots right now, wanderer!",
    "Fun Fact: Continuous shuffling machines were invented to stop card counters. Next round I'm shuffling with my sword!",
    "Fun Fact: A 'Charlie' rule gives an automatic win for drawing 5 cards without busting. You barely survived drawing one!",
    "Fun Fact: In old Castile, taverns closed at sundown to stop drunken brawls. Keep winning and I'll start one myself!",
    "Fun Fact: Probability theory was born from gambling puzzles in the 1600s. You are a living puzzle of terrible luck!",
    "Fun Fact: The dealer must stand on 17 in most casinos. If I didn't have honor, I would have crushed you!",
    "Fun Fact: Sancho Panza always warned me about treacherous travelers. I should have listened to my squire!",
    "Fun Fact: Early European playing cards were hand-painted and super expensive. This deck is wasted on a peasant like you!",
    "Fun Fact: In Spanish folklore, luck is called 'Fortuna'. Lady Fortuna must be blindfolded tonight!",
    "Fun Fact: Card counting isn't illegal, just frowned upon. Being this lucky against a knight, however, is treason!",
    "Fun Fact: The first legal casinos in Nevada opened in 1931. Even in Vegas, they would throw you out for this nonsense!",
    "Fun Fact: A deck of 52 cards has 80 undecillion possible shuffles. And somehow this ridiculous shuffle favored you!",
    "Fun Fact: Knights of La Mancha never surrender! You won a battle, wanderer, not the war for Dulcinea!",
    "Fun Fact: In Spain, the Ace of Coins (As de Oros) is the most famous card. Too bad you have zero gold to your name!",
    "Fun Fact: Surrendering is an option in modern Blackjack. A coward like you should have used it earlier!",
    "Fun Fact: Windmills in La Mancha were brand new technology in Cervantes' time. Still less confusing than your playstyle!",
    "Fun Fact: Many gamblers believe in lucky charms. Did you bring a dead frog in your pocket tonight?!",
    "Fun Fact: The term 'bust' comes from bursting over the limit. Don't worry, your bubble will burst next round!",
    "Fun Fact: Dulcinea hasn't even looked at you yet! She only has eyes for a true champion!",
    "Fun Fact: Enjoy this fleeting triumph. In the next hand, chivalry and mathematics will destroy you!"
]



# %%
#3. gamelogic

def calculate_score(hand):
    return sum(CARD_VALUES[card[0]] for card in hand)


def print_wrapped(text, color=RESET):
    print(f"{color}{textwrap.fill(text, width=60)}{RESET}")

def ask_sancho():
    p_score = game_state["player_score"]
    d_upcard = CARD_VALUES[game_state["dealer_hand"][0][0]]
    print(f"\n{GOLD}[Sancho Panza whispers]: ", end="")
    if p_score <= 11:
        print(f"{game_state['player_name']}, you can't bust! Definitely HIT!{RESET}")
    elif 12 <= p_score <= 16 and d_upcard >= 7:
        print(f"Don Quixote shows a strong card. Risky, but HIT!{RESET}")
    elif 12 <= p_score <= 16 and d_upcard <= 6:
        print(f"My friend has a weak card. Let him hit a windmill—STAND!{RESET}")
    else:
        print(f"You've got a great hand, {game_state['player_name']}. Don't push your luck—STAND!{RESET}")
    print(f"{GREEN}[Don Quixote]: \"Stop whispering with that fat squire, coward! Make your move!\"{RESET}")


# %%
#4. block  screen and cards,everything that draws, more or less

from IPython.display import clear_output

def clear_screen():
    clear_output(wait=True)

def print_wrapped(text, color=RESET):
    print(f"{color}{textwrap.fill(text, width=60)}{RESET}")

def print_banner():
    print(f"{GOLD}╔══════════════════════════════════════════════════════════╗{RESET}")
    print(f"{GOLD}║  {CYAN}♠ {RED}♥{GOLD}          HIJACK BLACKJACK:                     {RED}♦ {CYAN}♣{GOLD}  ║{RESET}")
    print(f"{GOLD}║             ~ LOVE IS AT STAKES ~                        ║{RESET}")
    print(f"{GOLD}║              [ Duel for Dulcinea ]                       ║{RESET}")
    print(f"{GOLD}╠══════════════════════════════════════════════════════════╣{RESET}")
    print(f"{GOLD}║  A game developed by Gemini and Aljas Panda  v1.0        ║{RESET}")
    print(f"{GOLD}╚══════════════════════════════════════════════════════════╝{RESET}\n")

def render_cards(hand):
    lines = ["", "", "", "", ""]
    for rank, suit in hand:
        color = RED if suit in ["♥", "♦"] else CYAN
        lines[0] += f"{color}┌─────┐{RESET} "
        lines[1] += f"{color}│{rank.ljust(2)}   │{RESET} "
        lines[2] += f"{color}│  {suit}  │{RESET} "
        lines[3] += f"{color}│   {rank.rjust(2)}│{RESET} "
        lines[4] += f"{color}└─────┘{RESET} "
    for line in lines:
        print(line)

def display_table(hide_dealer=True):
    clear_screen()
    print_banner()
    p_hearts = f"{RED}{'♥ ' * game_state['player_wins']}{RESET}" if game_state['player_wins'] > 0 else "None"
    d_hearts = f"{GREEN}{'♥ ' * game_state['dealer_wins']}{RESET}" if game_state['dealer_wins'] > 0 else "None"
    
    if game_state["sudden_death"]:
        print(f"{RED}🔥 FINAL ROUND: ALL OR NOTHING FOR DULCINEA! 🔥{RESET}")
    elif game_state["double_or_nothing_active"]:
        print(f"{GOLD}⚡ DOUBLE OR NOTHING ROUND! (Win = Victory | Lose = 1-1 Tie!) ⚡{RESET}")
    else:
        print(f"DUEL SCORE (First to 2) -> {game_state['player_name']}: {p_hearts} | Don Quixote: {d_hearts}")
    print("-" * 60)

    # Compact Dealer Hand 
    if hide_dealer:
        first_card = f"{game_state['dealer_hand'][0][0]}{game_state['dealer_hand'][0][1]}"
        vis_score = CARD_VALUES[game_state['dealer_hand'][0][0]]
        print(f"{GREEN}Don Quixote's Hand:{RESET} [ {first_card} ] [ ? ]  |  Visible Score: {vis_score} + ?")
    else:
        cards_str = " ".join([f"[ {r}{s} ]" for r, s in game_state["dealer_hand"]])
        print(f"{GREEN}Don Quixote's Hand:{RESET} {cards_str}  |  Dealer Score: {game_state['dealer_score']}")
    print("-" * 60)

    # Full Colored ASCII Art for Player's Hand!
    print(f"{CYAN}{game_state['player_name']}'s Hand:{RESET}")
    render_cards(game_state["player_hand"])
    print(f"Your Current Score: {GOLD}{game_state['player_score']}{RESET}")
    print("-" * 60)




# %%
#5. block ,the gameplay itself
def play_game():
    print_banner()
    print_wrapped("You push open the creaky doors of the Hijack Tavern. Across the smoky room sits Lady Dulcinea, the fairest maiden in all of Spain. As you walk toward her table, a crazy old knight in rusty armor blocks your path...", CYAN)
    
    name = get_input("\nWhat is your name, wanderer? ").strip().title()
    game_state["player_name"] = name if name else "Wanderer"
    
    print()
    print_wrapped(f'Don Quixote: "Halt, {game_state["player_name"]}! I am Don Quixote de la Blackjack! I saw the way you looked at my fair Lady Dulcinea. If you want a chance to win her heart, you must beat me at cards!"', GREEN)
    while True:
        played_before = get_input("\nHave you ever played before for Dulcinea's hand?  [Y] (Skip tutorial) or [N] (Show tutorial), or [Q]uit the game,: ").strip().lower()
        if played_before in ["n", "no"]:
            print(f"\n{GOLD}--- HOW TO PLAY ---{RESET}")
            print_wrapped("1. Try to get closer  to 21 than Don Quixote, without going over (Bust).", RESET)
            print_wrapped("2. Number cards = face value | J, Q, K = 10 | Ace = 11.", RESET)
            print_wrapped("3. Press [H] to Hit, [S] to Stand, or [A] to Ask Sancho for advice.", RESET)
            print_wrapped("4. Win 2 rounds (hearts) to claim Lady Dulcinea's heart!", RESET)
            print_wrapped("5. If you lead 2-0, Don Quixote may beg for 'Double or Nothing'—if he wins, it ties 1-1!", GOLD)
            print_wrapped("6. At 1-1, it's SUDDEN DEATH: All or Nothing for Dulcinea!", RED)
            print_wrapped("7. Win or lose, you can always sneak back in for a rematch (or walk away)!", CYAN)
            print_wrapped("8. Press [Q] at any prompt, to quit the game and give up Dulcinea's hand, Bastardinho!", GOLD)
            get_input("\nGot it? Press [ENTER] to step up to the table, or press [Q] to quit the game")
            break
        elif played_before in ["y", "yes"]:
            print(f"\n{CYAN}Skip the boring part? Fair enough. Let me shuffle the deck...{RESET}")
            time.sleep(3)
            break
        else:
            print(f"{RED}Invalid input! Please type Y or N.{RESET}")


    while True:
        game_state["player_wins"] = 0
        game_state["dealer_wins"] = 0
        game_state["double_or_nothing_active"] = False
        game_state["sudden_death"] = False
        game_state["game_over"] = False

        while not game_state["game_over"]:
            current_deck = deck.copy()
            random.shuffle(current_deck)
            game_state["player_hand"] = [current_deck.pop(), current_deck.pop()]
            game_state["dealer_hand"] = [current_deck.pop(), current_deck.pop()]
            game_state["player_score"] = calculate_score(game_state["player_hand"])
            game_state["dealer_score"] = calculate_score(game_state["dealer_hand"])

            player_busted = False
            while True:
                display_table(hide_dealer=True)
                if game_state["player_score"] > 21:
                    player_busted = True
                    break
                elif game_state["player_score"] == 21:
                    print(f"{GOLD}21, You won! Don Quixote drops his jaw on the floor with his cards!{RESET}")
                    winsound.Beep(1000, 150)
                    time.sleep(1.2)
                    break

                choice = get_input("The knight is waiting for Your next move -> [H]it, [S]tand,  [A]sk Sancho, or [Q]uit the game: ").strip().lower()
                if choice in ["h", "hit"]:
                    winsound.Beep(600, 80)  # Card draw beep!
                    game_state["player_hand"].append(current_deck.pop())
                    game_state["player_score"] = calculate_score(game_state["player_hand"])
                elif choice in ["s", "stand"]:
                    break
                elif choice in ["a", "ask", "sancho"]:
                    ask_sancho()
                    get_input("Press [ENTER] to continue, or [Q] to quit")
                else:
                    print(f"{RED}Invalid input! Type H, S, or A.{RESET}")
                    time.sleep(1)

            dealer_busted = False
            #when player won with 21 the dealer's round is getting to be skipped, 
            # otherwise have to wait for his deal,and it can be a draw too,which doesn"t make a sense
            if not player_busted and game_state["player_score"] != 21:
                display_table(hide_dealer=False)
                print(f"{GREEN}Don Quixote reveals his cards...{RESET}")
                time.sleep(1)
                while game_state["dealer_score"] < 17:
                    print(f"{GREEN}Don Quixote draws a card...{RESET}")
                    winsound.Beep(500, 80)
                    time.sleep(0.8)
                    game_state["dealer_hand"].append(current_deck.pop())
                    game_state["dealer_score"] = calculate_score(game_state["dealer_hand"])
                    display_table(hide_dealer=False)
                if game_state["dealer_score"] > 21:
                    dealer_busted = True

            display_table(hide_dealer=False)
            round_winner = "tie"
            if player_busted:
                print(f"{RED}BUST! You went over 21! Don Quixote wins this round!{RESET}\n")
                winsound.Beep(300, 300)  # Lose beep!
                round_winner = "dealer"
                print_wrapped(f'Don Quixote: "{random.choice(DEALER_WINS_QUOTES)}"', GREEN)
            elif dealer_busted:
                print_wrapped("DON QUIXOTE MISTOOK THE ACE FOR A GIANT WINDMILL AND CHARGED INTO IT! (DEALER BUSTS!)", GOLD)
                winsound.Beep(800, 150); winsound.Beep(1000, 250)  # Win fanfare!
                print()
                round_winner = "player"
                print_wrapped(f'Don Quixote: "{random.choice(PLAYER_WINS_QUOTES)}"', GREEN)
            elif game_state["player_score"] > game_state["dealer_score"]:
                print(f"{GOLD}YOU WIN THIS ROUND! ({game_state['player_score']} vs {game_state['dealer_score']}){RESET}\n")
                winsound.Beep(800, 150); winsound.Beep(1000, 250)  # Win fanfare!
                round_winner = "player"
                print_wrapped(f'Don Quixote: "{random.choice(PLAYER_WINS_QUOTES)}"', GREEN)
            elif game_state["dealer_score"] > game_state["player_score"]:
                print(f"{RED}DON QUIXOTE WINS THIS ROUND! ({game_state['dealer_score']} vs {game_state['player_score']}){RESET}\n")
                winsound.Beep(300, 300)  # Lose beep!
                round_winner = "dealer"
                print_wrapped(f'Don Quixote: "{random.choice(DEALER_WINS_QUOTES)}"', GREEN)
            else:
                print(f"{CYAN}IT'S A PUSH (TIE)! No hearts lost or gained. Replay the hand!{RESET}")
                winsound.Beep(550, 150)

            if game_state["double_or_nothing_active"]:
                if round_winner == "player":
                    print()
                    print_wrapped("🏆 UNBELIEVABLE! You won the Double or Nothing! Dulcinea is yours forever! She gives You a kiss on Your cheek as a reward! 🏆", GOLD)
                    winsound.Beep(800, 150); winsound.Beep(1000, 150); winsound.Beep(1200, 350)
                    game_state["game_over"] = True
                elif round_winner == "dealer":
                    print()
                    print_wrapped(f"DON QUIXOTE WON THE DOUBLE OR NOTHING! The score is tied: 1-1, and he looks fiercer than ever! LOVE IS AT STAKES, {game_state['player_name']}! ", RED)
                    winsound.Beep(300, 400)
                    game_state["player_wins"] = 1
                    game_state["dealer_wins"] = 1
                    game_state["double_or_nothing_active"] = False
                    game_state["sudden_death"] = True
            else:
                if round_winner == "player":
                    game_state["player_wins"] += 1
                elif round_winner == "dealer":
                    game_state["dealer_wins"] += 1

                if game_state["player_wins"] == 2 and game_state["dealer_wins"] == 0 and not game_state["sudden_death"]:
                    print()
                    print_wrapped("You won Dulcinea's heart two times aready! Your fair maiden  is ready to leave with you now, if You want!", GOLD)
                    print_wrapped(f"Don Quixote falls to his knees: \"WAIT, {game_state['player_name']}! One more hand! Double or nothing! If I win, it is 1-1 and we play a final sudden-death round for Lady Dulcinea de la Vega's honor!\"", GREEN)
                    while True:
                        accept = get_input("\nAccept 'Double or Nothing'? [Y/N], Or [Q]uit the game: ").strip().lower()
                        if accept in ["y", "yes"]:
                            print(f"\n{GOLD}Brave fool! The stakes are doubled!{RESET}")
                            game_state["double_or_nothing_active"] = True
                            break
                        elif accept in ["n", "no"]:
                            print()
                            print_wrapped("🏆 VICTORY! You take Lady Dulcinea by the hand and leave Don Quixote crying under the table! 🏆", GOLD)
                            winsound.Beep(800, 150); winsound.Beep(1000, 150); winsound.Beep(1200, 350)
                            game_state["game_over"] = True
                            break
                        else:
                            print("Please type Y or N.")
                elif game_state["player_wins"] >= 2:
                    print()
                    print_wrapped(f"🏆 CONGRATULATIONS, {game_state['player_name'].upper()}! YOU DEFEATED DON QUIXOTE AND WON DULCINEA'S HEART! 🏆", GOLD)
                    winsound.Beep(800, 150); winsound.Beep(1000, 150); winsound.Beep(1200, 350)
                    game_state["game_over"] = True
                elif game_state["dealer_wins"] >= 2:
                    print()
                    print_wrapped("💔 GAME OVER! Don Quixote keeps Dulcinea, and you get kicked out of the tavern! Now You are poor AND single! 💔", RED)
                    winsound.Beep(350, 200); winsound.Beep(250, 400)
                    game_state["game_over"] = True

            if not game_state["game_over"]:
                get_input("\nPress [ENTER] for the next round, or [Q] to go for a beer: ")

        #2 different ending implemented, depending on how the game ended.
        if game_state["player_wins"] >= 2 or (game_state["double_or_nothing_active"] and round_winner == "player"):
            print(f"\n{GOLD}🏆 You ride off into the Spanish sunset with Lady Dulcinea. THE END! 🏆  Thank You for playing Hijack Blackjack{RESET}")
            break
        else:
            again = get_input("\n💔 You're outside in the dirt... Sneak back into the tavern for a rematch? [Y/N]: ").strip().lower()
            if again not in ["y", "yes"]:
                print(f"\n{GOLD}Wise choice. You head to another tavern for a cold beer. Safe travels, {game_state['player_name']}! \nThank You for playing Hijack Blackjack{RESET}")
                break

if __name__ == "__main__":
    try:
        play_game()
    except (KeyboardInterrupt, SystemExit):
        pass




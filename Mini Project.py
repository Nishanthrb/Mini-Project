import random

# Step 1: Create a deck (1-52 representing cards)
deck = list(range(1, 53))

# Step 2: Shuffle the deck
random.shuffle(deck)

# Step 3: Deal 5 cards to each player
player1 = deck[:5]
player2 = deck[5:10]

# Step 4: Find the highest card for each player
p1_max = max(player1)
p2_max = max(player2)

# Step 5: Determine the winner
if p1_max > p2_max:
    winner = "Player 1"
else:
    winner = "Player 2"

# Display results
print(f"Player 1 cards: {player1}, highest: {p1_max}")
print(f"Player 2 cards: {player2}, highest: {p2_max}")
print(f"Winner: {winner}")


# Midnight pantry rescue recipe card, 600-950 characters.
import os

ENTRY = """MIDNIGHT PANTRY RESCUE: CRISPY CHICKPEA & EGG SKILLET (serves 1, 12 min)
You need: 1 can chickpeas (240g drained), 2 eggs, 1 tbsp oil, 1 tsp smoked paprika, 1/2 tsp cumin, 1/2 tsp salt, 1 garlic clove or 1/4 tsp powder, 2 tbsp grated cheese or yogurt, hot sauce, 1 slice toast.
Ratio: 120g chickpeas : 1 egg : 1/2 tbsp oil per portion.
1) Heat oil in a small pan on medium-high. Add chickpeas in one layer; leave 4 min until crisp underneath.
2) Stir in paprika, cumin, salt, garlic; cook 1 min until fragrant.
3) Crack eggs on top, cover, cook 3-4 min until whites set, yolks still runny.
4) Shower with cheese/yogurt and hot sauce. Eat straight from the pan with toast for yolk duty.
Pro tip: dry chickpeas on a towel first — surface water is the enemy of crisp, and crisp is the whole point at midnight."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

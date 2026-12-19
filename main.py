import os

ENTRY = """Crispy Chili-Crisp Egg Rice (1 pan, 9 minutes, serves 1)
You need: 250g cold cooked rice, 2 eggs, 1 tbsp chili crisp plus 1 tsp of its oil, 2 tsp soy sauce, 1 tsp sugar, 80g frozen peas, 2 spring onions sliced, 1 tsp rice vinegar.
1. Whisk eggs with sugar and 1 tsp soy. Heat chili oil in a nonstick pan on medium-high until shimmering.
2. Press rice into one thin, even layer. Do not stir for 3 minutes; listen for a faint crackle as a golden crust forms underneath.
3. Scatter peas over rice, drizzle on remaining soy and half the vinegar. Fold once; cook 1 minute.
4. Push rice to one side, pour in eggs, scramble 30 seconds, then fold through while still glossy.
5. Off the heat, spoon chili crisp over the top, add spring onions and the last vinegar drops.
Pro tip: cold, dry rice left untouched crisps; warm fresh rice steams. Vinegar added last cuts the fat without cooking off."""

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)

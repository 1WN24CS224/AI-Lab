facts = set()

n = int(input("Enter number of facts: "))

for i in range(n):
    fact = input("Enter fact: ").strip()
    facts.add(fact)

query = input("Enter query: ").strip()


rules = [
    (["Missile(M1)"], "Weapon(M1)"),

    (["American(Robert)",
      "Weapon(M1)",
      "Sells(Robert,M1,CountryA)",
      "Enemy(CountryA,America)"],
     "Criminal(Robert)")
]


while True:
    new = set()

    for premises, conclusion in rules:
        if all(p in facts for p in premises):
            if conclusion not in facts:
                new.add(conclusion)
                print("New fact derived:", conclusion)

    if not new:
        break

    facts.update(new)


print("\nFinal Knowledge Base:")
for fact in sorted(facts):
    print(fact)


if query.startswith("Not "):
    positive_query = query[4:].strip()
    result = positive_query not in facts
else:
    result = query in facts

if result:
    print("\nQuery is TRUE")
else:
    print("\nQuery is FALSE")
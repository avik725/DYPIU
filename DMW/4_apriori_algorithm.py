import pandas as pd

from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori
from mlxtend.frequent_patterns import association_rules

# Step 1: Create transactions
transactions = [
    ['Milk', 'Bread', 'Butter'],
    ['Bread', 'Butter'],
    ['Milk', 'Bread'],
    ['Milk', 'Bread', 'Butter', 'Eggs'],
    ['Bread', 'Eggs'],
    ['Milk', 'Butter'],
    ['Milk', 'Bread', 'Butter'],
    ['Bread', 'Butter', 'Eggs'],
    ['Milk', 'Bread', 'Eggs'],
    ['Milk', 'Bread', 'Butter'],
]

# transactions = [
#     ['Mobile', 'Cover', 'Screen_Guard'],
#     ['Mobile', 'Earphones'],
#     ['Mobile', 'Cover', 'Charger'],
#     ['Cover', 'Screen_Guard', 'Charger'],
#     ['Mobile', 'Cover', 'Earphones'],
#     ['Mobile', 'Charger', 'Screen_Guard'],
#     ['Mobile', 'Cover', 'Charger'],
#     ['Earphones', 'Screen_Guard'],
#     ['Mobile', 'Cover', 'Screen_Guard'],
#     ['Mobile', 'Earphones', 'Charger'],
# ]


# Step 2: Convert transactions into Boolean format
te = TransactionEncoder()

te_array = te.fit(transactions).transform(transactions)

df = pd.DataFrame(
    te_array,
    columns=te.columns_
)

print("Transaction Dataset:")
print(df)



# Step 3: Apply Apriori
frequent_itemsets = apriori(
    df,
    min_support=0.4,
    use_colnames=True
)

print("\nFrequent Itemsets:")
print(frequent_itemsets)

# Step 4: Generate association rules
rules = association_rules(
    frequent_itemsets,
    metric="confidence",
    min_threshold=0.6
)

print("\nAssociation Rules:")
print(rules[
    ['antecedents',
     'consequents',
     'support',
     'confidence',
     'lift']
])

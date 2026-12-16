import pandas as pd
import streamlit as st

# data in the basket
evos = pd.read_csv("evolutions_display.csv")
evos = evos.drop(columns=["update"])
passives = pd.read_csv("passive_evolutions.csv")
passives = passives.drop(columns=["update"])
recipes = pd.read_csv("evolutions.csv")
ing_cols = ["ingredient_1", "ingredient_2", "ingredient_3", "ingredient_4"]
all_balls = sorted(recipes[ing_cols].stack().dropna().unique())
passive_recipes = pd.read_csv("passive_recipes.csv")
all_passives = sorted(passive_recipes[ing_cols].stack().dropna().unique())


# balls to the wall
st.title("BALL X PIT Balls X Evolutions")
held = st.selectbox("Pick a ball:", all_balls)
has_it = (recipes[ing_cols].isin([held]).any(axis=1))

#out here trying to function 
def other_balls(row, held):
    balls = row.dropna().tolist()
    balls.remove(held)
    return "  +  ".join(balls)

rows = recipes[has_it] 
results = pd.DataFrame({
    "you have": held,
    "add": rows[ing_cols].apply(other_balls, axis=1, held=held),
    "makes": rows["evolution"],
})
st.dataframe(results, hide_index=True)

# skilllssssssssss
held_passive = st.selectbox("Pick a held passive:", all_passives)
has_passive = passive_recipes[ing_cols].isin([held_passive]).any(axis=1)
p_rows = passive_recipes[has_passive]
p_results = pd.DataFrame({
    "you have": held_passive,
    "add": p_rows[ing_cols].apply(other_balls, axis=1, held=held_passive),
    "makes": p_rows["evolution"],
})
st.dataframe(p_results, hide_index=True)

# more generally, show all evolutions
chosen = st.selectbox("Pick an evolution to see its inputs:", evos["evolution"])
st.dataframe(evos[evos["evolution"] == chosen], hide_index=True)
with st.expander("See all evolution recipes"):
    st.dataframe(evos, hide_index=True)
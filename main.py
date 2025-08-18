#%%
import pandas as pd

FILEPATH = r'SuperstoreDataset.csv'

df = pd.read_csv(FILEPATH, encoding="ISO-8859-1")

# %%

df.info()
# %%

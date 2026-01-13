import pandas as pd

input_path = "/Users/juliancharlankelly/Downloads/cms_crosswalk_placeholder_to_finalCPT.csv"
output_path = "sample_data/cpt_costs.csv"

df = df[['Final CPT Code']]
df.columns = ['cpt_code']
df = df.dropna()

df.to_csv(output_path, index=False)

print("CSV created:", output_path)
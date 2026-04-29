import pandas as pd

df = pd.read_csv("filmes.csv")
df = df.head(380)

df = df[[
    "title",
    "budget",
    "revenue",
    "vote_average",
    "popularity",
    "runtime",
    "original_language"
]]

df = df.dropna()
df = df.drop_duplicates(subset=["title"])
df = df[(df["budget"] >= 0) & (df["revenue"] >= 0)]
df["budget"] = df["budget"].astype(int)
df["revenue"] = df["revenue"].astype(int)
df["runtime"] = df["runtime"].astype(float)
df["vote_average"] = df["vote_average"].astype(float)
df["popularity"] = df["popularity"].astype(float)

def format_text(texto):
    texto = (
        str(texto)
        .lower()
        .replace(" ", "_")
        .replace(":", "")
        .replace("'", "")
        .replace(",", "")
        .replace("&", "and")
        .replace("-", "_")
        .replace(".", "")
    )
    
    if texto[0].isdigit():
        texto = "f_" + texto
        
    return texto

with open("filmes.pl", "w", encoding="utf-8") as f:
    for _, row in df.iterrows():
        linha = f"filme({format_text(row['title'])}, {row['budget']}, {row['revenue']}, {row['vote_average']}, {row['popularity']}, {row['runtime']}, {format_text(row['original_language'])}).\n"
        f.write(linha)
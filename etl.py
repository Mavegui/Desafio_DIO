import pandas as pd

df = pd.read_csv('notas_alunos.csv')
df1 = pd.read_csv('feedbacks.csv')

def select_feedback(media, df1):
    for _, row in df1.iterrows():
        if row['nota_min'] <= media <= row['nota_max']:
            return row['feedback']
    return "Feedback indisponível."
    
df['feedback'] = df['media'].apply(lambda m: select_feedback(m, df1))
 
df.to_csv('notas_alunos_finalizado.csv', index=False)

print(df)

import pandas as pd

df = pd.read_csv("Observation.csv")

df.info()

#Finding True Positives, True Negative, False Positive & False Negative:
count_TP = ((df['Actual Quality'] == 'OK') & (df['Predicted Quality'] == 'OK')).sum()
count_TN = ((df['Actual Quality'] == 'NOK') & (df['Predicted Quality'] == 'NOK')).sum()
count_FP = ((df['Actual Quality'] == 'NOK') & (df['Predicted Quality'] == 'OK')).sum()
count_FN = ((df['Actual Quality'] == 'OK') & (df['Predicted Quality'] == 'NOK')).sum()

#Computing Accuracy:
Accuracy = (count_TP + count_TN)/(count_TP + count_TN + count_FN + count_FP)

#Computing Precission:
Precission = count_TP/(count_TP + count_FP)

#Computing Recall:
Recall = count_TP/(count_TP + count_FN)

#Computing F1-Score:
F1_Score = (2*Precission*Recall)/(Precission + Recall)

print(f"\nTP = {count_TP} \nTN = {count_TN} \nFP = {count_FP} \nFN = {count_FN}")
print(f"\nAccuracy = {Accuracy:.3f} \nPrecission = {Precission:.3f} \nRecall = {Recall:.3f} \nF1-Score = {F1_Score:.3f}" )

cm = pd.crosstab(
    df['Actual Quality'],
    df['Predicted Quality'],
    rownames=['Actual'],
    colnames=['Predicted']
)

# Optional: Reorder rows and columns so 'OK' appears first (top-left)
cm = cm.reindex(index=['OK', 'NOK'], columns=['OK', 'NOK'], fill_value=0)

print("\nConfussion Matrix:\n", cm)
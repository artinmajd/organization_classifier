import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

# ==== Configuration section ====
csv_file = "/Users/artinmajd/PycharmProjects/org_classification_crewai/output/NY/Name/Name_NY_Validation_direct.csv"
label_column = "label" #"Immigration-Oriented (Yes/No)"
prediction_column = "prediction label"
output_metrics_path = "metrics_results.csv"
false_preds_path = "false_predictions_temp.csv"
# ===============================

# Load dataset
df = pd.read_csv(csv_file)
# Normalize labels if they are in Yes/No format
# if label_column == "Label" and label_column in df.columns:
#     df[label_column] = (
#         df[label_column]
#         .astype(str)
#         .str.strip()
#         .str.lower()
#         .map({"yes": 1, "no": 0})
#     )
#     df[label_column] = pd.to_numeric(df[label_column], errors="coerce")

if prediction_column in df.columns:
    df[prediction_column] = pd.to_numeric(df[prediction_column], errors="coerce")
# Drop rows with missing values
df = df.dropna(subset=[label_column, prediction_column])

print(df[prediction_column])
# Convert to integers
y_true = df[label_column].astype(int)
y_pred = df[prediction_column].astype(int)



# Count label occurrences
num_true_1 = (y_true == 1).sum()
num_true_0 = (y_true == 0).sum()
print(f"Number of true 1 labels: {num_true_1}")
print(f"Number of true 0 labels: {num_true_0}")

# Compute metrics
accuracy = accuracy_score(y_true, y_pred)
precision = precision_score(y_true, y_pred, average="binary", pos_label=1)
recall = recall_score(y_true, y_pred, average="binary", pos_label=1)
f1 = f1_score(y_true, y_pred, average="binary", pos_label=1)

# Confusion matrix
conf_matrix = confusion_matrix(y_true, y_pred)
tn, fp, fn, tp = conf_matrix.ravel()
specificity = tn / (tn + fp)

# Display results
print(f"Accuracy: {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall: {recall:.4f}")
print(f"Specificity: {specificity:.4f}")
print(f"F1-score: {f1:.4f}")
print("Confusion Matrix:")
print(conf_matrix)

# Print TP, FP, TN, FN
print(f"True Positives (TP): {tp}")
print(f"False Positives (FP): {fp}")
print(f"True Negatives (TN): {tn}")
print(f"False Negatives (FN): {fn}")

# Save to CSV
metrics_df = pd.DataFrame({
    "Metric": ["Accuracy", "Precision", "Recall", "Specificity", "F1-score", "TP", "FP", "TN", "FN"],
    "Value": [accuracy, precision, recall, specificity, f1, tp, fp, tn, fn]
})
metrics_df.to_csv(output_metrics_path, index=False)
print(f"Metrics saved to {output_metrics_path}")


# Get misclassified rows
df_misclassified = df[df[label_column] != df[prediction_column]]

# Save to separate CSV
df_misclassified.to_csv(false_preds_path, index=False)
print(f"Misclassified rows saved to: {false_preds_path}")
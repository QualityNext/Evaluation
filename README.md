# Evaluation

Periodically Evaluating a Testing Machine is necessary to maintain the Quality Control. Accuracy of a testing Machine is important but its is not the only measure we should look at. Specially when actual defective products are low. In modern manufacturing where actual defect percentages are less than 1% of the total production quantity our testing machine may pass every item and still score an accuracy of 99.00%. In a situation where there is extreme class imbalance, like where most of the products are actually good other Evaluation metrices are also to be considered.

Before moving on to our evaluation matrices we need to identify all possible condition:
1. If our Testing Equipment is saying the Quality is NOK and it is actually NOK we will call it TP (True Positive). We are taking both NOK as TP because the purpose of our Testing Equipment is to flag defective product.
2. If our Testing Equipment says Quality is NOK but it is actually OK we will call it FP (False Positive).
3. If oor Testing Equipment says Quality is OK but it is actually NOK we will call it FN (False Negative).
4. If our Testing Equipment says Quality is OK and it is actually OK we will call it TN (True Negative).

All possible conditions can be visualised as:

![All_Condition](images/All_cases.png)

## Evaluation Matrices:  
### Accuracy:
- Accyracy is a measure of how many time our Testing Equipment was able to correctly predict our product is OK or NOK from all the time testing was done.  

 ![Accuracy](images/Accuracy.png)

- Measuring accuracy is a good way of evaluation when the number of defective and non defective products are same in our dataset.
- We may simulate this condition by trying out equal ammount of OK and NOT OK product in our testing equipment and record how many time it correctly distinguish between the two.

### Precision:
- Precision is a measure of how many time our Testing Equipment was able to correctly predict that Quality is NOK out of all the times .

![Precision](images/Precision.png)

- Measuring Precision is a good way to evaluate our Testing Equipment when the False Positives are very costly.
- In a condition when every rejection is very expensive in terms of raw material or down time many False Positives can add up to cost us greater than just releasing the product specially in case of high volume no warranty condition.

### Recall:
- 
 

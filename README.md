# Evaluation

Periodically Evaluating a Testing Machine is necessary to maintain the Quality Control. Accuracy of a testing Machine is important but its is not the only measure we should look at. Specially when actual defective products are low. In modern manufacturing where actual defect percentages are less than 1% of the total production quantity our testing machine may pass every item and still score an accuracy of 99.00%. In a situation where there is extreme class imbalance, like where most of the products are actually good other Evaluation metrices are also to be considered.

Before moving on to our evaluation matrices we need to identify all possible condition:
1. If our Testing Equipment is saying the Quality is NOK and it is actually NOK we will call it TP (True Positive). We are taking both NOK as TP because the purpose of our Testing Equipment is to flag defective product.
2. If our Testing Equipment says Quality is NOK but it is actually OK we will call it FP (False Positive) this is a Type of error known as Type-I Error.
3. If our Testing Equipment says Quality is OK but it is actually NOK we will call it FN (False Negative) this is a type of error known as Type-II Error.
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
- Precision is a measure of how many time our Testing Equipment was able to correctly predict that Quality is NOK out of all the times it predicted quality is NOK.

![Precision](images/Precision.png)

- Measuring Precision is a good way to evaluate our Testing Equipment when the False Positives are very costly.
- In a condition when every rejection is very expensive in terms of raw material or down time many False Positives can add up to cost us greater than just releasing the product and later replace any defective product under waranty, this kind of condition may arise in case of production of expensive equipments where the chances of any defects are very rare.

### Recall:
- Recall is a measure of mow many thime our Testing Equipment was able to correctly predict Quality is NOK out of all the time Quality was actually NOK.

![Recall](images/Recall.png)

- Measuring Recall is a good way to evaluate our Testing Equipment when the False Negatives are very costly.
- In a condition when replacing the item under waranty becomes very expensive in terms of reputation or maintenance cost. This kind of situation may arrise in case of manufacturing of high volume comparatively expensive products like automobile etc.

### F1-Score:
- F1-Score is the measure of combined Recall and Precision.

![F1-Score](images/F1-Score.png)

- Measuring F1-Score is a prefered as a Evaluation metrics when False Positives and False Negatives are equally expensive.
- In a condition when we would like to avoid both False Positives and False Negatives. Naturally we would like to avoide both type of errors in our testing but reducing both type of error at the same time may become expensive.

### Relation between Type I Error (α-Error) and Type II Error (β-Error):
- By increasing the sensitivity of our Testing Equipment we can reduce the β-Error but this will increase our α-Error.
- With our Testing Equipment if we want to measure the thickness of a product with acceptable limit 9.5 mm to 10.5 mm. By increasing the sensitivity of our test equipment we decided to flag the product NOK above or below the limit 10.3 mm and 9.7 mm respectively, this will reduce the number of time we pass a defective product, or reduce β-Error but it will increase the rejection of acceptable products, or increase α-Error. Conversely if we decide to set the testing machine with reduced sensitivity, by allowing it to accept products within 9.2 mm to 10.8 mm this will reduce the number of rejection of acceptable parts but allow not acceptable parts to pass without flagging it NOK.
- Setting the machine to exactly as per the acceptable limits is not possible because of measurement uncertainity, variation of environmental conditions and many random event that do not allow exact measurement. So, we have to use our engineering judgement.


### YouTube Link: 
https://youtu.be/gWrmGPa6tPE

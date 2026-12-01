marks=[78,67,90,78,98,56,76,89,90,68]
total=sum(marks)
average=total/len(marks)
print("Average Marks:", average)
min_marks=min(marks)
print("Minimum Marks:", min_marks)
max_marks=max(marks)
print("Maximum Marks:", max_marks)
fun=[i for i in marks if i>average]
print("Marks greater than average:", fun)
marks.sort(reverse=True)
print("Marks in descending order:", marks)
for i in range(len(marks)-3,len(marks)):
    marks[i]=0
print("Marks after setting top 3 to 0:", marks)
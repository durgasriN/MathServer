# Ex.03 Design a Website for Server Side Processing
## Date:20/11/26

## AIM:
To create a web page to calculate Churn Rate using server-side scripts.

## FORMULA:
Churn Rate = (CustLost / InitCust) * 100
<br> InitCust --> Initial Customers Count
<br> CustLost --> Customers Lost Count

## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Create a HTML file to implement form based input and output.

### Step 5:
Create python programs for views and urls to perform server side processing.

### Step 6:
Receive input values from the form using request.POST.get().

### Step 7:
Calculate the Result using the given formula.

### Step 8:
Display the calculated result in the server console.

### Step 9:
Render the result to the HTML template.

### Step 10:
Publish the website in Localhost.

## PROGRAM:
```
math.html

<html>
    <head>
        <title>Churnrate</title>
    </head>
    <body bgcolor="light blue">
        <h2>Durgasri N (26019019)</h2>
        <form method="POST">
           {%csrf_token%}
           <label>Total_Customers</label>
           <input type="number" name="initialcustomer" value="{{ic}}"><br><br>
           <label>Customers_Left</label>
           <input type="number" name="customerlost" value="{{cl}}"><br><br>
           <input type="submit" value="Get Result"><br><br>
           <label>Churn_Rate</label>
           <input type="text" value="{{churnrate}}">
       </form>
    </body>
</html>

views.py 

from django.shortcuts import render
def churnrate(request):
    ic = float(request.POST.get('initialcustomer', '0'))
    cl = float(request.POST.get('customerlost', '0'))
    churnrate = ic + (ic * cl / 100) if request.method == 'POST' else 0
    print("initialcustomer =",ic)
    print("customerlost=",cl)
    print("total churnrate =",churnrate)
    return render(request, 'myapp/math.html',{'ic': ic, 'cl': cl, 'churnrate': churnrate})

urls.py 

from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('',views.churnrate,name='calculate_churnrate')
]

```

## OUTPUT - SERVER SIDE:
![alt text](image-1.png)

## OUTPUT - WEBPAGE:
![alt text](image.png)

## RESULT:
The the web page to calculate Churn Rate using server-side scripts is created successfully.

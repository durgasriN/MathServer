from django.shortcuts import render
def churnrate(request):
    ic = float(request.POST.get('initialcustomer', '0'))
    cl = float(request.POST.get('customerlost', '0'))
    churnrate = ic + (ic * cl / 100) if request.method == 'POST' else 0
    print("initialcustomer =",ic)
    print("customerlost=",cl)
    print("total churnrate =",churnrate)
    return render(request, 'myapp/math.html',{'ic': ic, 'cl': cl, 'churnrate': churnrate})
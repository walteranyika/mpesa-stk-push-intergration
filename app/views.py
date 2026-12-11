import json

from django.http import HttpResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django_daraja.mpesa.core import MpesaClient

from app.models import Payment


# Create your views here.
def initiate(request):
    cl = MpesaClient()
    phone_number = '0723740215'
    amount = 1
    account_reference = 'reference'
    transaction_desc = 'Description'
    callback_url = 'https://mature-octopus-causal.ngrok-free.app/callback'
    response = cl.stk_push(phone_number, amount, account_reference, transaction_desc, callback_url)
    m_id = response.merchant_request_id
    c_id = response.checkout_request_id
    Payment.objects.create(amount=amount, mid=m_id, cid=c_id, phone=phone_number)
    error_code = response.error_code
    print(error_code, m_id, c_id)
    return HttpResponse(response)


@csrf_exempt
def callback(request):
    result = json.loads(request.body)
    print(result)
    mid = result["Body"]["stkCallback"]["MerchantRequestID"]
    cid = result["Body"]["stkCallback"]["CheckoutRequestID"]
    code = result["Body"]["stkCallback"]["ResultCode"]
    print(f"From Callback Result {mid} {cid} {code}")
    p = Payment.objects.filter(mid = mid, cid=cid).first()
    if p and code==0:
        p.status = True
        p.save()

    return HttpResponse({"message": "Successfully received"})
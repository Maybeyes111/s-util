import requests,json,sys,re
requests.packages.urllib3.disable_warnings()
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
BASE="https://panel.setupay.co.in/SignIn.aspx/"
S=requests.Session(); S.headers.update({"User-Agent":UA,"Accept":"application/json, text/javascript, */*; q=0.01","Content-Type":"application/json; charset=utf-8","X-Requested-With":"XMLHttpRequest","Referer":"https://panel.setupay.co.in/SignIn","Origin":"https://panel.setupay.co.in"})

def pm(m,d):
    r=S.post(BASE+m,data=json.dumps(d),verify=False,timeout=25)
    return r

def show(tag,r):
    t=r.text.strip()
    print(tag+" st="+str(r.status_code)+" len="+str(len(t))+" body="+t[:400])

def check(u):
    r=pm("checkUser",{"loginId":u}); show("checkUser "+u,r)

def login(u,p,mode="OTP",tf=""):
    r=pm("login",{"loginId":u.upper(),"password":p,"mode":mode,"twofavalue":tf,"lat":"28.6139","longs":"77.2090","device":"WEB","deviceFingerprint":"2a1b3c4d-ABC"}); show("login "+u+" p="+p, r)

if __name__=="__main__":
    a=sys.argv[1]
    if a=="ip": show("getClientIp",pm("getClientIp",{}))
    elif a=="check":
        for u in sys.argv[2:]: check(u)
    elif a=="login": login(sys.argv[2],sys.argv[3])
    elif a=="methods":
        for m in ["getClientIp","checkUser","login","otpVerify","sendOtp","GetOtp","ForgotPassword","getUser","test"]:
            try:
                r=pm(m,{"loginId":"test"}); show(m,r)
            except Exception as e: print(m+" ERR "+str(e))

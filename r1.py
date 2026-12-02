import requests,re,sys
requests.packages.urllib3.disable_warnings()
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"

def fetch(url,sess=None):
    s=sess or requests.Session()
    s.headers.update({"User-Agent":UA,"Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"})
    return s.get(url,verify=False,timeout=25,allow_redirects=True)

def show_forms(t,ctx):
    print("=== "+ctx+" len="+str(len(t)))
    for m in re.finditer(r"<form[^>]*>",t,re.I):
        print("FORM: "+m.group(0)[:400])
    for m in re.finditer(r"<(input|select|textarea)[^>]*>",t,re.I):
        tag=m.group(0)
        print(tag[:500])

def fld(h,n):
    m=re.search("name=\""+re.escape(n)+"\"[^>]*?value=\"([^\"]*)\"",h)
    return m.group(1) if m else ""

if __name__=="__main__":
    which=sys.argv[1] if len(sys.argv)>1 else "forms"
    if which=="forms":
        r=fetch("https://panel.setupay.co.in/SignIn");show_forms(r.text,"PANEL SignIn")
        r=fetch("https://panel.setupay.co.in/ForgotPassword");show_forms(r.text,"PANEL FP")
        r=fetch("https://support.setupay.co.in/");show_forms(r.text,"SUPPORT")

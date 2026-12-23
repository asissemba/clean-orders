import csv,sys

def do(f):
    d=[]
    x=open(f)
    r=csv.DictReader(x)
    for i in r:
        d.append(i)
    x.close()
    return d

def calc(d):
    res=[]
    for i in range(len(d)):
        nm=d[i]['product']
        pr=float(d[i]['unit_price'])
        qt=int(d[i]['quantity'])
        tot=pr*qt
        disc=0
        if qt>10:
            disc=tot*0.1
        elif qt>5:
            disc=tot*0.05
        else:
            disc=0
        fin=tot-disc
        res.append({'product':nm,'unit_price':pr,'quantity':qt,'subtotal':tot,'discount':disc,'total':fin})
    return res

def show(data):
    g=0
    for item in data:
        print(item['product']+': $'+str(round(item['total'],2)))
        g=g+item['total']
    print('Grand total: $'+str(round(g,2)))

if __name__=='__main__':
    x=do(sys.argv[1])
    y=calc(x)
    show(y)
